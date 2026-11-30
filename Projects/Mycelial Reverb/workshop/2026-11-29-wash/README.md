# Does the tail turn to a wash sooner as the colony grows?

Workshop for the plan's open finding, 2026-11-29, steward cycle 1. Everything here runs the plugin's engine, `plugin/src/Algorithm.h`, read and not changed.

## The answer

**Yes, once, and then no.** The wash arrives when the colony stops being a tree, at about 25 threads. After that, growing makes the tail longer but not thicker at the start.

- Time until half of all samples carry an echo, median of 12 colonies (seeds 21–32, the piece check's): 240 ms at 10 threads, then 115, 108, 122 and 115 ms at 25, 60, 110 and 170 threads, and 118 ms frosted. From 10 to 170 the wash came sooner in 12 of 12 colonies. From 25 to 170 it came sooner in 7 and later in 5.
- Over the same growth RT60 goes 0.92 → 1.34 → 1.79 → 2.06 → 2.22 s, and 2.66 s frosted (the piece check's medians).
- The median thread stays about 9.1–9.4 ms long at every stage. The colony grows by adding threads, not by lengthening them, so the time an echo takes to reach the next junction stays the same.

## Why the tree stops at half

A colony without a loop is a tree. In a tree, every path from the spore back to the spore walks each thread out and back, so its length is an even number of samples. Every echo the spore hears lands on an even sample. With damping off the echo density climbs to exactly 24,000 a second, half of 48 kHz, and stays there (`curves.jsonl`: odd-sample arrivals 0 in all 24 colonies at 3 and 10 threads).

The odd slots open in one of two ways (`parity.txt`): a loop whose length in samples is odd, or a fruiting body coming up at a node an odd number of samples from the spore. At 25 threads they had opened in 10 of 12 colonies. Seed 22 had a loop by then, but an even one. From 60 threads up they had opened in 12 of 12.

So the piece check's "sooner in 10 of 12 from 10 threads" was mostly the tree becoming a graph. Its measure (Abel & Huang echo density on the damped output) splits 5 and 7 on this rerun of the same comparison, because damping colours the tail into a ringing that the measure reads as dense.

## How it was measured

`wash.cpp`: one click at the way in, through the grown network with **damping off**, so every thread is a pure delay and gain and every echo is a separate sample.

- **Echo density:** the samples in each 10 ms that carry an echo within 60 dB of that window's loudest.
- **Readings:** the first time density reaches 2,000 and 24,000 a second, and Abel & Huang's measure (20 ms window, at least 0.9 for 50 ms).
- **Ears:** each reading is taken twice, with the engine's own listening points and with the spore alone, so more ears can't pass for more mixing. The spore alone reaches half-dense about 45 ms later (160 against 115 ms at 170 threads).
- **Settings:** carry 3 s, tips 0.8, grown on the gate's food phrase. Frosted means frosted until nothing dies.

## Files

- `wash.cpp` — the measurement. `clang++ -std=c++20 -O2 -ffp-contract=off -I ../../plugin/src -I "../../../VST Template/machinery/src" wash.cpp -o /tmp/wash`, then `/tmp/wash` (rows), `/tmp/wash curves` (density curves and parity), `/tmp/wash wav <file>` (raw float32 clicks).
- `summarize.py` — `wash.jsonl` to `summary.json`: medians and paired counts.
- `figure.py` — draws `wash.png` and `wash.svg` in the Shop's Matplotlib house style. Use `/usr/local/bin/python3`, which has matplotlib. The PNG is byte-identical on rerun.
- `four-clicks.wav` — seed 21: one click at 10 threads, 25, 170, then frosted. 2 s each with a half-second gap, house damping 0.25, one gain over the file (+12.8 dB, peak −1 dBFS). Mono.

## Not settled

- **The ear.** Whether "half-dense at 115 ms" is when a listener hears a wash. Nobody has heard `four-clicks.wav`.
- **Damping.** With damping on, each thread's lowpass smears the even-sample lattice. Whether the tree's half-empty lattice is audible at the house settings is not tested. With damping off, an ear that hears only even samples has a spectrum that mirrors itself above 12 kHz. That is arithmetic, not a measurement.
- **Rates.** Only 48 kHz.
