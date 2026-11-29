# Where the crowd locks — the Coupling knob's scale

Loudon, 2026-11-10: "the K parameter must have lots of resolution near locking; so far we have most of the range in the locked range." Measured 2026-11-29: at defaults the crowd was locked from 0.009 of a 0.04 knob, so 78% of the travel turned a crowd that was already one tone. Worse, the lock point moved about three times per octave, landing at 0.003 on A1, 0.01 on A2 and 0.03 on A3. A4 never locked inside the knob at all. No fixed range could be right for the whole keyboard.

## The model

A slow neuron keeps up with the crowd only if the kicks it gets each cycle make up the charge it falls behind by. It falls behind by about (spread × period) samples. A sample of charge at the top of the ramp is worth the slope there: the drive minus the leak, `1/(leakTau(1−c)) − 1/leakTau` with `c = a^m`, `m` = the samples left to charge. A spike gives `riseS` samples of kick. So

    K_lock ≈ 1.5 × spread_eff × period × slope_at_threshold / (riseS × 44100/sr)

`spread_eff = √(spread² + thr_spread² + (0.3 × leak_spread)²)`, because the leak and threshold spreads keep the crowd apart at Rate spread 0 (it locks near 0.002 there). The slope has a floor of `0.012/m`: a membrane whose curve flattens onto threshold still needs a push. `model.py` is the Python form, and `grid.tsv` and `norm.tsv` are the sweeps it was fitted on: the knob held still on each setting, a note held, three seconds to settle, then two seconds of the sync probe read.

## The knob

Coupling now reads 0 to 1, and the engine sets `K = min(0.5, ratio(x) × K_lock)` from the knobs every sample (`src/Algorithm.h`, `reference/sketch.py`). `ratio` is `√(x/(1−x))`, with the top half stretched so x = 1 is 5⅓ times the half-lock, the same depth the old knob reached at defaults. It is flat through the middle and steep at the ends. The default, 0.5, is the edge of the lock.

Measured (`knob.tsv`, 25 settings: notes A1 to E4, spreads 0 to 0.3, leak 1 to 50 ms, spike 0.3 to 3 ms, refractory 1.5 to 6 ms, crowds 1 to 64, 44.1 to 96 kHz): the crowd's agreement passes 0.5 at a knob of 0.4 to 0.6 nearly everywhere. The climb from scattered (about 0.25) to locked (about 0.9) takes the knob from about 0.25 to 0.7, roughly 45% of its travel, where it used to take 15%. `coupling-before-after.png` shows it on three notes.

## Where it doesn't hold

- **The refractory ceiling.** On A4 with the default 1 ms spike and 1.5 ms refractory, the spike and recovery alone are longer than the period. Every neuron fires at its ceiling with no charge left to speed up, so no coupling can lock it. Shorten the spike or the refractory time and it locks again (E4 with a 0.5 ms spike and 1 ms refractory crosses at 0.5). That's the biology, and the page names it: the refractory period is the ceiling on pitch.
- **Very short leaks.** Under about 1 ms the membrane flattens onto threshold and locks at a touch: 0.2 on the knob at 1 ms, any coupling at all at 0.3 ms.
- **Rate spread 0.** A nearly identical crowd snaps into lock instead of climbing, somewhere between 0.1 and 0.6.
- **Wide spreads (0.3 and over)** climb early and level off below full agreement, because the crowd's outliers never join.

- **Spike shape (checked 2026-11-29, `shape/`).** Na rise share moved the lock from 0.27 to 0.65 until the model allowed for it; now 0.40 to 0.53. Spike peak and Gating don't move it at all. A deep Undershoot (−0.8) locks a little early, at 0.37 to 0.48, and heavy Recovery damping (2) a little late, up to 0.59.

## Files

- `sweep.cpp` — the measuring harness (build line at its top). `cases.txt`, `cases-knob.txt` and `lk.txt` are the settings it ran.
- `climb.cpp` — the knob turned from 0 to 1 over 12 s on one note; `coupling-climb-A1-A2-A3.wav` is three of them in turn, and `climb-*.tsv` the agreement every half second.
- `draw.py` — the picture.
