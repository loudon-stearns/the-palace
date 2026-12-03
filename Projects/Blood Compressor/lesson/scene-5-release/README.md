# Scene 5, rendered — release, the body is honest about its return

The lesson's release scene, rewritten around what the plugin measures and rendered as one take, the scene after the attack scene (`../scene-4-attack/`). The script's Scene 5 (`../../Blood Compressor — script — radio-play-lesson.md`) and `scene.json` hold the same lines; change both together.

**Listen:** `scene-5-release.m4a`, 4 min 2 s. The same three Kokoro voices (NARRATOR af_bella, BODY am_adam, ENGINEER am_michael) and six two-bar demos through Blood Compressor's own engine.

What changed from the May draft: the body said "I do not pump." The plugin's release goes down to 5 ms, faster than any muscle lets go, and at 40 ms it pumps. So the body now says it could never let go that fast, and that the knob can take it there anyway.

## What the demos measured

Release is heard between the hits, so the loop is the drum beat with a quiet held chord under it (A minor seventh, four sines, −26 dBFS peak). Threshold −30 dB, ratio 10, attack 30 ms, body knobs off. Each demo is brought to the same average level. The squeeze is the plugin's own gain probe over the kept two bars.

| demo | setting | deepest | swing | still held before each hit |
|---|---|---|---|---|
| bypass | — | — | — | — |
| r40 | release 40 ms | −17.8 dB | 17.7 dB | 1.9 dB |
| r300 | release 300 ms (default) | −18.2 dB | 13.6 dB | 7.4 dB |
| r1500 | release 1.5 s | −19.2 dB | 6.3 dB | 14.9 dB |
| sigh | release 600 ms, curve +1 | −18.3 dB | 12.2 dB | 8.0 dB |
| hold | release 600 ms, curve −1 | −19.4 dB | 5.3 dB | 16.0 dB |

The curve pair is the scene's point about program-dependent release: one release time, and the depth of the squeeze decides how long it lasts (the time is scaled by 2^(−curve × (depth − 6 dB) / 6 dB), between a quarter and four times).

## Files

- `demos.py` renders the six demos into `demos/` through `plugin/check/engine_check`, and writes `demos.json` and `squeeze.npz` (one bar of each squeeze, every fourth sample).
- `render.py` reads `scene.json` and the demos, voices each line with Kokoro (seed 15), and writes `scene-5-release.wav` (stays on this Mac), `scene-5-release.m4a` and `render.json`. Run it with `~/.venvs/kokoro/bin/python`.
- `picture.py` draws `letting-go.png`: one bar of the squeeze for five releases. Run it with `~/.venvs/palace-vital/bin/python`.

## Checked, and not

Checked: Whisper (large-v3-turbo) read the take back and every line came back as written; it repeated the last line once, which the audio does not (the take ends 0.8 s after it). The take is −22.7 LUFS, −1.1 dBTP. ENGINEER was held under −2 dBFS peaks, so it reads 1.5 dB quieter than the other two (−23.5 against −22.0 LUFS).

Not checked: nobody has heard it. In the picture the sigh at 600 ms traces almost the same line as plain 300 ms: on this loop the curve mostly changes how fast the wall lets go, not a shape the eye can tell apart; whether the ear hears a sigh is open. The 40 ms release still takes about half a second to open fully from 18 dB, so "release time" here is not the time to let go. The exhale is a placeholder made from filtered noise, not the cue sheet's Stable Audio sound. The heartbeat return and the transition flutter are in the script, not the take.
