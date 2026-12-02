# The "What moves democracy?" dashboard (input x outcome matrix)

The final matrix dashboard: 15 inputs against 35 outcomes, graded evidence (strict and lenient), input view, outcome view and overview. Open `index.html`; it loads `data.js` from the same folder.

To rebuild the data: `PYTHONPATH=src .venv/bin/python src/build_dashboard_matrix.py` (it writes `data.js` here), then `.venv/bin/python src/check_dashboard.py`. The build order is in the main [README](../../README.md).
