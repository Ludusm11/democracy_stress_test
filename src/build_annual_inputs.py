"""Country-year panel of candidate inputs for the "what moves democracy" matrix: data/processed/country_year_inputs.csv.

EU-27, calendar years 2000-2026 (2026 = months available). Monthly series are averaged over the calendar year. Each input has a group, a unit and a source:

 labour      unemp (%), youth_unemp (% of 15-24 active), employment_rate (% of 20-64)
 prices      inflation (headline HICP, % y/y), food_infl (%), energy_infl (%)
 growth      gdp_growth (real, % y/y), house_prices (house-price index, % y/y, 2005 on)
 public      deficit (net lending, % GDP, negative = deficit), debt (% GDP), spread (10-year yield minus Germany's, pp)
 social      gini (disposable income), poverty_exclusion (% at risk of poverty or social exclusion)
 migration   asylum_per_1000 (first-time asylum applicants per 1,000 inhabitants)
 politics    govt_falls (early government endings in the year, S1 definition)

Run: PYTHONPATH=src .venv/bin/python src/build_annual_inputs.py
"""
from pathlib import Path
import numpy as np, pandas as pd
from eurostat_util import decode, ISO, EU27

ROOT = Path(__file__).resolve().parents[1]; RAW = ROOT / "data/raw"
YEARS = list(range(2000, 2027))


def monthly_to_annual(old, new=None, geo="geo"):
    d = decode(old)
    if new is not None:
        n = decode(new); d = pd.concat([d[d.time <= "2025-12"], n[n.time >= "2026-01"]])
    d = d[d[geo].isin(ISO)].assign(iso3=lambda x: x[geo].map(ISO), year=lambda x: x.time.str[:4].astype(int))
    return d.groupby(["iso3", "year"]).value.mean()


def annual(path, **filt):
    d = decode(path)
    for k, v in filt.items():
        d = d[d[k] == v]
    d = d[d.geo.isin(ISO)]
    return d.assign(iso3=d.geo.map(ISO), year=d.time.astype(int)).groupby(["iso3", "year"]).value.mean()


S2, EN, MA, XI = RAW / "eurostat_s2", RAW / "eurostat_energy", RAW / "eurostat_macro_annual", RAW / "eurostat_inputs"
series = {}
series["unemp"] = monthly_to_annual(S2 / "une_rt_m_monthly_unemployment.json")
series["youth_unemp"] = annual(S2 / "une_rt_a_youth_unemployment.json")
series["employment_rate"] = annual(XI / "employment_rate.json")
series["inflation"] = monthly_to_annual(EN / "prc_hicp_manr_allitems.json", EN / "prc_hicp_minr_allitems_ecoicop2.json")
series["food_infl"] = monthly_to_annual(XI / "hicp_food_monthly.json", XI / "hicp_food_ecoicop2.json")
series["energy_infl"] = monthly_to_annual(EN / "prc_hicp_manr_energy.json", EN / "prc_hicp_minr_energy_ecoicop2.json")
macro = pd.read_csv(ROOT / "data/processed/eurostat_macro_country_year.csv")
macro = macro[macro.geo.isin(ISO)].assign(iso3=lambda d: d.geo.map(ISO)).set_index(["iso3", "year"])
series["gdp_growth"] = macro.nama_10_gdp_real_growth
series["debt"] = macro.gov_10dd_edpt1_debt_gdp
series["deficit"] = annual(S2 / "gov_10dd_edpt1_net_lending_gdp.json")
yld = decode(S2 / "irt_lt_mcby_m_monthly_bond_yield.json"); yld = yld[yld.geo.isin(ISO)].assign(iso3=lambda d: d.geo.map(ISO), m=lambda d: d.time)
yld = yld.pivot(index="m", columns="iso3", values="value"); spread = yld.sub(yld["DEU"], axis=0); spread.index = spread.index.str[:4].astype(int)
series["spread"] = spread.groupby(level=0).mean().stack().rename("spread").rename_axis(["year", "iso3"]).swaplevel().sort_index()
hp = decode(S2 / "prc_hpi_q_house_prices_quarterly.json"); hp = hp[hp.geo.isin(ISO)].assign(iso3=lambda d: d.geo.map(ISO))
hp = hp.pivot(index="time", columns="iso3", values="value"); hpg = hp.pct_change(4, fill_method=None) * 100; hpg.index = hpg.index.str[:4].astype(int)
series["house_prices"] = hpg.groupby(level=0).mean().stack().rename("house_prices").rename_axis(["year", "iso3"]).swaplevel().sort_index()
series["gini"] = annual(XI / "gini.json")
series["poverty_exclusion"] = annual(XI / "poverty_exclusion.json")
pop = annual(XI / "population.json")
asy = decode(XI / "asylum_applicants.json"); asy = asy[(asy.applicant == "FRST") & asy.geo.isin(ISO)].assign(iso3=lambda d: d.geo.map(ISO), year=lambda d: d.time.astype(int)).groupby(["iso3", "year"]).value.sum()
series["asylum_per_1000"] = (asy / pop * 1000).dropna()
end = pd.read_csv(ROOT / "data/processed/s1_all_endings_dataset.csv", parse_dates=["event_date"])
CONFLICT = {"government collapse", "collapse after a scandal", "collapse in a financial crisis"}
end = end[end.case_group.isin(CONFLICT) | ((end.case_group == "PPEG: cabinet dissension") & (end.s1_status == "include"))]
fl = end.assign(year=end.event_date.dt.year).groupby(["iso3", "year"]).size()
idx = pd.MultiIndex.from_product([EU27, YEARS], names=["iso3", "year"])
out = pd.DataFrame(index=idx)
for k, s in series.items():
    out[k] = s.reindex(idx)
out["govt_falls"] = fl.reindex(idx).fillna(0)
out = out.reset_index()
out.round(3).to_csv(ROOT / "data/processed/country_year_inputs.csv", index=False)
print(out.shape); print(out.drop(columns=["iso3", "year"]).notna().sum().to_string())
