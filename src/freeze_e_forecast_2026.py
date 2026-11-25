"""Pre-registered forecast for the 2026 energy surge: outputs/forecast/e_forecast_frozen_2026-11-25.csv (+ README in the same folder).

Frozen on 25 November 2026, before any Eurobarometer wave fieldworked after the surge started has been published to the team (the latest wave
in the repository is Standard EB 105.2, spring 2026). Do not re-run to "update" it: a re-run overwrites the frozen numbers. The script refuses
to run if the file exists, unless --force is given, and the file's git commit is the timestamp.

For every country above the energy threshold in the last month of data (outputs/model/e_current_surge.csv), the forecast reads the E grid
(outputs/model/e_grid.csv: the model estimated on past surges, France excluded) at two assumptions about the surge:
  ends_now      the surge's mean rise so far and its length so far (the lower bound: a surge that is still running can only get longer)
  plus6         the same mean rise, six more months
at horizon 1 and 2 (first and second Eurobarometer wave starting at least 30 days after the surge began), for the four survey outcomes.
Columns give the straight-line and bent dose-response readings with their 90% ranges, and the single-country range (conformal half-width).
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs/forecast"
DEST = OUT / "e_forecast_frozen_2026-11-25.csv"
if DEST.exists() and "--force" not in sys.argv:
    sys.exit(f"{DEST.name} already exists: it is frozen. Not overwriting.")
OUT.mkdir(parents=True, exist_ok=True)

grid = pd.read_csv(ROOT / "outputs/model/e_grid.csv")
conf = pd.read_csv(ROOT / "outputs/model/e_conformal.csv").set_index(["outcome", "horizon"])
live = pd.read_csv(ROOT / "outputs/model/e_current_surge.csv")
ys, ms = sorted(grid.yoy.unique()), sorted(grid.months.unique())


def read(o, h, col, yoy, months):
    g = grid[(grid.outcome == o) & (grid.horizon == h)].pivot(index="yoy", columns="months", values=col).reindex(index=ys, columns=ms)
    y, m = np.clip(yoy, ys[0], ys[-1]), np.clip(months, ms[0], ms[-1])
    from_y = [np.interp(m, ms, g.loc[yy].to_numpy(float)) for yy in ys]
    return float(np.interp(y, ys, from_y))


rows = []
for r in live.itertuples():
    for label, extra in [("ends_now", 0), ("plus6", 6)]:
        mo = r.months + extra
        for o in ["trust_gov", "trust_parl", "trust_parties", "swd"]:
            for h in (1, 2):
                vals = {c: read(o, h, c, r.yoy, mo) for c in ["line", "line_low", "line_high", "bend", "bend_low", "bend_high"]}
                rows.append({"iso3": r.iso3, "surge_start": r.start, "months_so_far": r.months, "mean_yoy_so_far": r.yoy, "scenario": label, "months_assumed": mo,
                             "outcome": o, "horizon": h, "forecast_mid": (vals["line"] + vals["bend"]) / 2,
                             "range_low": min(vals["line_low"], vals["bend_low"]), "range_high": max(vals["line_high"], vals["bend_high"]),
                             "single_country_half_width": conf.loc[(o, h), "conformal_half_width"]})
out = pd.DataFrame(rows).round(2)
out.to_csv(DEST, index=False)
print(f"Frozen {len(out)} rows: {live.iso3.nunique()} countries x 2 assumptions x 4 outcomes x 2 horizons -> {DEST}")
print(out[(out.outcome == "trust_gov") & (out.horizon == 2) & (out.scenario == "ends_now")][["iso3", "surge_start", "months_so_far", "mean_yoy_so_far", "forecast_mid", "range_low", "range_high"]].to_string(index=False))
