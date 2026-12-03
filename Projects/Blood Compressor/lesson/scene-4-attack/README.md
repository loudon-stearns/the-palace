# Scene 4, rendered — attack, a body that cannot see the future

The lesson's attack scene, rewritten around the punch after Loudon's KEEP-PUNCH (2026-11-30: the nerve delay is the character, no lookahead, and the lesson is built around it), and rendered as one take. The script's Scene 4 (`../../Blood Compressor — script — radio-play-lesson.md`) and `scene.json` hold the same lines; change both together.

**Listen:** `scene-4-attack.m4a`, 3 min 40 s. Three Kokoro voices (NARRATOR af_bella, BODY am_adam, ENGINEER am_michael) and five two-bar drum demos through Blood Compressor's own engine.

## What the demos measured

Threshold −36 dB, ratio 10, release 300 ms, body knobs off. Each demo is brought to the same average level, so the ear compares the beat's shape.

| demo | what it is | peaks over the average |
|---|---|---|
| bypass | the beat as it arrives | 14.6 dB |
| floor | attack 5 ms, the nerve's floor | 25.6 dB |
| a80 | attack 80 ms | 21.3 dB |
| a200 | attack 200 ms | 19.3 dB |
| foresight | the floor's own squeeze moved 20 ms earlier: lookahead | 13.7 dB |

`foresight` is not a plugin setting. It applies the squeeze the engine computed at the floor, moved 20 ms earlier, to the same loop: what lookahead would do. The squeeze rebuilds the engine's own output to 3e-8, so nothing else touches the audio. 20 ms came from a scan: moved 10 ms earlier the peaks still stood 20.2 dB over the average (the reflex takes time to reach depth), 15 ms gave 15.4, 20 ms 13.7, 30 ms 13.2.

## Files

- `demos.py` renders the five demos into `demos/` through `plugin/check/engine_check` (the C++ engine, which matches the installed plugin to 5e-8 of peak) and writes `demos.json`.
- `render.py` reads `scene.json` and the demos, voices each line with Kokoro (seeded), and writes `scene-4-attack.wav` (stays on this Mac), `scene-4-attack.m4a` and `render.json` (each cue's start, the loudness). Run it with `~/.venvs/kokoro/bin/python`.
- `picture.py` draws `five-beats.png`, one bar of each demo at the matched level. Run it with `~/.venvs/palace-vital/bin/python`, which has matplotlib.
- `five-beats.png`: the picture.

## Checked, and not

Checked: Whisper (large-v3-turbo) read the take back, and every line came back as written. The take is −23.4 LUFS, −0.8 dBTP. NARRATOR and ENGINEER were held under −2 dBFS peaks, so ENGINEER reads 2.6 dB quieter than BODY (−24.6 against −22.0 LUFS).

Not checked: nobody has heard it. It runs 3:40 against the script's 5:00 slot, and the scenes either side of it haven't been rendered. The zip and thump are placeholders made from code, not the cue sheet's Stable Audio sounds. There is no picture track.
