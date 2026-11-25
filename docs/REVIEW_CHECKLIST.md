# Review checklist for someone outside the project

The estimates here were written and checked by the same few people (and one AI assistant). Before anyone quotes a number, a reviewer who did not build it should go through this list. Each item names the file to open.

## 1. Data and definitions
- [ ] **Shock definitions.** S1: PPEG codes Diss and LoPS plus the team's case review (`data/reference/`, `docs/s1_review_cases.md`). E: threshold 15.6% (`outputs/model/e_threshold.txt`, `docs/E_decisions.md`). S2: severity = unemployment rise (`notebooks/Shock_2_financial_crisis_analysis.ipynb`, section 2). Are these the definitions the team would defend to an outsider?
- [ ] **Dates of the S1 falls** come from news and encyclopedia sources and were not checked against official records. Spot check 10.
- [ ] **Radical vote classification**: PopuList 4.0 via ParlGov ids (`src/build_radical_vote_panel.py`; check file `data/processed/radical_vote_panel_check.csv`). Decide on LR and on the 2024 NFP (`data/reference/france_radical_baseline_2024.csv`).
- [ ] **Eurobarometer series** (`data/processed/eb_panel.csv`): country-by-wave shares come from the published GESIS files; confirm a few against the Standard Eurobarometer reports.

## 2. Method
- [ ] **Timing**: baseline = mean of two waves before the shock; the after wave starts at least 30 days after it. Open one episode per scenario and recompute by hand.
- [ ] **Controls and fixed effects**: country and wave effects; no post-shock controls for E ("total effect"). Is that the question the team wants answered?
- [ ] **Inference**: ranges are wild cluster bootstrap-t by country (999 draws); single-episode ranges are conformal, leave-one-country-out. Check `outputs/model/*_conformal.csv`: coverage near 90%?
- [ ] **Out-of-sample skill** is scored against "no change" and "country average" (`*_backtest.csv`). S1 does not beat "no change" in most cells: confirm the dashboard says so.
- [ ] **Judgement calls** made after seeing results, listed so a reviewer can undo them: gas-only exposure (E), the 25% knot (E), one slider for S2 (unemployment), the choice of period fixed effects in the vote regressions, merging head-of-state exits in S3.

## 3. Results that deserve most suspicion
- **E trust effect (about -9 points at the second wave for a 35% surge lasting six months)** rests on a handful of surges; inside 2021-23 alone the slope on size cannot be told from zero. Try dropping each country.
- **S2 line** is mostly six stress countries against the rest. Reproduce the "outside the six" slope.
- **S1 turnout (-2.4 points per fall)**: includes elections called because of the fall. Rerun with only falls that did not trigger the election.
- **Vote outcomes**: a null is a statement about this measurement (alliances missing from the radical total).

## 4. The dashboard
- [ ] `.venv/bin/python src/check_dashboard.py` prints OK.
- [ ] For each scenario, set the default slider values, read the verdict line and the Reliability box, and check that neither claims more than the notebook does.
- [ ] Baselines (EB 105.2 spring 2026; IDEA 2024 turnout; radical vote lower bound) match their sources.

## 5. Reproducibility
- [ ] Fresh clone, `pip install -r requirements.txt`, run the order in the README: do all outputs regenerate to the same numbers?
- [ ] The frozen forecast (`outputs/forecast/`) is untouched since its commit.

## Known gaps no reviewer can close from here
Respondent-level Eurobarometer (GESIS login), IMF data (blocked), a French trust series before 2024, a model for two shocks at once, and the autumn 2026 Eurobarometer, which is the first real out-of-sample test of E.
