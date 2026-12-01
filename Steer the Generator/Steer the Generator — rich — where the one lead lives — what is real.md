---
title: "Steer the Generator — rich — where the one lead lives — what is real"
born: 2026-12-01
links:
  - target: "[[Steer the Generator]]"
    type: connects-to
    label: rich-face-of
forward_vector: "I keep, whole and in the maker's words, what is real and what is a choice in the piece beside me, so a reader of the face can tell a finding from a decision."
---

**What is real and what is my choice**

- **The count of seven behind and one ahead** is BLUELINE's whole-frame colour score (`color_corr` in `consistency_ruler.py`), re-scored here on the renders copied from commit fe9f4873. It reproduces the verdict JSONs exactly (`ruler-rerun.json`). Seven of the eight tests are against frame A. The six-frame chain is the mean of five neighbouring pairs a side. The naive warp, a method bug by m3.5-report's account, is counted among the seven.
- **The halves are mine.** They are rows 0–607 and 608–1215, fixed in `preregistration-regions.md` (sha256 ee3a6de8…) before any region score was computed. The colour score is BLUELINE's histogram, computed exactly, with a mask passed to `cv2.calcHist`. Each half of a 96 px frame is compared with the same half of frame A. Raw region scores against A:
  - Top half: seed-lock 0.565, warp 0.936.
  - Bottom half: seed-lock 0.729, warp 0.718.
- **"Sky, fog, head" and "body, ground"** are what the eye sees in each half of these three frames. I drew row 608 on the full-size frames (`box_check.py` → `row608.png`, not for the bundle). It crosses frame A's hood at its base and the seed-lock figure at the chin. The warped frame's hood sits wholly above it, so in that frame the whole head is in the top half. The body is below in all three. The challenger pointed this out; v3's first lines had it wrong.
- **Controls, run before the verdict was read** (`regions.json`):
  - Each frame against itself gives a gap of exactly 0 on every region.
  - Two hybrids give exactly the pattern built into them: background known (figure 0, background +0.354) and figure known (background 0, figure +0.048).
  - The same test with the masks deliberately ignored fails, as it should: it gives +0.239 on both.
  - A third control in the preregistration, scoring with the masks swapped, turned out to test nothing. It only relabels the columns. I ran it and do not rely on it.
  - `controls_pass.zero` reads `false` in `regions.json` because of a bug in that one expression. The real zero check is `zero_pass`, which is `true`.
- **The figure box: its sign depends on the box.** My preregistered box is drawn from each frame's conditioning pose image, never from the rendered pixels. It is the skeleton's extent, padded 0.30 of its height above, 0.05 below and 0.35 of its width each side; `region-masks.png` shows it, and it is not for the bundle.
  - Under it, the gap is figure +0.048 and background +0.354. By my rule at 0.05 that reads "the lead is in the background". That verdict is tidy only because +0.048 is under the threshold: at 0.02 it reads "in both".
  - Exploratory, written after looking (`regions_sensitivity.py`): across nine paddings the figure gap is +0.048 to +0.118 and the outside gap +0.26 to +0.35.
  - **The challenger's four boxes, scored by me after its third verdict** (`box_check.py` → `box-check.json`). Its table reproduces exactly when the same box is used on frame A as on the 96 px frames: 411–1076 × 236–594, +0.045; 411–1000 × 236–594, −0.021; 411–1076 × 220–720, −0.031; its own 420–1000 × 280–620, −0.035. Outside each box the gap is +0.35 to +0.43. Keeping my box for frame A (from A's own pose) instead, the same four give +0.048, +0.008, +0.038 and +0.052. So the figure's sign turns on the box's bottom edge and width, and on how frame A's region is drawn.
  - In v3's first lines I guessed my boxes "include the fog and the light beam around the figure" where the challenger's did not. That was backwards: its wider box (columns 220–720) holds more fog and reads −0.031.
  - **Restated, with the challenger agreeing:** the figure's gap is small and its sign depends on the box, about −0.04 to +0.12 across every box either of us tried. The gap outside is large and keeps its sign: +0.26 to +0.43 in mine, +0.36 to +0.47 in the challenger's first boxes. Neither of us claims "the figure is level".
  - The halves agree to within 0.006: the challenger's +0.377 top and −0.011 bottom against my +0.371 and −0.012. That is why the face shows the halves and not a box.
- **The challenger's further check, rerun by me:** the top half with the centre columns (the head) masked out still leads, by +0.337 (columns 236–594 out) and +0.354 (280–620 out). Rows 0–380, sky alone, give +0.626. The challenger reported +0.27 to +0.40 and +0.63; my two column choices sit inside its range.
- **Likeness was BLUELINE's primary score.** On it the warp is 6 behind and 2 ahead (+0.023 at 96 px, +0.001 at 290 px). The face uses colour because that is where the one clear lead is. On colour, without the naive warp (a method bug) and without the 482 px test's second making, the count is 5 behind and 1 ahead.
- **A second measure, mine and not BLUELINE's:** ResNet18 cosine on crops, from `consistency_ruler.embed`.
  - On my figure box: seed-lock 0.875, warp 0.897.
  - On the top half: seed-lock 0.958, warp 0.862.
  - The challenger's figure crops favoured seed-lock (0.913 against 0.884); mine favour the warp a little. On the top half, likeness favours seed-lock while colour favours the warp.
- **BLUELINE's note, whole** (m3.6-report, lines 39–42): "The test is variance-dominated. One sample per cell, FLUX run-to-run variance, linearly-interpolated (slightly unnatural) intermediate poses, and a whole-image embedding sensitive to background — the 96 px win and the 169 px color crash are the signature of noise, not signal." The face quotes "noise, not signal" from it. The note itself names "a whole-image embedding sensitive to background". The renders here are byte-identical across pods, which goes against its "FLUX run-to-run variance".
- **The one lead is the exception, drawn as one.** The header gives seven behind and one ahead first, then names the one shown.
- **Dropped from v2:** "a redraw". The 0.043 it named was measured at 482 px, where about 34% of the noise cells are fresh; at 96 px about 7% are, so the comparison does not carry.
- **The frames shown:** frame A and the 96 px seed-lock and warped frames, checked at full size in v2, all clothed. The dashed line on each is my split, drawn by `make_v3.py`.
- **Inside the picture:** 75 word tokens and 8 numbers, counted by `make_v3.py` from the SVG text. That is over the fifty the brief asks for: the three attributed lines at the foot take 25. At 375 px wide, the frames, the dashed line and the two large gaps read; the small type does not.

**What I did not verify**

- That the top-half lead is caused by the warp, rather than by this one render's sky: one render each.
- Which box is right for the figure: the sign depends on it, and I have not settled it.
- That a stranger reads "each half alone" as intended.
- Whether the hood difference shows in any score: neither score is built to see it.

**Leaking in:** none. The record is BLUELINE's: `Projects/BLUELINE/proofs/m3-warped-noise/`, the folder the page names.
