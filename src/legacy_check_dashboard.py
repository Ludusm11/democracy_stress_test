"""Automatic checks on dashboard/data.js. Run after src/build_dashboard_data.py:  .venv/bin/python src/check_dashboard.py

Fails (exit 1) when: a reading lies outside its own range; a grid cell has the wrong length or a missing/NaN value; an outcome id is unknown;
a scenario that claims a grid lacks one; a single-episode half-width is missing; a survey baseline is not between 0 and 100.
"""
import json, math, sys
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
src = (ROOT / "dashboard/legacy/data.js").read_text(encoding="utf8")
D = json.loads(src[src.index("window.MVP_DATA = ") + len("window.MVP_DATA = "):].rstrip().rstrip(";"))
errors, checked = [], 0
oids = {o["id"] for o in D["outcomes"]}
for o in D["outcomes"]:
    if o["baseline"] is not None and not 0 <= o["baseline"] <= 100:
        errors.append(f"baseline of {o['id']} outside 0-100: {o['baseline']}")
for s in D["scenarios"]:
    if s.get("placeholder") is not False:
        continue
    if not s.get("grid") or s["id"] not in D["grid"]:
        errors.append(f"{s['id']}: claims to be estimated but has no grid"); continue
    G = D["grid"][s["id"]]
    size = math.prod(len(a) for a in G["axes"])
    if len(G["params"]) != len(G["axes"]) or len(G["params"]) != len([p for p in s["params"]]):
        errors.append(f"{s['id']}: params and axes do not match the sliders")
    for key, c in G["cells"].items():
        o, h = key.split("|")
        if o not in oids:
            errors.append(f"{s['id']}: unknown outcome {o}")
        names = ["line", "line_low", "line_high"] + (["bend", "bend_low", "bend_high"] if G["shapes"] else [])
        for n in names:
            v = c.get(n)
            if v is None or len(v) != size:
                errors.append(f"{s['id']} {key}: {n} has {None if v is None else len(v)} values, expected {size}"); continue
            if any(x is None or (isinstance(x, float) and math.isnan(x)) for x in v):
                errors.append(f"{s['id']} {key}: {n} contains a missing value")
        for tag in ([""] + (["bend_"] if G["shapes"] else [])):
            for i, (m, lo, hi) in enumerate(zip(c[tag + "line" if tag == "" else "bend"], c[tag + "line_low" if tag == "" else "bend_low"], c[tag + "line_high" if tag == "" else "bend_high"])):
                checked += 1
                if not (lo - 0.011 <= m <= hi + 0.011):
                    errors.append(f"{s['id']} {key} {tag or 'line'} cell {i}: reading {m} outside range [{lo}, {hi}]")
        if s["id"] and o in ("trust_gov", "trust_parl", "trust_parties", "satisf_dem") and f"{o}|{h}" not in s.get("single_q", {}):
            errors.append(f"{s['id']} {key}: no single-episode half-width")
    for h in s.get("horizons", []):
        for o in ("trust_gov", "trust_parl", "trust_parties", "satisf_dem"):
            if f"{o}|{h['value']}" not in G["cells"]:
                errors.append(f"{s['id']}: horizon {h['value']} has no cell for {o}")
print(f"{checked} grid readings checked in {len([s for s in D['scenarios'] if s.get('placeholder') is False])} scenarios")
for e in errors[:40]:
    print("ERROR:", e)
print("OK" if not errors else f"{len(errors)} problem(s)")
sys.exit(1 if errors else 0)
