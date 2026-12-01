---
title: "Three.js — scroll"
born: 2026-11-15
links:
  - target: "[[Three.js]]"
    type: connects-to
    label: scroll-for
forward_vector: "I am Three.js's scroll — the page's front door, opening on where it stands now and the plan it is following, then reading down through what was made from it, newest first. My top is regenerated whenever anyone looks; my plan changes only when Loudon agrees; my standing orders are Loudon's; my trail only ever grows."
---

# Three.js — scroll

> The page's front door. **Now** is regenerated on every look; the **Plan** is the path agreed with Loudon, changed only with his yes; **Standing Orders** are Loudon's; **The making** is the trail, newest first. The entry [[Three.js]] stays the considered truth and this is the live one. See [[The Scroll]].

<!-- scroll:now:start -->
## Now

> _Regenerated 2026-11-15T14:11:44.180Z from the entry's frontmatter, its tuning ledger and git. This zone is machine-owned — the page is steered by the **Plan** and **Standing Orders** below, never here._

- **Status:** alive · **Stage:** — · **Steward:** none — this page has no permanent steward yet
- **Plan:** none agreed yet — the next run works from what the ledger owes and the forward vector
- **Runs:** 4 runs on 3 days, counted from the ledger's run lines
- **Last run:** 2026-11-15 — zoom out: r128 against r187, WebGLRenderer and WebGPURenderer, headless (proofs/2026-11-15-r128-against-r187), probe · taught items 8–9, owed a review
- **Owed in the ledger:** 5 — items 5, 6, 7, 8, 9; the next run's tail read picks them up first
- **Latest lesson:** item 9, from the test proofs — 2026-11-15 — two probes, checked headless — [[Three.js — tuning]]

### Runs

- 2026-11-15 — zoom out: r128 against r187, WebGLRenderer and WebGPURenderer, headless (proofs/2026-11-15-r128-against-r187), probe · taught items 8–9, owed a review
- 2026-11-15 — a lost context and a broken shader on r128, headless (proofs/2026-11-15-context-loss-and-glsl), probe · taught items 6–7, owed a review
- 2026-11-14 — the card's starter: web-smoke, conform --browser, a WebGL frame screenshotted headless, probe · taught item 5, owed a review
- 2026-05-31 — Wavetable Scanner, sketch · taught items 1–4

### Owed

- **5.** THREE.Color drops the alpha of an `rgba()` colour string, so a translucent token draws opaque. `palaceTokens().borderSoft` is `rgba(255,255,255,0.06)` in Graphite; handed to `Gr…
- **6.** r128 forgets its clear colour when a lost WebGL context comes back. Forced with `WEBGL_lose_context` and restored, r128 brought back the striped `DataTexture`, the line and the …
- **7.** An r128 GLSL failure is quiet on the screen, not in the console. A misspelt uniform drew nothing where the plane was, threw nothing, and three wrote `THREE.WebGLProgram: shader …
- **8.** Zoom out: three is at r187, and an r128 recipe's light goes dark there. npm `three` latest is 0.187.0, published 2026-10-30 (https://registry.npmjs.org/three, read 2026-11-15; r…
- **9.** The checks around a module piece. `web-smoke.mjs` reads a `<script type="importmap">` as classic JavaScript and fails it. `conform.mjs` reads an import map's URLs and integrity,…

<!-- scroll:now:end -->

## Plan

<!-- scroll:plan:start -->
_No plan agreed yet. Until there is one, the work leans on the page's forward vector. A plan is agreed with Loudon — he writes it here, or a steward proposes one as an ask and it lands here when he says yes._
<!-- scroll:plan:end -->

## Standing Orders

<!-- scroll:orders:start -->
_Loudon's standing direction for this page — never regenerated. A steward, if the page ever has one, reads it every cycle before anything else._
<!-- scroll:orders:end -->

## The making

<!-- scroll:making:start -->
<!-- scroll:entry id="shop-wavetable-scanner" -->
### 2026-11-30 — the second light enrichment round

the second light enrichment round: Wavetable Scanner's one piece

The job the-current-waveform-line is the piece: placed on 2026-12-01 as a proposal in Wavetable Scanner's rich face, after a remake and a second verdict of keep with one fix to its words. The job the-bright-line is the first version, kept here, not placed. The other jobs are the renders and checks both stand on. The working session's word from Loudon on 2026-12-01 was to place it ("Place all five"); the bench records no words of his on the piece. See challenge.md beside this file. Before placing, the note here read: Version 1 (render, worklet-check, centroids, the-bright-line) is kept as made and challenged (challenge.md: remake). Version 2 is render2, diff, colour and the-current-waveform-line, which is the piece now. worklet-check and centroids are the evidence of both. Nothing random: seed 0 is a placeholder.

**What each piece claims, written before it was made:**
- render: Not the piece: its base. The Sketch's own render of its centroid-sorted 6-frame table from the opening camera, at Position 0, 1 and 0.5, with the cursor plane's z, screen position, projected area and camera distance read out of the running page. Prediction written and hashed first (prediction.md, prediction.sha256); judged in judged.md.
- worklet-check: Not the piece: a check. The page's own worklet source, run in Node at Position 0.5, gives the drawn cursor line (times the gain 0.55) to within 6e-8, at the vertices and between them at 220 Hz. Agreement is by construction; the check can only catch the two copies of the blend drifting apart, and a positive control (frames picked by rounding) shows it does. The compressor after the worklet is not modelled.
- centroids: Not the piece: a check that the table the piece shows is sorted dull to bright by spectrum, as its label says, so that on it the colour sense and the spectrum sense of 'brightest' point at the same frame.
- the-bright-line: The bright line in the landscape is the blend being played: at Position 0.50 on the six-frame centroid-sorted table it is the halfway mix of frames 3 and 4, shown in the instrument's own render and laid flat beside those two frames.
- render2: Not the piece: the remake's base. The Sketch at device scale 2 (its own pixel-ratio cap), opening camera, table 2, Position 0.5, HUD hidden, drawn with the current waveform line visible and then hidden, nothing else changed.
- diff: Not the piece: which pixels are the current waveform line (on/off difference, rules written in the script before the numbers), how they compare with the ridges near them, and the maker's amber tint laid on exactly those pixels.
- colour: Not the piece: each ridge colour's luma on sRGB-encoded values and its relative luminance, labelled apart.
- the-current-waveform-line: The remake. The current waveform line is the blend being played: at Position 0.50 on the six-frame centroid-sorted table it is the halfway mix of frames 3 and 4, found in the Sketch's own render by an on/off difference and tinted amber by the maker, then laid flat beside those two frames.

**Each piece, and who has seen it:**
- **render**, for Wavetable Scanner, Load a wavetable, see all its frames as a 3D ridge-landscape (each frame a `BufferGeometry` line, brightest at the back under a centroid sort), hold a sustained tone, and scan the cursor across the table to morph through the frames. · hand: Wavetable Scanner Sketch (wavetable_scanner.html), the project's own instrument, served as committed and steered only through its window.__wavetable seam in headless Chrome (the bench has no roster line for a project's instrument, so it goes as hand) → Three.js · nobody has seen this yet
- **worklet-check**, for Wavetable Scanner, The audio and the picture cannot drift — they're the same arithmetic on the same numbers. · hand: Wavetable Scanner Sketch's AudioWorklet source, extracted from the page and run as written → Web Audio Worklet · nobody has heard this yet
- **centroids**, for Wavetable Scanner, brightest at the back under a centroid sort · hand: centroids.py, an FFT of each frame of the Sketch's own decoded table · nobody has heard this yet
- **the-bright-line**, for Wavetable Scanner, Load a wavetable, see all its frames as a 3D ridge-landscape (each frame a `BufferGeometry` line, brightest at the back under a centroid sort), hold a sustained tone, and scan the cursor across the table to morph through the frames. · Drawn SVG · nobody has seen this yet
- **render2**, for Wavetable Scanner, The audio and the picture cannot drift — they're the same arithmetic on the same numbers. · hand: Wavetable Scanner Sketch (wavetable_scanner.html), the project's own instrument, served as committed and steered only through its window.__wavetable seam in headless Chrome (the bench has no roster line for a project's instrument, so it goes as hand) → Three.js · nobody has seen this yet
- **diff**, for Wavetable Scanner, The audio and the picture cannot drift — they're the same arithmetic on the same numbers. · hand: diff.py, an on/off pixel difference and a tint, numpy and Pillow · nobody has seen this yet
- **colour**, for Wavetable Scanner, The audio and the picture cannot drift — they're the same arithmetic on the same numbers. · hand: colour.py, arithmetic on the instrument's hex colours · nobody has heard this yet
- **the-current-waveform-line**, for Wavetable Scanner, The audio and the picture cannot drift — they're the same arithmetic on the same numbers. · Drawn SVG · nobody has seen this yet

Nobody has seen any of these yet.

**Artifacts:**
- [render: out/pos0.png](Enrichment/light-round-2026-11-2/pieces/Wavetable Scanner/out/pos0.png)
- [render: out/pos1.png](Enrichment/light-round-2026-11-2/pieces/Wavetable Scanner/out/pos1.png)
- [render: out/still.png](Enrichment/light-round-2026-11-2/pieces/Wavetable Scanner/out/still.png)
- [render: out/still-375-native.png](Enrichment/light-round-2026-11-2/pieces/Wavetable Scanner/out/still-375-native.png)
- [render: out/measure.json](Enrichment/light-round-2026-11-2/pieces/Wavetable Scanner/out/measure.json)
- [render: out/cursor-pos050.json](Enrichment/light-round-2026-11-2/pieces/Wavetable Scanner/out/cursor-pos050.json)
- [render: out/table.json](Enrichment/light-round-2026-11-2/pieces/Wavetable Scanner/out/table.json)
- [worklet-check: out/worklet_check.json](Enrichment/light-round-2026-11-2/pieces/Wavetable Scanner/out/worklet_check.json)
- [centroids: out/centroids.json](Enrichment/light-round-2026-11-2/pieces/Wavetable Scanner/out/centroids.json)
- [the-bright-line: the-bright-line.svg](Enrichment/light-round-2026-11-2/pieces/Wavetable Scanner/the-bright-line.svg)
- [the-bright-line: the-bright-line.png](Enrichment/light-round-2026-11-2/pieces/Wavetable Scanner/the-bright-line.png)
- [the-bright-line: out/look-375.png](Enrichment/light-round-2026-11-2/pieces/Wavetable Scanner/out/look-375.png)
- [render2: v2/on.png](Enrichment/light-round-2026-11-2/pieces/Wavetable Scanner/v2/on.png)
- [render2: v2/off.png](Enrichment/light-round-2026-11-2/pieces/Wavetable Scanner/v2/off.png)
- [render2: v2/render2.json](Enrichment/light-round-2026-11-2/pieces/Wavetable Scanner/v2/render2.json)
- [diff: v2/mask.png](Enrichment/light-round-2026-11-2/pieces/Wavetable Scanner/v2/mask.png)
- [diff: v2/diff.json](Enrichment/light-round-2026-11-2/pieces/Wavetable Scanner/v2/diff.json)
- [diff: v2/tinted.png](Enrichment/light-round-2026-11-2/pieces/Wavetable Scanner/v2/tinted.png)
- [colour: v2/colour.json](Enrichment/light-round-2026-11-2/pieces/Wavetable Scanner/v2/colour.json)
- [the-current-waveform-line: the-current-waveform-line.svg](Enrichment/light-round-2026-11-2/pieces/Wavetable Scanner/the-current-waveform-line.svg)
- [the-current-waveform-line: the-current-waveform-line.png](Enrichment/light-round-2026-11-2/pieces/Wavetable Scanner/the-current-waveform-line.png)
- [the-current-waveform-line: v2/look-375.png](Enrichment/light-round-2026-11-2/pieces/Wavetable Scanner/v2/look-375.png)
- [what made each file, and who has heard or seen it](Enrichment/light-round-2026-11-2/pieces/Wavetable Scanner/provenance.json)
- [the jobs as written](Enrichment/light-round-2026-11-2/pieces/Wavetable Scanner/jobs.json)

<sub>sketch, 8 jobs · every job made through the bench, 8 batches from 2026-11-30 by wavetable-scanner maker at 9ea8f06b, 06011a44 · folder Enrichment/light-round-2026-11-2/pieces/Wavetable Scanner/ · presented 2026-12-01 by the bench (Shop/shop.mjs present) on Three.js's scroll</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-c7aca5c1aa" -->
### 2026-11-15 — zoom out: r128 against r187, WebGLRenderer and WebGPURenderer, headless (proofs/2026-11-15-r128-against-r187), probe

taught items 8–9, owed a review
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-23df8873d0" -->
### 2026-11-15 — a lost context and a broken shader on r128, headless (proofs/2026-11-15-context-loss-and-glsl), probe

taught items 6–7, owed a review
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="test-2026-11-15-test-list" -->
### 2026-11-15 — the open tests, written down

The card's "Not yet shown to hold" line and what the ledger owes, one line each: how it would be tested, whether it needs Loudon's eye or a device only he has, and whether a proof was made today. Two were: a lost context and a GLSL failure, and the zoom out to r187. Still open: R3F, the Study and Piece tiers, any real GPU or phone, the Waveguide interface, and ledger item 5.

**Artifacts:**
- [the test plan](Shop/Three.js/tests/test-plan.md)

<sub>Test list, 2026-11-15 · written by the session giving every Specialist a scroll of test proofs</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="test-2026-11-15-r128-against-r187" -->
### 2026-11-15 — r128 against r187: one scene, three renderers

The zoom out. The shelf's three is r128, from 2021; three is now r187 (published 2026-10-30). One function builds the same scene, a lit knot, the starter's string and a grid, in three panes side by side: r128 as the shelf loads it, r187's WebGLRenderer as an ES module through an import map, and r187's WebGPURenderer, which uses WebGPU where the browser has it and WebGL 2 where it doesn't. Drag any pane and the other two follow. A box makes r187 light the scene as r128 did.

What had to change: the loading only (no classic script since r161; an import map, with an integrity hash on every file). The scene code ran unchanged. What changes on screen: with r128's light numbers, r187's knot is less than half as bright (mean luma 33 against 71 of 255), because since r152 and r155 three manages colour and its lights are physical. Four settings undo it, and then r187 matched r128 within 0.4 of 255 on average. Headless had no WebGPU adapter, so the third pane ran on its WebGL 2 fallback and agreed with r187 WebGL within 1.3. The comparison is coarse (32 by 24 cells), too coarse to see a thin line drawn differently.

**The question:** with the box ticked, can you see any difference between the three panes, in the knot, the white line or the grid?

**Tick the box. Can you see any difference between the three panes now, in the knot, the white line or the grid?** If not, the Shop's quick scenes can move to r187 without their look changing. On a Mac with WebGPU the third pane runs on WebGPU itself. Nobody has seen this.

**Artifacts:**
- [the proof, three panes](Shop/Three.js/proofs/2026-11-15-r128-against-r187/r128-against-r187.html)
- [r187 lighting it its own way, headless](Shop/Three.js/proofs/2026-11-15-r128-against-r187/page-1-r187-own-light.png)
- [r187 told to light it as r128 did, headless](Shop/Three.js/proofs/2026-11-15-r128-against-r187/page-2-r187-matched-to-r128.png)
- [what was measured](Shop/Three.js/proofs/2026-11-15-r128-against-r187/measured.json)
- [the script that measured it](Shop/Three.js/proofs/2026-11-15-r128-against-r187/check.mjs)

<!-- scroll:answer by="Loudon" date="2026-11-29" at="2026-11-29T21:12:28.498Z" files="Shop%2FThree.js%2Fproofs%2F2026-11-15-r128-against-r187%2Fr128-against-r187.html=6d6df8455003;Shop%2FThree.js%2Fproofs%2F2026-11-15-r128-against-r187%2Fpage-1-r187-own-light.png=9e95f11645f4;Shop%2FThree.js%2Fproofs%2F2026-11-15-r128-against-r187%2Fpage-2-r187-matched-to-r128.png=47fe7196309b" -->
**Seen.** Loudon, 2026-11-29: "they look the same after the box is ticked."
<!-- /scroll:answer -->

<sub>Test proof, 2026-11-15 · three r128 (cdnjs, the shelf) and r187 (jsDelivr, import map with integrity) · check.mjs in headless Chromium, 7 of 7 rules pass · conform --browser: browser pass clean, 3 errors, all cdn-off-shelf for the r187 URLs until they go on the shelf · web-smoke fails the import map, read as JavaScript · ledger items 8 and 9</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="test-2026-11-15-context-loss-and-glsl" -->
### 2026-11-15 — a lost context and a broken shader, on r128

The card said no job had met a lost WebGL context or a silent GLSL failure. This proof meets both on purpose. A shader-striped plane, the starter's string and a grid, on the shelf's r128. One button loses the WebGL context and brings it back a second later; another misspells a uniform in the plane's shader.

Measured headless: r128 brought back the texture, the string and the shader after a restore by itself, but drew the background black; it forgets the clear colour. Set again in the restore handler, the frame matched the one before to the pixel. With the broken shader nothing was thrown and the plane vanished; three's own diagnostics said the program would not run, so the page shows the compiler's words, names line 9 of its own source, and draws the plane flat red until it is mended.

**Press "break the shader". Does the box that appears tell you plainly enough what went wrong, and where, that you would know where to look?**

Nobody has seen this. A forced loss is not a phone backgrounding a tab; that is still untested.

**Artifacts:**
- [the proof, playable](Shop/Three.js/proofs/2026-11-15-context-loss-and-glsl/context-loss-and-glsl.html)
- [the frame before the loss](Shop/Three.js/proofs/2026-11-15-context-loss-and-glsl/frame-1-before.png)
- [restored, r128 alone: the background black](Shop/Three.js/proofs/2026-11-15-context-loss-and-glsl/frame-2-restored-r128-alone.png)
- [restored, the clear colour set again](Shop/Three.js/proofs/2026-11-15-context-loss-and-glsl/frame-3-restored-clear-colour-set-again.png)
- [the page with the shader broken](Shop/Three.js/proofs/2026-11-15-context-loss-and-glsl/page-3-shader-broken.png)
- [what was measured](Shop/Three.js/proofs/2026-11-15-context-loss-and-glsl/measured.json)
- [the script that measured it](Shop/Three.js/proofs/2026-11-15-context-loss-and-glsl/check.mjs)

<!-- scroll:answer by="Loudon" date="2026-11-29" at="2026-11-29T21:10:59.771Z" files="Shop%2FThree.js%2Fproofs%2F2026-11-15-context-loss-and-glsl%2Fcontext-loss-and-glsl.html=758c472fb8c5;Shop%2FThree.js%2Fproofs%2F2026-11-15-context-loss-and-glsl%2Fframe-1-before.png=90a2c3446931;Shop%2FThree.js%2Fproofs%2F2026-11-15-context-loss-and-glsl%2Fframe-2-restored-r128-alone.png=910551077520;Shop%2FThree.js%2Fproofs%2F2026-11-15-context-loss-and-glsl%2Fframe-3-restored-clear-colour-set-again.png=90a2c3446931;Shop%2FThree.js%2Fproofs%2F2026-11-15-context-loss-and-glsl%2Fpage-3-shader-broken.png=6b8af4b1b8a9" -->
**Seen.** Loudon, 2026-11-29: "yes, it is working well."
<!-- /scroll:answer -->

<sub>Test proof, 2026-11-15 · three r128 from the shelf · check.mjs in headless Chromium (SwiftShader WebGL 2), 13 of 13 rules pass · web-smoke 1 ok · conform --browser 0 errors, 0 warnings · ledger items 6 and 7</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-f514a8b1b8" -->
### 2026-11-14 — the card's starter: web-smoke, conform --browser, a WebGL frame screenshotted headless, probe

taught item 5, owed a review
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-79f906913b" -->
### 2026-05-31 — Wavetable Scanner, sketch

taught items 1–4
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->
<!-- scroll:making:end -->
