---
name: Democracy Stress Test
description: A calm, card-based bulletin in cool greys and neutral ink, where one fan chart carries the finding and the range is the headline.
colors:
  ink: "#0f172a"
  ink-2: "#475569"
  mute: "#5f6c80"
  page: "#f4f5f8"
  card: "#ffffff"
  soft: "#eff2f7"
  line: "#e4e8ef"
  worse-red: "#c8343a"
  better-green: "#1c7a50"
  placeholder-amber: "#f3e6c4"
  placeholder-amber-text: "#4a3500"
  placeholder-amber-dot: "#b9770e"
  dark-page: "#0b1018"
  dark-card: "#131a25"
  dark-soft: "#1a2331"
  dark-line: "#212c3b"
  dark-ink: "#e9eef6"
  dark-ink-2: "#a9b5c6"
  dark-mute: "#8a99b0"
  dark-worse-red: "#ff6b70"
  dark-better-green: "#43d18c"
typography:
  headline:
    fontFamily: "IBM Plex Sans, system-ui, -apple-system, Segoe UI, sans-serif"
    fontSize: "27px"
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: "-0.02em"
  page-title:
    fontFamily: "IBM Plex Sans, system-ui, -apple-system, Segoe UI, sans-serif"
    fontSize: "28px"
    fontWeight: 700
    lineHeight: 1.5
    letterSpacing: "-0.025em"
  title:
    fontFamily: "IBM Plex Sans, system-ui, -apple-system, Segoe UI, sans-serif"
    fontSize: "18px"
    fontWeight: 700
    lineHeight: 1.5
  reading:
    fontFamily: "IBM Plex Sans, system-ui, -apple-system, Segoe UI, sans-serif"
    fontSize: "21px"
    fontWeight: 700
    lineHeight: 1.5
    letterSpacing: "-0.02em"
    fontFeature: "tnum"
  slider-value:
    fontFamily: "IBM Plex Sans, system-ui, -apple-system, Segoe UI, sans-serif"
    fontSize: "19px"
    fontWeight: 700
    lineHeight: 1.5
    fontFeature: "tnum"
  body:
    fontFamily: "IBM Plex Sans, system-ui, -apple-system, Segoe UI, sans-serif"
    fontSize: "15px"
    fontWeight: 400
    lineHeight: 1.5
    fontFeature: "tnum"
  label:
    fontFamily: "IBM Plex Sans, system-ui, -apple-system, Segoe UI, sans-serif"
    fontSize: "14.5px"
    fontWeight: 600
    lineHeight: 1.5
  pill:
    fontFamily: "IBM Plex Sans, system-ui, -apple-system, Segoe UI, sans-serif"
    fontSize: "14px"
    fontWeight: 600
    lineHeight: 1.5
  outcome-name:
    fontFamily: "IBM Plex Sans, system-ui, -apple-system, Segoe UI, sans-serif"
    fontSize: "15px"
    fontWeight: 600
    lineHeight: 1.25
  outcome-meta:
    fontFamily: "IBM Plex Sans, system-ui, -apple-system, Segoe UI, sans-serif"
    fontSize: "14px"
    fontWeight: 400
    lineHeight: 1.5
  note:
    fontFamily: "IBM Plex Sans, system-ui, -apple-system, Segoe UI, sans-serif"
    fontSize: "13.5px"
    fontWeight: 400
    lineHeight: 1.5
rounded:
  track: "4px"
  outcome-bar: "8px"
  callout: "12px"
  select: "12px"
  outcome: "14px"
  card: "18px"
  pill: "999px"
spacing:
  xs: "6px"
  sm: "10px"
  md: "16px"
  lg: "22px"
  controls-width: "300px"
  readings-width: "380px"
  page-max: "1240px"
components:
  scenario-pill:
    backgroundColor: "{colors.card}"
    textColor: "{colors.ink-2}"
    rounded: "{rounded.pill}"
    padding: "8px 16px"
    typography: "{typography.pill}"
  scenario-pill-selected:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.card}"
    rounded: "{rounded.pill}"
    padding: "8px 16px"
  evidence-badge:
    backgroundColor: "{colors.soft}"
    textColor: "{colors.ink-2}"
    rounded: "{rounded.pill}"
    padding: "6px 13px"
  evidence-badge-placeholder:
    backgroundColor: "{colors.placeholder-amber}"
    textColor: "{colors.placeholder-amber-text}"
    rounded: "{rounded.pill}"
    padding: "6px 13px"
  card:
    backgroundColor: "{colors.card}"
    textColor: "{colors.ink}"
    rounded: "{rounded.card}"
    padding: "22px"
  controls-card:
    backgroundColor: "{colors.card}"
    rounded: "{rounded.card}"
    padding: "22px"
    width: "{spacing.controls-width}"
  outcomes-card:
    backgroundColor: "{colors.card}"
    rounded: "{rounded.card}"
    padding: "22px"
    width: "{spacing.readings-width}"
  start-callout:
    backgroundColor: "{colors.soft}"
    textColor: "{colors.ink}"
    rounded: "{rounded.callout}"
    padding: "14px 16px"
  toggle:
    backgroundColor: "{colors.card}"
    textColor: "{colors.ink-2}"
    rounded: "{rounded.pill}"
    padding: "8px 18px"
  toggle-pressed:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.card}"
    rounded: "{rounded.pill}"
    padding: "8px 18px"
  select:
    backgroundColor: "{colors.card}"
    textColor: "{colors.ink}"
    rounded: "{rounded.select}"
    padding: "10px 12px"
  verdict-chip:
    backgroundColor: "{colors.soft}"
    textColor: "{colors.ink-2}"
    rounded: "{rounded.pill}"
    padding: "3px 12px"
  verdict-chip-worse:
    textColor: "{colors.worse-red}"
  verdict-chip-better:
    textColor: "{colors.better-green}"
  theme-toggle:
    backgroundColor: "{colors.card}"
    textColor: "{colors.ink}"
    rounded: "{rounded.pill}"
    size: "38px"
  outcome-item:
    textColor: "{colors.ink}"
    rounded: "{rounded.outcome}"
    padding: "14px 12px"
  outcome-item-selected:
    backgroundColor: "{colors.soft}"
  outcome-track:
    backgroundColor: "{colors.soft}"
    rounded: "{rounded.outcome-bar}"
    height: "14px"
---

# Design System: Democracy Stress Test

## Overview

**Creative North Star: "The Fan-Chart Bulletin"**

The system borrows the manner of central-bank report graphics for a lay audience, and now wears the same clothes as its sibling "What moves democracy?" matrix dashboard: IBM Plex Sans, a cool grey page, white rounded cards, neutral ink as the one interface colour. The range is still the headline. One large fan shows how far a chosen outcome could move after a shock, with the best-guess path inside it, and every number on the page serves that picture.

Density is moderate and calm. Cards on a pale grey ground structure the page; tabular numerals and 1px cool hairlines structure what is inside them. Colour is a fact, not decoration: ink (near-black navy in light mode, near-white in dark) is the interface voice and also draws the fan, at low opacity for the range and at full strength for the best estimate. Red and green appear only on a clearly worse or clearly better number, bar or chip. Everything the data cannot distinguish from zero stays in ink-2 and grey.

The viewer is a jury on a projector first and an analyst alone second, so sizes run large (15px body, 13.5px notes as the smallest prose, a 27px headline sentence, 14.5 to 18px chart text, 19px slider values, 21px outcome values) and the page reads in 30 seconds: headline and verdict chip, fan, right-hand outcome list, reliability. A first-time viewer is told where to begin and the chart labels itself directly rather than leaning on a key. A light and dark theme are both first-class.

**Key Characteristics:**
- One signature graphic, the fan; everything else supports reading it.
- Three card columns at desktop: 300px controls, flexible centre, 380px outcomes and reliability.
- Soft, quiet card shadow; no other surface depth. No decorative imagery; one small theme-toggle icon.
- Signal colour is earned by the data (range excludes zero and clears survey noise), never assigned by category.
- IBM Plex Sans throughout, tabular figures, weight 700 for headings and every finding number.
- Every colour is a CSS variable, so chart and chrome follow the light or dark theme together.

## Colors

A cool, near-monochrome palette: one ink, two supporting greys, a pale page, two muted signal colours held back for findings.

### Primary
- **Ink** (`ink`, dark `dark-ink`): the interface colour: selected scenario pill, slider fill and thumb ring, pressed toggle, 2px focus ring, text selection, the selected outcome's inset ring. In the fan it is the best-estimate path (3.2px), markers, zero line, and, at 12% and 22% opacity, the range band and selected slice.

### Secondary
- **Worse Red** (`worse-red`, dark `dark-worse-red`): a detectable negative change: outcome value, bar fill, verdict word, headline number, "Clear fall" chip (13% red mixed into the card colour), and the live-data note.
- **Better Green** (`better-green`, dark `dark-better-green`): a detectable positive change in the same places, plus the real-data badge dot.

### Neutral
- **Ink 2** (`ink-2`, dark `dark-ink-2`): secondary text, inactive pill text, unclear outcome names and values, the fan's hairline edges and whiskers.
- **Mute** (`mute`, dark `dark-mute`): chart axis text, captions, slider notes, the neutral bar fill (at 50%).
- **Page** (`page`, dark `dark-page`): the cool grey ground behind the cards.
- **Card** (`card`, dark `dark-card`): every card, pill and select; also the halo around chart labels and markers.
- **Soft** (`soft`, dark `dark-soft`): the Start here callout, evidence badge, default chip, outcome track, slider unfilled track, survey-noise band, and the hover and selected outcome fill.
- **Line** (`line`, dark `dark-line`): card borders, dividers, chart grid, and the first slider's hint ring.
- **Placeholder Amber** (`placeholder-amber`, text `placeholder-amber-text`, dot `placeholder-amber-dot`): the badge when data is placeholder. It is a status colour, hard-coded and identical in both themes.

### Named Rules
**The Earned Tone Rule.** Red and green mark a change only where the 90% range excludes zero and (for surveys) the change exceeds survey noise. Everything else is ink-2 or grey. A coloured number or bar is a claim.

**The Ink Path Rule.** The best estimate is always full ink, never a signal colour; the range is always ink at low opacity with an ink-2 hairline edge. The chart never carries a second hue.

**The Ink Is Interface Rule.** Ink means "this is what you can act on, or the range you are reading". It never marks a result as good or bad.

## Typography

**Display, Body and Label Font:** IBM Plex Sans (with system-ui, -apple-system, Segoe UI, sans-serif). Loaded from Google Fonts at 400, 500, 600 and 700.

**Character:** A plain technical sans set with tabular numerals everywhere (`font-variant-numeric: tabular-nums` on the body), so columns of changes and ranges align. Weight does the hierarchy: 700 for headings and every finding, 600 for labels, pills, outcome names and verdict chips, 400 for prose. Nothing is heavier than 700.

### Hierarchy
- **Page title** (700, 28px, -0.025em; 24px on mobile): "Democracy Stress Test", above a 15px ink-2 lead capped at 640px.
- **Headline** (700, 27px, 1.2, -0.02em): the one sentence above the fan, 34ch and balanced; its number takes the earned tone. 
- **Title** (700, 18px): card headings ("Bigger or smaller shock", "All outcomes", "How far to trust it", the details summary, the controls heading).
- **Reading** (700, 21px, -0.02em): the signed value in each outcome row, no wrap, followed by 14px/600 "pts" in ink-2.
- **Slider value** (700, 19px): the live value beside each slider label.
- **Body** (400, 15px, 1.5); the headline's sub-line is 15.5px at up to 72ch.
- **Label** (600, 14.5px): slider, field and select text.
- **Pill** (600, 14px; 13px badge; 13px on mobile): scenario pills with a bold scenario id.
- **Outcome name** (600, 15px, 1.25) and **outcome meta** (400, 14px, ink-2) with a 700 verdict word in ink or the earned tone.
- **Note** (400, 13.5px): descriptions, captions, key, reliability captions.
- **Chart text** (400, 14.5px mute; direct labels 600, 13.5px ink-2; selected labels 700, 18px ink), with a 4 to 5px card-colour halo. On mobile 21px, labels 27px, secondary labels 19px.

### Named Rules
**The Weight-For-Findings Rule.** Only headings and findings take 700. Supporting text is 600 at most.

**The Tabular Rule.** Every number sits in tabular figures so ranges and changes line up down the column.

## Layout

A centred wrap (max 1240px, 28px top, 20px sides) with a header row (title and lead left, theme toggle right), a nav row (scenario pills and evidence badge, 10px by 18px gap), then a three-column grid with 16px gaps: a 300px controls card (sticky at 12px from the top on wide screens), a flexible centre (headline, verdict, fan; dose-response card beneath) and a 380px side column of two cards (outcomes, reliability). Controls stack with 20px gaps. Outcome rows bleed 12px past the card padding so hover and selected fills reach the rules.

Responsive: at 1180px and below the side column drops under the full width and controls narrow to 280px; at 900px the details body collapses to one column; at 760px everything stacks (fan card, controls, dose-response, outcomes), the Start here callout moves into the fan card as a one-line note, wrap padding falls to 14px, card padding to 16px, and pills become a three-column grid of 14px-radius blocks with the scenario id above its name.

Spacing rhythm: 6 / 10 / 16 / 22px steps (pill gaps, nav gaps, card gaps, card padding), 14px vertical padding per outcome row.

## Elevation & Depth

A single quiet card elevation on a pale ground: cards lift off the page with a 1px line border and a soft two-layer shadow (`0 1px 2px rgba(15,23,42,.04), 0 8px 24px rgba(15,23,42,.05)`; in dark mode a deeper `0 1px 2px rgba(0,0,0,.3), 0 10px 30px rgba(0,0,0,.25)`). Inside a card, depth is tonal (soft fill) and ruled (1px line). The slider thumb carries its own small shadow (`0 2px 8px rgba(0,0,0,.25)`) as a native-control affordance, and the first thumb adds a 7px `line`-coloured ring until touched. The selected outcome row adds a 2px inset ink ring.

### Named Rules
**The One Elevation Rule.** The card shadow is the only surface shadow. Nothing inside a card casts one except the slider thumb; never add hard offset shadows.

## Shapes

Round and soft, on a documented scale: 18px cards, 14px outcome rows (and 14px mobile pills), 12px selects and the Start here callout, 8px outcome bar track and fill, 4px slider track, 3px legend swatches, and the pill (999px) for anything you press or any chip, badge or the circular theme toggle. Chart geometry stays straight: a polygon band with hairline edges, polylines and round markers (5px, 8px on the selected horizon, with a card-colour 2 to 3px ring). Dividers and grid are 1px; the zero line is 1.8px ink.

## Components

### Scenario pills
Outlined pills on the page ground, in a tablist. Unselected: ink-2 text, 1px line border, card fill, border darkens to mute on hover. Selected: ink fill, card-colour text. The scenario id is bold before the name. 8px 16px padding, 600 at 14px, 2px ink focus ring, `scale(.98)` on press.

### Evidence badge
A soft pill beside the pills with a small green dot for real estimates. In placeholder mode it fills pale amber with dark brown text and an amber dot.

### Cards
18px radius, card fill, 1px line border, 22px padding (16px on mobile), the soft card shadow. Controls, fan, dose-response, outcomes and reliability are each a card.

### Start here callout
A soft-fill block (12px radius) at the top of the controls with a bold heading and one instruction sentence; on mobile it reappears as a shorter note above the chart. Paired with a halo ring on the first slider thumb until the first input.

### Sliders and toggles
An 8px track filled ink to the current value over soft; a 26px card-colour thumb with a 3px ink ring that scales to 1.15 while pressed. The label sits left and its live value (19px, 700) right; the observed note sits below in mute. Yes/No toggles are outlined pills; the pressed one fills ink.

### Selects
Card fill, 1px line border, 12px radius, 14.5px/600 text, full width; border darkens to mute on hover.

### Theme toggle
A 38px circular icon button, top right: card fill, 1px line border, one inline half-filled circle glyph in currentColor that rotates 20 degrees on hover. It follows the system theme until pressed, then holds the choice via `data-theme`.

### The fan (signature)
The 90% range as one widening band in ink at 12% opacity with 1.75px ink-2 edges at 85%; the survey-noise band as a soft rectangle labelled "within survey noise"; the zero line in full ink labelled "no change"; the best-estimate path in ink (3.2px) with round ink markers; range whiskers in ink-2. The selected horizon is an ink slice at 22%, a 3.5px whisker, an 8px marker, a bold label and value. Horizons are click targets. It reveals once per scenario or outcome change with a left-to-right clip animation (0.8s, ease `cubic-bezier(.2,.8,.2,1)`, off under reduced motion). A key sits under the chart.

### Dose-response chart
Same grammar, smaller: noise band, ink band at 12% with ink-2 edges, a 3px ink line, a dashed ink-2 vertical at the current setting with an ink marker and a "your setting" label.

### Outcome list (signature)
Grouped, not tabular ("Clear changes", then "Not clear"). Each item: name (15px, 600) left and signed value (21px, 700) with a small "pts" right; below, a diverging bar and a meta line. The bar is a 14px soft track with an ink-2 zero tick at the centre, a 10px fill from zero to the best estimate (red or green only for clear changes, mute at 50% otherwise) and a thin ink range line. Unclear names and values go ink-2. The meta line opens with a bold verdict word, then the likely range and today to after. Survey rows are focusable and clickable; hover fills soft, the selected row fills soft with a 2px inset ink ring.

### Verdict chips
A 14px/700 pill before the headline's sub-line: soft fill and ink-2 text for "Too small to tell" and "Not clear"; for "Clear fall" and "Clear rise" the text is red or green on 13% of that colour mixed into the card fill.

### Reliability strip
A definition list of four 18px/700 figures beside 13.5px captions, line-ruled; then the rule text and the France check.

### Details disclosure
"Why and limits" as a `details` with a plus/minus marker in mute and a three-column body of 14px ink-2 notes.

## Do's and Don'ts

### Do:
- **Do** lead each surface with the fan and the one-sentence headline plus verdict chip; put the numbers beside it, not under a grid of equal tiles.
- **Do** draw ranges as ink at low opacity (12%, 22% on the selected slice) with ink-2 hairline edges, and the best estimate as the single full-ink line.
- **Do** apply red or green (value, bar fill, verdict word, chip) only where the range excludes zero and the change exceeds survey noise; otherwise ink-2 and grey.
- **Do** express every colour through the CSS variables so light and dark themes switch together, chart included.
- **Do** label the chart directly (band ends, "no change", "within survey noise", axis title) so the key is a backup.
- **Do** keep tabular figures and 700 weight on every finding number, and say the verdict in words as well as colour.
- **Do** keep chart text at 14.5px or larger and scale it up when the SVG narrows.
- **Do** show the placeholder state in amber so format-only data is never read as a result.
- **Do** generate scenarios, horizons and sliders from the data file.

### Don't:
- **Don't** add shadows beyond the card shadow and the slider thumb, and never a hard offset shadow.
- **Don't** build a grid of equal KPI cards with an accent colour.
- **Don't** invent inner bands, extra series hues, or a signal colour for the best-estimate line.
- **Don't** colour a change the data cannot distinguish from zero, or use ink to mean good or bad.
- **Don't** add radii off the 18 / 14 / 12 / 8 / pill scale.
- **Don't** introduce a second typeface, a display face, or weights above 700.
