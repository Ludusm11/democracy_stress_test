"""Build archive/dashboard_matrix_latest/data.js for the "what moves democracy" dashboard from outputs/model/matrix.csv.

Reads the matrix (input x outcome cells with grades), the outcome metadata and France's latest value for each outcome (a baseline for context).
Run: PYTHONPATH=src .venv/bin/python src/build_dashboard_matrix.py
"""
import json
from pathlib import Path
import numpy as np, pandas as pd

ROOT = Path(__file__).resolve().parents[1]; PROC, OUT = ROOT / "data/processed", ROOT / "outputs/model"
R = pd.read_csv(OUT / "matrix.csv"); M = pd.read_csv(PROC / "outcomes_meta.csv"); L = pd.read_csv(PROC / "outcomes_long.csv")
inp = pd.read_csv(PROC / "country_year_inputs.csv")
fr = L[L.iso3 == "FRA"].sort_values(["outcome", "year"]).groupby("outcome").tail(1).set_index("outcome")
FAMILY = {"eb": "Trust and satisfaction (Eurobarometer)", "ess": "Attitudes and participation (ESS)", "vdem": "Democracy quality (V-Dem)", "election": "Elections"}
outcomes = []
for r in M.itertuples():
    f = fr.loc[r.outcome] if r.outcome in fr.index else None
    outcomes.append({"id": r.outcome, "label": r.label, "family": r.family, "unit": r.unit, "good_up": bool(r.good_if_up), "source": r.source,
                     "fr": None if (f is None or r.family == "election") else round(float(f.value), 1), "fr_year": None if (f is None or r.family == "election") else int(f.year)})
# France's latest Eurobarometer values (Standard EB 105.2, spring 2026) from the published tables; the respondent-level panel ends at EB 104.1 (autumn 2025)
eb = pd.read_csv(PROC / "eurobarometer_france_trust_summary.csv").drop_duplicates(); eb = eb[eb.wave == "Spring 2026"].set_index("indicator").share_pct
EB105 = {"eb_trust_government": eb["Trust in national government"], "eb_trust_parliament": eb["Trust in national parliament"],
         "eb_trust_parties": eb["Trust in political parties"], "eb_satisfied_democracy": eb["Satisfied with democracy in France"]}
for o in outcomes:
    if o["id"] in EB105:
        o["fr"], o["fr_year"] = round(float(EB105[o["id"]]), 1), 2026
G = {"robust": "r", "probable": "p", "suggestive": "s", "none": "n"}
# lenient standard: the earlier Benjamini-Hochberg q (before the placebo calibration)
R["grade_len"] = np.where((R.q_bh <= 0.10) & R.stable & ~R.timing_ambiguous & (R.loo_share >= 0.9), "robust", np.where(R.q_bh <= 0.10, "probable", np.where(R.p < 0.10, "suggestive", "none")))
cells = []
for r in R.itertuples():
    cells.append({"i": r.input, "o": r.outcome, "n": int(r.n), "c": int(r.countries), "sx": round(r.sd_x, 3), "sy": round(r.sd_y, 3),
                  "b": round(r.beta_sd, 4), "lo": round(r.lo_sd, 4), "hi": round(r.hi_sd, 4), "s": round(r.std_beta, 3), "p": round(r.p, 4), "q": round(r.q, 4),
                  "g": G[r.grade], "gl": G[r.grade_len], "ql": round(r.q_bh, 4), "st": bool(r.stable), "tm": bool(r.timing_ambiguous), "ind": bool(r.independent), "loo": None if pd.isna(r.loo_share) else round(r.loo_share, 2),
                  "be": None if pd.isna(r.beta_early_sd) else round(r.beta_early_sd, 3), "bl": None if pd.isna(r.beta_late_sd) else round(r.beta_late_sd, 3)})
inputs = []
for k, g in R.groupby("input"):
    t = g.iloc[0]; inputs.append({"id": k, "label": t.input_label, "group": t.input_group, "unit": t.input_unit})
cal = pd.read_csv(OUT / "matrix_calibration.csv"); weak_fdr = float(cal[cal.p_threshold <= 0.10].fdr.iloc[-1])
D = {"meta": {"built": "2026-11-27", "families": FAMILY, "cells": len(cells), "tests": int(len(R)), "fdr": 0.10, "draws": 999, "perms": 60, "n_cal": int(R.grade.isin(["robust", "probable"]).sum()), "n_len": int(R.grade_len.isin(["robust", "probable"]).sum()), "weak_fdr": round(weak_fdr, 2),
              "years": [int(inp.year.min()), int(inp.year.max())], "countries": 26, "held_out": "France"},
     "inputs": inputs, "outcomes": outcomes, "cells": cells}
(ROOT / "archive/dashboard_matrix_latest/data.js").write_text("// Built by src/build_dashboard_matrix.py from outputs/model/matrix.csv. Do not edit by hand.\nwindow.MATRIX = " + json.dumps(D, separators=(",", ":")) + ";\n", encoding="utf8")
print(len(cells), "cells,", len(outcomes), "outcomes,", len(inputs), "inputs")
