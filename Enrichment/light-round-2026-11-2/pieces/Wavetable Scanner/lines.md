# Wavetable Scanner: the current waveform line (remake)

*Version 2. The first version, `the-bright-line.*` with `lines-v1.md`, is kept. `challenge.md` holds the challenger's verdict on it (remake).*

**Title:** The current waveform line is the blend being played

**Caption:** The landscape's "current waveform" line is the waveform the worklet is playing. At Position 0.50 on the six-frame centroid-sorted table, it is the halfway mix of frames 3 and 4, shown in the Sketch's own render and laid flat beside those two frames. The amber is the maker's: the instrument draws the line in the same green as frame 6. *(Maker's reading, not the page's: in the opening view, frame 6, the brightest colour, is the ridge nearest you; the camera orbits.)*

**The page's claim (§ Specialists, line 52):** "the line's vertex Y coordinates run the same `(a + fr*(b−a))` math the worklet uses, reading the same `Float32Array`. The audio and the picture cannot drift — they're the same arithmetic on the same numbers."

**The maker's reading, kept apart from it:** in the view the instrument opens on, frame 1 is the farthest ridge and frame 6 the nearest. The page's "back = high-index = brightest" holds only after an orbit.

## What is real and what is a choice

**Real**

- The 3D half is the Sketch's own pixels: `Projects/Wavetable Scanner/wavetable_scanner.html`, unchanged since `7b9f853e`.
  - Drawn by Chrome at device scale 2, which is the instrument's own pixel-ratio cap.
  - three r128 was loaded from its pinned CDN URLs, with no failed requests and no page errors (`v2/render2.json`).
  - The page was steered only through its `window.__wavetable` seam. No sound was started.
- The flat half draws the line's 1024 vertices as the page computed them (`out/cursor-pos050.json`), and frames 3 and 4 as the page decoded them (`out/table.json`).

**Choices**

- **The amber is mine, not the instrument's.**
  - Which pixels are the line came from an on/off difference: the same camera, the same Position, with only `cursorLine.visible` changed. A pixel counts if any channel moved by more than 8 of 255; that rule was written in `diff.py` before the numbers.
  - Those 1,316 device pixels are recoloured `rgb(255,180,60)`, with a 2 px halo of 4,180 pixels blended at 45 %.
  - Outside the halo, the render's pixels are the instrument's. Over it, though, I drew ten SVG elements, listed from `the-current-waveform-line.svg`:
    - three leader lines (to frame 1, frame 6 and the line);
    - two dots (on frame 1 and frame 6);
    - five texts: "frame 1 of 6", "frame 6 of 6", "current waveform line", and the two-line note "amber is the maker's; the instrument / draws it in frame 6's green".
  - Above and below the render, the headline and the whole flat panel are mine as well: the panel label, its three paths and its legend.
  - The pixel count depends on the renderer. I found 1,316 pixels in this Mac's Chrome. The challenger found 1,420 in another Chromium, 1,309 of them shared with mine. Under both renderers the line is the same and the tint finds it.
- **What the picture shows of line 52.** Beside the sentence "the same arithmetic on the same numbers", the picture shows only the drawing's side: the line the renderer computes. The worklet's side is asserted on the face ("being played") and shown only in the check below (`out/worklet_check.json`), not in the picture.
- **Why the tint.** The instrument draws the line `#00ff66` at opacity 1, and frame 6 `#00ff66` at opacity 0.85. Its declared `linewidth: 2` draws 1 px.
  - The line's pixels have mean green 135, against 100 for the ridges within 40 px of it (`v2/diff.json`).
  - Only 38 % of the line's pixels are brighter than the 90th percentile of those ridges. Untinted, it cannot be told from them.
- **The flat line's amber** is mine too, so that one subject has one colour. The dashes and dots on frames 3 and 4 are mine; in the instrument both are solid.
- **Position 0.50** gives an exact half. Any Position between frames places the line between two ridges, so I kept this one.
- **Crop:** device px x 600–1520, y 280–810, scaled ×1.087. Device scale 2 gave cleaner lines than the first version's 1× pixels enlarged ×2.17.
- **The table:** AKWF centroid-sorted, six frames, chosen so that on it the two senses of "brightest" name the same frame.
  - **Colour:** follows index on every table.
    - Luma on sRGB-encoded values: 0.397 → 0.744.
    - Relative luminance: 0.148 → 0.725.
    - Both are from the hex colours, before frame opacity (`v2/colour.json`). The first version printed the luma and wrongly called it "luminance".
  - **Spectrum:** follows only under a centroid sort. On this table the centroid rises at every step: 2.17, 4.93, 7.30, 32.74, 53.86, 65.36 harmonics (`out/centroids.json`).
- **Front and back.** These come from a prediction hashed before the first render (`prediction.md`, sha256 `444d195b…f62c`), judged in `judged.md`:
  - Position 0: the plane is at z −2, camera distance 16.88, area 19,194 px².
  - Position 1: z +2, distance 13.75, area 36,496 px² (`out/measure.json`).
- **The worklet check agrees by construction.** The page's worklet source, run in Node, divided by its gain of 0.55, equals the drawn line to 5.4e-8, both at the vertices and between them at 220 Hz (`out/worklet_check.json`).
  - It can only catch the blend's two copies, in the worklet string and in `updateCursor`, drifting apart. A positive control that picks frames by rounding fails by 1.19.
  - It is the worklet's output, before the page's GainNode (1.0) and DynamicsCompressor (threshold −3 dB, knee 6, ratio 12). Neither is modelled.
- **The page's "brighter" line** is brighter than frames 1 to 5 and the same colour as frame 6, on every table.
- **At phone width (375 px)** the amber line and the labels read, but the two-line note under "current waveform line" (17 px in the 1000 px picture, 375/1000 of that on a phone) does not. The caption carries the same words (`v2/look-375.png`).
- **Words in the picture:** 47.

## Not a sound

The challenger offered a sound as optional, and I did not make one. A held blend at Position 0.50 sounds like a sustained tone. It cannot put "the picture is the sound" to the ear, because a listener cannot hear that a waveform matches a drawing. The check above is where that sameness is shown. A sound would also be one more unheard thing.

## Leaking in

None. Beside [[1D Wavetable Scanning]]'s "switch or scan": that piece is a five-step player on the same six frames. It asks what blending does to the sound that picking cannot. This piece is a still of the scanner's own landscape. It asks where the line in that picture comes from, and it has no sound and nothing to operate.

## Anchor

"they're the same arithmetic on the same numbers" (§ Specialists, line 52)

## Made with

hand: Wavetable Scanner Sketch (its own render and worklet) → Three.js → Web Audio Worklet (the check) → hand: `diff.py` (the difference and the tint) → Drawn SVG.

## An offer for the page: "brightest at the back"

**What happened.** The page, its gotchas file, both instrument pages and the Three.js card say the brightest frame sits at the back. The code puts the last frame, which has the brightest colour by index (and on a centroid-sorted table the brightest sound), at z = +2. The opening camera is at (8, 5, 12), so that frame is the nearest ridge. Two renders measured this; it holds for the opening view only, since the camera orbits. The fog comment has the same reversal: the fog dims the far frames, and those are the low-index ones.

**Every line, checked by `git grep` and by reading each one:**

- `Projects/Wavetable Scanner.md`:
  - 39: "brightest at the back under a centroid sort"
  - 52: "back = high-index = brightest under centroid sort"
- `Projects/Wavetable Scanner/Wavetable Scanner — gotchas.md` 74: "frames laid out along Z, brightest at the back"
- `Projects/Wavetable Scanner/wavetable_scanner.html`:
  - 13–14, header comment: "the brightest frame at the back"
  - 137–138, the lead every user reads: "the brightest at the back, the dullest at the front"
  - 404–405, comment: "distant (high-index) frames recede … brightest-back convention"
  - 484, comment: "front .. back, conceptually back = brightest at end"
- `Projects/Wavetable Scanner/wavetable_scanner_study.html`:
  - 13–14, header comment
  - 141–142, lead
  - 1076–1077, comment
  - 1214, comment. The challenger's 1213 is the blank line above it.
- `Shop/Three.js.md` 172: "back = brightest under centroid sort"

**Lines that are already right:**

- Sketch 383: "back-to-front = first-to-last frame"
- Study 1055: the same
- `Projects/Wavetable Scanner/piece/tour_live.src.html` 169: "first frame at the back"

`wavetable_synth.html` and the plugin have no match.

**What "the brightest" means.** The code's colour ramp follows frame index on every table. The spectral sense holds only for a centroid-sorted table. Either fix is open:

- Say "nearest" in the words.
- Flip the ramp or the camera in the code.

That choice is the project's.

## Not for the bundle

- The folders `out/` and `v2/`.
- `prediction.md`, `prediction.sha256`, `judged.md`, `challenge.md`, `lines-v1.md`.
- The scripts and `jobs.json`.
- The first version, `the-bright-line.*`.

Only `the-current-waveform-line.png` (or its `.svg`) travels.
