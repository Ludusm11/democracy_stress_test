# Democracy Stress Test: France first

How might a democracy hold up under pressure? This project estimates what past shocks and economic conditions in the EU went with changes in trust, satisfaction, voting and democratic quality, and reads those estimates against France. France is held out of every estimate and used only as the case to read them on.

There are two final prototypes. Both are static web pages: open the HTML file in a browser, no server or account needed.

| | Scenario dashboard | "What moves democracy?" dashboard |
| --- | --- | --- |
| Open | [scenario_dashboard/index.html](scenario_dashboard/index.html) | [dashboard_matrix_latest/index.html](dashboard_matrix_latest/index.html) |
| Question | If France had a shock like a past EU episode, what happens to trust and satisfaction? | Which economic and social conditions go with which democratic outcomes, and how solid is the evidence? |
| Method | Three shocks, each estimated across EU episodes, with ranges and back-tests | 517 input-by-outcome comparisons, each graded for how much to trust it |
| Guide | [scenario_dashboard/README.md](scenario_dashboard/README.md) | [dashboard_matrix_latest/README.md](dashboard_matrix_latest/README.md) |

Both show associations across countries, not proven causes, and neither is a forecast.

## 1. Scenario dashboard

Pick a shock, set its size with the sliders, and read the change in four outcomes: trust in national government, trust in parliament, trust in political parties and satisfaction with democracy.

- **S1, government collapse:** a cabinet falls early and the country goes without a full-powered government. Sliders: days without one, cabinet falls in the last 24 months, whether it ends in an early election.
- **E, energy-price shock:** consumer energy prices rise sharply for several months.
- **S2, systemic financial crisis:** a banking crisis hits jobs and output, shown for unemployment alone and for unemployment with GDP.

Every estimate comes with a 90% bootstrap range, and the page says "not clear" when the range includes zero. Under **Explore the evidence** are the historical cases behind each shock and back-tests of the estimates. Data files, builders and the scenario calculations are described in [scenario_dashboard/README.md](scenario_dashboard/README.md).

## 2. "What moves democracy?" dashboard

Fifteen inputs (unemployment, inflation, food and energy prices, GDP growth, house prices, debt, bond spreads, inequality, poverty, asylum applications, government falls and others) are compared with 35 outcomes from Eurobarometer, the European Social Survey, V-Dem and election results, across 26 EU countries from 2000 to 2026.

Three views: pick an input, pick an outcome, or see everything at a glance. Each comparison gets a grade:

- **Solid:** clear after calibrating against 60 placebo runs, same direction in both halves of the period, not carried by one country, and not better explained by next year's input.
- **Likely:** clear after calibration but fails one of the other checks.
- **Weak sign:** clear at the usual 10% level but not after calibration; most of these are probably luck.
- **No clear effect.**

A switch moves between the strict standard and a lenient one. Of the 517 comparisons, 73 are clear under the strict standard (49 solid, 24 likely) and 108 under the lenient one.

Rebuild it from the project folder (about 10 minutes in total; needs the ESS respondent file described under Data):

```bash
export PYTHONPATH=src
.venv/bin/python src/build_radical_vote_panel.py
.venv/bin/python src/build_annual_inputs.py
.venv/bin/python src/build_outcome_panels.py
.venv/bin/python src/build_matrix.py
.venv/bin/python src/calibrate_matrix.py
.venv/bin/python src/build_dashboard_matrix.py
.venv/bin/python src/check_dashboard.py
```

Inputs are in `data/processed/country_year_inputs.csv` (Eurostat), outcomes in `data/processed/outcomes_long.csv`, and the results in `outputs/model/matrix.csv`.

## Set up

You need [Python 3.12](https://www.python.org/downloads/) and Git. The two dashboards only need a browser; set up is for rebuilding.

```bash
git clone https://github.com/Ludusm11/democracy_stress_test.git
cd democracy_stress_test
python3.12 -m venv .venv                      # Windows: py -3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

On Windows replace `.venv/bin/python` with `.\.venv\Scripts\python.exe`. To work in the notebooks, also run `.venv/bin/python -m ipykernel install --sys-prefix --name capstone-democracy --display-name "Capstone (.venv Python 3.12)"` and pick that kernel in VS Code or Jupyter.

## Data

- Source notes, in plain English: [data_sets_legend.txt](data_sets_legend.txt). Original downloads are in `data/raw/` and stay unchanged; smaller analysis tables are in `data/processed/`; tables written by the team are in `data/reference/`.
- **Not in the repository:** the ESS and GESIS Eurobarometer respondent files, whose terms bar redistribution (see `data/raw/ess/README.md`). The processed Eurobarometer panel is included; rebuilding the ESS outcomes needs the free ESS download.
- The EVS/WVS and Manifesto raw files have sharing restrictions: check their terms before distributing them.

## Supporting material

- **Data explorer:** [website/](website/index.html) charts eight prepared sources (V-Dem, Freedom House, International IDEA, Eurostat, Eurobarometer, EVS/WVS, CHES, PPEG) by country. Run `.venv/bin/python -m http.server 8765 --directory website` and open http://127.0.0.1:8765. `src/run_analysis.py` rebuilds its data, the audit tables and the short report [Where the project stands](outputs/data_audit/report.md).
- **Notebooks** (`notebooks/`): a gentle [data audit](notebooks/01_data_audit_and_analysis.ipynb), [quotable shock numbers](notebooks/02_shock_numbers.ipynb), [radical voting](notebooks/03_radical_voting.ipynb), and the event studies behind the scenario dashboard: `Shock_1_gov_collapse`, `Shock_1b_timing_clean_events`, `Shock_E_energy_price`, `Shock_2_financial_crisis` and `Shock_2_financial_crisis_analysis`.
- **Docs** (`docs/`): the [S1 input/output variable plan](docs/s1_input_output_variables.md), [case reviews](docs/s1_review_cases.md), [energy-model decisions](docs/E_decisions.md) and a [review checklist](docs/REVIEW_CHECKLIST.md).
- **Frozen forecast:** the 2026 energy-surge reading is saved in [outputs/forecast/](outputs/forecast/README.md) so it can be scored when new Eurobarometer waves come out.
- **Project brief and design notes:** `Scope_Review_Capstone_Democracy_v2(1).pptx`, `Democracy_Stress_Test_MVP_update-3.pdf`, [PRODUCT.md](PRODUCT.md) and [DESIGN.md](DESIGN.md).

| Folder | What is in it |
| --- | --- |
| `scenario_dashboard/`, `dashboard_matrix_latest/` | The two final prototypes |
| `src/` | Code that rebuilds the tables, estimates and dashboard data |
| `outputs/model/` | Model results behind both dashboards |
| `outputs/data_audit/` | The audit report, check files and charts |
| `data/` | Raw downloads, reference tables and processed tables |
| `website/` | The data explorer |
| `archive/dashboard_v1/` | The original scenario dashboard layout, kept for reference |

## What remains open

Open questions are tracked as [GitHub issues](https://github.com/Ludusm11/democracy_stress_test/issues). Besides those:

- **Radical vote shares** are descriptive. Two calls are still the team's: whether to count Les Républicains (and the RPR before it) as far right, as PopuList 4.0 does, and how to split the 2024 New Popular Front, which PPEG reports as one alliance. France's 2024 baseline is therefore a range: [france_radical_baseline_2024.csv](data/reference/france_radical_baseline_2024.csv).
- **Party links to CHES:** [data/reference/alliance_members.csv](data/reference/alliance_members.csv) lists the parties inside each 2024 French alliance; no one has checked it against an official list yet. [ches_coverage.csv](outputs/data_audit/ches_coverage.csv) shows how much of each election's vote links to CHES parties.
- **Not solvable from here:** respondent-level Eurobarometer (GESIS login), IMF databases, a French trust series before 2024 (CEVIPOF gives only 2009 and 2024), combined shocks (no model for two at once) and a review by someone outside the project.
- **The trust surveys** (Eurobarometer, EVS/WVS, CEVIPOF, ESS) ask different questions; their results stay separate.
