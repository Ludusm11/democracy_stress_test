# Scenario Dashboard

Open [index.html](index.html) to view government collapse (S1), energy-price shocks (E), and financial crises (S2). The page loads precomputed data from three JavaScript files. The browser interpolates between model estimates as you move the sliders. Python and Jupyter are needed only to rebuild the underlying results.

## Data

| File loaded by the dashboard | Where the data comes from |
| --- | --- |
| [`data.js`](data.js) | Scenario definitions, France baselines, and the original model grids and back-tests for S1, E, and S2. The scenario analyses write intermediate CSVs to [`outputs/model/`](../outputs/model/). The page replaces the original S2 grid and model checks with the versions below. |
| [`s2-gdp-data.js`](s2-gdp-data.js) | The current S2 estimates for unemployment alone and unemployment with GDP. [`build_s2_gdp_dashboard.py`](../src/build_s2_gdp_dashboard.py) fits both models using [Eurostat unemployment and real GDP](../data/raw/eurostat_s2/), the [Eurobarometer survey panel](../data/processed/eb_panel.csv), and the S2 notebook’s [country and election table](../outputs/model/s2_country_severity.csv) and [survey-wave table](../outputs/model/s2_dashboard_horizons.csv). It saves grids, back-tests, and diagnostics in [`outputs/model/s2_gdp/`](../outputs/model/s2_gdp/). |
| [`evidence-data.js`](evidence-data.js) | Historical cases and back-test points for the evidence charts. [`build_scenario_evidence.py`](../src/build_scenario_evidence.py) combines the Eurobarometer panel, the [government endings table](../data/processed/s1_all_endings_dataset.csv), the scenario CSVs in `outputs/model/`, and the current S2 back-tests. |

### Scenario calculations

- **S1, government collapse.** The notebook fits the model using PPEG cabinet records and the team’s case review, Eurobarometer survey outcomes, and Eurostat economic controls. `build_s1_grid.py` executes the notebook’s model-fitting cells and writes `s1_grid.csv` and `s1_conformal.csv`. The notebook exports `s1_backtest.csv`. [Government-collapse notebook](../notebooks/Shock_1_gov_collapse.ipynb) · [Grid builder](../src/build_s1_grid.py)
- **E, energy-price shocks.** The notebook identifies high-price episodes using Eurostat’s HICP energy series and estimates changes in Eurobarometer trust and satisfaction. It exports `e_grid.csv`, `e_spells.csv`, `e_backtest.csv`, and related tables. [Energy-price notebook](../notebooks/Shock_E_energy_price.ipynb) · [Eurostat energy inputs](../data/raw/eurostat_energy/)
- **S2, financial crisis.** The notebook produced the original S2 estimates in `data.js` and exports the country/election and survey-wave tables used by the current Python model. [Financial-crisis notebook](../notebooks/Shock_2_financial_crisis_analysis.ipynb)

The shared survey panel is built from GESIS Eurobarometer respondent files by [`build_eb_panel.py`](../src/build_eb_panel.py). The France survey baselines in `data.js` come from [published Standard Eurobarometer 105.2 results](../data/processed/eurobarometer_france_trust_summary.csv). The 2024 legislative turnout baseline comes from [International IDEA](../data/processed/idea_france_elections.csv).

### Rebuild the current S2 and evidence files

With the source tables above in place, run these from the repository root using the [project’s Python environment](../README.md#rebuild-the-analysis).

```bash
.venv/bin/python src/build_s2_gdp_dashboard.py
.venv/bin/python src/build_scenario_evidence.py
```

## Data Explorer

The separate [Data Explorer](../website/index.html) loads JSON from [`website/data/`](../website/data/). [`run_analysis.py`](../src/run_analysis.py) runs [`build_site_data.py`](../src/build_site_data.py) to export chart data from the raw and processed tables and [`build_shock_numbers.py`](../src/build_shock_numbers.py) to calculate historical episode comparisons in [`shocks.json`](../website/data/shocks.json). The episode comparisons use the same method as [notebook 02](../notebooks/02_shock_numbers.ipynb).
