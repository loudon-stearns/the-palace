# Wavetable Scanner — the bright line

**Title:** The bright line is the blend being played

**Caption:** The landscape's bright line is the waveform the worklet is playing. At Position 0.50 on the six-frame centroid-sorted table it is the halfway mix of frames 3 and 4, shown in the Sketch's own render (above) and laid flat beside those two frames (below).

**The page's claim (§ Specialists):** "the line's vertex Y coordinates run the same `(a + fr*(b−a))` math the worklet uses, reading the same `Float32Array`."
**The maker's reading, not the page's (from the code and this render, opening view only; the camera orbits):** frame 6 is the ridge nearest you and frame 1 the farthest. The page says "brightest at the back"; in the view the instrument opens on, the brightest colour (and, on this sorted table, the brightest sound) is at the front.

## What is real and what is a choice

- **Real:** the 3D part is the Sketch's own pixels (`Projects/Wavetable Scanner/wavetable_scanner.html` as committed at `7b9f853e`), drawn by headless Chrome with three r128 loaded from its pinned CDN URLs (`out/measure.json`: revision 128, no failed requests, no page errors). The page was steered only through its `window.__wavetable` seam. The Engage overlay was hidden, not clicked, so no sound was started. The flat panel draws the cursor line's 1024 vertices as the page computed them (`out/cursor-pos050.json`) and frames 3 and 4 from the table as the page decoded it (`out/table.json`).
- **Choices:**
  - The table: AKWF centroid-sorted, 6 frames. Few frames so the ridges can be told apart, and sorted so the two senses of "brightest" agree on it.
  - The position: Position 0.50, so the blend is an exact half.
  - The crop: x 300–760, y 140–405 of a 1050 × 520 canvas, enlarged ×2.17 with no smoothing, so each 1 px line shows about 2 px wide.
  - The HUD is hidden.
  - Label placement and leader lines are mine. Dashed and dotted are mine; in the instrument both neighbour frames are solid.
  - The view is the opening camera, (8, 5, 12), with no orbit.
- **Two senses of "brightest":**
  - Colour: the ramp runs by frame index on every table, from `#2d7a3d` for frame 1 to `#00ff66` for frame 6 (luminance 0.397 → 0.744, `out/measure.json`).
  - Spectrum: this only holds under a centroid sort. On this table the spectral centroid rises at every step: 2.17, 4.93, 7.30, 32.74, 53.86, 65.36 harmonics (`out/centroids.json`, FFT magnitude, DC removed). On a table in file order, the brightest colour and the brightest sound need not be the same frame.
- **The front/back reading** comes from a prediction written and hashed before the render (`prediction.md`, sha256 `444d195b…f62c`), judged in `judged.md`:
  - Plane at z −2 for Position 0: centre (579, 233) px, 19 194 px², camera distance 16.88.
  - Plane at z +2 for Position 1: centre (458, 293) px, 36 496 px², camera distance 13.75.
  - The Position 1 plane is nearer, lower-left and larger.
- **The worklet check (`out/worklet_check.json`) agrees by construction:**
  - The page's worklet source, run in Node at Position 0.5, divided by its gain of 0.55, matches the drawn line to 5.4e-8 at the vertices, and to 5.4e-8 between them at 220 Hz.
  - What it can catch: the page keeps the blend in two places (the worklet string and `updateCursor`), and an edit could let those copies drift. A positive control does exactly that (frames picked by rounding instead of flooring) and fails by 1.19.
  - So it is a test of the code's two copies, not of sound.
  - It is the worklet's output, not what reaches a speaker. The page then runs a GainNode (1.0) and a DynamicsCompressor (threshold −3 dB, knee 6, ratio 12, attack 3 ms, release 180 ms). These are not modelled, and nobody has listened.
- **A stranger's stumble, owned:** in the 3D part the bright line is the same colour as frame 6 (both the accent). In the tangle it is hard to follow by eye; the leader line points at one of its points, and the flat panel below is where it reads.
- **Phone width:** at 375 px the labels are about 9 px tall, and "frame 1 · dimmest colour" (drawn in the dimmest ridge's colour) is the hardest to read (`out/look-375.png`).
- **Words in the picture:** 40.

## Leaking in

None.

## Anchor

"see all its frames as a 3D ridge-landscape"

## Made with

hand: Wavetable Scanner Sketch (its own render and worklet) → Three.js → Web Audio Worklet (the check) → Drawn SVG.

## Not for the bundle

`out/` (`pos0.png`, `pos1.png`, `still.png`, `still-375-native.png`, `look-375.png`, `measure.json`, `cursor-pos050.json`, `table.json`, `worklet_check.json`, `centroids.json`), `prediction.md`, `prediction.sha256`, `judged.md`, the scripts and `jobs.json`. Only `the-bright-line.png` (or its `.svg`) travels.
