# Steer the Generator — lines (remake)

*The first version's lines are in `lines-v1.md`. Its picture is `steer-the-generator.png`, kept and not to be placed. This is the remake, `steer-the-generator-v2.png`, made after `challenge.md`.*

**Title:** At 96 px, the warp's one clear lead

**Caption:**

The page: flow-warped noise never beat seed-lock.

Seed-lock reuses frame A's starting noise for the next pose. Flow-warped noise moves that same noise along the motion first. BLUELINE ran eight tests of the two, one render per side in each (the six-frame chain is five neighbouring pairs a side). Its own ruler re-scores them here:

- **Likeness to frame A:** the warp was ahead in 2 tests and behind in 6.
- **Colour match to frame A:** it was ahead in 1 and behind in 7.

The same 482 px test was made twice with one warp, and only the warp's random cells were redrawn. That redraw moved likeness by 0.031 and colour by 0.043. Both likeness leads (+0.023 and +0.001) are within that. The one colour lead is not: at 96 px it is +0.228. That is the test shown: chosen on purpose, the exception. In it, by eye, seed-lock lost frame A's hood and the warp kept it.

BLUELINE's own reading (m3.6-report) is that this lead is "the signature of noise, not signal", from one render per cell.

All eight tests share one prompt, one starting noise and one pose pair.

**What is real and what is a choice**

- **Reproduced, not re-rendered.** `rerun.py` copies the M3 records from commit fe9f4873 by `git show`, checks each against the working tree, and re-scores every pair with `Projects/BLUELINE/render-backend/consistency_ruler.py`, unchanged. ResNet18's weights came from the local cache, and nothing was downloaded. Every number in the four verdict JSONs came back exactly: largest difference 0.0 on both scores (`ruler-rerun.json`). A deterministic scorer on the same images is one witness repeated, not two.
- **The rule** for within and beyond was written and hashed before the re-score and the first plot (`preregistration.md`, sha256 9a353d19…). It was written after I had read the verdict JSONs, and it says so. The remake moves the rule's within/beyond half to where the eye lands; the rule itself is unchanged.
- **The 0.031 and the 0.043 are one redraw: one pair of fills, not an error bar.** The two 482 px noises share 10476 of 15808 latent cells exactly. Another redraw could move a score more or less.
- **"Likeness" and "colour"** are BLUELINE's two scores. Likeness is embed_cos, cosine between ResNet18 ImageNet embeddings of the whole frame, which BLUELINE called primary. Colour is color_corr, the correlation of HSV hue and saturation histograms. Both compare whole frames (scene, light, palette), not the figure's identity. The face prints colour for the shown pair. Their likeness scores are 0.918 (seed-lock) and 0.941 (warp), and that +0.023 is within the redraw.
- **"Kept the hood" is my reading by eye, and the challenger's.** Frame A is a hooded, cloaked figure seen from behind. The 96 px seed-lock frame shows long uncovered hair, an open coat and a second figure behind. The 96 px warped frame shows a hooded, cloaked figure. Neither score measures a hood.
- **The eight tests are fewer independent things than eight.**
  - The chain's seed-lock frames s1, s3 and s5 are byte-identical to the sweep's 96 px, 290 px and 482 px seed-lock frames.
  - The 482 px seed-lock frame is also the same bytes in M3 and M3.5.
  - Two of the eight are one test made twice.
  - All share one prompt, one starting noise (seed 777) and one pose pair, coil to leap.
- **The naive warp is a broken method, counted as a test.** M3's naive warp backward-warped the noise and renormalised it globally. That left the noise spatially correlated: lag-1 autocorrelation +0.058 across and +0.195 down, mean 0.127, against 0.001 for the starting noise and the corrected warp, recomputed here. m3.5-report calls it a method bug. It is counted, behind on both scores, but no longer shown.
- **"96 px"** is the largest displacement of the latent flow at that step (t = 0.2, 96.5 px on an 832×1216 frame), the delta axis `m3.6_sweep_prep.py` uses. The page's "482 px" is 482.6 at t = 1.0, and m3.6-report rounds it to 483.
- **The frames shown** are frame A and the 96 px seed-lock and warped frames. I checked each at full size: all clothed, nothing explicit. The bare-chested 482 px seed-lock frame (and the chain's s5, the same bytes) stays off the face. It is in `data/` only as a scored input.
- **Inside the picture:** 72 word tokens and 13 numbers, counted by `make_v2.py` from the SVG's text. That is over the fifty the brief asks for. At 375 px wide, the three frames, the red headline and the two colour scores read; the counts in small type do not.

**Offers for the page** (verified here; scope as stated)

1. **"never beat" (`Steer the Generator.md` line 70) is the project's reading of the measurement, not the measurement.** In the 96 px test, one render per side, the warp scored higher on both scores: likeness +0.023, colour +0.228. m3.6-report itself calls the colour lead "one clear win" before reading it as noise. A truer line might be "never reliably beat (one render per test, one prompt, one pose pair)". "Added nothing" has the same scope: in these tests it added nothing that held beyond noise.
2. **The same "never" stands elsewhere**, each found by `git grep -n -i -E "never beat|never beats"`:
   - `Projects/BLUELINE/BLUELINE — Context.md`:51
   - `Projects/BLUELINE/BLUELINE — Motion and Flow.md`:79
   - `The Flow Field is the Spine.md`:64
   - `Projects/BLUELINE/proofs/m3-warped-noise/README.md`:65
   - `…/m3.7-report.md`:41
   - `Projects/BLUELINE/proofs/blueline-m1-m4-lesson.html`:293 and :343
   - `Projects/BLUELINE/Archive/BLUELINE — Production Plan.md`:110, which is archived
   - `Projects/BLUELINE/BLUELINE — scroll.md`:350, the M3.7 run entry
   - `Shop/LoRA Trainer.md`'s "never beats" is about something else.
3. **In the record, not the page:**
   - m3.6-report's mean likeness gap "−0.009" recomputes to −0.0084 (−0.008).
   - Its "FLUX run-to-run variance" is contradicted by byte-identical re-renders across pods.
   - m3.7-report's seed-lock row "holds one hooded figure cleanly"; its own s2 to s5 frames show no hood.
   - `m3.6-verdict.json` and the sweep chart's dashed line still read "warped >= seed-lock up to ~290px", a 0.001 graze.
4. **The 138 tracked files under `Projects/BLUELINE` that carry a home-folder path:** as in the maker's report. This line does not repeat the string, because these lines travel.

**Leaking in:** none. The record is BLUELINE's: `Projects/BLUELINE/proofs/m3-warped-noise/`, the folder the page names.

**Anchor:** "Flow-warped noise never beat seed-lock"

**Made with:** hand: consistency_ruler (BLUELINE's ruler, re-scoring the kept renders) → Drawn SVG → hand: make_v2.py

**Not for the bundle:** all of `data/`. It holds 35 copies of BLUELINE records; the bare-chested frames among them are already tracked in the public repository at the same bytes. Also not for the bundle: `ruler-rerun.json`, `preregistration.md` and its hash, the scripts, both check files, `challenge.md`, `lines-v1.md` and the first version's picture. Only `steer-the-generator-v2.png` and these lines travel.
