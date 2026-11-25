"""Continuous-exposure panel: do trust and satisfaction with democracy move with unemployment and energy prices, within countries?

Unit: country x Eurobarometer wave (2001 on, France left out). Outcome: trust in government, parliament, parties, satisfaction with democracy (% of respondents).
Regressors: 6-month average unemployment rate to the fieldwork month; 12-month average HICP energy inflation. Country and wave fixed effects,
90% wild cluster bootstrap-t by country. Writes outputs/model/continuous_exposure_panel.csv and continuous_unemployment_robustness.csv.
Association within countries over time, not an experiment. Run from the project folder: PYTHONPATH=src .venv/bin/python src/build_continuous_panel.py
"""
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[1]
src = (ROOT / "src/build_vote_effects.py").read_text()
exec(src.split("# ---- government falls")[0])                       # decode, U (unemployment), en (energy), ISO, imports
exec(src[src.index("def fit("):src.index("OUTC = ")])               # fit, wild
ISO["GR"] = "GRC"
p = pd.read_csv(ROOT / "data/processed/eb_panel.csv", parse_dates=["fieldwork_median"])
p["iso3"] = p.country.map(ISO); p = p.dropna(subset=["iso3"]); p = p[(p.fieldwork_median >= "2001-01-01") & (p.iso3 != "FRA")]
p["m"] = p.fieldwork_median.dt.to_period("M"); p["yr"] = p.fieldwork_median.dt.year
p["unemp"] = [U[r.iso3].loc[r.m - 5:r.m].mean() if r.iso3 in U.columns else np.nan for r in p.itertuples()]
p["energy12"] = [en[r.iso3].loc[r.m - 11:r.m].mean() if r.iso3 in en.columns else np.nan for r in p.itertuples()]
OUTS = ["trust_gov_pct", "trust_parl_pct", "trust_parties_pct", "swd_pct"]


def run(q, xs):
    D = pd.concat([pd.get_dummies(q.iso3, prefix="c", drop_first=True, dtype=float), pd.get_dummies(q.eb.astype(str), prefix="w", drop_first=True, dtype=float)], axis=1)
    q = pd.concat([q, D], axis=1).assign(years=0.0, fe="x"); rows = []
    for yc in OUTS:
        qq = q.dropna(subset=[yc] + xs); m = fit(qq, yc, xs + list(D.columns), "fe"); th, lo, hi = wild(m, xs, B=499)
        rows += [{"outcome": yc[:-4], "term": x, "n": m["n"], "coef_per_unit": th[i], "ci_low": lo[i], "ci_high": hi[i]} for i, x in enumerate(xs)]
    return pd.DataFrame(rows).round(3)


main = pd.concat([run(p, ["unemp"]).assign(spec="unemployment"), run(p, ["energy12"]).assign(spec="energy"), run(p, ["energy12", "unemp"]).assign(spec="both")])
main.to_csv(ROOT / "outputs/model/continuous_exposure_panel.csv", index=False)
subs = {"all": p, "excluding 2008-2014": p[~p.yr.between(2008, 2014)], "2015 onward": p[p.yr >= 2015], "2001-2007": p[p.yr <= 2007],
        "excluding six stress countries": p[~p.iso3.isin(["GRC", "ESP", "IRL", "PRT", "ITA", "CYP"])]}
rob = pd.concat([run(d, ["unemp"]).assign(sample=k) for k, d in subs.items()])
rob.to_csv(ROOT / "outputs/model/continuous_unemployment_robustness.csv", index=False)
print(main.to_string()); print(rob.to_string())

# ---- lagged unemployment (outcome at the survey; unemployment L months earlier) and single country-wave ranges -> outputs/model/u_coefs.csv
rows = []
for L in (0, 12, 24):
    q = p.copy()
    q["unemp"] = [U[r.iso3].loc[r.m - L - 5:r.m - L].mean() if r.iso3 in U.columns else np.nan for r in q.itertuples()]
    D = pd.concat([pd.get_dummies(q.iso3, prefix="c", drop_first=True, dtype=float), pd.get_dummies(q.eb.astype(str), prefix="w", drop_first=True, dtype=float)], axis=1)
    q = pd.concat([q, D], axis=1).assign(years=0.0, fe="x")
    for yc in OUTS:
        qq = q.dropna(subset=[yc, "unemp"]); m = fit(qq, yc, ["unemp"] + list(D.columns), "fe"); th, lo, hi = wild(m, ["unemp"], B=999)
        rows.append({"outcome": yc[:-4], "lag_months": L, "n": m["n"], "coef": th[0], "ci_low": lo[0], "ci_high": hi[0], "single_half_width": float(np.quantile(np.abs(m["u"]), 0.90)),
                     "countries": m["G"]})
pd.DataFrame(rows).round(3).to_csv(ROOT / "outputs/model/u_coefs.csv", index=False)
print(pd.DataFrame(rows).round(2).to_string())
