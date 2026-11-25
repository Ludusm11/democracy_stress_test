# The "What moves democracy?" dashboard (input x outcome matrix)

The version of `dashboard/` before it was reverted to the original prototype: 15 inputs against 35 outcomes, graded evidence (strict and lenient), input view, outcome view and overview.

To bring it back: copy `index.html` and `data.js` from this folder into `dashboard/`, or rebuild the data with `PYTHONPATH=src .venv/bin/python src/build_dashboard_matrix.py` (that script writes `dashboard/data.js`) and restore `index.html` from here.
