# Dashboard: what moves democracy?

`index.html` + `data.js`: one page that grades, for 15 inputs against 35 outcomes (517 estimable pairs), which inputs move trust, attitudes, voting and democratic quality across EU countries (France held out). Open it from a local server:

```bash
.venv/bin/python -m http.server 8777 -d dashboard      # then http://127.0.0.1:8777
```

## Rebuild
```bash
PYTHONPATH=src .venv/bin/python src/build_annual_inputs.py     # data/processed/country_year_inputs.csv
PYTHONPATH=src .venv/bin/python src/build_outcome_panels.py    # data/processed/outcomes_long.csv, outcomes_meta.csv, election_pairs.csv
PYTHONPATH=src .venv/bin/python src/build_matrix.py            # outputs/model/matrix.csv  (a minute)
PYTHONPATH=src .venv/bin/python src/calibrate_matrix.py        # placebo-calibrated q and grades (about 6 minutes)
PYTHONPATH=src .venv/bin/python src/build_dashboard_matrix.py  # dashboard/data.js
.venv/bin/python src/check_dashboard.py                        # must print OK
```

## What the page shows
- **Pick an outcome**: for one outcome (for example trust in government), a bar per input showing the change that goes with a typical swing in that input, red for worse and green for better, with its likely range. Inputs with no clear effect are listed underneath. Click a bar for the detail: the effect in a sentence, a "what if it moved by X" slider with France's latest value for context, and the checks behind the evidence level.
- **Everything at a glance**: one dot per input and outcome (size = strength, colour = direction), to see the whole picture; click a dot to open it.

The "Evidence standard" switch chooses between the calibrated grades (default; 73 clear cells) and the older Benjamini-Hochberg grades ("lenient"; 108 clear cells, some of which a placebo test shows may be false).

Grades and checks are defined in the header of `src/build_matrix.py` and in the page's "How to read this".

## Legacy
`legacy/` holds the earlier scenario dashboard (government collapse, energy shock, financial crisis, unemployment) and its builders (`src/legacy_build_dashboard_data.py`, `src/legacy_check_dashboard.py`). It is kept for reference and no longer maintained.
