# How far Gating reaches

Last cycle left Gating checked at one note, with one fitted spike. Three things were open: at the default 1 ms spike the eased rise is only 13 samples long, so would it still work at high notes and very short spikes, and what does it cost? This folder measures the installed engine (`../../../plugin/src/Algorithm.h`, 0.2.0) at six notes, seven spike lengths and three sample rates, with every other knob at its default.

## What it found

- **The number of samples doesn't matter; the spike's length in milliseconds does.** A lone neuron at A2 was rendered at 44.1, 48 and 96 kHz with the spike swept from 0.1 to 2 ms, so the eased rise got anywhere from 1.3 to 58 samples. All three rates lie on one curve (`reach.png`, left). Drawing the spike from the moment the charge actually crossed threshold, between samples, holds up even when the rise is one sample long.
- **Gating tilts the spectrum around a pivot set by the spike's length:** about 4 kHz for a 1 ms spike, 16 kHz for a quarter-millisecond one. Above that point Gating 1 is 6 to 8 dB quieter, and in the two octaves just below it is about 4 dB louder. The tilt is the same at every length and rate (`reach.png`, right; `scaled.json`). The quintic's middle is steeper than a straight line, and the extra lands just below the pivot.
- **So Gating darkens long spikes and brightens short ones.** Measured above a fixed 4 kHz, a lone neuron gets 10 dB quieter at a 1.1 ms spike and about 19 dB quieter at 2 ms. It gets 2 to 4 dB brighter between 0.1 and 0.3 ms, because there the region an ear hears as fizz is the part Gating lifts (`crossover.json`). The dip near 0.6 ms is a lobe of the spike's spectrum passing 4 kHz.
- **High notes.** When the spike and the refractory time fill the whole period, the neuron runs at its own top rate, not the note, and Gating takes off only about 2 dB above 4 kHz. The corner left there is the one-sample charge between recovery and threshold, which Gating doesn't ease (`reach.json`, A4 to A6 and A3 at 5 ms). This is the same wall the Coupling knob hits.
- **The crowd behaves like the lone neuron.** A crowd of 32 at the default Coupling shows the same cuts within a dB or two, and the measured pitch is identical at Gating 0 and 1 everywhere it could be measured.
- **A tiny overshoot.** When the charge arrives steeply (three times the straight rise's slope, the cap), the rise curve peaks 0.0066 above the spike peak, about 1.3 % of the rise. It happens only at Gating above 0, inside the output's level evening, and is too small to hear.
- **Cost: about a tenth more.** 64 neurons go from 1.99 % to 2.21 % of one core at 44.1 kHz, and from 4.2 % to 4.6 % at 96 kHz (`bench-gating-0.tsv`, `bench-gating-1.tsv`, best of five 3-second runs on this M1 Max).

## Listen

`gating-reach.m4a` (9 s; the wav beside it stays on this Mac): one neuron at A2, a 0.25 ms spike at Gating 0 then 1, then a 2 ms spike at Gating 0 then 1, two seconds each. The first pair should get harsher, the second smoother.

## What it suggests

Gating is the squid's smoothness, and on long spikes it does what the name says. On spikes shorter than about half a millisecond it does the opposite to the ear. A gentler ease, with a middle less steep than the quintic's, would trade some of the cut up high for less lift just below. That is a matter of taste, so it waits for someone to listen. Nothing in the plugin changed this cycle.

## Not checked

- Nobody has heard it.
- Only the default knobs besides Spike length; Na rise share, Peak and Undershoot change the corners' size and weren't swept.
- CPU inside Live, and on any other Mac.

## Files

`render.cpp` (the engine at one setting, raw float32, and the gated voltage's highest point), `reach.py` (notes × spikes × crowd), `crossover.py` and `scaled.py` (the fine sweep, then measured against the pivot), `bench-gating.cpp` (`../../../plugin/bench/bench.cpp` with Gating as an argument), `listen.py`, `plot.py`. Build the two C++ tools as their first lines say; run the Python under `/usr/local/bin/python3`, `crossover.py` before `scaled.py`.
