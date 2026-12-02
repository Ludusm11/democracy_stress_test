# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users
The capstone team's audiences, mixed (confirmed): a jury or board that sees the dashboard presented live on a laptop and projector and judges the project's rigour and clarity, then the same people and others (researchers, analysts) exploring it on their own and checking the evidence behind a number. Non-specialist readers may also arrive; the language has to work for them without hiding the caveats. Primary viewing is desktop and a presentation screen; phones only need to work.

## Product Purpose
"What moves democracy?" is a single static page (`archive/dashboard_matrix_latest/index.html` + `data.js`) that estimates, across 26 EU countries and 2000-2026, which economic and social conditions (15 inputs: unemployment, youth unemployment, employment rate, inflation, food and energy prices, GDP growth, house prices, government balance, debt, bond spreads, inequality, poverty, asylum applications, government falls) go with changes in 35 outcomes (Eurobarometer trust and satisfaction, ESS attitudes and participation, V-Dem democratic quality, election results). It is part of the "Democracy Stress Test" capstone project, whose original goal was to read what shocks do to trust for France as a held-out case. Success means a viewer can pick an input or an outcome, see an honest effect with its range, and understand how far to trust it.

## Positioning
It grades the evidence in every cell, not just reports effects: a placebo-calibrated false-discovery rate, a stability check across periods, a leave-one-country-out check and a timing check, with a switch between a calibrated and a lenient standard. France is held out of every estimate and appears only as a reference value. A neighbouring dashboard that shows correlations without grading them could not truthfully make that claim.

## Operating Context
Data pipeline in `src/` (build_annual_inputs.py, build_outcome_panels.py, build_matrix.py, calibrate_matrix.py, build_dashboard_matrix.py, check_dashboard.py) writes `archive/dashboard_matrix_latest/data.js` (`window.MATRIX`), which the page reads with no server code. The page is opened from a local static server or as files. The scenario dashboards (government collapse, energy, financial crisis) are in `scenario_dashboard/`; the original layout is kept in `archive/dashboard_v1/`. The team works in git on the branch `missing-pieces`; GitHub repo `Ludusm11/democracy_stress_test` is public.

## Capabilities and Constraints
- Three views: pick an input (slider that changes the input, every outcome responds), pick an outcome (what drives it, with a detail panel and "what if" slider), and an overview matrix of dots.
- Evidence levels: solid, likely, weak sign (mostly luck: about 38% expected false), no clear effect. A switch picks the calibrated standard (73 clear cells) or the lenient one (108).
- Effects are within-country associations averaged over the EU, not causal and not France-specific; timing between inputs and outcomes is not established for several inputs. These limits must stay visible.
- Numbers are in the outcome's own units for a "typical swing" of the input; units differ by outcome family and must not be mixed on one scale.
- No server, no build step; data comes only from `data.js`. Respondent-level Eurobarometer files are not available (GESIS login), so no further Eurobarometer questions.
- Open: whether the page is shown under a team, university or programme name (no branding supplied).

## Brand Commitments
None confirmed. The title "What moves democracy?" and the project name "Democracy Stress Test" are working names with no logo or institutional branding supplied.

## Evidence on Hand
Real, in-repo data and results: `outputs/model/matrix.csv` (517 input-by-outcome cells with grades), `outputs/model/matrix_calibration.csv`, `data/processed/outcomes_long.csv`, `data/processed/country_year_inputs.csv`. Absent and not to be fabricated: any testimonials, institutional logos, user studies, or a validation of the effects on France (an earlier back-cast of France's own history improved on wave effects by only 3-5%).

## Product Principles
1. Never state more than the data supports: every number comes with its range and its evidence grade, and nothing is called an effect without its caveat.
2. Make the first question answerable in seconds: pick one input or outcome and read the result without learning the method.
3. Keep the method inspectable: the checks behind each grade are one click from every number.
4. Show uncertainty and nulls as results, not as gaps; "no clear effect" is information.
5. Efficient and calm: minimal text, one idea per screen, readable from the back of a room.

## Accessibility & Inclusion
No product-specific standard was stated. Defaults apply: legible contrast on a projector, keyboard operation, reduced-motion respect, and colour never the only carrier of meaning (direction is also carried by sign and wording).
