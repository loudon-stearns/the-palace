# The order decides

**The piece:** `order-decides-2.webp`, the second cut. A 3.0 s loop of 75 frames at 40 ms, 1000 × 380, lossless, 233,436 bytes (`check-2.json`). The first cut, `order-decides.webp`, and its lines (`lines-1.md`) are kept as they were.

## Caption

Watch the left arrow: it never moves. All three arrows run on one clock in one render of one scene. The left and middle arrows are turned in place by the same function, called from another mobject's updater; that mobject is the driver, which draws nothing. The strip underneath shows where each stands in the scene's list. That place is the only difference between the left and middle arrows.

- **The page says** (§ Gotchas, Animating): in Manim CE 0.20.1, in-place changes made from another mobject's updater never reach the render, and the fix is `always_redraw`.
- **This maker found**, in 0.20.1's own source and in this one scene: at the start of each play or wait, Manim paints once, as a still background, everything before the first mobject that is animated, carries an updater (itself or one of its parts), or is in the foreground. Everything from that mobject on is redrawn every frame. The list is the scene's mobjects and their parts, sorted by z-index. Here every z-index is 0, so it is the order they were added.

## What is real and what is a choice

- **Same clock, same code: true by construction.** There is one scene (`loop2.py`, `OrderDecides`) and one render. One function, `drive`, advances one clock and calls the same `turn()` on the left and middle arrows. The right arrow is an `always_redraw` factory that calls the same `tip()` from the same clock.
- **Measured in the WebP after assembly** (`check-2.json`), at any pixel difference:
  - The left arrow differs from frame 0 in **0 of 75** frames, by a largest difference of 0. No pixel outside the middle and right dials ever changes.
  - The middle and right arrows each turn a full circle, within 0.26° of each other in every frame.
  - Each step is 4.63–4.93°, against 4.8° by construction. The step across the seam is 4.80° and 4.86°, so the loop has no seam.
  - A rerun in a clean copy gave a byte-identical WebP.
- **Why "at any difference" holds now.** Manim writes its frames straight to PNG (`--format png`, a flag 0.20.1 has). ffmpeg only scales them, RGB in and RGB out, and img2webp stores them losslessly, so no video codec touches the frames.
  - The first cut went through an h264 MP4 in yuv420p. There, "0 of 75" held only at `check.py`'s threshold (a change of more than 16 in a channel). At any difference, the left dial differed from frame 0 in 74 of 75 frames, by up to 14 of 255, and the static title flickered by up to 25 (`noise-v1.json`, which I measured). The challenger measured 27 for the title, in a band of its own choosing.
- **The rule, read by me in `scene/scene.py`:**
  - `get_moving_mobjects` walks `get_mobject_family_members()`. That is every mobject and its parts, sorted by `z_index` (the camera's `use_z_index` defaults to True).
  - It returns the list from the first one that is animated, has family updaters, or is a foreground mobject. `begin_animations` splits the moving part from the static part, and `CairoRenderer.play` saves the static part once as a still.
  - Every `wait` brings its own empty `Mobject` (`animation.py` line 160), added at the end of the list and counted as animated.
  - Manim's own `Scene.add_updater` docstring warns of the same thing, in its words: a mobject changed only through a scene updater "might not be updated every frame".
  - The challenger rendered a z-index probe: an arrow added before the driver, with `set_z_index(1)`, turned. I read the sorting in the code; I did not render that probe.
- **The kill test** (`kill-test/`). The rule and the prediction were hashed before the first render (`7b2b15e9…7a43`). The original a94481f0 `sync-arriving.py` froze its eight arrows: fraction 0.00004 between 1 s and 20 s, 0.0 between 20 s and 35 s. The same file with only the driver's two lines moved first did not freeze: 0.043 and 0.038. Fifteen of the sixteen cells came out as predicted. The one miss: the swapped R arrow from 0.6 s to 1.0 s read inconclusive (0.0077), where I predicted moving.
- **Where the original's freeze begins** (`noise-v1.json`, my own count, agreeing with the challenger). In the dial row, frames 1 to 8 each differ from the one before by 532 to 759 pixels (the eight steps 0→1 through 7→8). Frame 8 to 9 differs by 2, then by 0. The arrows hold their frame-8 state, t ≈ 0.53 s at 15 fps, after the 0.5 s FadeIn, not their state at `t=0`.
- **Scope:** Manim CE 0.20.1, the Cairo renderer, this scene, and one kill test. The still-background step is inside `if config.renderer == RendererType.CAIRO`. OpenGL was not tried, and neither was 0.22.1.
- **The strip is a simplification.** It shows the four mobjects that matter, in their order. The title, circles, labels and the strip itself come earlier and are painted once too. The wait's empty `Mobject` comes last and is not drawn. The driver is drawn as a dashed box because it has no points and draws nothing.
- **Choices:**
  - one turn in 3 s, clockwise from twelve;
  - one colour for all three arrows;
  - 2000 × 760, scaled by ffmpeg (lanczos) to 1000 wide, at 25 fps so each frame is a whole 40 ms;
  - the Graphite tokens;
  - the name "driver", taken from the original script;
  - the kill test's thresholds (changed if any channel moves more than 16; frozen below 0.1 %, moving above 1 %).
- **Frames where nothing shows:** none is blank. The left arrow is still in all 75 frames on purpose.
- **At phone width** (375 px): the title, dials, arrows and dial labels read. The grey subtitle and the strip's words are small, roughly 7 px (judged by eye on a resize, not measured), so the caption carries both.
- **Words in the picture:** 41.

## Offers for the page

Each is verified by me, with its scope: Manim CE 0.20.1, Cairo, one scene and one kill test.

1. **`Shop/Manim CE.md` line 197, "never reach the render".** In the original sync-arriving script, the arrows changed from the driver's updater did not reach the render. With only the driver's two lines moved ahead of them, they did. So "never" is too strong for 0.20.1 under Cairo. What decides it is whether the changed mobject stands after the first animated or updater-carrying mobject in the z-index-sorted list. Fixes that work:
   - `always_redraw` (rendered here);
   - adding the driver first (rendered here);
   - a higher z-index (read in the source; rendered by the challenger, not by me);
   - the arrow's own updater (read in the source; it is the pattern in `Kuramoto Coupling/two-phasors-uncoupled.py` lines 81–84. In the kept render committed beside that script (`two-phasors-uncoupled-manim.mp4`, commit 6d4de06c), both arrows stand at different angles at 2.0 s and 2.4 s, judged by eye. That the render came from this exact version of the script rests on their sharing a commit, not on a re-render).
2. **Line 197, "freeze at `t=0`".** In that script the arrows froze in their frame-8 state, about 0.53 s, after the 0.5 s FadeIn redrew everything. Tuning item 3 says "at their `t=0` positions" too.
3. **Tuning item 3's cause**, "re-extracts geometry only for mobjects whose `become()` is called or whose factory is wrapped by `always_redraw`". The 0.20.1 source has no such rule. The cause is the still background painted at the start of each play or wait. Commit `071ae3b7`'s message says the same as item 3.
4. **The same claim outside the page:**
   - `Kuramoto Coupling/sync-arriving.py` lines 104–107: in-place change from a foreign updater "does NOT propagate".
   - `Shop/Manim CE/tests/test-plan.md` line 60: "silent freeze of mutated mobjects", with `always_redraw` as the fix.

   Both are true of that script's order, not as a rule.
5. **Until line 197 changes, the rich face and the text disagree, and the text wins.** The piece is placed as a proposal; whether the page changes is Loudon's call.
6. **For the bench, not the page:** `node Shop/shop.mjs check` reads `provenance.json` only in each file's own folder and matches by bare filename. Outputs in a subfolder (here, the twelve under `kill-test/`) always show as "nothing says what made it", though their hashes match. All 20 recorded output hashes in this folder match, checked by hand.

## Leaking in

[[Kuramoto Coupling]]. The kill test re-renders that page's first `sync-arriving.py` (a94481f0). The sentence tested is in its present source, lines 104–107: "mutating-in-place via Arrow.put_start_and_end_on() inside a foreign updater does NOT propagate to the scene's render path in Manim CE 0.20.1."

## Anchor

"in-place point changes to a VMobject made from another mobject's updater"

## Made with

Manim CE (`loop2.py`, `-qh --format png`, 2000×760 at 25 fps in source, caching off) → ffmpeg (scaled to 1000 px, rgb24) → hand: img2webp (libwebp, lossless, 40 ms, loop 0; this Mac's ffmpeg has no WebP encoder) → hand: check2.py. Kill test: Manim CE (`-ql`, twice) → ffmpeg (frames 0, 9, 15, 300, 525) → hand: diff.py.

## Not for the bundle

Only `order-decides-2.webp` travels. These stay in the workshop:
- the first cut (`order-decides.webp`, `order-decides.mp4`, `check.json`, `lines-1.md`);
- `order-decides-2-frame31.png`, `check-2.json`, `noise-v1.json`, `provenance.json`, `challenge.md`, all the scripts;
- the whole of `kill-test/`.
