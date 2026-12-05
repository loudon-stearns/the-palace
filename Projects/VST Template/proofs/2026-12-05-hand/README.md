---
title: "A hand on the loom — proof, 2026-12-05"
born: 2026-12-05
---

# A hand on the loom

Loudon, after playing Frustration in Live on 2026-11-03: "I'd also be curious about draggin a mouse across the loom adn what that could do." The plan carries it as an open question, outside what finishes the move that gives Frustration keys and modulation. This proof is one answer to it. It is a sketch to try, and nobody has played it yet.

## The idea

The loom draws a thread from each outside voice to the partial it pulls. A hand on the loom grips threads. Gripping multiplies those threads' coupling, by up to four times on the thread under the hand and less on its neighbours, in both directions (the voice's pull on the tone and the tone's pull on the voice). Across picks the threads, down toward the rod grips harder, and letting go lifts the hand.

I tried the other way first, a hand that loosens the threads it touches. In the sketch it barely moved the wobble (at Stretch 3e-5, 2.0 Hz became 1.4 to 1.9 Hz wherever the hand lay). Gripping moved it a great deal, so the hand grips.

## What it does

`hand-heal` (14 s, drone, bright, 40 partials, Stretch 3e-5, Coupling 6): torn for three seconds, a full grip on partial 36, the hand slides down to partial 4, then lets go. From the sketch's fundamental:

| when | the hand | mean | wobble (0.5 s windows) |
|---|---|---|---|
| 1–3 s | none | 108.90 Hz | 2.11 Hz, torn |
| 4–8 s | full grip on partial 36 | 107.90 Hz | 0.18 Hz, held |
| 9.5–11 s | sliding down | 109.39 Hz | 1.25 Hz |
| 11–12.5 s | on partial 4 | 109.36 Hz | 2.42 Hz, torn |
| 12.8–14 s | let go | 108.93 Hz | 2.03 Hz |

So the hand plays the tear. On the top threads it heals the tone and pulls it a hertz flat, because the strongest voices drag the rod. On the low threads it does nothing to calm it.

## What changed

- `plugins/Frustration/src/Algorithm.h`, `reference/sketch.py`: two parameters, **Hand at** (partial 1–96) and **Grip** (0–1), automatable, in a new Hand panel. Each thread's coupling is multiplied by 1 + 3 · grip · exp(−½ ((k − at)/4)²). At grip 0 every factor is exactly 1, so every older path is unchanged to the bit.
- `ui/visualizer.js`: the loom takes the editor's hooks. A press and drag sets the two parameters through them, so it is the knobs moving, with automation and undo. The hand is drawn as a soft column with a bar where the finger presses, and each thread's lock test uses its own gripped coupling. When the hand is up, the glass says "press and drag: a hand on the threads".
- `reference/paths.py`: `hand-under` (6 s, under the edge, the hand sliding and gripping; every sample must match) and `hand-heal` (above). `plugin.json`: the host check moves Grip.

## What was checked

- `./plugin.sh verify`: all gates pass. `hand-under` matches the sketch to 4.4e-8 of peak over all 6 s, which exercises the grip term exactly. `hand-heal` is exact for its first second, then within 0.38 Hz in mean and 0.68 Hz in spread against a 2 Hz gate. The nine older paths pass as before.
- Built, installed, pluginval at strictness 5 and auval pass; the host check passes and hears Grip change the sound (0.64 of peak).
- `ui.py fit`: the eight panels fit at 1000 × 640, 1120 × 700 and 1600 × 1000.

## The pictures and the sound

- `loom-torn-1120x700.png`: drone at Stretch 3e-5, no hand. 3 of 40 threads held, TEARING ±0.68 Hz.
- `loom-gripped-1120x700.png`: the same with a full grip on partial 36. 10 of 40 held, HELD ±0.12 Hz, 108.01 Hz. `loom-gripped-1000x640.png`: a lighter grip at the small size.
- `hand-heal.wav`: the plugin's render of the `hand-heal` path, 44.1 kHz.

## Not checked

- **Nobody has dragged it.** The drag code runs in the browser mock, but no pointer has pressed it there or in the plugin, so whether pointer capture behaves in Live's plugin window is untested. Nobody has heard `hand-heal.wav` either.
- The pictures are the page in Chrome, not the plugin's window: `screencapture` still says "could not create image from display" from this session.
- The grip's strength (4×) and width (4 partials) are my guesses, fixed in code. Either could become a knob if the hand wants it.
