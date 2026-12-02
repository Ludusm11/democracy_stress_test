"""Permutation calibration of the matrix: replaces the Benjamini-Hochberg q with a placebo-calibrated false-discovery rate, and re-grades every cell.

Why: a placebo (give every country another country's input history) flagged 3, 13 and 7 "clear" cells out of ~517 under BH, where a valid test flags about none, because 26 countries
and a shared crisis pattern make the bootstrap p-values too small. So the false-discovery rate is estimated from the placebo itself:
    for a threshold t on p:   FDR(t) = (average number of placebo cells with p <= t) / (number of real cells with p <= t)
    q_perm(cell) = the smallest FDR(t) over all thresholds t >= the cell's p       (monotone, capped at 1)
This uses N_PERM placebo re-runs of the whole matrix (all cells, all checks). The grade rule is unchanged except that q is now q_perm:
robust = q_perm <= 0.10, stable, not timing-ambiguous, leave-one-country-out >= 90%; probable = q_perm <= 0.10 otherwise; suggestive = p < 0.10; none otherwise.
The BH value is kept as q_bh. Run after build_matrix.py:   PYTHONPATH=src .venv/bin/python src/calibrate_matrix.py     (a few minutes)
"""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_matrix as bm

N_PERM = 60
OUT = bm.OUT


def calibrate(R, null_p):
    """Grade a fitted matrix using sorted arrays of p-values from placebo runs."""
    R = R.copy()
    real = np.sort(R.p.to_numpy())
    thr = np.unique(real)
    null_count = np.array([np.mean([np.searchsorted(n, t, side="right") for n in null_p]) for t in thr])
    real_count = np.searchsorted(real, thr, side="right")
    fdr = np.minimum(1.0, null_count / real_count)
    qt = np.minimum.accumulate(fdr[::-1])[::-1]                    # smallest FDR over thresholds >= t
    R["q_bh"] = bm.bh(R.p.to_numpy()) if "q_bh" not in R else R["q_bh"]
    R["q"] = np.interp(R.p, thr, qt)
    stable, tm, loo = R.stable.astype(bool), R.timing_ambiguous.astype(bool), R.loo_share
    R["grade"] = np.where((R.q <= 0.10) & stable & ~tm & (loo >= 0.9), "robust", np.where(R.q <= 0.10, "probable", np.where(R.p < 0.10, "suggestive", "none")))
    R["effect_on_democracy"] = np.where(R.grade == "none", "none", np.where((R.beta_sd > 0) == R.good_if_up, "better", "worse"))
    thresholds = pd.DataFrame({"p_threshold": thr, "placebo_cells_mean": null_count, "real_cells": real_count, "fdr": fdr, "q_perm": qt})
    return R, thresholds


def main():
    import placebo_matrix as pm

    R = pd.read_csv(OUT / "matrix.csv")
    # Preserve the original rounded BH values on reruns of this script.
    if "q_bh" not in R:
        R["q_bh"] = R["q"]
    null_p = []
    with ProcessPoolExecutor() as ex:
        for seed in range(100, 100 + N_PERM):
            rows = [r for r in ex.map(bm.one_cell, pm.build(seed), chunksize=8) if r]
            null_p.append(np.sort(np.array([r["p"] for r in rows])))
    R, thresholds = calibrate(R, null_p)
    R.round(4).to_csv(OUT / "matrix.csv", index=False)
    thresholds.round(4).to_csv(OUT / "matrix_calibration.csv", index=False)
    print(f"{N_PERM} placebo runs; mean placebo cells with p<0.10: {np.mean([np.searchsorted(n, 0.10, side='right') for n in null_p]):.1f} of {len(R)} (real: {(R.p < 0.10).sum()})")
    print("grades before (BH q):", "see build_matrix output; after:"); print(R.grade.value_counts().to_string())


if __name__ == "__main__":
    main()
