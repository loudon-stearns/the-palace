# Level through the blend — Bent Line

From the level baton of 2026-11-19: blend each partial's level by power, `√((1−t)·a² + t·b²)`, not in a straight line. Done 2026-12-07 (steward cycle 13) in the sketch, the engine, the screen and the dual-wavetable page together.

Level here means power (the sum of the partials' squared amplitudes), not loudness as the ear weighs it.

- `measure.py [--law linear|power]` reads every adjacent pair of frames on every table Bent Line plays and prints what the blend loses against the straight line between the two frames' powers: at the middle (median over pairs) and at the worst point (t from 0.05 to 0.95). `loss-linear.json` is before, `loss-power.json` after (0.000 dB everywhere, by construction).
- `audition.py` plays a Piano A2 chord on the organ wall, A position 0.80 → 1.00 over 10 s, through the sketch under both laws. `level-ab.wav` is before then after, at one gain. `level-trace.png` and `level-trace.json` are the 50 ms power of each. Run with a Python that has numpy and matplotlib (`.venvs/kokoro/bin/python` on this Mac).

## What it found

| table | middle of a pair, before | worst, before |
|---|---|---|
| organ wall, 48 frames | −0.47 dB | −2.06 dB (frames 46–47) |
| piano A2, own levels | −0.03 | −0.86 |
| piano C6, own levels | −0.44 | −2.44 |
| bell, own levels | −0.20 | −13.0 (its last frame fades to near silence) |
| vibraphone, own levels | −0.12 | −8.4 (the same, near the end) |
| singing bowl, own levels | −0.23 | −1.86 |

In the audition the power blend sits up to 1.9 dB above the old one between frames, 0.6 dB on average. Most of the passage's 8 dB swing is the organ frames themselves differing, and that stays.

The large numbers on the bell and vibraphone are where a frame fades toward silence: the straight line through levels makes the fade's power fall as (1−t)², the power blend as (1−t). So their tails now hold a little longer before they go. Nobody has listened to that yet.
