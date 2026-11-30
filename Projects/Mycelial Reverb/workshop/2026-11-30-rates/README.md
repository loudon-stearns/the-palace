# The dish at 44.1, 48 and 96 kHz

2026-11-30, steward cycle 3. Until today only 48 kHz had been checked. A DAW session can run at any rate, so two questions: is the C++ port still exact at other rates, and what does the rate do to the room?

## The port, at every rate

`plugin/check/gate.mjs` now takes `--sr=<rate>` and runs every case, in both engines, at that rate. The full run at 44.1 kHz and at 96 kHz passes every case with a largest difference of 0, the same as at 48 kHz (`plugin/out/gate-output-44100.txt`, `gate-output-96000.txt`). The 48 kHz run, repeated today, matches the 2026-11-10 report number for number.

## The room, at every rate

`rates.cpp` runs the dish the way the plugin does (`Dish`, fed every 512 samples), with carry 3 s and wetness 0.25. Eight spores (seeds 41–48) are each fed 30 s of the check script's plucked notes. Every room is measured from its impulse response with growth held. The rows are in `rates.jsonl`, the summary in `summary.txt`.

**A room saved at one rate keeps itself at another.** Grown and saved at 48 kHz, then reopened at 44.1 and 96 kHz the way the plugin loads a state: the same threads and the same loops in all eight. Every thread comes back within half a sample of its drawn length, which is the most rounding can do. RT60 moved by at most 1.4%.

**The same spore grown fresh at another rate grows a different room of the same kind.** Only 2 of the 8 seeds grew the same number of threads at all three rates, and both of those had filled the dish (170). Seed 47 grew 170 threads at 44.1 and 48 kHz and 115 at 96 kHz. The kind of room holds: the mean thread is 9.5 ms at every rate, and RT60 sits between 2.0 and 2.5 s at every rate. The means (2.12, 2.19, 2.27 s) drift upward with the rate, but by less than the spread across seeds, and eight seeds cannot tell that drift from chance.

Why they differ: a thread's length is its drawn length rounded to whole samples, and the rounding falls differently at each rate. So the energy each thread carries differs in its last digits, a tip's growth credit crosses 1 a block earlier or later, and from there the random draws go to different tips. The growth rule is the same at every rate. What it grows depends on the order of small events.

What it means for a player: a dish you grew is safe in the session at any rate. A new spore with the same seed at another rate is a new room.

**One thing not to read from the numbers.** `washMs`, when half of all samples in a 10 ms window carry an echo, comes later at 96 kHz even for the same reopened room (45–60 ms against 40–50). That comes from the measure, not the room. The echoes per second are the same, and there are twice as many samples to fill. Echo density across rates has to be counted per second, not per sample.

Also seen, not chased: at carry 3 s the measured RT60 is 2.0–2.5 s. Carry sets each line's loss. The soil's lowpass and the 0.8 at each dead end take more on top of it.

## Not done

Nobody has heard the dish at any rate. 88.2 and 192 kHz were not run. The probe's food is resampled by generating it at each rate, not by resampling one file.

```
clang++ -std=c++20 -O2 -ffp-contract=off -I ../../plugin/src -I "../../../VST Template/machinery/src" rates.cpp -o /tmp/rates && /tmp/rates > rates.jsonl
```
