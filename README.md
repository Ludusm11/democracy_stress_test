# Democracy Stress Test: France first

We are building a way to explain how democracies might hold up under pressure. France is our first case. The project is at the **data prototype** stage: we have collected and checked sources, but we have not built a stress-test model or made a forecast.

## Start here

Open the [scenario dashboard](scenario_dashboard/index.html) for government collapse, energy-price shocks and financial crises. Its data and [instructions](scenario_dashboard/README.md) are in `scenario_dashboard/`.

1. **Explore the website.** Run the command below, then open the address. The **Shocks** view shows the three documented France scenarios and their reference episodes. **Explore data** lets you chart the prepared datasets by country and measure.
2. Read [Where the project stands](outputs/data_audit/report.md) for a short account of what we know and what remains uncertain.
3. Use [the data guide](data_sets_legend.txt) to understand a source. The [short notebook](notebooks/01_data_audit_and_analysis.ipynb) is another gentle introduction.
4. Open [the shock numbers notebook](notebooks/02_shock_numbers.ipynb) for quotable figures around each reference episode: trust, turnout, party system, economy and V-Dem, next to the EU and France today. Observations, not effects.
5. Open [the radical voting notebook](notebooks/03_radical_voting.ipynb) for far-right and far-left vote shares: France since 1978, around each episode, and the eight countries today. The party classification is in [data/reference/radical_parties.csv](data/reference/radical_parties.csv).

To open the website, run this from the project folder.

Windows (PowerShell):

```powershell
.\.venv\Scripts\python.exe -m http.server 8765 --directory website
```

macOS (Terminal):

```bash
.venv/bin/python -m http.server 8765 --directory website
```

Open **http://127.0.0.1:8765** in your browser. Press `Ctrl+C` in the terminal to stop the website. It runs only on your computer; no data are uploaded.

The website's scenario catalogue follows the Scope Review: government collapse, systemic financial crisis, integrity scandal, electoral-integrity shock, and concentration of executive power. The Board 1 MVP update makes the first three the immediate focus; the last two are listed as planned for Board 2. For each Board 1 scenario, the Shocks view gives a short summary and one table comparing its reference episodes (trust, turnout, party fragmentation, biggest party swings and, for S2, the economy). Click an episode for its details and charts against the EU average; the red band covers the episode's months. The numbers come from `src/build_shock_numbers.py`, which uses the same method as [notebook 02](notebooks/02_shock_numbers.ipynb) and reads the episodes in `data/raw/shocks/episodes.csv`. All countries' full trends are in Explore data. **These are observations, not stressed outcomes:** the effect ranges and severity levels still need a documented method.

The data view covers the eight prepared sources: V-Dem, Freedom House, International IDEA, Eurostat, Eurobarometer, EVS/WVS, CHES and PPEG. Charts have year gridlines; hover over a point for its exact date and value, or click to keep it selected. V-Dem charts show its uncertainty intervals. Source notes explain limits such as survey waves and party alliances. Other downloads remain in `data/raw/` for later work; they are not all charted on the site.

## Where things are

For the proposed S1 prediction pilot, see the [input/output variable plan](docs/s1_input_output_variables.md). All 28 PPEG lack-of-parliamentary-support candidates now have a provisional case review; 14 remain possible S1 cases and 12 have the proposed trust measurement window. These checks do not calculate shock effects or train a model.

| Folder | What you will find |
| --- | --- |
| `data/raw/` | Original downloads. Leave these files as they are. |
| `data/reference/` | Tables written by the team, such as the radical-party classification. |
| `data/processed/` | Smaller tables prepared for analysis. |
| `outputs/data_audit/figures/` | Charts made from the working tables. |
| `outputs/data_audit/` | The short report and detailed check files. |
| `website/` | The small website and its prepared chart data. |
| `src/` | Code that rebuilds the tables, checks and charts. |

The project brief is `Scope_Review_Capstone_Democracy_v2(1).pptx` in this folder. The Board 1 update supplied by the team narrows the MVP to France and S1–S3.

## Rebuild the analysis

You need [Python 3.12](https://www.python.org/downloads/) and Git. All raw data is in the repository, so nothing else needs downloading.

### Windows (PowerShell)

First time only: clone the repository, create the environment, install the packages and register the notebook kernel.

```powershell
git clone https://github.com/Ludusm11/democracy_stress_test.git
cd democracy_stress_test
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m ipykernel install --sys-prefix --name capstone-democracy --display-name "Capstone (.venv Python 3.12)"
```

Rebuild the processed tables, outputs and website data, then open the notebooks:

```powershell
.\.venv\Scripts\python.exe src\run_analysis.py
.\.venv\Scripts\python.exe -m jupyter lab
```

### macOS (Terminal)

If `python3.12 --version` fails, install Python 3.12 from [python.org](https://www.python.org/downloads/macos/) or with `brew install python@3.12`. Git comes with the Xcode command line tools (`xcode-select --install`).

First time only: clone the repository, create the environment, install the packages and register the notebook kernel.

```bash
git clone https://github.com/Ludusm11/democracy_stress_test.git
cd democracy_stress_test
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m ipykernel install --sys-prefix --name capstone-democracy --display-name "Capstone (.venv Python 3.12)"
```

Rebuild the processed tables, outputs and website data, then open the notebooks:

```bash
.venv/bin/python src/run_analysis.py
.venv/bin/python -m jupyter lab
```

On a later day, start with `cd democracy_stress_test` and run only the second block.

### Both

In VS Code, open the folder and select the **Capstone (.venv Python 3.12)** kernel at the top right of a notebook.

**Get teammates' changes / share yours:** `git pull` before you start; `git add -A`, `git commit -m "what changed"` and `git push` when you are done. (or just ask ai to commit and push to GitHub for you)

## Shock analyses and the dashboard

The [S1/E/S2 scenario dashboard](scenario_dashboard/index.html) includes historical cases, estimates by survey wave and back-tests. See its [data guide](scenario_dashboard/README.md#data) for the source tables.

Run from the project folder with `.venv/bin/python` (notebooks: `jupyter nbconvert --execute --inplace --ExecutePreprocessor.kernel_name=capstone-democracy`). Scripts need `PYTHONPATH=src`.

**Main product: the "what moves democracy" dashboard** (open [archive/dashboard_matrix_latest/index.html](archive/dashboard_matrix_latest/index.html); see its [README](archive/dashboard_matrix_latest/README.md)). Build order: `build_radical_vote_panel.py` → `build_annual_inputs.py` → `build_outcome_panels.py` → `build_matrix.py` → `calibrate_matrix.py` (about 6 minutes) → `build_dashboard_matrix.py` → `check_dashboard.py`. Inputs are in `data/processed/country_year_inputs.csv` (Eurostat; extra downloads in `data/raw/eurostat_inputs/`), outcomes in `data/processed/outcomes_long.csv` (Eurobarometer, ESS, V-Dem, elections), results in `outputs/model/matrix.csv`.

**Earlier event-based studies** (kept as supporting evidence, not part of the dashboard): `notebooks/Shock_1_gov_collapse.ipynb`, `Shock_1b_timing_clean_events.ipynb`, `Shock_E_energy_price.ipynb`, `Shock_2_financial_crisis_analysis.ipynb`; `src/build_s1_grid.py`, `build_vote_effects.py`, `build_continuous_panel.py`, `build_input_race.py`, `build_u_grid.py`; `src/freeze_e_forecast_2026.py` (frozen 2026 energy forecast, `outputs/forecast/`).

## What remains open

- Radical vote shares are calculated descriptively in [notebook 03](notebooks/03_radical_voting.ipynb), using PopuList classes linked to PPEG results in [data/reference/](data/reference/). Two judgment calls are still the team's to make: whether to count Les Républicains (and the RPR before it) as far right, as PopuList 4.0 does, and how to split the 2024 New Popular Front, which PPEG reports as one alliance.
- Linking election votes to CHES party positions: [data/reference/alliance_members.csv](data/reference/alliance_members.csv) lists the parties inside each 2024 French alliance, but no one has checked it against an official list yet. [ches_coverage.csv](outputs/data_audit/ches_coverage.csv) reports, for every election since 1999 in 28 countries, how much of the vote links to CHES parties. Links come from Manifesto IDs, then name plus vote share, then vote shares that sum to an alliance ([ppeg_ches_links.csv](outputs/data_audit/ppeg_ches_links.csv) lists each link with its evidence, none yet checked by a person; [ches_link_precision.csv](outputs/data_audit/ches_link_precision.csv) tests the name and vote method against the ID links).
- Shock estimates now exist for S1, E and S2 (S3 is built and parked). They are associations across countries, with ranges; none is a forecast. See [Shock analyses](#shock-analyses) and the [review checklist](docs/REVIEW_CHECKLIST.md). The public website does not present them.
- France's radical-vote baseline is a range (35% strict lower bound, 42% with LR, 64% upper bound with all of the NFP): [france_radical_baseline_2024.csv](data/reference/france_radical_baseline_2024.csv). The dashboard shows the lower bound. The team still has to decide on LR and the NFP split.
- Not solvable from here: respondent-level Eurobarometer (GESIS login), IMF databases (blocked), a time series of French trust before 2024 (CEVIPOF's 15-year review gives only 2009 and 2024 endpoints: [cevipof_trust_france_published.csv](data/processed/cevipof_trust_france_published.csv)), combined shocks (no model for two shocks at once), and a review by someone outside the project.
- The 2026 energy surge forecast is frozen in [outputs/forecast/](outputs/forecast/README.md); it can be scored when the next Eurobarometer waves are published.
- The ESS folder contains guidance, but no respondent data yet.
- The trust surveys ask different questions. Their results stay separate.

The detailed findings are in [the issue log](outputs/data_audit/quality_issues.csv). The original EVS/WVS and Manifesto files have sharing restrictions; check their terms before distributing them.
