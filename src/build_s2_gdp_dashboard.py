"""Fit both severity models for the S2 dashboard.

Run from the repository root, then rebuild the evidence data:
    .venv/bin/python src/build_s2_gdp_dashboard.py
    .venv/bin/python src/build_scenario_evidence.py
"""

import json
from itertools import product
from pathlib import Path
from tempfile import NamedTemporaryFile

import numpy as np
import pandas as pd

from build_scenario_evidence import DASHBOARD, ROOT, SHOCKS, financial_observations, survey_data
from eurostat_util import ISO, decode


RAW = ROOT / "data/raw/eurostat_s2"
OUTPUT = SHOCKS / "s2_gdp"
FRANCE = "FRA"
BOOTSTRAPS = 4000


def eurostat_series(filename, frequency):
    data = decode(RAW / filename)
    data = data[data.geo.isin(ISO)].assign(iso3=lambda d: d.geo.map(ISO))
    data["period"] = pd.PeriodIndex(data.time, freq=frequency)
    return data.pivot(index="period", columns="iso3", values="value").sort_index()


def severity():
    unemployment = eurostat_series("une_rt_m_monthly_unemployment.json", "M")
    gdp = eurostat_series("namq_10_gdp_quarterly_real.json", "Q")
    unemployment_baseline = unemployment.loc["2007"].mean()
    peak = unemployment.rolling(3, min_periods=3).mean().loc["2008":"2014"].max()
    gdp_baseline = gdp.loc["2007"].mean()
    trough = gdp.loc["2008":"2014"].min()
    return pd.DataFrame({
        "unemp": peak - unemployment_baseline,
        "gdp_fall": (100 * (1 - trough / gdp_baseline)).clip(lower=0),
    }).rename_axis("iso3")


def observed_outcomes(countries):
    surveys = pd.DataFrame(financial_observations(survey_data(set(countries))))
    # The study also has a before-and-after crisis comparison using the same countries
    # and severity measures, separate from its panel of elections outside the crisis.
    elections = pd.read_csv(SHOCKS / "s2_country_severity.csv", usecols=[
        "iso3", "post_election", "d_radical", "d_turnout",
    ]).rename(columns={"post_election": "surveyDate", "d_radical": "radical_vote", "d_turnout": "turnout"})
    elections = elections.melt(
        id_vars=["iso3", "surveyDate"], value_vars=["radical_vote", "turnout"],
        var_name="outcome", value_name="observed",
    ).assign(horizon=0)
    return pd.concat([surveys, elections], ignore_index=True)


def half_width(errors):
    """Same finite-sample order statistic as the S2 notebook."""
    rank = min(len(errors), int(np.ceil(0.90 * (len(errors) + 1))))
    return float(np.sort(errors)[rank - 1])


def estimate(group, predictors, settings, rng):
    countries = group.iso3.to_numpy()
    y = group.observed.to_numpy()
    x = group[predictors].to_numpy()
    design = np.column_stack([np.ones(len(x)), x])
    training = countries != FRANCE
    xt, yt = design[training], y[training]
    fit, _, rank, _ = np.linalg.lstsq(xt, yt, rcond=None)
    if rank < design.shape[1]:
        raise ValueError(f"Insufficient independent variation for {', '.join(predictors)}.")

    # Resample countries, keeping the GDP and unemployment coefficients from each
    # draw together so the range retains their covariance at every setting.
    n = len(yt)
    draws = np.empty((BOOTSTRAPS, len(predictors)))
    for i, sample in enumerate(rng.integers(0, n, size=(BOOTSTRAPS, n))):
        draws[i] = np.linalg.lstsq(xt[sample], yt[sample], rcond=None)[0][1:]
    reading = settings @ fit[1:]
    ranges = np.hstack([
        np.quantile(draws @ settings[start:start + 256].T, [0.05, 0.95], axis=0)
        for start in range(0, len(settings), 256)
    ])
    grid = pd.DataFrame(settings, columns=predictors).assign(
        reading=reading, ci_low=np.minimum(ranges[0], reading),
        ci_high=np.maximum(ranges[1], reading), n=n,
    )

    rows = []
    for i, country in enumerate(countries):
        holdout = training & (countries != country)
        fitted = np.linalg.lstsq(design[holdout], y[holdout], rcond=None)[0]
        rows.append({
            "iso3": country, "predicted": x[i] @ fitted[1:], "actual": y[i] - fitted[0],
            "observed": y[i], "surveyDate": group.surveyDate.iloc[i],
        })
    backtest = pd.DataFrame(rows)
    errors = (backtest.actual - backtest.predicted).abs()
    calibration = backtest.iso3.ne(FRANCE)
    band = half_width(errors[calibration])
    backtest["half_width"] = [
        half_width(errors[calibration & backtest.iso3.ne(country)]) for country in backtest.iso3
    ]
    diagnostics = {
        "countries": n, **dict(zip((f"{name.removesuffix('_fall')}_coef" for name in predictors), fit[1:])),
        "half_width": band, "mae": errors.mean(), "no_change_mae": backtest.actual.abs().mean(),
    }
    return grid, backtest, diagnostics


def dashboard_data(grid, backtest, diagnostics, unemp_grid, gdp_grid, countries, comparison):
    cells = {}
    for (outcome, horizon), group in grid.groupby(["outcome", "horizon"]):
        cells[f"{outcome}|{horizon}"] = {
            "line": group.reading.round(3).tolist(),
            "line_low": group.ci_low.round(3).tolist(),
            "line_high": group.ci_high.round(3).tolist(),
            "n": int(group.n.iloc[0]),
        }
    survey_diagnostics = diagnostics[diagnostics.horizon.gt(0)]
    france = countries.loc[FRANCE]
    params = [{
        "id": "unemp_pp", "label": "Rise in unemployment", "unit": "pp",
        "min": 0, "max": unemp_grid[-1], "step": 0.5, "default": 3, "type": "range",
        "note": "Peak three-month unemployment rate in 2008–2014 above its 2007 average.",
    }]
    axes = [unemp_grid]
    evidence_note = "One historical crisis. Severity is based on the rise in unemployment."
    threshold = (
        "Crisis follow-ups are dated from September 2008. Severity is measured as the rise "
        "from 2007 average unemployment to the peak three-month rate in 2008–2014."
    )
    cautions = [
        "The fitted estimates compare countries in one historical crisis. Bank rescues, austerity and political events also differed between countries.",
    ]
    if gdp_grid is None:
        cautions.append("Severity covers the full crisis. A country's unemployment peak may come after the selected survey or election.")
    else:
        params.append({
            "id": "gdp_fall", "label": "Fall in real GDP", "unit": "%",
            "min": 0, "max": gdp_grid[-1], "step": 0.5, "default": 3, "type": "range",
            "note": "Percent below the 2007 average at the lowest quarter in 2008–2014. Use 0% when output stayed above its 2007 level.",
        })
        axes.append(gdp_grid)
        evidence_note = "One historical crisis. " + comparison
        threshold = (
            "Crisis follow-ups are dated from September 2008. Severity is fitted jointly using the change "
            "from 2007 to peak unemployment and the percentage fall from 2007 real GDP to its lowest quarter in 2008–2014."
        )
        cautions.extend([
            "Severity covers the full crisis. A country's lowest GDP or highest unemployment may come after the selected survey or election.",
            comparison,
            "Unusual combinations of GDP loss and unemployment rise can rely on few comparable countries. Past shocks shows which countries were close on both measures.",
        ])
    cautions.append("Vote outcomes compare the last election before 2008 with the first available from 2011 to June 2015. Turnout uses countries with an eligible comparison.")
    scenario = {
        "params": params,
        "evidence_note": evidence_note,
        "threshold": threshold,
        "episodes": [
            "The 2008–2014 financial and sovereign-debt crisis in the EU.",
            "France is held out. The estimates compare the other EU countries with available outcomes.",
        ],
        "sources": [
            "Eurostat quarterly real GDP (namq_10_gdp), seasonally and calendar adjusted.",
            "Eurostat monthly unemployment (une_rt_m), seasonally adjusted.",
            "Eurobarometer (GESIS) survey changes since 2006–07. ParlGov/PopuList and PPEG for the election comparison.",
        ],
        "country_note": f"France: unemployment rose {france.unemp:.1f} points and real GDP fell {france.gdp_fall:.1f}%.",
        "election_note": "Vote estimates compare the last pre-crisis election with the first election from 2011 to June 2015.",
        "backtest_note": "back-test: held-out countries in the trust-in-government range at this follow-up",
        "fc_note": "The France comparison is displayed for trust in government at the selected survey.",
        "single_q": {
            f"{row.outcome}|{row.horizon}": round(row.half_width, 1)
            for row in survey_diagnostics.itertuples()
        },
        "cautions": cautions,
    }
    rows = []
    for r in backtest[backtest.horizon.gt(0)].itertuples():
        rows.append({
            "scenario": "S2", "outcome": r.outcome, "horizon": int(r.horizon), "episode": r.iso3,
            "pred_low": round(r.predicted - r.half_width, 1), "pred_high": round(r.predicted + r.half_width, 1),
            "actual": round(r.actual, 1),
        })
    return {
        "scenario": scenario,
        "grid": {
            "params": [param["id"] for param in params], "axes": axes,
            "shapes": False, "cells": cells,
        },
        "backtest": rows,
        "france_check": [dict(row, episode="France 2008–2014") for row in rows if row["episode"] == FRANCE],
    }


def fit_model(data, predictors, axes):
    settings = np.array(list(product(*axes)))
    rng = np.random.default_rng(20261124)
    grids, tests, diagnostics = [], [], []
    for (outcome, horizon), group in data.groupby(["outcome", "horizon"]):
        grid, backtest, fit = estimate(group, predictors, settings, rng)
        grids.append(grid.assign(outcome=outcome, horizon=horizon))
        tests.append(backtest.assign(outcome=outcome, horizon=horizon))
        diagnostics.append({"outcome": outcome, "horizon": horizon, **fit})
    return pd.concat(grids, ignore_index=True), pd.concat(tests, ignore_index=True), pd.DataFrame(diagnostics)


def main():
    countries = severity()
    unemp_grid = [step / 2 for step in range(41)]
    gdp_grid = [step / 2 for step in range(int(countries.gdp_fall.max() * 2) + 1)]
    data = observed_outcomes(countries.index).join(countries, on="iso3").dropna(
        subset=["observed", "unemp", "gdp_fall"],
    ).sort_values(["outcome", "horizon", "iso3"])
    grid, backtest, joint = fit_model(data, ["unemp", "gdp_fall"], [unemp_grid, gdp_grid])
    unemp_grid_data, unemp_backtest, unemp = fit_model(data, ["unemp"], [unemp_grid])
    diagnostics = joint.rename(columns={"mae": "joint_mae"}).merge(
        unemp[["outcome", "horizon", "mae"]].rename(columns={"mae": "unemployment_only_mae"}),
        on=["outcome", "horizon"], validate="one_to_one",
    )
    survey_diagnostics = diagnostics[diagnostics.horizon.gt(0)]
    improved = int(survey_diagnostics.joint_mae.lt(survey_diagnostics.unemployment_only_mae).sum())
    comparison = (
        f"Adding GDP reduced the average miss in {improved} of {len(survey_diagnostics)} survey back-tests."
    )
    payload = {
        "unemployment": dashboard_data(unemp_grid_data, unemp_backtest, unemp, unemp_grid, None, countries, comparison),
        "withGdp": dashboard_data(grid, backtest, joint, unemp_grid, gdp_grid, countries, comparison),
    }

    source = "// Generated by src/build_s2_gdp_dashboard.py.\nwindow.S2_MODELS = "
    source += json.dumps(payload, allow_nan=False, separators=(",", ":"), ensure_ascii=False) + ";\n"
    OUTPUT.mkdir(parents=True, exist_ok=True)
    grid.round(4).to_csv(OUTPUT / "grid.csv", index=False)
    unemp_grid_data.round(4).to_csv(OUTPUT / "unemployment_grid.csv", index=False)
    unemp_backtest.round(4).to_csv(OUTPUT / "unemployment_backtest.csv", index=False)
    case_keys = ["outcome", "horizon", "iso3"]
    unemp_errors = unemp_backtest.assign(unemployment_only_error=lambda d: (d.actual - d.predicted).abs())
    backtest = backtest.merge(unemp_errors[case_keys + ["unemployment_only_error"]], on=case_keys, validate="one_to_one")
    backtest[[
        "iso3", "predicted", "actual", "observed", "surveyDate", "unemployment_only_error",
        "half_width", "outcome", "horizon",
    ]].round(4).to_csv(OUTPUT / "backtest.csv", index=False)
    diagnostics[[
        "outcome", "horizon", "countries", "unemp_coef", "gdp_coef", "half_width",
        "joint_mae", "unemployment_only_mae", "no_change_mae",
    ]].round(4).to_csv(OUTPUT / "diagnostics.csv", index=False)
    with NamedTemporaryFile(mode="w", encoding="utf8", dir=DASHBOARD, delete=False) as temp:
        temp.write(source)
        temporary = Path(temp.name)
    temporary.chmod(0o644)
    temporary.replace(DASHBOARD / "s2-gdp-data.js")
    print(f"Fitted both models in {len(diagnostics)} outcome/follow-up cells and wrote {len(grid) + len(unemp_grid_data):,} grid points")


if __name__ == "__main__":
    main()
