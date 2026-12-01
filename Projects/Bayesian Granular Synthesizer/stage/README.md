# stage/ — A Chord Is a Hypothesis

Belief Cloud's stage piece: the plan's last move, a Live Set and a short performance for
Loudon Live with the helix on screen. Begun 2026-12-01 (steward cycle 8).

One score, read three ways. Edit `score.json`, then:

```
python3 stage/make-stage.py     # the Live Set, the take through the engine, frames.json
python3 stage/build_stage.py    # stage.html, the take with the helix replayed
```

- `A Chord Is a Hypothesis.als` opens in Live 12: one Belief Cloud track, seven clips with the
  chords, and ten lanes (Device On plus nine knobs). 28 bars at 72 bpm, about 93 s. Silent until
  you press play. Written by the Shop's Live Set writer (`live-set.mjs plugin`, ride in
  `stage.live-set.json`); the writer puts one middle C in every clip, so make-stage.py then
  writes the score's notes into each clip and runs the writer's `check`.
- `a-chord-is-a-hypothesis.wav` is the same score through the C++ engine (Algorithm.h), the rides
  drawn as Live draws them: straight lines between breakpoints in each knob's normalised space.
  Stays on this Mac, out of git. `stage-levels.json` has each section's level.
- `stage.html` plays the take with `plugin/ui/visualizer.js` inlined unchanged, fed the engine's own
  probes at 30 frames a second (`frames.json`) and the knob rides. It loads the take as a blob, so
  seeking works on any server.

## The seven sections

1. Fog: nothing held, the flat prior clicks (2 bars)
2. Evidence: low A alone, then A minor arrives note by note (6)
3. Doubt: the chord (F A C E) stays, Doubt rises to 3 and falls, the belief smears and settles (4)
4. Change of mind: G6, then C major seventh, Time to believe 1 s (4)
5. Lock: Entrain 0 → 1 over C major ninth, Level −4 → −10 dB to cancel entrainment's 7.5 dB (4)
6. Let go: Prior shape and Prior tone rise, the prior is painted A minor pentatonic around A3 (4)
7. Last hypothesis: low A and E over the painted belief, then let go (4)

The section levels stay within 2.6 dB of each other (−21.5 to −24.1 dB RMS). Section 6 peaks highest,
at −3.4 dB, where the painted prior starts to hum.

## Not yet done

Nobody has heard the take or opened the Set in Live. The take is the engine, not the plugin in
Live, so it carries no smoothing or block-wise automation; the plugin was held to the engine's
loudness within 0.19 dB on 2026-11-11. The page replays a render, it doesn't run in the plugin.
