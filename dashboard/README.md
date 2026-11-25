# Dashboard

`index.html` + `data.js` are the **first scenario dashboard with real estimates**: the original prototype's look (copied from the shared artifact, version 1795262560-abff), with estimates for government collapse (S1), the energy-price shock (E) and the systemic financial crisis (S2), as first merged into `main` (commit `a584ffc`).

Other versions are kept, nothing was deleted:

| Where | What |
|---|---|
| `archive/dashboard_v1/1_original_prototype/` | the prototype exactly as received, with placeholder numbers |
| `archive/dashboard_v1/2_scenario_dashboard_S1_E_S2/` | the version now in this folder |
| `archive/dashboard_v1/3_scenario_dashboard_latest/` | the last scenario version (adds economic conditions, flat energy reading, single government-fall reading) |
| `archive/dashboard_v1/shock_data/` | the data behind each shock |
| `archive/dashboard_matrix_latest/` | the "What moves democracy?" matrix dashboard (15 inputs x 35 outcomes, graded evidence) |
| `dashboard/legacy/` | earlier working copies and their builders |

Warning: `src/build_dashboard_matrix.py` writes `dashboard/data.js` for the matrix dashboard and would replace this version's data.

To view: `.venv/bin/python -m http.server 8777 -d dashboard` and open http://127.0.0.1:8777.
