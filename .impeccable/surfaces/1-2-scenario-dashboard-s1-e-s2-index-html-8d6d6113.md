---
version: 1
slug: "1-2-scenario-dashboard-s1-e-s2-index-html-8d6d6113"
primary_target: "archive/dashboard_v1/2_scenario_dashboard_S1_E_S2/index.html"
related_targets: []
---

# Surface brief: scenario dashboard (S1, E, S2)

Scope: `archive/dashboard_v1/2_scenario_dashboard_S1_E_S2/index.html`, with `data.js` (window.MVP_DATA) unchanged. Visitor mode: Operate.

Audience and job: a jury watching on a projector, then analysts alone. The task: pick a shock, set its size, choose when to read it, and read every outcome's change with its 90% range, the evidence behind it, and the check on France. Must keep (confirmed): scenario and sliders; the reading table with ranges; the time path and the dose-response; reliability and the France check. Success (confirmed): a viewer can state the finding with its caveat in 30 seconds. Avoid (confirmed): too dense or too empty; a stock-template look. Constraints: no build step, works from files, fonts from Google Fonts only; every scenario, horizon list and slider comes from data.js.

Unresolved: none.

## Direction contract

THESIS: The range is the headline. One large fan chart shows how far the chosen outcome could move after the shock, and the numbers sit beside it; it refuses the grid of equal KPI cards with a blue accent.
OWN-WORLD: Central-bank report graphics. A deep navy bar (#0b3b57) carries the scenarios; the page ground is a cold near-white; the fan is one blue hue in two steps of opacity, the central path in vermilion (#b13a22); worse is vermilion and better a deep green, only where a range excludes zero, grey otherwise. Public Sans, tabular numerals, hairline grid, no shadows, no icons.
STORY: The reader sees the fan open up and understands that the dark path is the best guess and the shaded fan is what the data allows; they read the right-hand column for the six numbers, then the reliability strip for how far to trust them, and can say "this shock lowers trust in government by about 3 points and the range excludes zero".
FIRST VIEWPORT: 1440 wide: a 64px navy bar (title, three scenario tabs, an evidence badge). Below, three columns: 280px controls (sliders from the scenario, read-after select, outcome select, a short note), a flexible centre with a headline sentence and the fan chart at about 520px tall, and a 380px right column listing the six outcomes (change, range, value after, signal). The dose-response chart and the reliability and France check sit under the fan and the outcome list. The primary action is the sliders at left; the fan responds as they move.
FORM: Fan-Chart Bulletin, position 1 on my ordered list (the pick), seed:554ce1d903123bf6.
SIGNATURE: the fan. It draws the data's 90% range at each horizon as one widening band (no invented inner bands), with the survey-noise band as dashed lines, the central path, and the selected horizon marked.

FINISH: unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, DESIGN.md, and every shipping raster carrying its provenance
