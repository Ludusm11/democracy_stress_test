# Archive: the first dashboard versions and the data for each shock

Everything here is a copy; nothing was changed. Each dashboard folder opens on its own: serve it with `python3 -m http.server -d <folder>` (the page reads `data.js` next to it).

| Folder | What it is |
|---|---|
| `1_original_prototype/` | The prototype as received (copied from the shared artifact, version 1795262560-abff): the first visual style, with its **placeholder numbers** (they show the format, not results). |
| `2_scenario_dashboard_S1_E_S2/` | The same style with real estimates for the three shocks, as first merged into `main` (commit `a584ffc`): government collapse (S1), energy-price shock (E), systemic financial crisis (S2). |
| `3_scenario_dashboard_latest/` | The last version of that dashboard before the rework: adds the "economic conditions" scenario (unemployment, inflation, energy), the flat/average energy reading, the S1 single reading and the evidence notes. |
| `shock_data/` | The data behind each shock: `s1_*`, `s1b_*` (government collapse, with the clean-events and timing version), `e_*` (energy), `s2_*` (financial crisis), `s3_*` (integrity scandal, parked), `u_*`, `input_core.csv`, `continuous_exposure_panel.csv` (unemployment / economic conditions), `vote_effects.csv` (vote outcomes), and the decision notes and event lists. The `*_grid.csv` files are what the dashboards read. |

The notebooks that produce the shock data are in `notebooks/` (`Shock_1_gov_collapse`, `Shock_1b_timing_clean_events`, `Shock_E_energy_price`, `Shock_2_financial_crisis_analysis`, `Shock_3_integrity_scandal`); the current "what moves democracy" dashboard is in `dashboard/`.
