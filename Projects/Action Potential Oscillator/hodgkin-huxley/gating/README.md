# Gating — the squid's smooth spike, as a knob

Last cycle's comparison (`../README.md`) found one place where Hodgkin-Huxley and the plugin's Stage-4 neuron part: above 2 kHz. Stage 4 draws its spike as straight lines meeting at corners, and corners ring on, a fizz the squid's spike doesn't have. The squid's spike is smooth because its channels don't snap open: each gate moves toward open at its own rate, so the voltage turns gradually. **Gating** puts that in the plugin as a knob, in the Spike group, from 0 to 1.

## What it does

- **At 0** the spike is Stage 4's, exactly as before. The default is 0, so every old sound and every old check is unchanged.
- **At 1** the rise eases out of the charge at the slope the charge arrived with and eases into the peak. The fall eases out of the peak and into the undershoot. Each is a quintic whose slope and curvature match at both ends, so no corner is left. The spike is drawn from the moment the charge actually crossed threshold, which falls between samples, so its timing doesn't snap to the sample grid. And the charge, which sets off faster than the recovery was moving, eases in over a few samples.
- **Only the sound is shaped.** The four phases, their timing, the kick each spike gives the crowd and so the lock are the same at any Gating. The crowd's agreement is identical at 0, 0.5 and 1 in every state below.

## What it found (`gating.json`, `gating.png`)

Stage 4 dressed as the squid (`../fit.json`), A2, 10 % rate spread, measured the way `../point.py` measures. The gap is Stage 4 minus Hodgkin-Huxley, averaged over the third-octave bands above 2 kHz.

| state | gap above 2 kHz, Gating 0 | Gating 1 | centroid: squid, Gating 0, Gating 1 |
|---|---|---|---|
| one neuron | +53 dB | +28 dB | 185, 169, 186 Hz |
| scattered | +42 dB | +17 dB | 196, 174, 195 Hz |
| pulling in | +11 dB | −11 dB | 125, 117, 121 Hz |
| locked | +3.5 dB | −14 dB | 154, 148, 160 Hz |

- **A lone neuron loses about 25 dB of fizz, and its brightness lands on the squid's** (186 Hz against 185). Up to about 4 kHz the gated spectrum follows the squid's. Above that the squid falls away faster still: it is smooth to every order, and the gated spike only to the second.
- **In a crowd the gated neuron is now quieter up high than the squid.** The squid crowd keeps a floor near −75 dB above 4 kHz that its lone neuron doesn't have. Last cycle guessed it comes from the kick stepping once per sample in `../hh.c`; this doesn't test that.
- **The shape moves a little too.** The gated spike peaks a fraction of a millisecond later than the straight one and is a little fuller at the top (`gating.png`, left).

## Listen

`squid-stage4-gated.m4a` (28 s, −16.1 LUFS; the wav beside it stays on this Mac): at a lone neuron, a scattered crowd and a locked crowd, two seconds each of the squid, Stage 4 at Gating 0 and Stage 4 at Gating 1, matched for loudness. Then the three lone neurons again with everything below 2 kHz removed. `audition.json` gives every section's start time. `gating-sweep-plugin.wav` is the real plugin: eight neurons at the edge of the lock with a long spike, Gating swept from 0 to 1 over two seconds.

## How it was checked

The knob is in `../../plugin/reference/sketch.py`, `../../plugin/src/Algorithm.h` and `../../web/engine.js`, line for line. A fifth test path (`gating` in `../../plugin/reference/paths.py`) sweeps it. The engine matches the sketch to 3e-8 of peak, and the real plugin's loudness to 0.002 dB, on all five paths. The browser engine matches the sketch to 2.2e-16 on the new path. pluginval at strictness 5, auval and the host check pass (Gating 1 moves the default sound's centroid from 777 to 586 Hz). The browser check still passes. The plugin is 0.2.0 and installed.

## Not checked

- Nobody has heard it.
- The squid comparison is one note (A2) and one fitted spike. How far Gating reaches across notes, spike lengths and sample rates, and what it costs, was measured afterwards in `reach/`: it works at any number of samples, darkens spikes longer than about half a millisecond, brightens shorter ones, and costs about a tenth more CPU.

## Files

`measure.py` (the twelve states; needs `../sweep/` and writes `/tmp/apo_gating/`), `audition.py`, `plot.py`. Run under `/usr/local/bin/python3`.
