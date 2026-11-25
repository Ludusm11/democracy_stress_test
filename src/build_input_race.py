"""Which inputs move trust? A horse race on the country x Eurobarometer-wave panel (2001-2026), plus checks.

Inputs, each measured at the survey's fieldwork month (monthly series: 6-month average to that month), in its natural unit:
  unemp       unemployment rate, pp                         (Eurostat une_rt_m)
  inflation   headline HICP, year-on-year, %                (prc_hicp_manr CP00, prc_hicp_minr from 2026)
  energy      HICP energy, year-on-year, %                  (as in the E notebook)
  gdp_growth  real GDP growth, year-on-year, % (latest full quarter before fieldwork; namq_10_gdp)
  house       house-price index, year-on-year, %            (prc_hpi_q; from 2005)
  spread      10-year government bond yield minus Germany's, pp (irt_lt_mcby_m)
  deficit     government net lending, % of GDP, previous year (gov_10dd_edpt1)
  debt        gross government debt, % of GDP, previous year (gov_10dd_edpt1)

Everything has country and wave fixed effects: the comparison is a country against its own history and against what happened in the same wave elsewhere.
Coefficients are reported per one standard deviation of the input's within-country, within-wave variation (what the fixed-effects estimator uses), 90% wild cluster
bootstrap-t by country, France left out of estimation. Outputs: data/processed/input_panel.csv and outputs/model/input_race.csv, input_joint.csv,
france_backcast.csv, placebo_leads.csv, dynamics.csv, heterogeneity.csv.

Run from the project folder:  PYTHONPATH=src .venv/bin/python src/build_input_race.py
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
src = (ROOT / "src/build_vote_effects.py").read_text()
exec(src.split("# ---- government falls")[0])                      # decode, U, en (energy yoy), ISO, THR
exec(src[src.index("def fit("):src.index("OUTC = ")])              # fit, wild
ISO["GR"] = "GRC"
OUT = ROOT / "outputs/model"
EN = ROOT / "data/raw/eurostat_energy"
S2 = ROOT / "data/raw/eurostat_s2"


def monthly(path_old, path_new=None, key="time"):
    old = decode(path_old)
    if path_new is not None:
        new = decode(path_new)
        old = pd.concat([old[old.time <= "2025-12"], new[new.time >= "2026-01"]])
    old = old[old.geo.isin(ISO)].assign(m=lambda d: pd.PeriodIndex(d.time, freq="M"), iso3=lambda d: d.geo.map(ISO))
    return old.pivot(index="m", columns="iso3", values="value")


INFL = monthly(EN / "prc_hicp_manr_allitems.json", EN / "prc_hicp_minr_allitems_ecoicop2.json")
YLD = decode(S2 / "irt_lt_mcby_m_monthly_bond_yield.json"); YLD = YLD[YLD.geo.isin(ISO)]
YLD = YLD.assign(m=pd.PeriodIndex(YLD.time, freq="M"), iso3=YLD.geo.map(ISO)).pivot(index="m", columns="iso3", values="value")
SPREAD = YLD.sub(YLD["DEU"], axis=0)
GDPQ = decode(S2 / "namq_10_gdp_quarterly_real.json"); GDPQ = GDPQ[GDPQ.geo.isin(ISO)]
GDPQ = GDPQ.assign(q=pd.PeriodIndex(GDPQ.time.str.replace("-", ""), freq="Q"), iso3=GDPQ.geo.map(ISO)).pivot(index="q", columns="iso3", values="value")
GDPG = GDPQ.pct_change(4) * 100
HP = decode(S2 / "prc_hpi_q_house_prices_quarterly.json"); HP = HP[HP.geo.isin(ISO)]
HP = HP.assign(q=pd.PeriodIndex(HP.time.str.replace("-", ""), freq="Q"), iso3=HP.geo.map(ISO)).pivot(index="q", columns="iso3", values="value")
HPG = HP.pct_change(4) * 100


def annual(path):
    d = decode(path); d = d[d.geo.isin(ISO)]
    return d.assign(y=d.time.astype(int), iso3=d.geo.map(ISO)).pivot(index="y", columns="iso3", values="value")


DEF = annual(S2 / "gov_10dd_edpt1_net_lending_gdp.json")
DEBT = annual(ROOT / "data/raw/eurostat_macro_annual/gov_10dd_edpt1_debt_gdp.json")

p = pd.read_csv(ROOT / "data/processed/eb_panel.csv", parse_dates=["fieldwork_median"])
p["iso3"] = p.country.map(ISO); p = p.dropna(subset=["iso3"]); p = p[p.fieldwork_median >= "2001-01-01"].copy()
p["m"] = p.fieldwork_median.dt.to_period("M"); p["yr"] = p.fieldwork_median.dt.year


def avg6(df, iso, m):
    return df[iso].loc[m - 5:m].mean() if iso in df.columns else np.nan


def at(df, iso, idx):
    try:
        return df[iso].loc[idx] if iso in df.columns else np.nan
    except KeyError:
        return np.nan


p["unemp"] = [avg6(U, r.iso3, r.m) for r in p.itertuples()]
p["inflation"] = [avg6(INFL, r.iso3, r.m) for r in p.itertuples()]
p["energy"] = [avg6(en, r.iso3, r.m) for r in p.itertuples()]
p["spread"] = [avg6(SPREAD, r.iso3, r.m) for r in p.itertuples()]
p["gdp_growth"] = [at(GDPG, r.iso3, (r.m - 3).asfreq("Q")) for r in p.itertuples()]
p["house"] = [at(HPG, r.iso3, (r.m - 3).asfreq("Q")) for r in p.itertuples()]
p["deficit"] = [at(DEF, r.iso3, r.yr - 1) for r in p.itertuples()]
p["debt"] = [at(DEBT, r.iso3, r.yr - 1) for r in p.itertuples()]
p["unemp_lead12"] = [avg6(U, r.iso3, r.m + 12) for r in p.itertuples()]
p["unemp_lag12"] = [avg6(U, r.iso3, r.m - 12) for r in p.itertuples()]
INPUTS = ["unemp", "inflation", "energy", "gdp_growth", "house", "spread", "deficit", "debt"]
NICE = {"unemp": "Unemployment (pp)", "inflation": "Headline inflation (%)", "energy": "Energy inflation (%)", "gdp_growth": "GDP growth (%)", "house": "House prices, y/y (%)",
        "spread": "Bond spread over Germany (pp)", "deficit": "Government deficit (% GDP, net lending)", "debt": "Government debt (% GDP)"}
p.drop(columns=["za"], errors="ignore").to_csv(ROOT / "data/processed/input_panel.csv", index=False)
OUTS = ["trust_gov_pct", "trust_parl_pct", "trust_parties_pct", "swd_pct"]
est = p[p.iso3 != "FRA"].copy()


def dummies(q):
    return pd.concat([pd.get_dummies(q.iso3, prefix="c", drop_first=True, dtype=float), pd.get_dummies(q.eb.astype(str), prefix="w", drop_first=True, dtype=float)], axis=1)


def within_sd(q, x):
    """SD of x after removing country and wave means (what the fixed-effects estimator uses)."""
    D = dummies(q); D.insert(0, "const", 1.0)
    b = np.linalg.lstsq(D.to_numpy(), q[x].to_numpy(), rcond=None)[0]
    return float((q[x].to_numpy() - D.to_numpy() @ b).std())


def run(q, xs, outs=OUTS, B=299, per_sd=True):
    q = q.dropna(subset=xs).copy(); sds = {x: (within_sd(q, x) if per_sd else 1.0) for x in xs}
    for x in xs:
        q[x] = q[x] / sds[x]
    D = dummies(q); q = pd.concat([q, D], axis=1).assign(years=0.0, fe="x"); rows = []
    for yc in outs:
        qq = q.dropna(subset=[yc])
        m = fit(qq, yc, xs + list(D.columns), "fe"); th, lo, hi = wild(m, xs, B=B)
        for i, x in enumerate(xs):
            rows.append({"outcome": yc[:-4], "input": x, "n": m["n"], "countries": m["G"], "per_sd": sds[x], "coef": th[i], "ci_low": lo[i], "ci_high": hi[i]})
    return pd.DataFrame(rows)


# 1. each input on its own -------------------------------------------------------------------------------------------------------------
race = pd.concat([run(est, [x]) for x in INPUTS]); race["sig"] = (race.ci_low > 0) | (race.ci_high < 0)
race.round(3).to_csv(OUT / "input_race.csv", index=False)
# 2. all inputs together (common sample; house prices start in 2005, so a second version without them) ------------------------------
joint_all = run(est, INPUTS).assign(spec="all eight inputs, common sample")
JOINT6 = ["unemp", "inflation", "energy", "gdp_growth", "spread", "deficit", "debt"]
joint_six = run(est, JOINT6).assign(spec="without house prices")
joint = pd.concat([joint_all, joint_six]); joint["sig"] = (joint.ci_low > 0) | (joint.ci_high < 0)
joint.round(3).to_csv(OUT / "input_joint.csv", index=False)
# 3. a compact model for the dashboard: unemployment, inflation, energy ------------------------------------------------------------------
core = run(est, ["unemp", "inflation", "energy"], B=999, per_sd=False).assign(spec="unemployment, inflation, energy (natural units)")
core.round(3).to_csv(OUT / "input_core.csv", index=False)

# 4. placebo: next year's unemployment should not predict today's trust, given today's ------------------------------------------------
est["unemp_lead12"] = est["unemp_lead12"]
pl = run(est.dropna(subset=["unemp_lead12"]), ["unemp", "unemp_lead12"], per_sd=False).assign(spec="today and 12 months ahead")
pl["sig"] = (pl.ci_low > 0) | (pl.ci_high < 0)
pl.round(3).to_csv(OUT / "placebo_leads.csv", index=False)

# 5. dynamics: rises and falls separately, and curvature ------------------------------------------------------------------------------
est["d12"] = est.unemp - est.unemp_lag12
est["rise12"] = est.d12.clip(lower=0); est["fall12"] = est.d12.clip(upper=0)
est["unemp_sq"] = est.unemp ** 2 / 100
dyn = pd.concat([run(est.dropna(subset=["d12"]), ["rise12", "fall12"], per_sd=False).assign(spec="12-month rise and fall (pp), together"),
                 run(est, ["unemp", "unemp_sq"], per_sd=False).assign(spec="level and square/100")])
dyn.round(3).to_csv(OUT / "dynamics.csv", index=False)

# 6. who is hurt: split samples -----------------------------------------------------------------------------------------------------------
EURO = {"AUT", "BEL", "DEU", "ESP", "FIN", "IRL", "ITA", "LUX", "NLD", "PRT", "GRC", "SVN", "CYP", "MLT", "SVK", "EST", "LVA", "LTU", "HRV"}
EAST = {"BGR", "CZE", "EST", "HRV", "HUN", "LVA", "LTU", "POL", "ROU", "SVK", "SVN"}
mean_trust = est.groupby("iso3").trust_gov_pct.mean(); HIGH = set(mean_trust[mean_trust >= mean_trust.median()].index)
groups = {"euro area": est.iso3.isin(EURO), "non-euro": ~est.iso3.isin(EURO), "East": est.iso3.isin(EAST), "West": ~est.iso3.isin(EAST),
          "high-trust countries": est.iso3.isin(HIGH), "low-trust countries": ~est.iso3.isin(HIGH)}
het = pd.concat([run(est[m], ["unemp"], per_sd=False).assign(group=g) for g, m in groups.items()])
het.round(3).to_csv(OUT / "heterogeneity.csv", index=False)

# 7. France back-cast: the model estimated without France, applied to France's own path of inputs -------------------------------------------
def backcast(xs, label):
    q = est.dropna(subset=xs).copy(); D = dummies(q); q = pd.concat([q, D], axis=1).assign(years=0.0, fe="x"); fr = p[p.iso3 == "FRA"].dropna(subset=xs)
    rows = []
    for yc in OUTS:
        qq = q.dropna(subset=[yc]); m = fit(qq, yc, xs + list(D.columns), "fe"); b = m["b"]
        wave_fx = {c[2:]: b[c] for c in b.index if c.startswith("w_")}
        f = fr.dropna(subset=[yc]).copy(); f["wave"] = f.eb.astype(str); f = f[f.wave.isin(list(wave_fx) + [qq.eb.astype(str).min()])]
        wfx = f.wave.map(lambda w: wave_fx.get(w, 0.0)).to_numpy(); xb = f[xs].to_numpy() @ b[xs].to_numpy()
        alpha_x = (f[yc].to_numpy() - wfx - xb).mean(); alpha_0 = (f[yc].to_numpy() - wfx).mean()
        pred_x, pred_0 = alpha_x + wfx + xb, alpha_0 + wfx
        err_x, err_0 = np.abs(f[yc].to_numpy() - pred_x), np.abs(f[yc].to_numpy() - pred_0)
        rows.append({"model": label, "outcome": yc[:-4], "france_waves": len(f), "mae_with_inputs": err_x.mean(), "mae_wave_effects_only": err_0.mean(),
                     "skill": 1 - err_x.mean() / err_0.mean(), "corr_pred_actual": float(np.corrcoef(pred_x, f[yc])[0, 1]),
                     "corr_inputs_part": float(np.corrcoef(xb, f[yc].to_numpy() - wfx)[0, 1])})
    return pd.DataFrame(rows)


bc = pd.concat([backcast(["unemp"], "unemployment"), backcast(["unemp", "inflation", "energy"], "unemployment + inflation + energy")])
bc.round(3).to_csv(OUT / "france_backcast.csv", index=False)

pd.set_option("display.width", 220)
print("== horse race (per 1 within-SD) =="); print(race.pivot(index="input", columns="outcome", values="coef").round(2).reindex(INPUTS))
print(race[race.sig].groupby("input").size().reindex(INPUTS).fillna(0).astype(int).rename("significant outcomes (of 4)"))
print("== joint (all eight) =="); print(joint_all.pivot(index="input", columns="outcome", values="coef").round(2).reindex(INPUTS))
print(joint[joint.spec.str.startswith("all")].assign(sig=lambda d: d.sig).pivot(index="input", columns="outcome", values="sig").reindex(INPUTS))
print("== core =="); print(core.round(3).to_string())
print("== placebo =="); print(pl.round(2).to_string())
print("== dynamics =="); print(dyn.round(2).to_string())
print("== heterogeneity =="); print(het.round(2).to_string())
print("== France back-cast =="); print(bc.round(2).to_string())
