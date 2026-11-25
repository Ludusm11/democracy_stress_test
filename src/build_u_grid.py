"""Combined economic-conditions scenario for the dashboard (scenario U): outputs/model/u_grid.csv.

One model per outcome and lag: trust or satisfaction on unemployment, headline inflation and energy inflation (6-month averages, natural units, lagged 0, 12 or 24 months),
country and wave fixed effects, France left out. The reading for any combination of the three sliders is the linear combination of the three coefficients, with a joint 90%
wild cluster bootstrap-t range (so ranges are not added up across sliders). Run:  PYTHONPATH=src .venv/bin/python src/build_u_grid.py
"""
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[1]
head = (ROOT / "src/build_input_race.py").read_text().split("# 1. each input on its own")[0]
exec(head)

def wild_combo(m, cols, C, B=999, seed=20261126, alpha=0.10):
    Xv, u, XtXi, D, inv, G = m["Xv"], m["u"], m["XtXi"], m["D"], m["inv"], m["G"]
    idx = [list(m["X"].columns).index(c) for c in cols]; Cf = np.zeros((len(C), Xv.shape[1])); Cf[:, idx] = C
    n, k = Xv.shape; adj = G / (G - 1) * (n - 1) / (n - k); Pm = Cf @ XtXi; bv = m["b"].to_numpy(); theta = Cf @ bv
    se_of = lambda uv: np.sqrt(adj * ((D.T @ (Xv * uv[:, None]) @ Pm.T) ** 2).sum(axis=0)); se0 = se_of(u)
    rng = np.random.default_rng(seed); fitted = Xv @ bv; T = np.empty((B, len(Cf)))
    for i in range(B):
        ys = fitted + rng.choice([-1.0, 1.0], size=G)[inv] * u; bs = XtXi @ (Xv.T @ ys)
        T[i] = (Cf @ bs - theta) / se_of(ys - Xv @ bs)
    qlo, qhi = np.nanquantile(T, [alpha / 2, 1 - alpha / 2], axis=0)
    return theta, theta - qhi * se0, theta - qlo * se0

UN = np.arange(0, 15.5, 1.0); IN = np.arange(0, 10.5, 1.0); EN_ = np.arange(0, 60.5, 10.0)
combos = np.array([(a, b, c) for a in UN for b in IN for c in EN_])
rows = []
for L in (0, 12, 24):
    q = est.copy()
    q["unemp"] = [avg6(U, r.iso3, r.m - L) for r in q.itertuples()]
    q["inflation"] = [avg6(INFL, r.iso3, r.m - L) for r in q.itertuples()]
    q["energy"] = [avg6(en, r.iso3, r.m - L) for r in q.itertuples()]
    q = q.dropna(subset=["unemp", "inflation", "energy"])
    D_ = dummies(q); q = pd.concat([q, D_], axis=1).assign(years=0.0, fe="x"); xs = ["unemp", "inflation", "energy"]
    for yc in OUTS:
        qq = q.dropna(subset=[yc]); m = fit(qq, yc, xs + list(D_.columns), "fe")
        th, lo, hi = wild_combo(m, xs, combos)
        half = float(np.quantile(np.abs(m["u"]), 0.90))
        for (a, b, c), t, l, h in zip(combos, th, lo, hi):
            rows.append({"outcome": yc[:-4], "lag_months": L, "unemp": a, "inflation": b, "energy": c, "reading": t, "ci_low": l, "ci_high": h, "n": m["n"], "single_half_width": half})
pd.DataFrame(rows).round(3).to_csv(OUT / "u_grid.csv", index=False)
g = pd.DataFrame(rows)
print(len(g), "rows;", g[(g.lag_months == 0) & (g.unemp == 3) & (g.inflation == 0) & (g.energy == 0)][["outcome", "reading", "ci_low", "ci_high"]].round(2).to_string())
