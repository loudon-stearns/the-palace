# Coupling and the spike's shape

The Coupling knob promises that 0.5 is the edge of the lock on any note (`../README.md`). Its model of the lock point was fitted across notes, spreads, leak, spike length, refractory time, crowd size and sample rate, but not across the spike's own shape. This folder checks the other spike and recovery knobs.

`edge.cpp` holds every knob at its default except one, holds a note on a crowd of 32, and turns Coupling in 41 steps from 0 to 1. At each step it lets the crowd settle for three seconds, then reads its agreement for two. It reports the knob where agreement first passes 0.5, and the agreement at 0.25, 0.5 and 0.75. `cases.txt` lists the 57 runs: A1, A2 and A3, each with Na rise share 0.05–0.95, Spike peak 1.05–3, Undershoot −0.8 to −0.01, Recovery damping 0.05–2, and Gating 1.

## What it found (`edge.tsv`, before the fix)

- **Na rise share was the one that broke the promise.** A short sodium rise (0.05) locked the crowd at a quarter turn, 0.27–0.29. A long one (0.95) waited until 0.58–0.65. The model divides by the rise length in samples, on the idea that each sample of rise is one sample of kick. The crowd needs less than that: the lock point follows (share / 0.3)^0.22 on top of the model, fitted by least squares across the three notes.
- **Spike peak and Gating change nothing**, to the third decimal. The kick is added to the charge whatever height the spike reaches, and Gating shapes only the sound.
- **Undershoot and Recovery damping move it a little.** A deep undershoot (−0.8) locks early, at 0.37–0.48, and heavy damping (2) late, up to 0.59, because both change how long the recovery takes and so how much charge is left to pull. Both stay near the 0.4–0.6 band, so the model leaves them alone.

## The fix (0.2.1)

`Algorithm.h`, `reference/sketch.py` and `web/engine.js` multiply the predicted lock by `pow(riseShare / 0.3, 0.22)`. At the default 0.3 that is exactly 1, so nothing at default changes. `edge-after.tsv` is the same 57 runs afterwards: across every rise share the edge sits at 0.40–0.53. `coupling-edge-by-shape.png` (drawn by `draw.py`) shows both.

Build: `clang++ -std=c++17 -O3 -DNDEBUG -I../../src -I"../../../../VST Template/machinery/src" edge.cpp -o edge`, then `cat cases.txt | xargs -P 8 -L 1 ./edge > edge.tsv`. The binary isn't kept.

## Not checked

- Only at 44.1 kHz, with a 1 ms spike, and one knob moved at a time. A short rise combined with a short spike or a high note wasn't tried.
- Nobody has turned the knob by ear.
