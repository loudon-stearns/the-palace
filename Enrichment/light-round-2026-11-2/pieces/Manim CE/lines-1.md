# The order decides

**The piece:** `order-decides.webp`, a 3.0 s loop of 75 frames at 40 ms, 1000 × 380, lossless, 396,856 bytes (`check.json`).

## Caption

Watch the left arrow: it never moves. In one render of one scene, all three arrows run on one clock, and the left and middle ones are turned in place by the same function, called from another mobject's updater (the driver). The only difference between those two is where each sits in the scene's list.

- **The page says** (§ Gotchas, Animating): in Manim CE 0.20.1, in-place changes made from another mobject's updater never reach the render, and the fix is `always_redraw`.
- **This maker found**, in 0.20.1's own source (`scene.py`, `get_moving_mobjects` and `begin_animations`) and in this one scene: at the start of each play or wait, Manim paints once, as a still background, every mobject that comes before the first one in the scene's list that is animated or carries an updater. An arrow added before the driver is painted into that still; one added after it is redrawn every frame. `always_redraw` (right) works too.

## What is real and what is a choice

- **Same clock, same code: true by construction.** There is one scene (`loop.py`, `OrderDecides`) and one render. One function, `drive`, advances one clock and calls the same `turn()` on the left and middle arrows. The right arrow is an `always_redraw` factory that calls the same `tip()` from the same clock.
- **Measured in the WebP after assembly** (`check.json`):
  - The left arrow differs from frame 0 in **0 of 75** frames.
  - The middle and right arrows turn a full circle. Their angles stay within **0.9°** of each other in every frame.
  - Each step is 4.46–5.09° by the measure used (the centroid of the amber pixels), against 4.8° by construction, so the spread is the measure's noise.
  - The step across the seam, from frame 75 back to frame 1, is 4.76° and 4.81°, the same as any other step, so the loop has no seam.
- **The test that could have killed the claim** (`kill-test/`). The rule and the prediction were written in `kill-test/prediction.md` and hashed (SHA-256 `7b2b15e9…7a43`) before the first render. Then two renders at `-ql`:
  - the original a94481f0 `sync-arriving.py`, byte for byte;
  - the same file with only `driver = Mobject()` and `self.add(driver)` moved before `self.add(row)`.

  Changed-pixel fraction in the crop of the eight dials:

  | frames | original | swapped |
  |---|---|---|
  | 1 s ↔ 20 s | 0.00004 (frozen) | 0.043 (moving) |
  | 20 s ↔ 35 s | 0.0 (frozen) | 0.038 (moving) |

  Every cell came out as predicted but one: the swapped R arrow from 0.6 s to 1.0 s read inconclusive (0.0077, between the two thresholds), where I had predicted moving. The R arrow is short then. All the frames judged are in `kill-test/frames/`.
- **One script, one version, one renderer.** All of this is Manim CE 0.20.1, the Cairo renderer, one scene and one kill test. The still-background step is inside `if config.renderer == RendererType.CAIRO`; OpenGL was not tried, and neither was 0.22.1.
- **"At `t=0`".** In the original, the arrows moved during the first half-second (crop fraction 0.033 between 0 s and 0.6 s) and were still by 0.6 s (0.00002 from 0.6 s to 1.0 s). The FadeIn animates the title, first in the list, so everything was redrawn until it ended. Only frames 0 and 9 were judged, so the exact frame where the freeze starts is not located.
- **Choices**:
  - one full turn in 3 s, clockwise from twelve;
  - one colour for all three arrows, so that only the motion differs;
  - 2000 × 760 rendered and scaled to 1000 wide by ffmpeg (lanczos), 25 fps so each frame is a whole 40 ms;
  - the Graphite tokens;
  - the words "the driver" for the mobject that carries the updater (a name from the original script);
  - the thresholds in the kill test (changed if any channel moves more than 16; frozen below 0.1 % of the crop, moving above 1 %).
- **Frames where nothing shows.** None is blank. The left arrow is still in all 75 frames on purpose; the middle and right move in every frame.
- **At phone width** (375 px): the dials, the arrows, the title and the three labels read. The grey subtitle is small, roughly 7 px tall (judged by eye on a 375 px resize, not measured), and will be hard to read, so the caption carries it.
- **Reproducible**: on a rerun, `order-decides.mp4` and both kill-test MP4s came out byte-identical, and so did the WebP.

## Leaking in

[[Kuramoto Coupling]]. The kill test re-renders that page's own first `sync-arriving.py` (commit a94481f0), the render in which the frozen arrows were found. The sentence borrowed is from its present source, `Kuramoto Coupling/sync-arriving.py` lines 104–107: "mutating-in-place via Arrow.put_start_and_end_on() inside a foreign updater does NOT propagate to the scene's render path in Manim CE 0.20.1." The piece does not repeat that sentence; it tests it.

## Anchor

"in-place point changes to a VMobject made from another mobject's updater"

## Made with

Manim CE (loop.py, `-qh`, 2000×760 at 25 fps in source, caching off) → ffmpeg (frames scaled to 1000 px) → hand: img2webp (libwebp, lossless, 40 ms, loop 0; this Mac's ffmpeg has no WebP encoder) → hand: check.py. Kill test: Manim CE (`-ql`, twice) → ffmpeg (frames 0, 9, 15, 300, 525) → hand: diff.py.

## Not for the bundle

Only `order-decides.webp` travels. These stay in the workshop:
- `order-decides.mp4`, `check.json`, `provenance.json`, the scripts;
- the whole of `kill-test/`, including its two MP4s, its frames, `render.log`, `first-run-hashes.txt` and `first-run-kill-test.json`. The renders are of a Kuramoto Coupling source.
