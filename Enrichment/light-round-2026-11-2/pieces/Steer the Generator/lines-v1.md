# Steer the Generator — lines

**Title:** Eight tests, one gap each

**Caption:**

The page: flow-warped noise never beat seed-lock.

BLUELINE's own ruler, re-run here on its kept renders, gives the count. There are eight tests of warped noise against seed-lock: one at a 482 px jump with the naive warp, two at that jump with the corrected warp, four along a sweep from 48 to 290 px, and one six-frame chain. Each is one render per side.

- On likeness (embed_cos), the score BLUELINE called primary, the warp was ahead in 2 tests (by 0.023 at 96 px and 0.001 at 290 px) and behind in 6, by 0.004 to 0.236.
- On colour (color_corr), it was ahead in 1 (by 0.228 at 96 px) and behind in 7, by 0.007 to 0.578.

Two of the eight are the same 482 px test made twice. The warp is the same; only the random fill differs, in the third of the cells the moved noise did not reach. Those two came out 0.031 apart on likeness and 0.043 on colour. On likeness, 4 of the 8 gaps are no larger than that; on colour, 2 are.

**What is real and what is a choice**

- **The numbers are BLUELINE's, reproduced.** `rerun.py` copies the M3 records from commit fe9f4873 by `git show`, checks each against the working tree, and re-scores every pair with `Projects/BLUELINE/render-backend/consistency_ruler.py`, unchanged. ResNet18's weights came from the local cache, and nothing was downloaded. Every number in the four verdict JSONs came back exactly; the largest difference on both scores is 0.0 (`ruler-rerun.json`).
- **The eight tests are every warped-against-seed-lock comparison M3 scored on the pod**, none dropped. M4 compares two styles, not warp against seed-lock, and is left out. The local SDXL inject check (`local-sdxl/inject-check.json`) measures pixel change, not the ruler, and is left out too.
- **"Ahead" and "behind" are by sign only.** No threshold makes a tie.
- **The 0.031 and the 0.043 are one measured difference between two fills, not an error bar.** The rule for "no larger than" was written and hashed before the re-run and the plot (`preregistration.md`, sha256 9a353d19…). It was written after I had read the verdict JSONs, and it says so. One pair of fills is one sample of how far a fill can move a score; another pair could differ by more or less.
- **The two fills.** M3.5's `N_warped_gtf.npy` and M3.6's `sweep/N_warp_t100.npy` share 10476 of 15808 latent cells exactly (66.3%). M3.5 drew its fresh noise first from the random generator; the sweep reached t = 1.0 last, after four other warps had drawn from the same generator. So the fresh noise in the other 33.7% differs. The seed-lock frame at 482 px is byte-identical in the two tests, so their gaps share one seed-lock score.
- **Renders repeat exactly.** Frame A is byte-identical across four pod sessions (M3, M3.5, M3.6, M3.7), and so is the 482 px seed-lock frame across four (`renders/B_seedlock.png`, `renders-gtf/B_seedlock.png`, `renders-sweep/B_t100_seedlock.png`, `renders-seq/B_s5_seedlock.png`). The same noise and pose give the same picture, so the 0.031 comes from the fill, not from the renderer.
- **The six-frame chain is a different kind of score.** It is the mean over five neighbouring frames, not a score against frame A. It is marked with * and counted with the rest.
- **The scales differ.** Likeness runs −0.06 to +0.04, with the naive warp's −0.236 off the scale, marked by an arrow and its value. Colour runs −0.62 to +0.30.
- **Scope.** One model (FLUX with a pose ControlNet, on RunPod), one prompt, one pose pair (coil to leap) and its in-betweens, one starting noise, one render per cell. It shows how this record came out. It does not measure how often a warp helps.
- **What the frames show.** Frame A and the three warped frames at 482 px. The seed-lock frame at 482 px is not shown, by choice: it shows a bare-chested figure, as does the chain's last seed-lock frame. Both are scored and neither travels. Neither seed-lock nor warp kept frame A's hooded figure at 482 px. Both scores measure likeness to the whole frame (scene, light, palette), not identity.
- **What a reader might take instead.** The two red counts sit beside "never beat", and a reader may take them as calling the page wrong. BLUELINE's reports read the two leads as noise. The piece gives the counts and the one fill difference, and leaves the reading to the reader.
- **Inside the picture:** about 61 words, counting units and labels. That is over the fifty the brief asks for: the eight row labels repeat "px". At 375 px wide, the four frames and the red counts read; the dot values and row labels do not.

**Leaking in:** none. The record is BLUELINE's: `Projects/BLUELINE/proofs/m3-warped-noise/`, the folder the page names.

**Anchor:** "Flow-warped noise never beat seed-lock"

**Made with:** hand: consistency_ruler (BLUELINE's ruler, re-run) → Drawn SVG → hand: make.py

**Not for the bundle:** all of `data/`. It holds 35 copies of BLUELINE records, among them `renders/B_seedlock.png`, `renders-gtf/B_seedlock.png`, `renders-sweep/B_t100_seedlock.png` and `renders-seq/B_s5_seedlock.png`, which are the bare-chested frames and are never to be shown. Also not for the bundle: `ruler-rerun.json`, `preregistration.md` and its hash, the scripts, and `steer-the-generator-check.json`. Only `steer-the-generator.png` and these lines travel.
