"""Vote outcomes for scenarios S1 (government collapse) and E (energy shock): outputs/model/vote_pairs.csv and vote_effects.csv.

Unit: a pair of consecutive parliamentary elections in the same EU country (2001 on; ParlGov x PopuList radical vote, PPEG turnout and
effective number of parties). Outcome: the change between the two elections in the radical, far-right, far-left and populist vote
(percentage points), the effective number of parties and turnout (compulsory-voting pairs left out).

Regressors, measured between the two elections:
  falls      number of S1 government falls (the team's S1 definition, s1_all_endings_dataset.csv) with a date after the first election, up to the second
  exposure   energy excess, sum over the months of max(HICP energy year-on-year rate - 15.6, 0) / 12, in "points x years" (E notebook's threshold)
  dU         change in the unemployment rate (6-month average before each election), the control that keeps both from picking up the economy
plus the years between the elections and either period effects (2001-07, 2008-11, 2012-15, 2016-20, 2021 on) or election-year effects.
Ranges are 90% wild cluster bootstrap-t by country. France is left out of the estimation (held-out case).

Run from the project folder:  .venv/bin/python src/build_vote_effects.py
"""
import itertools, json, sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import build_s1_dataset as b1

OUT = ROOT / "outputs/model"
THR = 15.6
ISO = {'AT': 'AUT', 'BE': 'BEL', 'BG': 'BGR', 'CY': 'CYP', 'CZ': 'CZE', 'DE': 'DEU', 'DK': 'DNK', 'EE': 'EST', 'EL': 'GRC', 'ES': 'ESP', 'FI': 'FIN', 'FR': 'FRA',
       'HR': 'HRV', 'HU': 'HUN', 'IE': 'IRL', 'IT': 'ITA', 'LT': 'LTU', 'LU': 'LUX', 'LV': 'LVA', 'MT': 'MLT', 'NL': 'NLD', 'PL': 'POL', 'PT': 'PRT', 'RO': 'ROU',
       'SE': 'SWE', 'SI': 'SVN', 'SK': 'SVK'}


def decode(path):
    d = json.load(open(path)); ids, sizes = d["id"], d["size"]
    cats = [list(d["dimension"][k]["category"]["index"]) for k in ids]
    rows = []
    for pos, combo in enumerate(itertools.product(*[range(s) for s in sizes])):
        v = d["value"].get(str(pos))
        if v is not None:
            rows.append({k: cats[i][combo[i]] for i, k in enumerate(ids)} | {"value": v})
    return pd.DataFrame(rows)


# ---- monthly series -------------------------------------------------------------------------------------------------------------------
U = decode(ROOT / "data/raw/eurostat_s2/une_rt_m_monthly_unemployment.json"); U = U[U.geo.isin(ISO)]
U = U.assign(m=pd.PeriodIndex(U.time, freq="M"), iso3=U.geo.map(ISO)).pivot(index="m", columns="iso3", values="value")
old = decode(ROOT / "data/raw/eurostat_energy/prc_hicp_manr_energy.json")
new = decode(ROOT / "data/raw/eurostat_energy/prc_hicp_minr_energy_ecoicop2.json")
en = pd.concat([old[old.time <= "2025-12"], new[new.time >= "2026-01"]])
en = en[en.geo.isin(ISO)].assign(m=lambda d: pd.PeriodIndex(d.time, freq="M"), iso3=lambda d: d.geo.map(ISO)).pivot(index="m", columns="iso3", values="value")
EXCESS = (en - THR).clip(lower=0) / 12

# ---- government falls (S1) --------------------------------------------------------------------------------------------------------------
end = pd.read_csv(ROOT / "data/processed/s1_all_endings_dataset.csv", parse_dates=["event_date"])
CONFLICT = {"government collapse", "collapse after a scandal", "collapse in a financial crisis"}
end["s1_fall"] = end.case_group.isin(CONFLICT) | ((end.case_group == "PPEG: cabinet dissension") & (end.s1_status == "include"))
falls = end[end.s1_fall]

# ---- elections ---------------------------------------------------------------------------------------------------------------------------
rp = pd.read_csv(ROOT / "data/processed/radical_vote_panel.csv", parse_dates=["election_date"])
et = b1.election_table().rename(columns={"iso3c": "iso3", "edate": "election_date"})
rp = rp.merge(et[["iso3", "election_date", "turnout_pct", "effective_parties", "compulsory_voting"]], on=["iso3", "election_date"], how="left")
for i in rp.index[rp.effective_parties.isna()]:
    near = et[(et.iso3 == rp.at[i, "iso3"]) & ((et.election_date - rp.at[i, "election_date"]).abs() <= pd.Timedelta(days=5))]
    if len(near):
        rp.loc[i, ["turnout_pct", "effective_parties", "compulsory_voting"]] = near.iloc[0][["turnout_pct", "effective_parties", "compulsory_voting"]].to_numpy()

pairs = []
for iso, g in rp.groupby("iso3"):
    g = g.sort_values("election_date").reset_index(drop=True)
    for i in range(1, len(g)):
        a, b = g.election_date[i - 1], g.election_date[i]
        if a < pd.Timestamp("2001-01-01") or iso not in U.columns:
            continue
        ua = U[iso].loc[pd.Period(a, "M") - 5:pd.Period(a, "M")].mean(); ub = U[iso].loc[pd.Period(b, "M") - 5:pd.Period(b, "M")].mean()
        if np.isnan(ua) or np.isnan(ub):
            continue
        ex = EXCESS[iso].loc[pd.Period(a, "M") + 1:pd.Period(b, "M")].sum() if iso in EXCESS.columns else np.nan
        comp = bool(g.compulsory_voting[i] or g.compulsory_voting[i - 1]) if pd.notna(g.compulsory_voting[i]) and pd.notna(g.compulsory_voting[i - 1]) else False
        pairs.append({"iso3": iso, "prev": a, "date": b, "years": (b - a).days / 365.25, "dU": ub - ua,
                      "falls": int(((falls.iso3 == iso) & (falls.event_date > a) & (falls.event_date <= b)).sum()), "exposure": ex,
                      "d_radical": g.radical_pct[i] - g.radical_pct[i - 1], "d_farright": g.farright_pct[i] - g.farright_pct[i - 1],
                      "d_farleft": g.farleft_pct[i] - g.farleft_pct[i - 1], "d_populist": g.populist_pct[i] - g.populist_pct[i - 1],
                      "d_enp": g.effective_parties[i] - g.effective_parties[i - 1],
                      "d_turnout": np.nan if comp else g.turnout_pct[i] - g.turnout_pct[i - 1]})
P = pd.DataFrame(pairs)
P["period"] = pd.cut(P.date.dt.year, [2000, 2007, 2011, 2015, 2020, 2100], labels=["2001-07", "2008-11", "2012-15", "2016-20", "2021+"]).astype(str)
P["year"] = P.date.dt.year.astype(str)
P.round(3).to_csv(OUT / "vote_pairs.csv", index=False)
HELD = "FRA"
Pe = P[P.iso3 != HELD]


def fit(df, ycol, xcols, fe):
    pn = df.dropna(subset=[ycol] + xcols)
    X = pd.concat([pn[xcols + ["years"]], pd.get_dummies(pn[fe], prefix="f", drop_first=True, dtype=float)], axis=1).astype(float); X.insert(0, "const", 1.0)
    keep = X.columns[(X.abs().sum() > 0)]; X = X[keep]
    Xv, y = X.to_numpy(), pn[ycol].to_numpy(); XtXi = np.linalg.pinv(Xv.T @ Xv); b = XtXi @ Xv.T @ y; u = y - Xv @ b
    _, inv = np.unique(pn.iso3.to_numpy(), return_inverse=True); G = inv.max() + 1
    D = np.zeros((len(y), G)); D[np.arange(len(y)), inv] = 1
    return dict(X=X, Xv=Xv, y=y, b=pd.Series(b, X.columns), u=u, inv=inv, D=D, XtXi=XtXi, G=G, n=len(y))


def wild(m, cols, B=999, seed=20261125, alpha=0.10):
    Xv, u, XtXi, D, inv, G = m["Xv"], m["u"], m["XtXi"], m["D"], m["inv"], m["G"]
    C = np.zeros((len(cols), Xv.shape[1]))
    for i, c in enumerate(cols):
        C[i, list(m["X"].columns).index(c)] = 1.0
    n, k = Xv.shape; adj = G / (G - 1) * (n - 1) / (n - k); Pm = C @ XtXi; bv = m["b"].to_numpy(); theta = C @ bv
    se_of = lambda uv: np.sqrt(adj * ((D.T @ (Xv * uv[:, None]) @ Pm.T) ** 2).sum(axis=0)); se0 = se_of(u)
    rng = np.random.default_rng(seed); fitted = Xv @ bv; T = np.empty((B, len(C)))
    for i in range(B):
        ys = fitted + rng.choice([-1.0, 1.0], size=G)[inv] * u; bs = XtXi @ (Xv.T @ ys)
        T[i] = (C @ bs - theta) / se_of(ys - Xv @ bs)
    qlo, qhi = np.nanquantile(T, [alpha / 2, 1 - alpha / 2], axis=0)
    return theta, theta - qhi * se0, theta - qlo * se0


OUTC = {"d_radical": "radical_vote", "d_farright": "far_right_vote", "d_farleft": "far_left_vote", "d_populist": "populist_vote", "d_enp": "effective_parties", "d_turnout": "turnout"}
rows = []
for shock, x, fes in [("S1", "falls", ["period", "year"]), ("E", "exposure", ["period", "year"])]:
    for fe in fes:
        for yc, lab in OUTC.items():
            m = fit(Pe, yc, [x, "dU"], fe)
            th, lo, hi = wild(m, [x, "dU"])
            rows.append({"shock": shock, "regressor": x, "fixed_effects": fe, "outcome": lab, "n_pairs": m["n"], "countries": m["G"],
                         "effect": th[0], "ci_low": lo[0], "ci_high": hi[0], "dU_effect": th[1], "dU_low": lo[1], "dU_high": hi[1],
                         "regressor_mean": float(Pe[x].mean()), "regressor_max": float(Pe[x].max()), "outcome_sd": float(Pe[yc].std())})
res = pd.DataFrame(rows).round(3)
res.to_csv(OUT / "vote_effects.csv", index=False)
print(f"{len(P)} election pairs ({len(Pe)} without France) in {P.iso3.nunique()} countries; pairs with a fall: {(Pe.falls > 0).sum()}, with energy exposure > 0: {(Pe.exposure > 0).sum()}, > 5: {(Pe.exposure > 5).sum()}")
print(res[["shock", "fixed_effects", "outcome", "n_pairs", "effect", "ci_low", "ci_high", "dU_effect", "outcome_sd"]].to_string())
