# Challenge — Manim CE, `order-decides.webp`

2026-11-30, one challenger (Opus), brief `challenge-v4.md`. Condensed by the working session from the challenger's report. Read at HEAD 9ea8f06b, with the installed Manim CE 0.20.1. The challenger rendered probes at `-ql` in its scratch space and wrote nothing in the palace.

**Verdict: keep.** The claim is true by the source, by the pre-registered test and by the challenger's own probe, and the piece reproduces byte for byte. No picture change is required; `lines.md` must change in two places.

**The gap is real:** the page gives the rule and the fix, no picture of the failure and no reason for it.

**Read cold (all 75 frames pulled):** the eye lands on the title, the claim, then the frozen left arrow. Stumble: "the driver" is named in the labels and never drawn; the picture needs the caption to say what it is. No blank frames. Below row 294 of 380 there is nothing: the bottom 22% is empty. At 375 px the dials, labels and title read; the subtitle is tiny. The picture shows what the anchor sentence names and contradicts its "never", which is the point.

**Manim's source, read before anyone's account. The maker's account holds:** `Scene.begin_animations` calls `get_moving_and_static_mobjects`; `get_moving_mobjects` returns the list from the first mobject that is animated, has family updaters, or is a foreground mobject; `CairoRenderer.play` saves the static mobjects as a still; `update_frame` paints only the moving list over it. Three refinements the maker's wording leaves out:
1. "The scene's list" is the z-index-sorted, family-flattened list. Probe rendered: an arrow added before the driver with `set_z_index(1)` turns; a plain one freezes.
2. "Carries an updater" means the mobject or any submobject does; foreground mobjects count too.
3. Every `wait` puts its own empty Mobject at the end of the list, counted as animated. So a mobject changed only by a scene-level updater (`self.add_updater`) freezes wherever it sits (probe rendered), and Manim's own `Scene.add_updater` docstring warns of it: a second witness in the source the maker did not cite.

**The kill test, judged by the maker's rule before opening `kill-test.json`:** the prediction's hash matches; `original.py` is byte for byte the script at a94481f0; the swap moves only the two driver lines. Every frame of both MP4s decoded with the challenger's own script: 15 of 16 cells as predicted, the one miss the maker reports (swapped R, 0.6 to 1.0 s, f = 0.00771); all 16 values agree to five decimals. **The freeze's start, which the maker did not locate:** frames 0 to 8 each differ from the one before by 500 to 760 pixels; frame 8 to 9 by 2, then 0. The freeze holds the frame-8 state (t ≈ 0.53 s), when the wait began after the 0.5 s FadeIn. That the prediction came first is consistent with file times (14:22 against 14:27); nothing outside the folder proves it.

**Numbers recomputed:** size, frames, frame time, bytes match. The whole chain rebuilt in scratch: `loop.py` byte-identical to the MP4 (even at `-ql`, since the source sets its own size and rate); ffmpeg and img2webp gave a byte-identical WebP. Angles by its own measure: middle and right within 0.20° and 0.15° of the built 4.8° a frame, within 0.22° of each other; steps 4.67 to 4.91°, the seam 4.78° and 4.91°. The maker's "within 0.9°" is true and loose (probably crop-origin truncation; the challenger's inference).

**"The left arrow differs from frame 0 in 0 of 75 frames" holds only at `check.py`'s threshold of more than 16.** At any difference it differs in 74 of 75, by up to 14/255 a channel; static text flickers by up to 27. The "lossless" WebP is built from an h264 yuv420p MP4. Nobody will see it; the honest line has to say it.

**The words:** "never moves" true over the loop; "same updater, same clock" true by construction and credited; the page's claim and the maker's are kept apart; the piece leans against its page, not toward it. "The only difference is where each sits in the scene's list" is true here because every z-index is 0.

**Provenance:** all 27 recorded hashes match. `shop check`'s "nothing says what made it" for the 12 kill-test files is the tool's fault (it reads `provenance.json` only in each file's own folder, by basename; `Shop/shop.mjs` about lines 583 to 590). `make.sh` reproduces the placed file exactly.

**What must change, in `lines.md` only:**
1. The frames pass through an h264 yuv420p MP4; "0 of 75" is at a threshold of more than 16, maximum delta 14.
2. The rule: "the first mobject in the z-index-sorted family list that is animated, carries an updater (itself or a submobject), or is in the foreground"; z-index can reorder that list.

**Optional, not verified as a picture:** draw the scene's list as a strip under the dials (left · driver · middle · right) with a mark where "painted once" ends and "redrawn every frame" begins. It would put "the driver" and "the order" in view and use the empty band. Also unrendered: 0.20.1's `--format=png` would skip the h264 step.

**Offers for the page and around it:**
- `Shop/Manim CE.md` line 197, "never reach the render": false as a "never", under Cairo in 0.20.1. Fixes that work: `always_redraw`; adding the driver first (rendered by the maker); a z-index (rendered by the challenger); the arrow's own updater (read in source and in the two-phasor scripts, not rendered).
- Line 197, "freeze at `t=0`": frame 8, about 0.53 s. Ledger item 3 says the same t=0.
- `Manim CE — tuning.md` item 3 gives a root cause the source does not contain.
- The same claim stands in `Kuramoto Coupling/sync-arriving.py` lines 104 to 107 and `Shop/Manim CE/tests/test-plan.md` line 60.
- Until line 197 changes, the rich face and the text disagree, and the text wins.

**To the next maker:** when a page names a cause, read the code that decides it before you draw the symptom. A "lossless" file is only as lossless as the step before it.

## The maker's second cut — 2026-11-30

`order-decides-2.webp`; the first cut's files are kept, its words as `lines-1.md`. The maker verified the challenger's claims its own way: the h264 noise (74 of 75 frames, up to 14), the frame-8 freeze start, and the three refinements from the source all held. One did not hold as stated: "a mobject changed only by a scene updater freezes wherever it sits" is too strong by the code. Changes: frames now go from Manim straight to PNG (`--format png`) into a lossless WebP, no video codec; a still strip under the dials draws the scene's list (left arrow · driver, dashed · middle arrow · right arrow) with a mark between "painted once" and "redrawn every frame"; the caption says in plain words what the driver is. 41 words. Eight ledger lines in all (Manim CE 4, ffmpeg 4).

## Second verdict, on the remake — keep, with one small wording fix in `lines.md`

Same challenger, judging it as a new piece; all 75 frames pulled.

- **It was wrong on the scene-updater statement and says so.** Probe rendered at `-ql`: a circle with a do-nothing updater added first, then an arrow only a scene updater turns; the arrow turns. The maker's reading of the code is right: the order decides there too.
- **Read cold:** the eye lands on the title, the claim. "The driver" now has a place in the picture; the first cut's stumble is gone. No blank frames; content runs rows 14 to 372. At 375 px the strip is about 8 px and the caption carries it.
- **Checked against the files:** `make2.sh` runs `manim --format png`, ffmpeg with `-pix_fmt rgb24`, `img2webp -lossless`. Rebuilt in scratch byte-identical (sha256 d0f69405…a2cf). At any difference the left arrow changes in 0 of 75 frames, largest difference 0; every changed pixel lies inside the middle and right dials. Middle and right within 0.06° and 0.07° of the built angle; steps 4.71 to 4.88°, the seam 4.81° for both. `shop check`: 4 files match; the kill-test files are the tool's known fault, now offer 6 in `lines.md`.
- **Is the strip true?** True in order and in where the boundary falls: `loop2.py` adds circles and labels, title and subtitle, the strip, then left arrow, driver, middle arrow, the `always_redraw` arrow; the first mobject carrying an updater is the driver. It is a simplification that teaches nothing false about the claim: everything left out falls on the "painted once" side, and the wait's mobject falls last and draws nothing. The honest line owns it. An ellipsis before "left arrow" would let the picture own it too; optional.
- **Still strip under a moving loop:** helps. Each box sits under its own dial; the driver's box sits where no dial is; a still strip is read across repeats.
- **The caption's account of the driver** holds against the source (`camera/camera.py` line 223; `get_moving_mobjects`; `animation.py` line 160).

**The one small fix (no third verdict):** in `lines.md`, "frames 0 to 8 each differ from the one before" should be "frames 1 to 8" (the eight differences 0→1 to 7→8); verify the 532 to 759 range is exactly those eight.

**Not verified by the challenger:** that the two-phasor renders "moved" (it confirmed only that lines 81 to 84 use the arrow's own updater).

The page offers in `lines.md` are worded with their scope, are worth more than the picture, and should go to Loudon with it.

**To the next maker:** when a challenger hands you a rule, test it the way you would test the page's.

## The small fix, applied by the maker — 2026-11-30

Words only, in `lines.md`; no bench run. The piece to place is `order-decides-2.webp`, unchanged since the second verdict.

- "Frames 1 to 8 each differ from the one before by 532 to 759 pixels"; checked against `noise-v1.json` first (705, 684, 700, 663, 759, 696, 752, 532).
- The two-phasor line: the maker had written "whose renders moved" without looking at one. It has now looked at `Kuramoto Coupling/two-phasors-uncoupled-manim.mp4` (committed with the script in 6d4de06c): at 2.0 s and 2.4 s both arrows stand at different angles, by eye. That this render came from this version of the script rests on the shared commit, not a re-render.
- The ellipsis before "left arrow" was not drawn: `lines.md` owns that the list is longer, and the change would cost a bench run and two ledger lines for a small gain. Eight ledger lines in all.
