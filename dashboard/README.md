# Dashboard: what moves democracy?

`index.html` + `data.js`: one page that grades, for 15 inputs against 35 outcomes (517 estimable pairs), which inputs move trust, attitudes, voting and democratic quality across EU countries (France held out). Open it from a local server:

```bash
.venv/bin/python -m http.server 8777 -d dashboard      # then http://127.0.0.1:8777
```

## Rebuild
```bash
PYTHONPATH=src .venv/bin/python src/build_annual_inputs.py     # data/processed/country_year_inputs.csv
PYTHONPATH=src .venv/bin/python src/build_outcome_panels.py    # data/processed/outcomes_long.csv, outcomes_meta.csv, election_pairs.csv
PYTHONPATH=src .venv/bin/python src/build_matrix.py            # outputs/model/matrix.csv  (about a minute)
PYTHONPATH=src .venv/bin/python src/build_dashboard_matrix.py  # dashboard/data.js
.venv/bin/python src/check_dashboard.py                        # must print OK
```

## What the page shows
- **Ranking**: for the chosen outcome family and evidence level, each input's summed standardised effect, split into worse and better for democracy.
- **Matrix**: every input against every outcome; colour is direction, shade is strength, frame is the evidence grade (robust, probable, suggestive).
- **Detail**: the effect in natural units with its range, a slider to ask "what if it changed by X", France's latest value for context, and the five checks behind the grade.

Grades and checks are defined in the header of `src/build_matrix.py` and in the page's "How to read this".

## Legacy
`legacy/` holds the earlier scenario dashboard (government collapse, energy shock, financial crisis, unemployment) and its builders (`src/legacy_build_dashboard_data.py`, `src/legacy_check_dashboard.py`). It is kept for reference and no longer maintained.
