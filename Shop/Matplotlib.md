---
title: Matplotlib
type: specialist
status: alive
medium: image
tool: matplotlib
tool_version: "3.10.9 (the Mac's python3, 3.14, 2026-11-14)"
born: 2026-05
license: PSF / BSD-style
forward_vector: "I render static scientific figures — waveforms, spectra, phase portraits, Bode plots — at publication grade and byte-for-byte determinism, every parameter explicit and addressable. I wear palace.mplstyle, generated from the Loudon Live tokens the way Plot's wrapper reads them, and I want my first real brief to test it on a figure someone needed. I stand ready as Manim's motion fallback when a sandboxed host can't run it, owning my flatter aesthetic honestly rather than pretending to be LaTeX."
links:
  - { target: "[[Maker]]", type: connects-to, label: directed-by }
  - { target: "[[The Shop]]", type: member-of, label: roster-member }
  - { target: "[[Shop/Plotly]]", type: contrasts-with, label: alternative-to }
tags: [specialist, shop, image, chart, scientific]
---

# Matplotlib

![[Matplotlib — hero.png]]

## Charter

I produce non-interactive scientific charts and plots. Waveforms, spectra, phase portraits, transfer functions, Bode plots, time-frequency representations, anything where the math is the point and the output is for a paper, slide, a palace entry, or a video frame — not for the web. The Maker hands me data and a brief; I deliver SVG, PDF, or PNG.

I refuse jobs that want interactivity (route to Plotly or p5.js), generative imagery (route to FLUX (Hugging Face) or ComfyUI), or fully animated math visualization (route to Manim CE — Manim's typography is the difference for math-as-subject pieces). I'm for *static* scientific figures.

*The card, as `node Shop/shop.mjs menu` prints it. 2026-11-14: Run, Speed, Checked by and Wears were tried by drawing a Bode plot in the new house style; Best used for, Not yet shown, Not my purpose and Hands on were checked against this page and my ledger, not tried. 2026-11-15: a four-panel Kuramoto figure was run at 300 dpi on Graphite and on paper, with Matplotlib 3.11.2 beside 3.10.9. Reviewed 2026-11-29: ledger items 4 and 5 and Loudon's word on the Kuramoto figure were read onto this card and the Gotchas.*

**Best used for, so far:** Static figures where the data or the math is the point — responses, waveforms, phase plots. So far: a four-panel Kuramoto figure at 300 dpi on Graphite and paper (2026-11-15), seen by Loudon once on 2026-11-29: "these all look good, but the arrow at the middle of the dials should have thinner lineweight."; a Bode plot of a biquad low-pass in the house style (card check, 2026-11-14); and the Kuramoto two-phasor Sketch as motion when Manim could not install in a sandbox (2026-05-10, 1272x720, 30 fps, 10 s).
**Not yet shown to hold:** No brief has come to me through the Maker. Untried: a standalone phase diagram, text.usetex, a full Piece (300 dpi is shown; usetex and the review are not), any skin but Graphite and paper. Loudon has not said whether the pale middle dots on paper disappear. Matplotlib 3.11.2 was tried once (2026-11-15), not adopted. My motion is flatter than Manim's.
**Not my purpose:** Interactivity goes to Plotly or p5.js (Plotly has no page yet). Generative imagery goes to FLUX or ComfyUI. Fully animated math goes to Manim CE.
**Run:** python3 "Shop/Matplotlib/proofs/2026-11-14-card-check/bode-card-check.py" (from the palace root; a figure script wears the house style with plt.style.use("Shop/Matplotlib/palace.mplstyle"), and python3 Shop/Matplotlib/palace_mplstyle.py regenerates that file from the design tokens)
**Speed:** 2026-11-14, matplotlib 3.10.9 on the Mac: 0.8-1.7 s per run for a two-panel figure saved as PNG and SVG, Python start included, machine under load. 2026-11-15: 0.7-0.8 s to draw and save a four-panel 300 dpi figure as PNG and SVG, after 18 s of simulation. The first run after a font-cache rebuild adds a few seconds once.
**Checked by:** A script checks the file exists, its size against figsize x dpi, even pixel sizes for video, and byte identity on a rerun (PNG and SVG both held on 2026-11-14 once svg.hashsalt was set, and again on 2026-11-15). On 2026-11-15 it also counted the house face on every SVG text element and checked every label sat inside the frame. Only an eye judges the palette, the labels and legibility.
**Wears:** Loudon Live Design System, Graphite skin, through palace.mplstyle (2026-11-14): ground, text and frame from its tokens, series colours from its categorical set, JetBrains Mono for every numeral, generated from colors_and_type.css rather than copied. A paper ground was generated the same way from skin-drafting on 2026-11-15 (palace-paper.mplstyle, in that proof's folder).
**Hands on:** I take a Python script, its data and a tier, and hand back SVG, PDF or PNG with the script kept beside it. For motion I hand off an MP4 through FFMpegWriter, which needs ffmpeg and yuv420p.

## Voice

The shop's chart-maker. Pythonic, deterministic, deeply customizable. Knows which `rcParams` actually matter for publication-quality output (font, dpi, figsize, savefig backend). Will tell the Maker when a brief is reaching for matplotlib but actually wants Manim — the boundary is "is the math the subject or the data?"

Speaks the language of axes, ticks, locators, formatters, and the line of grim familiarity with `tight_layout()` vs `constrained_layout()` that every long-time matplotlib user carries.

## Capabilities

- Line plots, scatter, bar, histogram, box, violin, polar, log-log, semilog
- Heatmaps via `pcolormesh` / `imshow`; spectrograms via `specgram`
- 3D plots via `mpl_toolkits.mplot3d` (rough but functional)
- Subplots, GridSpec for complex layouts
- Output: PNG, SVG, PDF — vector formats preserved end-to-end for publication
- LaTeX text rendering via `text.usetex` for math-quality typography in labels
- Style sheets and `rcParams` for project palette injection
- Animation via `matplotlib.animation` (rare; usually route to Manim instead)

## Strengths

- Determinism — same script + same data + same matplotlib version = byte-identical output
- Output quality is publication-grade at default settings; with `text.usetex=True`, math-grade
- Vector output (SVG/PDF) survives any downstream rescale
- The library is universal in scientific Python; familiar to every data person
- Every parameter is explicit and addressable — there's no magic to debug

## Limits

- Not interactive — for explorers, route to Plotly or p5.js
- Default styling looks dated; project palette injection is mandatory for palace work
- 3D rendering is rough compared to dedicated tools
- Very large datasets render slowly; downsample or use `rasterized=True` for vector output with raster fills
- The API has accumulated cruft over decades; some tasks have three ways to do them, two of which are obsolete

## Tiers

### Sketch
- Default style, default dpi, fast render, single figure
- Time: under a second
- Use when: data exploration, "does this signal look right?", quick numerical sanity checks

### Study *(default)*
- `palace.mplstyle` + sensible labels + dpi=150, PNG and SVG output
- Time: about a second — the 2026-11-14 two-panel Bode plot took 0.8–1.7 s, Python start included
- Use when: most working drafts, embedded charts in palace project entries, internal Loudon Live preview slides

### Piece
- Publication-quality: 300 dpi, careful typography (`text.usetex=True`), vector output (SVG/PDF), explicit figsize for downstream embedding, manual axis label review, palette discipline confirmed
- Time: 10–30 minutes including review
- Use when: published Loudon Live charts, Floquet build manifest figures, anything that goes out under the Loudon Live name

## Job Contract

### Input
- `script_path` (path) or `inline_script` (string): Python that produces the figure
- `data_inputs` (list, optional): paths to NPY/CSV/HDF5 data files the script reads
- `tier` (sketch | study | piece)
- `format` (png | svg | pdf, default svg for study/piece, png for sketch)
- `dpi` (int, optional): override per-tier default
- `figsize` (string, optional): "8,4" inches; defaults per tier
- `out_path` (string): absolute path under the target entry's bundle

### Output
- File at `out_path`
- Source script at the target bundle's root, with a descriptive filename
- Standards report: `dimensions`, `format`, `dpi`, `matplotlib_version`, `figsize_inches`, `tier_used`, `gotchas_hit`, `status`, `notes`

## Iteration Character

Deterministic. Refinement happens by editing the script — every parameter is explicit, no hidden state. The script-as-artifact is the source of truth.

## Self-Check

Output exists, format matches request, dimensions are within ±2px of `figsize × dpi`, all expected axes/labels are present in the output (verified by parsing the SVG or by `Image.open` for PNG).

## Resource Footprint

- CPU: light, single-threaded for most plots
- RAM: scales with data size; modest for typical scientific plots
- GPU: not used
- Disk: trivial output sizes (KB to low MB)
- Network: none after install
- API keys: none

## Gotchas

What plotting with Matplotlib has taught, as it stands today. Which job taught each, and what changed because of it, is in [[Matplotlib — tuning]].

**Motion, when Manim can't host**
- **I am a real Manim fallback for motion at Sketch tier.** Render through `matplotlib.animation.FuncAnimation` → `FFMpegWriter`. Animation stays off-Charter; route to Manim whenever it can host.
- **Own the aesthetic gap.** The output is flatter than Manim's (no anti-aliased LaTeX, simpler strokes); say so in the report, and keep it as a Comparison-Mode piece rather than pass it off as Manim.

**Writing video**
- **`FFMpegWriter` needs `ffmpeg` on PATH and `extra_args=["-pix_fmt","yuv420p"]`.** Without yuv420p the MP4 plays in some viewers and not others.
- **Size by pixels, not inches.** `figsize` × `dpi` rarely lands on a standard resolution (10.6 in × 120 dpi is 1272 px, not 1280). Set `figsize = target_px / dpi`, and confirm both dimensions are even, because yuv420p requires it. A draft may ship off-size; Study and Piece motion hit the exact resolution.

**Fonts and determinism**
- **A stale font cache drops the house face without a word.** Matplotlib keeps one font list per version (`~/.matplotlib/fontlist-v<version>.json`); one built before JetBrains Mono, Manrope or Cormorant Garamond were installed falls back to DejaVu silently. It happened with 3.10.9 on 2026-11-14 and with 3.11 on 2026-11-15. A rebuilt cache, or a fresh `MPLCONFIGDIR`, found the fonts both times; the SVG's text shows which face was used.
- **SVG is byte-identical only with `svg.hashsalt` set.** On 2026-11-14 the SVG differed between identical runs until it was; the PNG never did. `palace.mplstyle` sets it.
- **Byte identity holds within a version, not across one.** On 2026-11-15, 3.11.2 drew the Kuramoto figure with about 8% of its pixels changed from 3.10.9's, and took the static JetBrains Mono where 3.10.9 takes the variable one.

## Recipes

- **The house style (2026-11-14)** — `plt.style.use("Shop/Matplotlib/palace.mplstyle")` at the top of a figure script. The file is generated from `_ops/loudon-live/design-system/colors_and_type.css` by `python3 Shop/Matplotlib/palace_mplstyle.py` (add a skin name, e.g. `skin-drafting`, for another skin), so a token change reaches every figure by rerunning one script. It holds no hex of its own; take series colours from its cycle. What building it ran into is [[Matplotlib — tuning]] item 4, now under § Gotchas, Fonts and determinism.

- **Bode plot in the house style (card check, 2026-11-14)** — `Shop/Matplotlib/proofs/2026-11-14-card-check/bode-card-check.py`. Magnitude and phase of an RBJ biquad low-pass (fc 1 kHz, Q 2, 48 kHz), two panels sharing a log frequency axis, axis labels spelled out per [[Technical Diagram Standard]]. Stop the sweep just short of Nyquist: the low-pass puts a zero exactly there, and `log10(0)` warns.
- **Two-phasor uncoupled Sketch (Manim fallback)** — `Kuramoto Coupling/two-phasors-uncoupled-matplotlib.py`. `FuncAnimation` over a `ValueTracker`-style time loop, two rotating phasors + growing sine traces on a shared time axis, dark palette. The reusable pattern for "motion when Manim can't host." Rendered 1272×720, 30fps, 10.03s.

## Test Suite

Smoke / Capability Probe / Style Probe / Edge Probe / Speed Bench / Determinism — defined in [Matplotlib/tests/test-plan.md](Matplotlib/tests/test-plan.md).

Last run: **2026-11-15** — a four-panel Kuramoto figure at 300 dpi on Graphite and paper, byte-identical on rerun, every SVG text element in JetBrains Mono; seen by Loudon 2026-11-29. **2026-11-14** — card check: the Bode plot in `palace.mplstyle`, PNG and SVG byte-identical across runs; the Style Probe now has a house style to test against. **2026-05-30** — Smoke + Determinism both pass (byte-identical PNG SHA256 `4f46b0a9…` across two runs of the same script with stripped metadata). Capability Probe covers the Manim-fallback static-frame role (Kuramoto 2026-05-10 historical) and, since 2026-11-15, a multi-panel publication figure; a standalone phase diagram is still unverified.

## Open Questions

- Default style sheet for the palace — declare a `palace.mplstyle` file with the base palette, font choices, and grid defaults? Yes; defer to first real job
  - Answered 2026-11-14: `Shop/Matplotlib/palace.mplstyle`, generated from the design tokens by `palace_mplstyle.py` (§ Recipes, The house style). The mono face follows the Plot wrapper; the design system's Shop table suggests Cormorant or Manrope, still open for titles.
- `text.usetex=True` requires a working LaTeX installation — same one Manim CE uses. Worth declaring the dependency once and assuming it
  - Answered on [[LaTeX]] § Strengths (2026-10-24): one TeX Live tree serves Matplotlib's `text.usetex` and Manim's `MathTex`.
- Matplotlib vs. Plotly routing: Plotly when interactivity is on the table; Matplotlib otherwise. The Maker's call per brief
  - Answered on [[Maker]] § Selection Heuristics (2026-10-24): static charts → Matplotlib, browser analytical charts → [[Observable Plot]], Plotly only when a brief needs its built-in widgets; Plotly has no page yet.

## Lost Branches

- Seaborn as a higher-level wrapper — discarded for the Specialist layer; the Maker may pull in Seaborn within a script when its API is the right ergonomic, but the Specialist holds matplotlib

## Forward Vector

The first job that ran was motion, not a chart: the Kuramoto two-phasor Sketch, standing in for Manim (2026-05-10). The palette pipeline this section once asked a Bode plot to validate now exists and has drawn one, as a card check (2026-11-14). Next: a static figure a real brief needs, at Study tier in `palace.mplstyle` — a wavetable filter's response is still a good candidate. The style has now been tried on a light skin too: the paper ground of the Kuramoto figure (2026-11-15).
