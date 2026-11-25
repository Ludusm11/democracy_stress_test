# Dashboard

`index.html` + `data.js` are the **original prototype**, restored exactly as received (copied from the shared artifact, version 1795262560-abff). Its numbers are placeholders: the page shows a "Placeholder data" badge, and the values illustrate the format, not results.

Other versions are kept, nothing was deleted:

| Where | What |
|---|---|
| `archive/dashboard_v1/1_original_prototype/` | the same prototype, kept as a second copy |
| `archive/dashboard_v1/2_scenario_dashboard_S1_E_S2/` | the prototype's style with real estimates for government collapse, energy and the financial crisis |
| `archive/dashboard_v1/3_scenario_dashboard_latest/` | the last scenario version (adds economic conditions) |
| `archive/dashboard_matrix_latest/` | the "What moves democracy?" matrix dashboard (15 inputs x 35 outcomes, graded evidence) |
| `dashboard/legacy/` | earlier working copies and their builders |

Warning: `src/build_dashboard_matrix.py` writes `dashboard/data.js` for the matrix dashboard. Running it replaces the prototype's data; restore the matrix `index.html` from `archive/dashboard_matrix_latest/` if you do.

To view: `.venv/bin/python -m http.server 8777 -d dashboard` and open http://127.0.0.1:8777.
