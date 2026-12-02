"""Input x outcome matrix: which inputs move which parts of democracy, with the evidence graded.

For every pair (input, outcome) one regression, estimated without France:
    levels families (Eurobarometer, ESS, V-Dem):  outcome(country, time) = a_country + b_time + beta * input(country, year) + e
    election family:                              change in outcome between consecutive elections = period effect + beta * change in input between the two election years
                                                  + c * years between the elections + e
The input is scaled to one within-country, within-period standard deviation (what the fixed effects leave), so every input has a comparable "one typical swing".
The standardised effect is beta per SD divided by the outcome's own within SD. 90% ranges and two-sided p-values: wild cluster bootstrap-t by country (Rademacher, 999 draws).

Checks on every cell
  p, q        two-sided bootstrap p; q = Benjamini-Hochberg false-discovery-rate adjustment over ALL cells at once (so with 500 cells, about 1 in 10 "clear" cells can still be luck)
  stable      the sign is the same in 2000-2012 and 2013 on
  timing      for level families: next year's input added to the model; flagged if it has the same sign, at least half the size, and p < 0.10 (trust may be moving before the input)
  loo         share of leave-one-country-out re-fits in which the effect keeps its sign and stays clear (one country cannot carry it)
  independent the effect survives controlling for unemployment (for unemployment itself: for GDP growth)

Grade: robust = q <= 0.10, stable, not timing-ambiguous, and still clear (|t| > 1.645, same sign) in at least 90% of leave-one-country-out re-fits; probable = q <= 0.10 but not stable or timing-ambiguous; suggestive = p < 0.10 but q > 0.10; none otherwise.
NOTE: the q printed and graded here is Benjamini-Hochberg. src/calibrate_matrix.py then replaces it with a placebo-calibrated q (BH was too optimistic: a placebo
flagged 3-13 cells) and re-grades; the dashboard uses the calibrated values.
Run: PYTHONPATH=src .venv/bin/python src/build_matrix.py      (about a minute)
"""
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd

ROOT = Path(__file__).resolve().parents[1]; PROC, OUT = ROOT / "data/processed", ROOT / "outputs/model"
INPUTS = {  # id: (label, group, unit of the natural scale)
    "unemp": ("Unemployment rate", "Labour market", "pp"), "youth_unemp": ("Youth unemployment rate", "Labour market", "pp"), "employment_rate": ("Employment rate (20-64)", "Labour market", "pp"),
    "inflation": ("Headline inflation", "Prices", "pp"), "food_infl": ("Food price inflation", "Prices", "pp"), "energy_infl": ("Energy price inflation", "Prices", "pp"),
    "gdp_growth": ("Real GDP growth", "Growth and housing", "pp"), "house_prices": ("House-price growth", "Growth and housing", "pp"),
    "deficit": ("Government balance (net lending, % of GDP)", "Public finances", "pp of GDP"), "debt": ("Government debt", "Public finances", "pp of GDP"), "spread": ("Bond spread over Germany", "Public finances", "pp"),
    "gini": ("Income inequality (Gini)", "Inequality and migration", "points"), "poverty_exclusion": ("At risk of poverty or social exclusion", "Inequality and migration", "pp"),
    "asylum_per_1000": ("Asylum applications per 1,000 inhabitants", "Inequality and migration", "per 1,000"),
    "govt_falls": ("Government falls in the year", "Politics", "falls")}
B = 999


def design(d, fe, extra=()):
    parts = [d[list(extra)].astype(float)] if extra else []
    if fe == "country+time":
        parts += [pd.get_dummies(d.iso3, prefix="c", drop_first=True, dtype=float), pd.get_dummies(d.time_key, prefix="t", drop_first=True, dtype=float)]
    else:
        parts += [pd.get_dummies(d.time_key, prefix="t", drop_first=True, dtype=float)]
    X = pd.concat(parts, axis=1); X.insert(0, "const", 1.0)
    return X.loc[:, (X.abs().sum() > 0)]


def wild(X, y, inv, cols, B=B, seed=20261127):
    """Vectorised wild cluster bootstrap-t for the coefficients in `cols` (indices into X). Returns coef, se, lo, hi (90%), p."""
    Xv = X.to_numpy(); n, k = Xv.shape; G = inv.max() + 1
    XtXi = np.linalg.pinv(Xv.T @ Xv); b = XtXi @ (Xv.T @ y); u = y - Xv @ b
    adj = G / (G - 1) * (n - 1) / (n - k); Dm = np.zeros((n, G)); Dm[np.arange(n), inv] = 1.0
    out = []
    rng = np.random.default_rng(seed); W = rng.choice([-1.0, 1.0], size=(G, B)); fitted = Xv @ b
    Ys = fitted[:, None] + W[inv, :] * u[:, None]
    Bs = XtXi @ (Xv.T @ Ys); Us = Ys - Xv @ Bs
    for j in cols:
        a = Xv @ XtXi[:, j]                                  # score weights for coefficient j
        se0 = np.sqrt(adj * ((Dm.T @ (a * u)) ** 2).sum())
        seb = np.sqrt(adj * ((Dm.T @ (a[:, None] * Us)) ** 2).sum(axis=0))
        T = (Bs[j] - b[j]) / seb
        t0 = b[j] / se0
        qlo, qhi = np.nanquantile(T, [0.05, 0.95])
        out.append({"coef": b[j], "se": se0, "lo": b[j] - qhi * se0, "hi": b[j] - qlo * se0, "p": float((np.abs(T) >= abs(t0)).mean())})
    return out


def within_sd(v, X):
    """SD of v after removing the fixed effects in X (all columns except the regressor of interest)."""
    Xv = X.to_numpy(); r = v - Xv @ np.linalg.lstsq(Xv, v, rcond=None)[0]
    return float(r.std())


def cr1_t(Xv, y, inv):
    n, k = Xv.shape; G = inv.max() + 1; XtXi = np.linalg.pinv(Xv.T @ Xv); b = XtXi @ (Xv.T @ y); u = y - Xv @ b
    S = np.zeros((G, k)); np.add.at(S, inv, Xv * u[:, None]); V = XtXi @ (S.T @ S) @ XtXi * G / (G - 1) * (n - 1) / (n - k)
    return b[0], b[0] / np.sqrt(V[0, 0])


def loo_share(dd, fe, extra, sdx, sign):
    """Share of leave-one-country-out re-fits in which the effect keeps its sign and |t| > 1.645 (cluster-robust)."""
    ok = []
    for c in dd.iso3.unique():
        h = dd[dd.iso3 != c]
        if h.iso3.nunique() < 10:
            continue
        Xh = design(h, fe, extra); Xh.insert(0, "x", (h["x"] / sdx).to_numpy()); inv = np.unique(h.iso3.to_numpy(), return_inverse=True)[1]
        b0, t = cr1_t(Xh.to_numpy(), h.value.to_numpy(float), inv); ok.append(np.sign(b0) == sign and abs(t) > 1.645)
    return float(np.mean(ok)) if ok else np.nan


def fit_cell(d, fe, xcol, extra=(), ctrl=None):
    d = d.dropna(subset=["value", xcol] + ([ctrl] if ctrl else []))
    if len(d) < 60 or d.iso3.nunique() < 15:
        return None
    base = design(d, fe, extra)
    sdx = within_sd(d[xcol].to_numpy(float), base); sdy = within_sd(d.value.to_numpy(float), base)
    if not np.isfinite(sdx) or sdx == 0:
        return None
    X = pd.concat([(d[xcol] / sdx).rename("x"), d[[ctrl]].rename(columns={ctrl: "ctrl"}) if ctrl else None, base], axis=1)
    X = X.dropna(axis=1, how="all")
    inv = np.unique(d.iso3.to_numpy(), return_inverse=True)[1]
    return d, X, inv, sdx, sdy


def one_cell(args, p_only=False):
    o, fam, x, d = args                                    # d: iso3, time_key, year, value, x, x_lead, ctrl, years_between
    fe = "time" if fam == "election" else "country+time"; extra = ("years_between",) if fam == "election" else ()
    f = fit_cell(d, fe, "x", extra)
    if f is None:
        return None
    dd, X, inv, sdx, sdy = f
    y = dd.value.to_numpy(float); r = wild(X, y, inv, [0])[0]
    if p_only:
        return r["p"]
    row = {"outcome": o, "family": fam, "input": x, "n": len(dd), "countries": int(dd.iso3.nunique()), "sd_x": sdx, "sd_y": sdy,
           "beta_sd": r["coef"], "lo_sd": r["lo"], "hi_sd": r["hi"], "p": r["p"], "beta_nat": r["coef"] / sdx, "lo_nat": r["lo"] / sdx, "hi_nat": r["hi"] / sdx, "std_beta": r["coef"] / sdy}
    row["loo_share"] = loo_share(dd, fe, extra, sdx, np.sign(r["coef"]))
    # stability across periods: same sign before and after 2012
    sg = []
    for part in (dd.year <= 2012, dd.year > 2012):
        h = dd[part]
        if len(h) >= 40 and h.iso3.nunique() >= 10:
            Xh = design(h, fe, extra); Xh.insert(0, "x", (h["x"] / sdx).to_numpy()); invh = np.unique(h.iso3.to_numpy(), return_inverse=True)[1]
            Xv = Xh.to_numpy(); bh = np.linalg.pinv(Xv.T @ Xv) @ (Xv.T @ h.value.to_numpy(float)); sg.append(bh[0])
        else:
            sg.append(np.nan)
    row["beta_early_sd"], row["beta_late_sd"] = sg
    row["stable"] = bool(np.isfinite(sg[0]) and np.isfinite(sg[1]) and np.sign(sg[0]) == np.sign(sg[1]) == np.sign(r["coef"]))
    # timing: add next year's input (levels only)
    row["lead_beta_sd"], row["lead_p"] = np.nan, np.nan
    if fam != "election":
        h = dd.dropna(subset=["x_lead"])
        if len(h) >= 60:
            Xh = design(h, fe, extra); Xh.insert(0, "x_lead", (h["x_lead"] / sdx).to_numpy()); Xh.insert(0, "x", (h["x"] / sdx).to_numpy())
            invh = np.unique(h.iso3.to_numpy(), return_inverse=True)[1]
            rr = wild(Xh, h.value.to_numpy(float), invh, [0, 1], B=499)
            row["lead_beta_sd"], row["lead_p"] = rr[1]["coef"], rr[1]["p"]
            row["timing_ambiguous"] = bool(rr[1]["p"] < 0.10 and np.sign(rr[1]["coef"]) == np.sign(rr[0]["coef"]) and abs(rr[1]["coef"]) >= 0.5 * abs(rr[0]["coef"]))
    row.setdefault("timing_ambiguous", False)
    # independent of unemployment (or of GDP growth, for unemployment itself)
    ctrl = "ctrl"
    if dd[ctrl].notna().sum() >= 60 and x not in ("youth_unemp", "employment_rate"):
        h = dd.dropna(subset=[ctrl]); Xh = design(h, fe, extra); Xh.insert(0, "ctrl", (h[ctrl] / h[ctrl].std()).to_numpy()); Xh.insert(0, "x", (h["x"] / sdx).to_numpy())
        invh = np.unique(h.iso3.to_numpy(), return_inverse=True)[1]
        rr = wild(Xh, h.value.to_numpy(float), invh, [0], B=499)[0]
        row["ctrl_beta_sd"], row["ctrl_p"] = rr["coef"], rr["p"]
        row["independent"] = bool(rr["p"] < 0.10 and np.sign(rr["coef"]) == np.sign(r["coef"]))
    else:
        row["ctrl_beta_sd"], row["ctrl_p"], row["independent"] = np.nan, np.nan, False
    return row


def bh(p):
    p = np.asarray(p, float); n = len(p); order = np.argsort(p); q = np.empty(n)
    ranked = p[order] * n / (np.arange(n) + 1); q[order] = np.minimum.accumulate(ranked[::-1])[::-1]
    return np.minimum(q, 1.0)


if __name__ == "__main__":
    inp = pd.read_csv(PROC / "country_year_inputs.csv"); L = pd.read_csv(PROC / "outcomes_long.csv"); M = pd.read_csv(PROC / "outcomes_meta.csv")
    pairs = pd.read_csv(PROC / "election_pairs.csv")[["iso3", "year", "prev_year", "years_between"]].drop_duplicates(["iso3", "year"])
    ix = inp.set_index(["iso3", "year"])
    L = L[L.iso3 != "FRA"]
    tasks = []
    for o, fam in M[["outcome", "family"]].itertuples(index=False):
        d0 = L[L.outcome == o].copy()
        if fam == "election":
            d0 = d0.merge(pairs, on=["iso3", "year"], how="left")
        for x in INPUTS:
            d = d0.copy()
            if fam == "election":
                a = ix[x].reindex(pd.MultiIndex.from_arrays([d.iso3, d.year])).to_numpy(); b = ix[x].reindex(pd.MultiIndex.from_arrays([d.iso3, d.prev_year])).to_numpy()
                d["x"] = a - b; d["x_lead"] = np.nan
                cb = ix["unemp" if x != "unemp" else "gdp_growth"]
                d["ctrl"] = cb.reindex(pd.MultiIndex.from_arrays([d.iso3, d.year])).to_numpy() - cb.reindex(pd.MultiIndex.from_arrays([d.iso3, d.prev_year])).to_numpy()
            else:
                d["x"] = ix[x].reindex(pd.MultiIndex.from_arrays([d.iso3, d.year])).to_numpy(); d["x_lead"] = ix[x].reindex(pd.MultiIndex.from_arrays([d.iso3, d.year + 1])).to_numpy()
                cb = ix["unemp" if x != "unemp" else "gdp_growth"]; d["ctrl"] = cb.reindex(pd.MultiIndex.from_arrays([d.iso3, d.year])).to_numpy()
                d["years_between"] = np.nan
            tasks.append((o, fam, x, d[["iso3", "time_key", "year", "value", "x", "x_lead", "ctrl", "years_between"]].dropna(subset=["value", "x"])))
    print(len(tasks), "cells to estimate")
    with ProcessPoolExecutor() as ex:
        rows = [r for r in ex.map(one_cell, tasks, chunksize=8) if r is not None]
    R = pd.DataFrame(rows)
    R["q"] = bh(R.p.to_numpy())
    R["grade"] = np.where((R.q <= 0.10) & R.stable & ~R.timing_ambiguous & (R.loo_share >= 0.9), "robust", np.where(R.q <= 0.10, "probable", np.where(R.p < 0.10, "suggestive", "none")))
    meta = M.set_index("outcome"); R["label"] = R.outcome.map(meta.label); R["good_if_up"] = R.outcome.map(meta.good_if_up); R["unit"] = R.outcome.map(meta.unit)
    R["input_label"] = R.input.map(lambda k: INPUTS[k][0]); R["input_group"] = R.input.map(lambda k: INPUTS[k][1]); R["input_unit"] = R.input.map(lambda k: INPUTS[k][2])
    R["effect_on_democracy"] = np.where(R.grade == "none", "none", np.where((R.beta_sd > 0) == R.good_if_up, "better", "worse"))
    R.round(4).to_csv(OUT / "matrix.csv", index=False)
    print(R.grade.value_counts().to_string())
    print(R[R.grade.isin(["robust", "probable"])].groupby("input").size().sort_values(ascending=False).to_string())
