# stage/ — A Chord Is a Hypothesis

Belief Cloud's stage piece: the plan's last move, a Live Set and a short performance for
Loudon Live with the helix on screen. Begun 2026-12-01 (steward cycle 8).

One score, read three ways. Edit `score.json`, then:

```
python3 stage/make-stage.py     # the Live Set, the take through the engine, frames.json
python3 stage/build_stage.py    # stage.html, the take with the helix replayed
/usr/local/bin/python3 stage/render_plugin.py   # the score through the real plugin, held to the take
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
6. Let go: the chord releases; Entrain falls 1 → 0 and Level climbs −10 → −4 dB over the first bar, together, while
   Prior shape and Prior tone rise and the prior is painted A minor pentatonic around A3 (4)
7. Last hypothesis: low A and E over the painted belief, then let go (4)

The section levels stay within 2.6 dB of each other (−21.5 to −24.1 dB RMS); the piece peaks at
−5.8 dB, in section 6, as the painted prior starts to hum.

Until 2026-12-01 (cycle 9) section 6 snapped Entrain to 0 and Level back to −4 dB on its first sample,
while the locked chord was still sounding: a quarter second 4.8 dB louder than the one before, and the
loudest moment of the piece (−3.4 dB) was that snap, not the music. Now the two ride down and up
together over the first bar, so entrainment's 7.5 dB keeps being cancelled as it leaves.

## Through the real plugin

`render_plugin.py` plays the score through the template's Harness in "plugin" mode: the real
`processBlock`, every knob set once per 512-sample buffer through the host-facing parameters (the
way Live's automation lands), the notes as MIDI on their exact sample. On 2026-12-01 it matched the
engine take to within 0.1 dB in every section; 99.5 % of quarter seconds within 0.5 dB, the worst
0.68 dB (in Doubt, whose ride is read only when the belief ticks), waveform correlation 0.999, peak
−5.9 dB against the engine's −5.8. At 128-sample buffers it was closer still. The take
(`a-chord-is-a-hypothesis-plugin-512.wav`, on this Mac only) is what Live should play.

## Not yet done

Nobody has heard the take or opened the Set in Live. The plugin take runs the real processBlock
in a console host, not inside Live: Live's own automation timing, its Limiter on Main and any
latency it adds are not in it. The page replays the engine render, it doesn't run in the plugin.
