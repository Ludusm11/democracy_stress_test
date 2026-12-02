# Frozen forecast: the 2026 energy surge

`e_forecast_frozen_2026-11-25.csv` was written by `src/freeze_e_forecast_2026.py` on 25 November 2026 and committed the same day. The git commit is its timestamp. **Do not regenerate or edit it.** The script refuses to overwrite it.

**What it is.** For each of the 19 countries above the energy threshold in October 2026 (France included), the model's reading of the change in trust in government, parliament, parties and satisfaction with democracy at the first and second survey wave after the surge, under two assumptions: the surge ends now (`ends_now`, the lower bound) or lasts six more months (`plus6`). `range_low` to `range_high` is the 90% range of the model; add `single_country_half_width` to `forecast_mid` for a range that covers one country about 90% of the time in the past back-test.

**How to score it** when the Eurobarometer waves arrive (Autumn 2026, then Spring 2027):
1. For each country, baseline = mean of the two waves before `surge_start`; horizon 1 = first wave whose fieldwork starts at least 30 days after `surge_start`, horizon 2 = the next. Change = wave value minus baseline.
2. Use the row whose assumption matches what the surge did (`ends_now` if it has ended by then, `plus6` if it ran about six more months; otherwise interpolate on `months_assumed`).
3. Report (a) the share of country-outcome cells whose actual change fell inside `forecast_mid ± single_country_half_width`, (b) the mean absolute error against forecasting zero change, (c) the correlation of `forecast_mid` with the actual change across countries. The claim holds only if (b) beats zero change and (a) is near 90%. A failure is a result and goes in the notebook.

**Known limits, stated now.**
- Sweden's mean rise so far (12.6%) is below the 15.6% threshold because the spell bridges gaps; the grid is clipped at 16%, so its forecast is the mildest case.
- The model was estimated on past surges that were mostly 2021–23; it assumes the same dose-response, and the exposure control (gas share) is not used here.
- France's regulated prices can make its measured inflation lower than its households' experience; France is included as the held-out case and is the one the dashboard shows.
