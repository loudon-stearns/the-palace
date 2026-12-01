---
title: "Manim CE — rich — the order decides — what is real"
born: 2026-12-01
links:
  - target: "[[Manim CE]]"
    type: connects-to
    label: rich-face-of
forward_vector: "I keep, whole and in the maker's words, what is real and what is a choice in the piece beside me, so a reader of the face can tell a finding from a decision."
---

**What is real and what is a choice**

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

**Leaking in**

[[Kuramoto Coupling]]. The kill test re-renders that page's first `sync-arriving.py` (a94481f0). The sentence tested is in its present source, lines 104–107: "mutating-in-place via Arrow.put_start_and_end_on() inside a foreign updater does NOT propagate to the scene's render path in Manim CE 0.20.1."
