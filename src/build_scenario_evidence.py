"""Export the historical evidence shown in the S1/E/S2 scenario dashboard."""

import json
from collections import defaultdict
from pathlib import Path
from tempfile import NamedTemporaryFile

import pandas as pd

from eurostat_util import ISO


ROOT = Path(__file__).resolve().parents[1]
SHOCKS = ROOT / "outputs/model"
DASHBOARD = ROOT / "scenario_dashboard"
COUNTRIES = {**ISO, "GB": "GBR", "UK": "GBR"}
OUTCOMES = {
    "trust_gov": "trust_gov_pct",
    "trust_parl": "trust_parl_pct",
    "trust_parties": "trust_parties_pct",
    "satisf_dem": "swd_pct",
}
OUTCOME_NAMES = {"swd": "satisf_dem"}
S2_LABELS = {
    "Trust in government": "trust_gov", "Trust in parliament": "trust_parl",
    "Trust in political parties": "trust_parties", "Satisfied with democracy": "satisf_dem",
}


def survey_data(countries):
    data = pd.read_csv(ROOT / "data/processed/eb_panel.csv",
                       usecols=["country", "za", "fieldwork_median", *OUTCOMES.values()])
    data["iso3"] = data.country.map(COUNTRIES)
    data = data[data.iso3.isin(countries)].sort_values(["iso3", "fieldwork_median"])
    return {
        country: [
            {
                "za": row.za, "date": row.fieldwork_median,
                "values": {outcome: getattr(row, column) for outcome, column in OUTCOMES.items()
                           if pd.notna(getattr(row, column))},
            }
            for row in group.itertuples()
        ]
        for country, group in data.groupby("iso3", sort=False)
    }


def followups(surveys):
    return {
        (country, outcome): [w["date"] for w in rows if outcome in w["values"]]
        for country, rows in surveys.items()
        for outcome in OUTCOMES
    }


def energy_cases(episodes, waves):
    by_country = defaultdict(list)
    for episode in episodes:
        by_country[episode["country"]].append(episode)
    cases = defaultdict(list)
    for row in pd.read_csv(SHOCKS / "e_backtest.csv").itertuples():
        outcome = OUTCOME_NAMES.get(row.outcome, row.outcome)
        # The archived exports round spell intensity to different precision.
        matches = [
            episode for episode in by_country[row.iso3]
            if episode["months"] == row.spell_months
            and abs(episode["rise"] - row.spell_yoy) <= 0.011
            and episode["start"] <= row.date[:7]
        ]
        if len(matches) != 1:
            raise ValueError(f"Expected one energy episode for {row.iso3} at {row.date}, got {len(matches)}")
        dates = waves[row.iso3, outcome]
        after = dates[dates.index(row.date) + int(row.horizon) - 1]
        cases[f"{outcome}|{row.horizon}"].append({
            "id": matches[0]["id"], "country": row.iso3, "surveyDate": after,
            "predicted": row.predicted, "actual": row.actual, "observed": row.observed_change,
        })
    return cases


def government_episodes(backtest):
    endings = pd.read_csv(ROOT / "data/processed/s1_all_endings_dataset.csv")
    ids = set(backtest.episode)
    rows = endings[endings.episode_id.isin(ids)]
    if len(rows) != len(ids):
        raise ValueError("Missing or duplicated government episode records")
    return [
        {
            "id": row.episode_id, "country": row.iso3, "start": row.event_date,
            "days": int(row.days_until_non_caretaker_cabinet) if pd.notna(row.days_until_non_caretaker_cabinet) else None,
            "earlier": int(row.early_endings_24m_before),
            "early": bool(row.next_election_gap_days <= 365),
        }
        for row in rows.sort_values("event_date").itertuples()
    ]


def government_cases(backtest, waves):
    cases = defaultdict(list)
    for row in backtest.itertuples():
        outcome = OUTCOME_NAMES.get(row.outcome, row.outcome)
        country = row.episode[:3]
        dates = waves[country, outcome]
        after = dates[dates.index(row.wave_date) + int(row.horizon) - 1]
        cases[f"{outcome}|{row.horizon}"].append({
            "id": row.episode, "country": country, "surveyDate": after,
            "predicted": row.predicted, "actual": row.actual, "observed": row.observed_change,
        })
    return cases


def financial_observations(surveys):
    """Reconstruct the observed 2006–07 to follow-up changes in the S2 study."""
    horizons = pd.read_csv(SHOCKS / "s2_dashboard_horizons.csv")
    waves = {
        (S2_LABELS[outcome], h): za
        for outcome, h, za, _ in horizons.itertuples(index=False, name=None)
    }
    by_wave = {(country, row["za"]): row for country, rows in surveys.items() for row in rows}
    baseline = {}
    for country, rows in surveys.items():
        for outcome in OUTCOMES:
            values = [row["values"][outcome] for row in rows
                      if "2006" <= row["date"] < "2008" and outcome in row["values"]]
            if values:
                baseline[country, outcome] = sum(values) / len(values)
    for (outcome, horizon), za in waves.items():
        for country in surveys:
            survey = by_wave.get((country, za))
            before = baseline.get((country, outcome))
            if survey and before is not None and outcome in survey["values"]:
                yield {
                    "outcome": outcome, "horizon": horizon, "iso3": country,
                    "observed": survey["values"][outcome] - before, "surveyDate": survey["date"],
                }


def financial_cases(filename):
    cases = defaultdict(list)
    backtest = pd.read_csv(SHOCKS / "s2_gdp" / filename)
    for row in backtest[backtest.horizon.gt(0)].itertuples():
        cases[f"{row.outcome}|{row.horizon}"].append({
            "id": row.iso3, "country": row.iso3, "predicted": row.predicted, "actual": row.actual,
            "surveyDate": row.surveyDate, "observed": row.observed,
        })
    return cases


def main():
    episodes = [
        {
            "id": f"{r.iso3}-{r.start}", "country": r.iso3, "start": r.start, "end": r.end,
            "months": r.months, "rise": r.yoy,
        }
        for r in pd.read_csv(SHOCKS / "e_spells.csv").itertuples()
    ]
    s1_backtest = pd.read_csv(SHOCKS / "s1_backtest.csv")
    government = government_episodes(s1_backtest)
    financial = [
        {
            "id": row.iso3, "country": row.iso3, "rise": row.u_rise, "peak": row.u_peak_month,
            "gdpFall": row.gdp_below_2007,
        }
        for row in pd.read_csv(SHOCKS / "s2_country_severity.csv").itertuples()
    ]
    surveys = survey_data({row["country"] for row in episodes + government + financial})
    waves = followups(surveys)
    energy = energy_cases(episodes, waves)
    plotted_energy_ids = {row["id"] for rows in energy.values() for row in rows}
    episodes = [row for row in episodes if row["id"] in plotted_energy_ids]
    payload = {
        "episodes": {"S1": government, "E": episodes, "S2": financial},
        "backtests": {
            "S1": government_cases(s1_backtest, waves), "E": energy,
            "S2": financial_cases("unemployment_backtest.csv"),
        },
        "s2BacktestWithGdp": financial_cases("backtest.csv"),
    }
    source = "// Generated by src/build_scenario_evidence.py.\nwindow.SCENARIO_EVIDENCE = "
    source += json.dumps(payload, allow_nan=False, separators=(",", ":")) + ";\n"
    with NamedTemporaryFile(mode="w", encoding="utf8", dir=DASHBOARD, delete=False) as temp:
        temp.write(source)
        temporary = Path(temp.name)
    temporary.chmod(0o644)
    temporary.replace(DASHBOARD / "evidence-data.js")
    print(f"{len(government)} government falls, {len(episodes)} energy surges and {len(financial)} financial-crisis country records")


if __name__ == "__main__":
    main()
