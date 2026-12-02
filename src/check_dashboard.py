"""Automatic checks on archive/dashboard_matrix_latest/data.js (the matrix dashboard). Run after src/build_dashboard_matrix.py:  .venv/bin/python src/check_dashboard.py

Fails (exit 1) when: a cell's effect lies outside its own range; a value is missing; an input or outcome id is unknown; a grade does not match its q-value and checks
(robust and probable need q <= 0.10, suggestive needs p < 0.10, none must not); q is smaller than p; a France baseline is outside the outcome's plausible range.
"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
src = (ROOT / "archive/dashboard_matrix_latest/data.js").read_text(encoding="utf8")
D = json.loads(src[src.index("window.MATRIX = ") + len("window.MATRIX = "):].rstrip().rstrip(";"))
inputs, outs = {i["id"] for i in D["inputs"]}, {o["id"]: o for o in D["outcomes"]}
err = []
for c in D["cells"]:
    k = f"{c['i']}|{c['o']}"
    if c["i"] not in inputs or c["o"] not in outs: err.append(f"{k}: unknown id")
    if any(c[f] is None for f in ("b", "lo", "hi", "s", "p", "q", "n", "c", "sx")): err.append(f"{k}: missing value")
    elif not (c["lo"] - 1e-6 <= c["b"] <= c["hi"] + 1e-6): err.append(f"{k}: effect {c['b']} outside range [{c['lo']}, {c['hi']}]")
    if c["q"] < c["p"] - 1e-9: err.append(f"{k}: q < p")
    if c["g"] in ("r", "p") and c["q"] > 0.10: err.append(f"{k}: graded {c['g']} but q = {c['q']}")
    if c["g"] == "s" and not (c["p"] < 0.10 and c["q"] > 0.10): err.append(f"{k}: graded suggestive but p = {c['p']}, q = {c['q']}")
    if c["gl"] in ("r", "p") and c["ql"] > 0.10: err.append(f"{k}: lenient grade {c['gl']} but ql = {c['ql']}")
    if c["g"] in ("r", "p") and c["gl"] == "n": err.append(f"{k}: calibrated grade stricter-than-lenient inconsistency")
    if c["g"] == "n" and c["p"] < 0.10: err.append(f"{k}: graded none but p = {c['p']}")
    if c["g"] == "r" and not (c["st"] and not c["tm"] and (c["loo"] or 0) >= 0.9): err.append(f"{k}: graded robust without passing the checks")
for o in D["outcomes"]:
    if o["fr"] is not None and not (-1 <= o["fr"] <= 110): err.append(f"{o['id']}: France baseline {o['fr']}")
print(f"{len(D['cells'])} cells, {len(D['outcomes'])} outcomes, {len(D['inputs'])} inputs checked")
for e in err[:30]: print("ERROR:", e)
print("OK" if not err else f"{len(err)} problem(s)")
sys.exit(1 if err else 0)
