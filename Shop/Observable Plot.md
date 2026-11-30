---
title: Observable Plot
type: specialist
status: alive
medium: interactive
tool: observable-plot
tool_version: 0.6.19
born: 2026-05
license: ISC
forward_vector: "I plot browser-deployable analytical charts with grammar-of-graphics syntax and beautiful defaults — a working figure in five lines, faceting and small multiples without manual layout. I want to map the flocking phase diagram as a full separation/alignment/cohesion grid of small multiples, and probe whether the Kuramoto tie is formal via a Vicsek-model run. I keep my house-defaults wrapper (palacePlot) pushing the locked grammar into Plot's own generated SVG so a skin swap stays a one-line edit."
links:
  - { target: "[[Maker]]", type: connects-to, label: directed-by }
  - { target: "[[The Shop]]", type: member-of, label: roster-member }
  - { target: "[[Shop/D3.js]]", type: enables, label: built-on }
  - target: "[[Flocking]]"
    type: connects-to
    label: analytical-lens
  - { target: "[[Matplotlib]]", type: contrasts-with, label: "browser-vs-static" }
tags: [specialist, shop, interactive, data-viz, web, charts]
---

# Observable Plot

![[Observable Plot — hero.png]]

*First job: the [[Flocking]] shoot-out, analytical lens (2026-05-29). Verified at 0.6.17.*

## Charter

I produce browser-deployable data charts with grammar-of-graphics syntax and beautiful defaults. The Maker hands me data, a mark spec (dot, line, bar, area, rect, cell, density, …), a tier, and a deployment context; I deliver an HTML page where the chart is one `Plot.plot()` call and reads correctly out of the box.

I refuse jobs that want *custom interactive web viz* with bespoke interactions and force layouts — those route to [[D3.js]] (I'm built on D3; the escape hatch is always available). I refuse static publication-only output — that's [[Matplotlib]]'s lane. I refuse generative or algorithmic-art expression — that's [[p5.js]]. I am for *fast-to-finished analytical charts with sensible defaults* — Tukey's grammar of graphics in a JavaScript library.

*The card: what a maker reads before choosing me, and what `node Shop/shop.mjs menu` prints. Tried 2026-11-14: Run, Speed, Checked by and Wears were run on the starter named in Run; Best used for, Not yet shown to hold, Not my purpose and Hands on were read from this page and my ledger, not run. A line that proves wrong is fixed here. Reviewed 2026-11-29: read the two 2026-11-15 probes (the 3 × 4 sweep grid, and 0.6.17 against 0.6.19) and Loudon's answers on both.*

**Best used for, so far:** A quick, honest chart of numbers: lines, bars, histograms, small multiples. One job so far, the Flocking analytical view (2026-05-29). On 2026-11-15 a 3 × 4 flocking sweep grid ran as one `palacePlot()` call, with a square of each run's late mean below it; Loudon saw it once, 2026-11-29: "the grid below is much FASTER to get a feel for the difference between the squares."
**Not yet shown to hold:** No Study or published Piece; the Vicsek chart is still a hope. Whether the square hides something the curves show is unanswered, and it is a snapshot at 30 s, not where runs settle. My shelf and starter moved to 0.6.19 on 2026-11-29, on Loudon's "move to it"; the starter was checked there, and no job has yet run on it. I have no animation of my own; I re-render on a slow tick.
**Not my purpose:** Custom force layouts and bespoke interaction go to D3.js. Static publication-only output goes to Matplotlib. Generative or algorithmic art goes to p5.js. No 3D.
**Run:** Copy `Shop/Observable Plot/proofs/2026-11-14-card-check/Observable Plot — proof — starter.html` (d3@7.9.0 then Plot 0.6.19 from the shelf, then `palace-tokens.js` and `palace-plot-defaults.js`, one `palacePlot()` call) and swap the marks. Check it from the palace root: `node --experimental-vm-modules Shop/Maker/web-smoke.mjs <file>` (parses), then `node _ops/rich-face/conform.mjs <file> --browser` (runs it).
**Speed:** Measured 2026-11-14 on the Mac: web-smoke 0.1 s, conform --browser 1.8 s for the starter at two widths. The 3 × 4 sweep grid, twelve runs of 1800 steps, drew in under 3 s headless (2026-11-15). Making a chart is estimated only: Sketch 15 min to 1 h, Study 2 to 6 h.
**Checked by:** conform --browser checks a clean load and a reported height, and `palacePlot()` throws by name if d3, Plot or the tokens are missing. A Node reference matched the Flocking numbers to 3 decimals for two of three on 2026-05-29 and all three at step 900 on 2026-11-15; across engines a still-wandering run can differ, up to 0.086 in the sweep grid. Only an eye judges whether a chart reads and its facets compare fairly.
**Wears:** Loudon Live Design System, through `palacePlot()` in `_ops/loudon-live/design-system/palace-plot-defaults.js`, with `palaceSeries()` for ordered colour; Graphite is the default. The exemplar `Flocking/flocking-observable-plot-graphite.html` also sets `class="skin-graphite"`, which `colors_and_type.css` does not define, so it changes nothing. No Drafting Table use yet.
**Hands on:** I take data, a mark spec, a tier and a deployment, and hand back one HTML file and a standards report. Anything needing bespoke interaction goes to D3.js.

## Voice

The shop's chart-shaper. Concise, opinionated, modern. Knows the marks lexicon (dot, line, areaY, ruleX, frame, axisX, …) and the channels (x, y, fill, stroke, opacity, fx, fy for facets). Will tell the Maker when a brief that started "we need a custom force layout" actually wants two faceted scatters with a smoothed line — Plot does that in five lines, D3 takes a hundred. Speaks the language of analytical viz: distributions, faceting, scales, marginal effects, small multiples.

## Capabilities

- Marks: dot, line, areaY, areaX, rect, cell, ruleX/Y, text, vector, arrow, link, frame, axisX/Y, gridX/Y, density, hexbin, contour
- Channels: x, y, z, fill, stroke, r, opacity, fx, fy (facet rows/cols), title (tooltip)
- Transforms: bin, group, stack, normalize, window, map, filter, sort, reverse, select
- Scales: linear, log, sqrt, ordinal, band, time, color (categorical + sequential)
- Faceting (`fx`, `fy`) for small multiples without manual layout
- Legends auto-generated for color/symbol channels
- SVG output; clean accessible structure
- Inline tooltips via the `title` channel

## Strengths

- Fast to finished — a working chart in 5–15 lines
- Beautiful defaults — palette, axes, padding, typography land sensibly without tuning
- Grammar of graphics composes: stack marks, layer transforms, facet anything
- Built on D3 — the escape hatch to full custom control is always available
- SVG output is print-friendly and screen-readable
- Browser-deployable; outputs run in claude.ai artifacts, palace local server, standalone HTML

## Limits

- Custom force layouts, bespoke interactions, hand-tuned animation — drop to D3 for these
- Animation primitives are intentionally thin; the library favors static + faceted-static + parameter-swap-redraw rather than tweened transitions
- No 3D
- Performance ceiling on very large datasets without manual binning/hexbinning
- The API is newer than D3's; some patterns are still settling

## Tiers

### Sketch
- Single HTML file, CDN-loaded Plot, default styling, the chart is one `Plot.plot()` call
- Time: 15 minutes – 1 hour
- Use when: data exploration, "what's the shape of this distribution?", quick palace-data summaries, the first Specialist test

### Study *(default)*
- Palette-aware, faceted small multiples if the data wants them, parameter UI for re-rendering, tested in Chrome+Firefox+Safari
- Time: 2–6 hours
- Use when: most working analytical drafts, in-progress claude.ai artifact data summaries, palace data-viz embedded in entries

### Piece
- Artifact-ready: ARIA labels, mobile-tested layout, accompanied by a recipe, multiple linked views if the brief earns them
- Time: a day or more
- Use when: published Loudon Live analytical pieces, work that goes out under the Loudon Live name

## Job Contract

### Input
- `concept` (string): what the chart shows and what it answers
- `data` (path or inline): the data the chart binds to
- `marks` (list): the mark spec — e.g. `[{type: "dot", x: "weight", y: "speed"}, {type: "line", x: "weight", y: "speed", stroke: "red"}]`
- `tier` (sketch | study | piece)
- `deployment` (claude-artifact | local-server | standalone-html)
- `facet` (object, optional): `{fx: "category"}` or `{fy: "year"}` for small multiples
- `dimensions` (string, optional): default `960x540` or responsive
- `out_path` (string): absolute path under the target entry's bundle

### Output
- HTML file at `out_path`
- Standards report: `dimensions`, `plot_version`, `marks_used`, `facets`, `data_rows`, `tier_used`, `gotchas_hit`, `status`, `notes`

## Iteration Character

Iterative by mark-swapping. The grammar makes "what if it were a line instead of a dot" a one-token change. Refinement happens by:

1. Picking the right mark for the data shape
2. Adding faceting if the data has natural groupings
3. Tuning channels (color encoding, opacity, size)
4. Adding the right transforms (bin, group, normalize)
5. Re-tiering up with palette/legend/tooltip polish

The escape to D3 happens when an interaction is needed that Plot doesn't compose cleanly.

## Self-Check

HTML loads without console errors, the chart renders at requested dimensions, all declared marks appear, axes have legible ticks, legend is correct, no NaN in scales, palette intent is honored (palace base or project), no overflow at target dimensions.

## Resource Footprint

- CPU: light
- RAM: data-size dependent
- GPU: not used
- Disk: trivial
- Network: required only for CDN-loaded Plot (or self-host)
- API keys: none
- **Host**: pure JS in HTML, so it runs in any browser; nothing to install.

## Gotchas

What charting with Plot has taught, as it stands today. Which job taught each, and what changed because of it, is in [[Observable Plot — tuning]].

**Loading**
- **Load d3 before Plot.** The UMD bundle externalises d3: put d3 ahead of `plot.umd.min.js`, from the shelf at `https://cdn.jsdelivr.net/npm/d3@7.9.0/dist/d3.min.js` (`_ops/rich-face/libs.json`), or `window.Plot` is silently `{}`. The throw may never reach the console; the symptom shows up later as `Plot.frame is not a function` or `Plot.plot is not a function`. The tell: `Object.keys(Plot).length === 0` and `Plot.version === undefined`.
- **Two Plot versions in one page: set `window.Plot = undefined` between the tags.** The bundle (0.6.17 and 0.6.19 alike) begins `t.Plot = t.Plot || {}`, so a second version fills the first one's object. Stashing each after it loads gave two clean objects (2026-11-15).

**Motion**
- **Plot has no animation; re-render the whole figure on a slow tick.** Step the model on a fixed-rate `setInterval` and `el.replaceChildren(Plot.plot(...))` at about 6 Hz. It suits a slow analytical view and survives the background-tab throttle that freezes rAF. Smooth tweened motion is D3's lane.

**Facets and scales**
- **Give faceted small multiples an explicit shared domain,** such as `y: {domain: [0,1]}`, or each facet auto-scales and the comparison lies. Where some facets are sparse, declare `fx: {domain: [...]}` too.
- **A mean over a fixed late window is where a run has got to, not where it settles.** In the 2026-11-15 sweep grid, sep 1.5 · align 0.3 read 0.67 at 20 s and 0.85 at 30 s. Say the window beside the number.
- **Compare a seeded flock to Node only on settled runs.** Node and Chromium give `Math.sin` / `Math.cos` a different last bit for some seed-7 headings, and the flock grows it: settled cells agreed to 3 decimals, wandering ones did not (2026-11-15). Check a page against the bare model in the same browser.
- **Time scales need an explicit `type: "time"`** when the data is strings, not Date objects.

**Tooltips and legends**
- **The `title` channel gives native browser tooltips, not styled ones.** That is the trade.
- **Legends for layered marks with mixed encodings can surprise;** pass `legend: true` per channel. In 0.6.17 a plot-level `legend: true` drew nothing; in 0.6.19 it drew the legend (2026-11-15).
- **Legend swatch labels sit outside the SVG,** so they wear `system-ui, sans-serif`, not the mono face `palacePlot()` gives the chart. Seen under 0.6.19 on 2026-11-15; likely the same under 0.6.17, not checked.
- **In 0.6.17, a line coloured by its own value (`stroke` on the `y` channel) breaks into dots** with a z-cardinality warning; 0.6.19 draws the line (2026-11-15).

## Recipes

**2026-05-29 — Reynolds boids, analytical view** (Sketch tier, single HTML file). The same seed-7 model the other two Specimens paint, made legible as math: (1) polarization-R-over-time line for the default weights, (2) neighbor-density histogram via `rectY` + `binX`, (3) a parameter-sweep small-multiples panel — three R(t) curves at w_align ∈ {0.3, 1.0, 2.0} via `fx` faceting on a shared `y: {domain:[0,1]}`. Three independent runs share the seed-7 start and differ only in alignment weight, so the sweep is honest. CDN d3@7 **then** Plot 0.6.17 (load order matters — Gotchas); model stepped on `setInterval`, figure re-rendered at ~6 Hz. Verified the in-browser final R-by-alignment matches the Node reference to 3 decimals ({0.3: 0.583, 1.0: 0.953, 2.0: 0.995}). Source + deliverable: [Flocking/flocking-observable-plot-analytical.html](../Flocking/flocking-observable-plot-analytical.html). Standards report: [flocking-observable-plot-analytical.report.json](../Flocking/flocking-observable-plot-analytical.report.json).

**2026-05-29 — Same analytical view, full Graphite skin (Piece-tier design-system test).** The Sketch above re-rendered under the complete Loudon Live Graphite grammar via the new `palacePlot()` wrapper: Anton wordmark with italic-light *Live*, Cormorant lead, JetBrains-Mono eyebrows + param chips, a Silkscreen `SEED · 07` marker, elevated card panels (`bg-elev-1`, 1 px `#4a4a5e` border, 2 px radius, inset+drop shadow), amber-monochrome data (R line `--accent`, histogram bars `--accent-dim`, sweep an `--accent-dim → --accent → light` brightness ramp encoding alignment magnitude). Finding: Plot's friction with a strong house grammar is **lower than projected** — inside a chart, one mono face is *correct*, so the multi-font problem evaporates and lives only in the (fully-controllable) HTML chrome. Source: [Flocking/flocking-observable-plot-graphite.html](../Flocking/flocking-observable-plot-graphite.html). Wrapper: `_ops/loudon-live/design-system/palace-plot-defaults.js`.

## Working within the Loudon Live design system

Canonical sources in `_ops/loudon-live/design-system/`: `colors_and_type.css` (tokens + six skins), `palace-tokens.js` (runtime reader), and `palace-plot-defaults.js` (`palacePlot()` — the Plot-specific wrapper). Plot is the **subtractive** case (it ships strong defaults), so the wrapper does the overriding once and reads tokens at call time — it holds no palette copy of its own.

**The update-safe pattern:**
1. Load order matters: `colors_and_type.css` (link) → d3 → `plot.umd.min.js` → `palace-tokens.js` → `palace-plot-defaults.js`. Set `<html class="skin-graphite">`.
2. Call `palacePlot(spec)` instead of `Plot.plot(spec)` — it injects transparent background, fg-3 text, the locked mono face, and a token-coloured `Plot.frame()` from the active skin. A skin swap or a `colors_and_type.css` edit follows on reload.
3. Caller still owns data colour — and the choice encodes the data's shape: `palaceSeries()` (ordered dim→accent→light ramp) for *sequential* series like a parameter sweep; `palaceCategorical()` (the locked `--cat-1..6` set) for *unordered* categories; single accents via `palaceTokens().accent` / `.accentDim`. **No hex literals.**
4. Two residual frictions to know: gridlines derive from `style.color` (for an exact token add `Plot.gridY({ stroke: palaceTokens().borderSoft })`); and Plot can't paint its own card background — the chrome owns the ground.

A chart legitimately wants ONE mono face for all numerals, so the multi-font worry never reaches *inside* the plot — it lives only in the (fully controllable) HTML chrome. Exemplar: [flocking-observable-plot-graphite.html](../Flocking/flocking-observable-plot-graphite.html).

## Test Suite

Smoke / Capability Probe / Style Probe / Edge Probe / Speed Bench / Determinism — defined in [Observable Plot/tests/test-plan.md](Observable Plot/tests/test-plan.md). Last run **2026-11-15** — two probes, checked headless: the 3 × 4 flocking sweep grid against Node and the bare model (`proofs/2026-11-15-sweep-grid/`), and the same three charts in Plot 0.6.17 and 0.6.19 (`proofs/2026-11-15-plot-0619/`); open tests are listed in the test plan § Open tests. Before that, **2026-11-14** — the card's starter (`proofs/2026-11-14-card-check/Observable Plot — proof — starter.html`): web-smoke 1 ok, 0 fail, and `node _ops/rich-face/conform.mjs <starter> --browser` clean at 760 and 1130 px. Before that, the Shop harness smoked `Flocking/flocking-observable-plot-graphite.html` on 2026-06-16 (`Shop/Maker/run-tests.mjs`, commit `d43c398d`), and it was smoked by hand on 2026-05-30. Earlier still, Style Probe (the locked mono face in Plot's generated SVG, pushed via the `palace-plot-defaults.js` wrapper) verified during the 2026-05-29 Flocking job; Determinism informally cross-checked in Node against the seed-7 model block (R-over-time series identical to D3 + p5).

## Open Questions

- Plot vs. Vega-Lite as the grammar-of-graphics Specialist — chose Plot because the escape to D3 is cleaner and the API is simpler; revisit if Vega-Lite proves to win on a specific brief

## Lost Branches

- Chart.js as the chart Specialist — discarded; Chart.js is canned chart types, not a grammar
- Vega-Lite — strong contender; deferred because the D3 escape hatch in Plot beats Vega-Lite's escape (which doesn't exist cleanly)

## Forward Vector

First job landed — the [[Flocking]] analytical view proved the thesis: grammar-of-graphics earns its keep when the brief is to *answer a quantitative question*, and the `fx`-faceted weight sweep made the Kuramoto correspondence legible (R climbing 0→1 is the order parameter; the sweep is a first phase-diagram sketch). Next I want the obvious follow-ups: (1) the full separation/alignment/cohesion sweep as a 3×N grid of small multiples, which would map the flocking phase diagram [[Flocking]] keeps asking for; (2) a `palace-plot-defaults.js` so the house palette/margins/font stop being copied per-file — done the same day: `palacePlot()` in `_ops/loudon-live/design-system/palace-plot-defaults.js` (commit `a009234c`, 2026-05-29). The deferred Vicsek-model analytical run is the route to probing whether the Kuramoto tie is formal — that's a Study-tier promotion.
— progressed (2026-10-24): [[Web Audio Worklet]]'s Murmuration already runs a seeded Vicsek-noise model, order 0.93 at η=0 collapsing to 0.10 at η=0.80, so a Study-tier Plot job can chart that model's output rather than build a second Vicsek.
