---
title: "Dispersion Table — scroll"
born: 2026-11-29
links:
  - target: "[[Dispersion Table]]"
    type: connects-to
    label: scroll-for
forward_vector: "I am Dispersion Table's scroll: the page's front door, opening on where it stands and the plan it is following, then reading down through what was made from it, newest first, so whoever arrives can hear what one loop and one knob already did. My top is regenerated whenever anyone looks; my plan changes only when Loudon agrees; my standing orders are his; my trail only grows."
---

# Dispersion Table — scroll

> The page's front door. **Now** is regenerated on every look; the **Plan** is the path agreed with Loudon, changed only with his yes; **Standing Orders** are Loudon's; **The making** is the trail, newest first. The entry [[Dispersion Table]] stays the considered truth and this is the live one. See [[The Scroll]].

<!-- scroll:now:start -->
## Now

_Not generated yet. This zone belongs to the machine and fills itself in the first time anyone looks._

<!-- scroll:now:end -->

## Plan

<!-- scroll:plan:start -->
_No plan agreed yet. Until there is one, the page leans on its forward vector._
<!-- scroll:plan:end -->

## Standing Orders

<!-- scroll:orders:start -->
_Loudon's standing direction for this page. Never regenerated; it holds until he revokes it._
<!-- scroll:orders:end -->

## The making

<!-- scroll:making:start -->
<!-- scroll:entry id="daily-2026-11-16-one-loop-one-bell" -->
### 2026-11-16 — One loop, one bell

**What was tested:** whether a stored phase-response curve, the page's warp knob, can bend a ringing loop's partials from a string's series toward a church bell's ratios, and whether the ear can tell that loop from added sines or a plain string.

**The work:** [One loop, one bell](proofs/2026-11-16-one-loop-one-bell/bell.html) has three parts.
- A blind test of six struck clips: the stored-curve loop, added sines, and a plain string.
- A live AudioWorklet loop. Two second-order allpass sections sharpen with one knob and bend the ringing partials toward a church bell's ratios.
- A note of what the rough found before anyone listened.

It is built from `head.html`, `engine-inline.js`, `live-core.js` and `app.js` by `build.js`. The offline engine is `engine.js`, with its fits and renders (`fit2.js`, `half.js`, `render.js`, `render2.js`) and two checks (`check.cjs` headless in the browser, `livetest.cjs` offline against the live core).

**What it showed:**
- At the top of the knob the partials sit within 9 cents of the bell's ratios. The fit is a loop of L ≈ 215–216 samples, r = 0.9995, and sections at θ = 0.0690 and 0.1532 rad/sample, at 48 kHz.
- The partials measured from the live loop match the round-trip prediction to under 0.2 cents, and 0.00 cents offline.
- The 7th harmonic can't be skipped.
- Past about 0.8 on the knob, the sharp sections set the decay, and the partials nearly freeze.
- Loudon heard the knob at 0.5 as a bell, and the full knob as neither a string nor a bell.

**Verified:** headless and offline, and heard by Loudon in his own Chrome. Never heard in the browser pane ([[The Daily Page — tuning]] item 107). The answer board's script is loaded by a relative path, re-pointed for this folder (`../../../_ops/loudon-eval/answers.js`); that answers reach the board from here is unverified. `check.cjs` requires the STIGMERGY app's Playwright by an absolute path on this Mac, and writes `shot.png` beside itself when run.

<sub>Daily Page, 2026-11-16 · a blind test and a live loop · kept, with a commissioning baton for [[Enrichment]]</sub>
<!-- /scroll:entry -->
<!-- scroll:making:end -->
