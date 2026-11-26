---
name: Democracy Stress Test
description: A warm, plain-spoken bulletin where one fan chart carries the finding and the range is the headline.
colors:
  charcoal: "#3b4150"
  charcoal-deep: "#2b303b"
  warm-tint: "#efece6"
  range-slate: "#a9b8c6"
  range-edge: "#6f8196"
  hint-ring: "#d9dee4"
  ink: "#1f2430"
  ink-soft: "#454d5c"
  mute: "#5b6475"
  ground: "#ffffff"
  stone-panel: "#f4f2ee"
  hairline: "#e3dfd6"
  noise-band: "#ece8df"
  noise-label: "#6b6455"
  field-border: "#cfc9bb"
  slider-track: "#d9d4c8"
  worse-brick: "#b0473b"
  worse-tint: "#f6e3df"
  worse-text: "#9a3a2f"
  better-sage: "#3b7a5c"
  better-tint: "#e0eee6"
  better-text: "#2f6a4e"
  placeholder-amber: "#f3e6c4"
  placeholder-amber-text: "#4a3500"
  placeholder-amber-dot: "#b9770e"
typography:
  headline:
    fontFamily: "Public Sans, system-ui, -apple-system, Segoe UI, sans-serif"
    fontSize: "27px"
    fontWeight: 800
    lineHeight: 1.2
    letterSpacing: "-0.02em"
  title:
    fontFamily: "Public Sans, system-ui, -apple-system, Segoe UI, sans-serif"
    fontSize: "18px"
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
    fontSize: "21px"
    fontWeight: 800
    lineHeight: 1.45
    fontFeature: "tnum"
  slider-value:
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
    fontSize: "14.5px"
    fontWeight: 600
    lineHeight: 1.45
  note:
    fontFamily: "Public Sans, system-ui, -apple-system, Segoe UI, sans-serif"
    fontSize: "13.5px"
    fontWeight: 400
    lineHeight: 1.45
  outcome-name:
    fontFamily: "Public Sans, system-ui, -apple-system, Segoe UI, sans-serif"
    fontSize: "15px"
    fontWeight: 700
    lineHeight: 1.25
  outcome-meta:
    fontFamily: "Public Sans, system-ui, -apple-system, Segoe UI, sans-serif"
    fontSize: "14px"
    fontWeight: 400
    lineHeight: 1.45
rounded:
  sm: "3px"
  track: "4px"
  field: "8px"
  outcome: "8px"
  callout: "12px"
  pill: "999px"
spacing:
  xs: "6px"
  sm: "12px"
  md: "22px"
  lg: "36px"
  bar-gutter: "32px"
  controls-width: "300px"
  readings-width: "380px"
components:
  scenario-tab:
    backgroundColor: "{colors.ground}"
    textColor: "{colors.ink-soft}"
    rounded: "{rounded.pill}"
    padding: "10px 18px"
    typography: "{typography.label}"
  scenario-tab-selected:
    backgroundColor: "{colors.charcoal}"
    textColor: "{colors.ground}"
    rounded: "{rounded.pill}"
    padding: "10px 18px"
  scenario-tab-hover:
    backgroundColor: "{colors.stone-panel}"
  evidence-badge:
    backgroundColor: "{colors.stone-panel}"
    textColor: "{colors.ink-soft}"
    rounded: "{rounded.pill}"
    padding: "6px 13px"
  evidence-badge-placeholder:
    backgroundColor: "{colors.placeholder-amber}"
    textColor: "{colors.placeholder-amber-text}"
    rounded: "{rounded.pill}"
    padding: "6px 13px"
  start-callout:
    backgroundColor: "{colors.warm-tint}"
    textColor: "{colors.ink}"
    rounded: "{rounded.callout}"
    padding: "14px 16px"
  toggle:
    backgroundColor: "{colors.ground}"
    textColor: "{colors.ink}"
    rounded: "{rounded.pill}"
    padding: "8px 18px"
  toggle-pressed:
    backgroundColor: "{colors.charcoal}"
    textColor: "{colors.ground}"
    rounded: "{rounded.pill}"
    padding: "8px 18px"
  select:
    backgroundColor: "{colors.ground}"
    textColor: "{colors.ink}"
    rounded: "{rounded.field}"
    padding: "10px 11px"
  verdict-chip:
    backgroundColor: "{colors.stone-panel}"
    textColor: "{colors.ink-soft}"
    rounded: "{rounded.pill}"
    padding: "3px 12px"
  verdict-chip-worse:
    backgroundColor: "{colors.worse-tint}"
    textColor: "{colors.worse-text}"
  verdict-chip-better:
    backgroundColor: "{colors.better-tint}"
    textColor: "{colors.better-text}"
  controls-panel:
    backgroundColor: "{colors.stone-panel}"
    padding: "26px 24px"
    width: "{spacing.controls-width}"
  readings-column:
    backgroundColor: "{colors.ground}"
    padding: "28px 28px 40px"
    width: "{spacing.readings-width}"
  outcome-item:
    backgroundColor: "{colors.ground}"
    textColor: "{colors.ink}"
    rounded: "{rounded.outcome}"
    padding: "14px 12px"
  outcome-item-selected:
    backgroundColor: "{colors.warm-tint}"
  outcome-track:
    backgroundColor: "{colors.stone-panel}"
    rounded: "{rounded.outcome}"
    height: "14px"
---

# Design System: Democracy Stress Test

## Overview

**Creative North Star: "The Fan-Chart Bulletin"**

The system borrows the manner of central-bank report graphics, then warms it for a lay audience. The range is the headline: one large fan shows how far a chosen outcome could move after a shock, with the best-guess path inside it, and every number on the page serves that picture. A white bar carries the scenarios, a white page holds the chart, a warm stone panel holds the controls, and the data is the only thing allowed to be loud.

Density is moderate and ruled. Warm hairlines, tabular numerals and tonal panels do the structuring work that cards and shadows do elsewhere. Color is a fact, not decoration: soft charcoal is the interface voice (selection, sliders, focus) and a dusty blue-grey is the data's range; the best estimate is plain ink; muted brick and sage green appear only on a worse or better number, bar or chip. Warm grey is the default for everything the data cannot distinguish from zero.

The viewer is a jury on a projector first and an analyst alone second, so sizes run large (15px body, 13.5px notes as the smallest prose, a 27px headline sentence, 14.5 to 18px chart text, 19px slider values, 21px outcome values) and the page reads in 30 seconds: headline and verdict chip, fan, right-hand outcome list, reliability. A first-time viewer is told where to begin ("Start here", a ring on the first slider) and the chart labels itself directly rather than leaning on a key.

**Key Characteristics:**
- One signature graphic, the fan; everything else supports reading it.
- Three columns at desktop: 300px controls, flexible centre, 380px readings.
- Flat: no surface shadows, no icons, no decorative imagery. Depth is tonal (white, stone, warm tint) and ruled.
- Signal color is earned by the data (range excludes zero and clears survey noise), never assigned by category.
- Public Sans throughout, tabular figures, weight 800 for anything that is a number or a heading.

## Colors

A warm, light palette: one soft charcoal for action, one dusty blue-grey for ranges, two muted signal colors held back for findings, and stone neutrals with a slight yellow cast.

### Primary
- **Soft Charcoal** (`charcoal`): selected scenario tab, pressed toggle, slider fill and thumb ring, focus outline, text selection.
- **Deep Charcoal** (`charcoal-deep`): the slider's live value and the "Start here" heading, where the accent as text needs more contrast.
- **Range Slate** (`range-slate`, edge `range-edge`): the fan and dose-response band (about 40% fill, 62% on the selected horizon slice), its 1.75px hairline edges (85%) and range whiskers in the darker `range-edge` slate, the dose chart's dashed setting line, and the legend swatch.
- **Warm Tint** (`warm-tint`): the "Start here" callout and the selected outcome row. `hint-ring` is the halo ring on the first slider's thumb until the viewer touches it.

### Secondary
- **Muted Brick** (`worse-brick`, tint `worse-tint`, chip text `worse-text`): a detectable negative change (value, bar fill, "Worse" verdict word, "Clear fall" chip), the live-data note, and "outside the range" on the France check.
- **Sage Green** (`better-sage`, tint `better-tint`, chip text `better-text`): a detectable positive change (value, bar fill, "Better" verdict word, "Clear rise" chip), "inside the range" on the France check, and the status dot on the real-data badge.

### Neutral
- **Ink** (`ink`): text, the best-estimate path and its markers, the zero line and zero tick, the outcome range line.
- **Ink Soft** (`ink-soft`): secondary text, inactive tab text, unclear outcome names and values.
- **Mute** (`mute`): chart axis text, group heads, captions.
- **White Ground** (`ground`): page, top bar, readings column, form fields.
- **Stone Panel** (`stone-panel`): the controls column, tab and row hover, the outcome bar track, the default chip and badge fill.
- **Warm Hairline** (`hairline`): every divider, the chart grid, the bar's bottom rule, the readings column border.
- **Noise Band** (`noise-band`, label `noise-label`): the grey band marking changes small enough to be survey noise, in the fan and dose chart.
- **Field Border / Slider Track** (`field-border`, `slider-track`): select and toggle outlines, unfilled slider track. `field-border` (#cfc9bb) is also the warm-grey bar fill for outcomes that are not clear.
- **Placeholder Amber** (`placeholder-amber`, text `placeholder-amber-text`, dot `placeholder-amber-dot`): the badge when data is placeholder, so format-only results cannot be mistaken for findings. It is a status colour, distinct from the charcoal accent.

### Named Rules
**The Earned Tone Rule.** Brick and sage mark a change only where the 90% range excludes zero and (for surveys) the change exceeds survey noise. Everything else is ink or grey. A colored number or bar is a claim.

**The Ink Path Rule.** The best estimate is always ink, never a signal color; the range is always the one dusty blue-grey at low opacity with a darker slate hairline edge. The chart never carries a second hue.

**The Charcoal Is Interface Rule.** Charcoal and slate mean "this is what you can act on, or the range you are reading": selection, sliders, focus, the callout, the band. It never marks a result as good or bad.

## Typography

**Display, Body and Label Font:** Public Sans (with system-ui, -apple-system, Segoe UI, sans-serif). Loaded from Google Fonts at 400, 500, 600 and 800.

**Character:** A civic, institutional sans set with tabular numerals everywhere (`font-variant-numeric: tabular-nums` on the body), so columns of changes and ranges align. Weight does the hierarchy: 800 for headings and every figure that is a finding, 600 to 700 for labels, tabs and verdict words, 400 for prose.

### Hierarchy
- **Headline** (800, 27px, 1.2, -0.02em): the one sentence above the fan, 34ch and balanced; its number takes the earned tone. 21px below 760px.
- **Title** (800, 18px): "Bigger or smaller shock", "All outcomes", "How far to trust it", details summary; controls heading 18px.
- **Brand** (800, 18px, -0.01em): product name in the bar, with a 13px regular subline in mute.
- **Reading** (800, 21px, -0.02em): the signed value in each outcome row, no wrap, followed by a 14px/600 "pts" in ink-soft.
- **Slider value** (800, 19px, deep charcoal): the live value beside each slider label.
- **Body** (400, 15px, 1.45): base; the headline's sub-line is 15.5px at up to 72ch.
- **Label** (600, 14.5px): slider, field and tab labels.
- **Outcome name** (700, 15px, 1.25): each outcome in the list.
- **Outcome meta** (400, 14px, ink-soft): the verdict word (700, ink or earned tone), likely range, and today to after, wrapping on a 14px gap.
- **Note** (400, 13.5px): descriptions, captions, legend key, reliability captions; prose measure capped at 72 to 78ch.
- **Chart text** (400, 14.5px mute; direct labels 600, 13.5px ink-soft; selected labels 800, 18px ink), all with a 4 to 5px white halo.

### Named Rules
**The Weight-For-Findings Rule.** Only headings and findings take 800. Supporting text never exceeds 700, and only for names and verdict words.

**The Tabular Rule.** Every number sits in tabular figures so ranges and changes line up down the column.

## Layout

A three-column grid at desktop: 300px controls, a flexible centre (headline and verdict, fan, dose-response beneath), and a 380px readings column that spans both centre rows. The bar is 68px minimum with 32px side padding and 28px between items. Centre padding is 28px top and 36px sides; the fan is drawn on a 760 by 440 canvas and scales to the column. Sections inside the centre are separated by a hairline with 30px above and 18px below. Control groups sit 22px apart, sliders 20px.

The readings column is a grouped list, "Clear changes" first, then "Not clear" (or "No clear change in any outcome"). Each outcome is a 14px-padded block that bleeds 12px past the column edge so its hover and selected fill reach the rules, separated by hairlines.

Responsive: below 1180px the readings column moves under the full width and controls narrow to 270px; below 900px the details body collapses to one column; below 760px everything stacks (title, then controls, dose-response, readings), tabs become a three-column grid with the scenario id above its name, gutters fall to 16px, the "Start here" callout moves into the centre column as a one-line note, and chart text scales up (21px, labels 27px) because the SVG shrinks. Everything flows from `data.js`: scenarios, horizons and sliders are generated, never hard-coded.

Spacing rhythm: 6 / 12 / 22 / 36 px steps, with 14px vertical padding per outcome.

## Elevation & Depth

Flat. Surfaces carry no shadows; depth is tonal and ruled: white for page, bar and readings; warm stone for controls, hover and bar tracks; pale warm tint for the selected row and the callout; warm hairlines between. The slider thumb carries one small soft shadow (`0 1px 5px rgba(31,36,48,.25)`) as a native-control affordance, and the first slider carries a 7px pale slate (`hint-ring`) ring around the thumb as a spread, not an offset, until touched. Neither is a pattern to extend to surfaces.

### Named Rules
**The Hairline Rule.** Separate with a 1px warm hairline, a tonal panel, or whitespace. Never a shadow, never a bordered card.

## Shapes

Soft but not bubbly. Three radii only: pill (999px) for anything you press (scenario tabs, toggles, badge, verdict chips); 12px for the Start here callouts and mobile tabs; 8px for selects, outcome rows and the outcome bar track and fill. The slider track (4px) and legend swatches (3px) are native-control and key details, not surface radii. Chart geometry stays straight: a polygon band with hairline edges, polylines and round markers (5px, 8px on the selected horizon, with a white 2 to 3px ring). Dividers and chart grid are 1px; the zero line is heavier (1.8px) in ink.

## Components

### Scenario tabs
Outlined pills on the white bar. Unselected: soft ink text, 1px hairline border, stone fill on hover. Selected: soft-charcoal fill, white text, matching border. The scenario id is bold before the name. 10px 18px padding, weight 600, tab role with `aria-selected`, 3px charcoal focus ring.

### Evidence badge
A stone pill, right-aligned on the bar, with a small green status dot for real estimates. In placeholder mode it fills pale amber with dark brown text and an amber-brown dot so it cannot be read as a result.

### Start here callout
A pale warm tint block (12px radius) at the top of the controls with a deep-charcoal bold heading and one instruction sentence; on mobile it reappears as a shorter note above the chart. It is paired with a halo ring on the first slider thumb that disappears at the first input.

### Sliders and toggles
An 8px track filled soft charcoal to the current value over warm grey; a 26px white thumb with a 3px charcoal ring. The label sits left and its live value (19px, 800, deep charcoal) right; the observed note sits below in mute. Yes/No toggles are outlined pills; the pressed one fills soft charcoal with white text.

### Selects
White fill, 1px `field-border`, 8px radius, 14.5px text, full width of the controls column.

### The fan (signature)
The 90% range at each horizon as one widening dusty blue-grey band (about 40% fill, 1.75px darker-slate edges at 85%), the survey-noise band as a warm grey rectangle labelled "within survey noise", the zero line in ink labelled "no change" at the right, the best-estimate path in ink (3.2px) with round ink markers, and a "Change in points" axis title. The selected horizon is a darker band slice (62%), a thicker whisker, a larger marker, a bold label and the value, with the band's top and bottom values labelled at the end. Horizons are click targets. It reveals once per scenario or outcome change with a left-to-right clip animation (0.8s, expo-out, off under reduced motion). A three-item key sits under the chart.

### Dose-response chart
Same grammar as the fan, smaller: noise band, slate band with hairline edges, a 3px ink line, a dashed darker-slate vertical at the current setting with an ink marker and a "your setting" label, three axis labels (min, middle, max).

### Outcome list (signature)
Grouped, not tabular. Each item: the name (15px, 700) left and the signed value (21px, 800) with a small "pts" right; below, a diverging bar and a meta line. The bar is a 14px track in the stone panel colour with an ink zero tick at the centre, a 10px fill from zero to the best estimate, and a thin ink range line for the likely range. The fill is brick or sage only for clear changes and warm grey (#cfc9bb) otherwise; unclear names and values go ink-soft. The meta line opens with a bold verdict word (Worse, Better, Too small to tell, No clear change), then the likely range and "today to after". Survey rows are clickable and focusable; hover uses stone, the selected row the warm tint.

### Verdict chips
A pill (14px, 700) before the headline's sub-line: stone for "Too small to tell" and "Not clear", brick on its tint for "Clear fall", sage on its tint for "Clear rise". Each is followed by one plain sentence saying why.

### Reliability strip
A definition list of four 18px/800 figures beside 13.5px captions, hairline-ruled; then the rule text and the France check, with its verdict in sage or brick.

### Details disclosure
"Why and limits" as a ruled `details` with a plus/minus marker and a three-column body of 14px notes.

## Do's and Don'ts

### Do:
- **Do** lead each surface with the fan and the one-sentence headline plus verdict chip; put the numbers beside it, not under a grid of cards.
- **Do** draw ranges as one dusty blue-grey band with a darker slate hairline edge and the best estimate as the single ink line.
- **Do** apply brick or sage (value, bar fill, verdict word) only where the range excludes zero and the change exceeds survey noise; otherwise use ink-soft and warm grey.
- **Do** label the chart directly (band ends, "no change", "within survey noise", axis title) so the key is a backup, not a requirement.
- **Do** keep tabular figures and 800 weight on every finding number, and say the verdict in words as well as colour.
- **Do** separate with warm hairlines (1px) and tonal panels.
- **Do** tell a first-time viewer where to begin and remove the hint once they act.
- **Do** keep chart text at 14.5px or larger and scale it up when the SVG narrows on small screens.
- **Do** show the placeholder state in amber so format-only data is never read as a result.
- **Do** generate scenarios, horizons and sliders from the data file.

### Don't:
- **Don't** use shadows on surfaces, cards, or icons of any kind.
- **Don't** build a grid of equal KPI cards with an accent color.
- **Don't** invent inner bands, extra series hues, or a signal color for the best-estimate line.
- **Don't** color a change that the data cannot distinguish from zero, or use charcoal or slate to mean good or bad.
- **Don't** add radii beyond pill, 12px and 8px.
- **Don't** introduce a second typeface or a display face.
