---
title: "Rich-face Kit — tuning"
born: 2026-11-15
links:
  - target: "[[Rich-face Kit]]"
    type: connects-to
    label: tuning-for
forward_vector: "I am the Rich-face Kit page's record of what starting and checking playable pieces has taught it: a line for every run, and a numbered item when a run taught something, naming what changed because of it. Never prune what a real piece taught."
ledger: tuning
standards:
  for: "what starting and checking playable pieces taught the Rich-face Kit page"
  run: "a piece started from a starter or checked by the checker on a job, a comparison of a maker's own way against the starter's, or a probe of the kit itself"
  line: "- run · <date> · <piece or probe>, <piece | comparison | probe> · nothing new | taught item N"
  read: "the last 40 lines with run lines set aside, plus every line not yet paid, before a change to a starter or a house rule"
  writes: "by hand, in the run's commit — the Maker at delivery, or the elder placing a reviewed proposal"
  merge: union
  kept: git
  trim: never
---

# Rich-face Kit — tuning

What each run taught the Rich-face Kit page. Each item names what the run showed and what changed because of it, if anything did. Newest last. The kit's lessons from before it was a page live in `Enrichment/Enrichment — tuning.md` (item 11) and `Enrichment/proposal-round-2026-11/ROUND-NOTES.md`; the page's Gotchas carry the ones still true.

## From the test proofs — 2026-11-15 — two probes, at the page's birth

1. **The checker's browser pass frames every piece opaque, whatever its plan.** `second-file.html` declares `piece:files pluck.wav`, so its plan gives it an origin (`sameOrigin: true`); conform still framed it `sandbox="allow-scripts"` and reported the fetch of its own declared file as `sandbox-blocked`, twice. On a piece origin started in-process and framed by the plan, the same piece fetched the wav (200), and an undeclared file beside it answered 404. So conform cannot say whether a declaring piece works; the second-file `check.mjs` can. Changed: the page's Checked by and Gotchas say so. A fix to conform (frame by the plan) is a tool change for whoever holds `_ops/rich-face/`. Reviewed 2026-11-29 · no change: Not yet shown and the gotcha already carry it; the conform fix is still tool work.
2. **A second file reaches its piece, bit for bit.** The wav and the pluck made in the page differ by at most 2.7e-5 (−91.5 dBFS, the wav's 16-bit rounding), in the frame. So a maker may ship a generated wav beside a piece instead of synthesizing everything in the page; the discovery walk's "the kit learns the second file" holds headless. Not yet heard on Loudon's scroll; the proof asks him. Reviewed 2026-11-29 · Best used for: heard once on his scroll; taken out of Not yet shown.
3. **A module worker from a Blob URL fails in an opaque frame and works framed same-origin and alone** (Chromium 147.0.7727.15, headless). Every other feature probed answered the same in all three: WebGPU gave an adapter (headless, with `--enable-unsafe-webgpu`), import maps, OffscreenCanvas WebGL2, WASM SIMD, WebCodecs' AudioEncoder, View Transitions, CSS anchor positioning and Popover all yes; cross-origin isolation no (so no SharedArrayBuffer); `AudioContext({renderSizeHint})` was accepted and ignored (quantum 128, without a flag); `playbackStats` (once `playoutStats`) present. The Web Audio Worklet proof of the same day found the render size honoured behind `--enable-blink-features=WebAudioConfigurableRenderQuantum`, with Chrome 153 named to ship it. Changed: a gotcha on the page. Reviewed 2026-11-29 · no change: the Blob-worker gotcha already holds it.
4. **Zoom out, 2026-11-15.** What changed since the starters (sources: the npm registry, read 2026-11-15, `registry.npmjs.org/<pkg>`): tone 15.1.22 (next line 15.5.72) against the shelf's 15.0.4; p5 2.4.0 against 1.10.0, a major version; d3 7.9.2 against 7.9.0; Plot 0.6.19 against 0.6.17; three 0.187.0 against r128. Each web Specialist's 2026-11-15 zoom-out proof tries its own; their URLs go on the shelf through `pin-cdn.mjs --add`. In the browser, the frame-features proof is the kit's own try. Not tried: Firefox and Safari, a phone. Reviewed 2026-11-29 · no change: Firefox, Safari and a phone already in Not yet shown; versions belong to each web Specialist's card.

5. **The two checkers misread an import map, the way two web Specialists now load libraries.** web-smoke parses `<script type="importmap">` as JavaScript and fails it ("Unexpected token ':'"; D3's and Three's zoom-out proofs). conform reads the map's integrity for some loads, but on D3's page it reports two `import` lines as carrying no integrity once their URLs were on the shelf, though the map pins both and Chromium 147 refused a wrong hash in it (D3 ledger, 2026-11-15). Earlier it read a bare `import 'three'` as a missing file beside the piece (Three's report). Changed: nothing; the fixes belong to `Shop/Maker/web-smoke.mjs` and `_ops/rich-face/conform.mjs`. Also on 2026-11-15, fourteen new library files went on the shelf through `pin-cdn.mjs --add`, each hash matching the one the Specialist's session computed: tone 15.1.22 and 15.5.72, p5 2.4.0, Plot 0.6.19, five d3 modules, five three@0.187.0 files. Reviewed 2026-11-29 · new gotcha: the two checkers misread an import map.

- run · 2026-11-15 · shelf: fourteen library files added through pin-cdn.mjs --add, and the fourteen 2026-11-15 web proofs run through web-smoke and conform --browser together, probe · taught item 5, reviewed 2026-11-29 · settled with item 5: new gotcha
- run · 2026-11-15 · second-file proof: a declared wav played in a frame on a piece origin, nulled against the page's own pluck, probe · taught items 1 and 2, reviewed 2026-11-29 · settled with items 1 and 2
- run · 2026-11-15 · frame-features proof: thirteen newer browser features asked alone, framed opaque and framed same-origin, probe · taught items 3 and 4, reviewed 2026-11-29 · settled with items 3 and 4: no change
- run · 2026-11-17 · One piece for Generative Sample Libraries (1 job: one-flute; `Enrichment/shop-round-2026-11/pieces/flute/`), sketch · nothing new · by the bench
- run · 2026-11-17 · One piece for Generative Sample Libraries (1 job: one-flute; `Enrichment/shop-round-2026-11/pieces/flute/`), sketch · nothing new · by the bench
- run · 2026-11-17 · One piece for Generative Sample Libraries (1 job: one-flute-2; `Enrichment/shop-round-2026-11/pieces/flute/`), sketch · nothing new · by the bench
- run · 2026-11-17 · One piece for Generative Sample Libraries (1 job: one-flute-2; `Enrichment/shop-round-2026-11/pieces/flute/`), sketch · nothing new · by the bench
- seen by Loudon · 2026-11-29 · `Shop/Rich-face Kit/proofs/2026-11-15-frame-features/` · "midi" · reviewed 2026-11-29 · Not yet shown: a piece taking Web MIDI in its frame, untried
- heard and seen by Loudon · 2026-11-29 · `Shop/Rich-face Kit/proofs/2026-11-15-second-file/` · "they sound the same." · reviewed 2026-11-29 · Best used for: heard once on his scroll
- read · 2026-11-29 · the second file · the file plays in his scroll and sounds the same as the one made in the page, so a declared second file works where he reads, not only headless · by the session holding the Shop baton · reviewed 2026-11-29 · Best used for: his quoted words carry it, said once
- read · 2026-11-29 · frame features · asked which feature a piece should try next, he said 'midi'. The next kit test is a piece that takes Web MIDI inside its frame; whether a scroll's frame is allowed MIDI at all has not been tried · by the session holding the Shop baton · reviewed 2026-11-29 · Not yet shown: the MIDI test, still untried
- taken up · 2026-11-29 · `Shop/Rich-face Kit/proofs/2026-11-15-second-file/` · 2fb17ab7 · ledger: a declared second file plays in his scroll and sounds the same · by the session holding the Shop baton
- taken up · 2026-11-29 · `Shop/Rich-face Kit/proofs/2026-11-15-frame-features/` · 2fb17ab7 · ledger: MIDI is the feature to try next in a frame · by the session holding the Shop baton
- from the Shop round · 2026-11-29 · A second worked harness for a piece that declares files, this one with a folder declaration: `Enrichment/shop-round-2026-11/pieces/flute/v1/check.mjs`. The opaque-frame limit it works around is already on the card · found by the flute's maker; carried by the Concierge from `Enrichment/shop-round-2026-11/findings.md` item 44; not checked by the Concierge · owed a review
- from the Shop round · 2026-11-29 · Under about 1 MB of media, a piece that carries it as base64 stays one file and stays checkable by `conform.mjs --browser`. The flute page carries 3.64 MB that way, which is heavy for a phone · found by the flute's maker; carried by the Concierge from `Enrichment/shop-round-2026-11/findings.md` item 45; not checked by the Concierge · owed a review
- from the Shop round · 2026-11-29 · `web-smoke.mjs` given two files reported "1 ok" · found by the flute's maker; carried by the Concierge from `Enrichment/shop-round-2026-11/findings.md` item 46; not checked by the Concierge · owed a review
- from the Shop round · 2026-11-29 · `_ops/rich-face/README.md` says a piece's fonts come from Google; a piece that must work offline cannot use them. Drafting Table CSS has to be declared file by file, and its relative depth breaks when a piece moves from a workshop to a bundle; the Drafting Table folder could be served undeclared, as Loudon Live's is · found by the flute's maker; carried by the Concierge from `Enrichment/shop-round-2026-11/findings.md` item 47; not checked by the Concierge · owed a review
- from the Shop round · 2026-11-29 · `conform`'s click-to-play finds a sound control by its label, so a piece whose only sound control is a drawing would read "play-silent" · found by the flute's maker; carried by the Concierge from `Enrichment/shop-round-2026-11/findings.md` item 48; not checked by the Concierge · owed a review
