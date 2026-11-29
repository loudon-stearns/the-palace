# Hodgkin-Huxley beside Stage 4 — where the detail matters

The page carries a question: where does Hodgkin-Huxley detail stop mattering to the ear? Its guess was that spike shape matters for one neuron and averages out in a crowd. This folder tests that guess. It plays 32 real Hodgkin-Huxley neurons (the squid axon, 1952, at 6.3 °C) beside 32 of the plugin's own Stage-4 neurons, with the Stage-4 knobs fitted to look like the squid's spike.

**Listen:** `hh-vs-stage4-tour.m4a` (23.5 s, −16.1 LUFS; the wav beside it stays on this Mac). At each of four states you hear two seconds of Hodgkin-Huxley, then two of Stage 4, matched for loudness: one neuron, a scattered crowd, a crowd pulling in at the edge of the lock, and a locked crowd. Then both single neurons again with everything below 2 kHz removed, because that is the only place they differ. `tour.json` gives the start time of every section. **Look:** `findings.png`.

## What it found

- **Below about 1.5 kHz the fitted Stage-4 neuron matches Hodgkin-Huxley in every state.** One cycle of each matches to 3.5 % of the spike's height (`fit.json`). The third-octave bands up to 1.6 kHz agree within 6 to 9 dB alone, scattered and locked, and the spectral centroids sit within 25 Hz. The plugin's default spike doesn't look like the squid's (an error of 34 % of the height). The fit needs a slow leak (50 ms), a spike 2.8 ms long that rises for a quarter of it, and almost no undershoot. A squid axon driven to 110 Hz has a shallow undershoot.
- **Above 2 kHz they part, and the crowd closes the gap.** Stage 4 is built from straight lines meeting at corners, and corners ring on: at 5 kHz it sits at −52 dB of the total, and Hodgkin-Huxley's smooth spike at −101. That is about 50 dB, and you hear it as a fizz on the Stage-4 neuron. In the locked crowd the gap is 5 dB (−70 against −75). The members fire a few samples apart, the corners blur, and the blur acts as a lowpass on spike shape. So the page's guess is half right. A crowd averages away the fine detail of the spike, the corners. It keeps the broad shape, which sets the colour below 1.5 kHz in every state.
- **The lock has the same shape in both.** Measure coupling as a multiple of the point where each crowd half-locks, and the two synchrony curves lie on top of each other (right panel). Hodgkin-Huxley half-locks at a kick of 29 µA/cm². Its phase response is two-sided, with inputs that can delay a spike as well as hurry it, but that doesn't change how the crowd pulls in. Both crowds also go darker at the edge of the lock: the centroid falls from about 175 Hz to about 120 Hz, then rises again as they lock.
- **Hodgkin-Huxley has a lowest note, and temperature moves it.** A squid neuron can't fire slowly. Below its onset it doesn't fire at all, and at its onset it jumps straight to 55 Hz (at 6.3 °C). Between 0 and 200 µA/cm² it reaches 55–148 Hz at 6.3 °C, 134–350 Hz at 16 °C and 311–597 Hz at 25 °C. Warming the axon transposes it up, about an octave and a third for each 10 °C. The plugin's neuron has no floor. This one does, and the floor is a mechanism a player could turn.

## Not checked

- Nobody has listened to the tour.
- The pulling-in state is the least matched: the crowds sat at slightly different agreement (0.54 against 0.45), and its bands differ by up to 21 dB, so read that row loosely.
- One note (A2), one spread (10 %), rate spread only, 32 neurons. With the fitted knobs the plugin's Coupling edge sits near 0.62 instead of 0.5. The taper's lock model was fitted around the default leak, and this leak is ten times slower.
- Hodgkin-Huxley's coupled crowd has a floor near −75 dB above 4 kHz that the lone neuron doesn't. It is most likely the kick stepping once per sample, so this is a guess, not a measurement.

## How it is made

`hh.c` is the crowd (build: `cc -O2 -o /tmp/apo_hh hh.c -lm`). It uses exponential gates, four sub-steps per sample, and the plugin's jitter, pitch anchor and pulse coupling. `probe.py` takes one squid cycle at A2, and `fit.py` fits the Stage-4 knobs to it. `crowd.py` runs both crowds; the Stage-4 one goes through `plugin/reference/sketch.py` itself. `point.py kind value [n]` measures one state into `sweep/`. `tour.py` and `picture.py` make the sound and the figure, and `findings.json` holds the numbers. It runs under `/usr/local/bin/python3`, which has numpy, scipy and matplotlib.
