---
name: Democracy Stress Test
description: A central-bank-style bulletin where one fan chart carries the finding and the range is the headline.
colors:
  navy: "#0b3b57"
  navy-light: "#1d5a7d"
  ink: "#0b2230"
  ink-soft: "#3f5b6c"
  mute: "#53707f"
  ground: "#f7fafb"
  panel: "#eaf1f5"
  line: "#cfdde5"
  white: "#ffffff"
  worse-vermilion: "#b13a22"
  better-green: "#1c7a50"
  bar-text-soft: "#b9d3e1"
  bar-tab-text: "#c9deea"
  field-border: "#9db8c6"
  slider-track: "#c3d4de"
  placeholder-amber: "#f2c14e"
typography:
  headline:
    fontFamily: "Public Sans, system-ui, -apple-system, Segoe UI, sans-serif"
    fontSize: "25px"
    fontWeight: 800
    lineHeight: 1.2
    letterSpacing: "-0.02em"
  title:
    fontFamily: "Public Sans, system-ui, -apple-system, Segoe UI, sans-serif"
    fontSize: "17px"
    fontWeight: 800
    lineHeight: 1.45
  brand:
    fontFamily: "Public Sans, system-ui, -apple-system, Segoe UI, sans-serif"
    fontSize: "18px"
    fontWeight: 800
    lineHeight: 1.25
    letterSpacing: "-0.01em"
  reading:
    fontFamily: "Public Sans, system-ui, -apple-system, Segoe UI, sans-serif"
    fontSize: "19px"
    fontWeight: 800
    lineHeight: 1.45
    fontFeature: "tnum"
  body:
    fontFamily: "Public Sans, system-ui, -apple-system, Segoe UI, sans-serif"
    fontSize: "15px"
    fontWeight: 400
    lineHeight: 1.45
    fontFeature: "tnum"
  label:
    fontFamily: "Public Sans, system-ui, -apple-system, Segoe UI, sans-serif"
    fontSize: "14px"
    fontWeight: 600
    lineHeight: 1.45
  note:
    fontFamily: "Public Sans, system-ui, -apple-system, Segoe UI, sans-serif"
    fontSize: "13.5px"
    fontWeight: 400
    lineHeight: 1.45
  column-head:
    fontFamily: "Public Sans, system-ui, -apple-system, Segoe UI, sans-serif"
    fontSize: "12px"
    fontWeight: 600
    lineHeight: 1.45
rounded:
  sm: "3px"
  md: "5px"
  pill: "999px"
spacing:
  xs: "6px"
  sm: "12px"
  md: "22px"
  lg: "34px"
  bar-gap: "32px"
  controls-width: "280px"
  readings-width: "380px"
components:
  scenario-tab:
    textColor: "{colors.bar-tab-text}"
    rounded: "{rounded.md}"
    padding: "9px 16px"
    typography: "{typography.label}"
  scenario-tab-selected:
    backgroundColor: "{colors.white}"
    textColor: "{colors.navy}"
    rounded: "{rounded.md}"
    padding: "9px 16px"
  evidence-badge:
    textColor: "{colors.bar-tab-text}"
    rounded: "{rounded.pill}"
    padding: "5px 12px"
  evidence-badge-placeholder:
    backgroundColor: "{colors.placeholder-amber}"
    textColor: "#3a2a00"
    rounded: "{rounded.pill}"
    padding: "5px 12px"
  toggle:
    backgroundColor: "{colors.white}"
    textColor: "{colors.ink}"
    rounded: "{rounded.md}"
    padding: "6px 16px"
  toggle-pressed:
    backgroundColor: "{colors.navy}"
    textColor: "{colors.white}"
    rounded: "{rounded.md}"
    padding: "6px 16px"
  select:
    backgroundColor: "{colors.white}"
    textColor: "{colors.ink}"
    rounded: "{rounded.md}"
    padding: "9px 10px"
  controls-panel:
    backgroundColor: "{colors.panel}"
    padding: "26px 24px"
    width: "{spacing.controls-width}"
  readings-column:
    backgroundColor: "{colors.white}"
    padding: "26px 28px 40px"
    width: "{spacing.readings-width}"
  reading-row-selected:
    backgroundColor: "{colors.panel}"
---

# Design System: Democracy Stress Test

## Overview

**Creative North Star: "The Fan-Chart Bulletin"**

The system borrows the manner of central-bank report graphics. The range is the headline: one large fan shows how far a chosen outcome could move after a shock, with the best-guess path inside it, and every number on the page serves that picture. The page is a bulletin, not a dashboard. A deep navy bar carries the scenarios, a cold near-white ground holds the chart, and the data is the only thing allowed to be loud.

Density is moderate and ruled. Hairline grid lines, hairline dividers and tabular numerals do the structuring work that cards and shadows do elsewhere. Color is a fact, not decoration: blue is the data's range, vermilion is the best estimate and the "worse" direction, green is "better", and the last two appear only where a range excludes zero. Grey is the default for everything the data cannot distinguish from zero.

The viewer is a jury on a projector first and an analyst alone second, so sizes run large (15px body, 13.5px notes at the smallest prose, a 25px headline sentence, 14.5 to 16px chart text) and the page reads in 30 seconds: headline sentence, fan, right-hand numbers, reliability.

**Key Characteristics:**
- One signature graphic, the fan; everything else supports reading it.
- Three columns at desktop: 280px controls, flexible centre, 380px readings.
- Flat: no shadows on surfaces, no icons, no decorative imagery. Depth is tonal (panel, white, ground) and ruled.
- Signal color is earned by the data (range excludes zero), never assigned by category.
- Public Sans throughout, tabular figures, weight 800 for anything that is a number or a heading.

## Colors

A cold, restrained palette: one navy hue family for structure and ranges, two signal colors, and blue-grey neutrals.

### Primary
- **Bulletin Navy** (`navy`): the top bar, selected toggles, slider fill and thumb ring, the fan band (drawn at 22% opacity, 30% on the selected horizon), range whiskers, text selection.
- **Harbour Blue** (`navy-light`): focus outline on the page. On the bar, focus is white.

### Secondary
- **Vermilion** (`worse-vermilion`): the central best-estimate path and its markers, the live-data note, and the "worse" tone for a detectable negative change. Outside-the-range verdicts on the France check also use it.
- **Evidence Green** (`better-green`): the "better" tone for a detectable positive change and the "inside the range" verdict on the France check.

### Neutral
- **Cold Ground** (`ground`): page background; also the halo behind chart labels.
- **Panel Blue-Grey** (`panel`): the controls column, selected and hovered reading rows.
- **Sheet White** (`white`): the readings column and form fields.
- **Hairline** (`line`): every divider, the chart grid, the column border.
- **Deep Ink** (`ink`): text, the zero line, table header rule, the mini-bar's zero tick.
- **Ink Soft** (`ink-soft`): secondary text and the dashed survey-noise lines.
- **Mute** (`mute`): chart axis text, column heads, captions, tertiary notes.
- **Bar Tints** (`bar-text-soft`, `bar-tab-text`): text on the navy bar only.
- **Field Border / Slider Track** (`field-border`, `slider-track`): select and toggle outlines, unfilled slider track.
- **Placeholder Amber** (`placeholder-amber`): the evidence badge when the data is placeholder, so format-only results cannot be mistaken for findings.

### Named Rules
**The Earned Tone Rule.** Vermilion and green mark a change only where the 90% range excludes zero and (for surveys) the change exceeds survey noise. Everything else is grey ink. A colored number is a claim.

**The One Hue Fan Rule.** Ranges are the navy hue in two steps of opacity, never a second hue; the best estimate is the only warm line in the chart.

## Typography

**Display, Body and Label Font:** Public Sans (with system-ui, -apple-system, Segoe UI, sans-serif). Loaded from Google Fonts at 400, 500, 600 and 800.

**Character:** A civic, institutional sans set with tabular numerals everywhere (`font-variant-numeric: tabular-nums` on the body), so columns of changes and ranges align. Weight does the hierarchy: 800 for headings and every figure that is a finding, 600 for labels, 400 for prose.

### Hierarchy
- **Headline** (800, 25px, 1.2, -0.02em): the one sentence above the fan, limited to 34ch and balanced; its number takes the earned tone.
- **Title** (800, 17px): section heads ("Bigger or smaller shock", "All outcomes", "How far to trust it") and reliability figures.
- **Brand** (800, 18px, -0.01em): product name in the bar, with a 13px regular subline.
- **Reading** (800, 19px): the change figure in each outcome row, no wrap.
- **Body** (400, 15px, 1.45): base.
- **Label** (600, 14px): slider and field labels, tabs (500, selected 600), outcome names (14.5px).
- **Note** (400, 13.5px): descriptions, range lines, captions, legend key, details body; prose measure capped at 70 to 78ch.
- **Column head** (600, 12px, mute): table header only.
- **Chart text** (400, 14.5px mute; selected labels 800, 16px ink with a ground-colored 5px halo): axis ticks, horizon labels, the selected value.

### Named Rules
**The Weight-For-Findings Rule.** Only headings and findings take 800. Supporting text never exceeds 600.

**The Tabular Rule.** Every number sits in tabular figures so ranges and changes line up down the column.

## Layout

A three-column grid at desktop: 280px controls, a flexible centre (headline, fan about 520px tall at 1440 wide, dose-response beneath), and a 380px readings column that spans both centre rows. The bar is 64px minimum, items 32px apart. Centre padding is 26px top and 34px sides. Sections inside the centre are separated by a hairline and 30px of space. Control groups sit 22px apart, sliders 20px.

Responsive: below 1180px the readings column moves under the full width, controls stay at 260px; below 900px two-up blocks collapse to one column; below 760px everything stacks (title, controls, dose-response, readings), tabs become a three-column grid with the scenario id above its name, gutters fall to 16px, and chart text scales up (21px, labels 25px) because the SVG shrinks. Everything flows from `data.js`: scenarios, horizons and sliders are generated, never hard-coded.

Spacing rhythm: 6 / 12 / 22 / 34 px steps, with 12px row padding in the readings table.

## Elevation & Depth

Flat. Surfaces carry no shadows; depth is tonal and ruled: ground for the page, panel blue-grey for controls and selected rows, white for the readings column, hairlines between. The sole shadow in the build is a small soft one under the slider thumb (`0 1px 4px rgba(11,34,48,.3)`); it is a native-control affordance and is not a pattern to extend to surfaces.

### Named Rules
**The Hairline Rule.** Separate with a 1px `line` rule, a tonal panel, or whitespace. Never a shadow, never a card.

## Shapes

Mostly square and ruled. Controls take a restrained 5px corner (tabs, selects, toggles); the legend swatch 2px; the slider track 3px; the badge is a pill; slider thumbs are circles. Chart geometry is straight segments: a polygon band, polylines and round markers (4.5px, 7px on the selected horizon, with a white 2px ring). Dividers and chart grid are 1px; the table header and the zero line are heavier (1.5px and 1.4px) in ink.

## Components

### Scenario tabs
Quiet pills on the navy bar. Unselected: soft blue-white text, a 10% white wash on hover. Selected: white fill, navy text, weight 600. Scenario id in bold before the name. 5px radius, 9px 16px padding, tab role with `aria-selected`.

### Evidence badge
A 999px pill outlined in a blue tint on the bar, right-aligned. In placeholder mode it fills amber with dark brown text so it cannot be read as a result.

### Sliders and toggles
A 6px track filled navy to the current value over a pale blue-grey; a 22px white thumb with a 3px navy ring. The label row puts the label left and its live value (800) right; the observed note sits below in mute. Yes/No toggles are 5px-radius outlined buttons; the pressed one fills navy with white text.

### Selects
White fill, 1px `field-border`, 5px radius, 14px text, full width of the controls column.

### The fan (signature)
The data's 90% range at each horizon as one widening band (navy, 22% opacity, with 1.25px outlines at 70%), the survey-noise band as two dashed `ink-soft` lines, the zero line in ink, the best-estimate path in vermilion (3px) with round markers, and the selected horizon marked by a darker band slice (30%), a thicker whisker, a larger marker, a bold label and the value. Horizons are click targets. No invented inner bands. It reveals once per scenario or outcome change with a left-to-right clip animation (0.8s, expo-out, off under reduced motion).

### Dose-response chart
Same grammar as the fan, at smaller height: the band at 16% opacity, a 2.5px vermilion line, a dotted vertical at the current setting with a marker, three axis labels (min, middle, max).

### Reading rows
A two-column table: outcome name (14.5px, 600), range and signal text below (13.5px), a 12px mini range bar (noise band at 7%, ink zero tick, navy range at half opacity, ink dot), and at right the change (19px, 800, earned tone) over "baseline to result" in 13px. Survey rows are clickable and focusable; hover and selected state use the panel tint.

### Reliability strip
A definition list of four 17px/800 figures beside 13.5px captions (past events, outcomes clearly changed, back-test hits, evidence level), hairline-ruled; then the rule text and the France check, with its verdict in green or vermilion.

### Details disclosure
"Why and limits" as a ruled `details` with a plus/minus marker and a three-column body of 13.5px notes.

## Do's and Don'ts

### Do:
- **Do** lead each surface with the fan and the one-sentence headline; put the numbers beside it, not under a grid of cards.
- **Do** draw ranges as one band in the navy hue and the best estimate as the single vermilion line.
- **Do** apply vermilion or green only where the range excludes zero and the change exceeds survey noise; otherwise use ink-soft grey.
- **Do** keep tabular figures and 800 weight on every finding number.
- **Do** separate with hairlines (`line`, 1px) and tonal panels.
- **Do** generate scenarios, horizons and sliders from the data file.
- **Do** keep chart text at 14.5px or larger and scale it up when the SVG narrows on small screens.
- **Do** show the placeholder state in amber so format-only data is never read as a result.

### Don't:
- **Don't** use shadows on surfaces, cards, or icons of any kind.
- **Don't** build a grid of equal KPI cards with a blue accent.
- **Don't** invent inner bands, extra series hues, or a second best-estimate color in the fan.
- **Don't** color a change that the data cannot distinguish from zero.
- **Don't** introduce a second typeface or a display face.
