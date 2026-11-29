# Shimmer Cloud — Model Lineage

This folder traces three successive models for what a "shimmer cloud" is. Each model is a different answer to the question "what is the lens?" — the unit object that the cloud is made of.

The dry input (`dry.wav`, also copied into each model's folder) is a Kokoro TTS rendering of the phrase *"the prism, and the cloud."* All wet outputs in all models are processed from this same input.

## The three models

### `01_feedback_lens/` — single moving lens with octave feedback (Stage 1, initial)

The first attempt. A single lens that hears the dry signal, pitch-shifts it up by an octave, delays it, mixes it back into a feedback loop. Each trip through the loop = one "generation" of the shimmer. Six generations stack into the classic H3000-style shimmer reverb tail. A slow chorus drift inside the loop gives it the moving-lens quality.

This model's strength: instantly recognizable shimmer, clearly audible feedback structure.
This model's weakness: structurally a chorus/H3000 effect, not a prism. Octave-stacking is the dominant aesthetic. Doesn't actually disperse.

Has `dry.wav`, `wet.wav`, `lens.py`. No 30-variation set saved (it was overwritten by Model 02 before being archived; the lens.py is here as the reference implementation).

### `02_droplet_cloud/` — population of rate-resampled droplets (Stage 2, current)

The second attempt. Drops the feedback loop. Each lens is now a "droplet" — a rate-resampled copy of the dry signal at a slightly different rate (cents-level around a target). Pitch and time are coupled by the physics of resampling: a droplet at +5 cents is also slightly shorter. A cloud is hundreds of these droplets, panned across stereo, started at slightly random times, summed.

This model's strength: many droplets close to in-tune sounds genuinely cloud-like, with natural micro-detuning and natural temporal drift.
This model's weakness: still pitch-shift dispersion, not frequency dispersion. Each droplet is internally rate-shifted but not internally dispersed. The prism metaphor is only approximated.

Has `dry.wav`, `cloud.py`, `cloud_demo.wav`, `variations.py`, and a full `variations/` folder with 30 WAVs and a listening guide.

### `03_dispersion_cloud/` — population of all-pass-dispersing lenses (Stage 3, current)

The third attempt. Brings dispersion back to its physical meaning. Each lens applies an all-pass filter (frequency-domain phase manipulation) with a power-law group-delay curve — different frequency components delayed by different amounts within a single droplet. Unity magnitude everywhere; the lens preserves the spectrum but smears it across time-by-frequency. The cloud is hundreds of dispersing lenses with subtly different dispersion characteristics, panned, time-offset, summed. No pitch shifting (in the canonical case).

This model's strength: this is what a prism actually does. Sibilants smear differently from vowels because they live in different frequency bands. The "fanning out" feels optical-prism-like.
This model's character: less obviously musical than the rate-resampled cloud — subtler, more spectral, more like the inside of an echo chamber.

Has `dry.wav`, `lens.py`, `lens_demo.wav`, `variations.py`, and a full `variations/` folder with 30 WAVs and a listening guide.

## Why three models exist

Each was the right answer to a slightly different question:

| Model | Answers... |
|---|---|
| 01 feedback lens | What does a moving pitch-shifter in feedback sound like? |
| 02 droplet cloud | What does a population of nearly-identical pitch-shifted droplets sound like? |
| 03 dispersion cloud | What does a population of frequency-dispersing lenses sound like? |

The third is the most physics-honest interpretation of "Shimmer Cloud as prism." The first two are stops along the way that produce useful and distinct sounds in their own right, so they're saved here rather than thrown away.

## Connection to the palace

- Project entry: [[Shimmer Cloud]] (`Projects/Shimmer Cloud.md`)
- Sister project: [[Crystal Synthesizer]] Stage 4 also uses an all-pass dispersion filter (different deployment of the same primitive)
- Underlying concept: [[Frequency-Time Duality]]
- Audio architecture inheritance: [[Granular Synthesis]] for the population idea; [[Particle Synthesis]] for the per-droplet-as-particle framing

## The dispersion pushed (2026-10-22)

`proofs/2026-10-22-pushed/` re-renders the revival's three pairs with the prism pushed hard, and `proofs/2026-10-22-pushed-listening.html` plays them. Why May's pairs sounded close: its lens put 4–20 ms of delay at Nyquist and let it fall linearly, so struck with a click, the canonical cloud landed its lows and highs ~3 ms apart while scattering lenses over 350 ms. The pushed lens spreads its delay evenly per octave (80 Hz–11 kHz), runs D to 150–600 ms, and cuts the scatter to 25 ms; lows and highs land ~213 ms apart. Measure a cloud with a click (`render_pushed.py` § findings), not with the phrase: the phrase's own words bias any band timing. Run the scripts with `/usr/local/bin/python3`.

## An interval, then a cloud (2026-10-22)

`proofs/2026-10-22-interval/` rebuilds the feedback lens the way Loudon asked at the revival: the phrase jumps once at the door (a fourth, fifth, octave, twelfth, or octave down), then goes round a loop where each pass runs through a fresh pushed-prism cloud (150–600 ms) and drifts a few cents, never jumping again. `proofs/2026-10-22-interval-listening.html` plays it. With no pitch jitter a whole cloud folds into one transfer function per channel, so a 600-lens pass is one FFT multiply. Measure the pitch with one tone (`tone_test`): May's lens lands 69/21/7% at +12/+24/+36; every new take lands 100% on its interval. Gotcha: below 80 Hz the lenses don't disperse and sum in phase, so in a loop the rumble multiplies every pass. Each pass is flattened to unity gain per third-octave to stop it.

## A swell before the dry, and long tails (2026-11-09)

`proofs/2026-11-09-swell/` makes the cloud arrive before the sound and hang after it, from the lens's own timing. A prism lens is an all-pass, so it only delays; run the same loop backward in time (`lead = reverse(loop(reverse(dry)))`) and every delay becomes an advance. The loop's quietest pass then comes first, so the swell crescendos into the onset with no envelope drawn by hand, and with highs late in the forward lens the swell brings highs first. The tail is the same loop forward, sixteen passes, losing a little top each time. `proofs/2026-11-09-swell-listening.html` plays it. Gotcha: run backward, the nearest pass still ends one loop gap before the onset and leaves a hole there; `lead_lens` slides the swell up one gap. Live cost: the dry must wait the swell's length (2 s here), so a live version carries the swell as lookahead — fine on a playback track or looper, impossible on a monitored mic.

## Next-stage candidates (not yet built)

- Time-modulated dispersion: each lens's dispersion curve drifts over its lifetime
- Spatial prism: different frequencies pan to different positions
- Dispersion + particle physics: each droplet's position in a force field determines its dispersion params

## The prism as a plugin (2026-11-29)

`plugin/` is Shimmer Cloud as a VST3 and AU effect (code `Shcl`), made from VST Template. It moves the dispersion cloud to real time a different way from the offline lenses: no FFT all-pass, but 16 bands (80 Hz–11 kHz), each with its own delay line, and up to 256 lenses that each read one band at their own delay. Bend is one knob from lows-last through unsorted to highs-last, and the tail is each band feeding its lenses' mean back in, with the input scaled by √(1−g²) so a tiny spread under a long tail can't ring into clipping. `plugin/README.md` has the knobs and checks; `proofs/2026-11-29-plugin-listening.html` plays its first takes. Gotcha: in the comb regime (spreads of a few ms) a *moving* spread makes the plugin's smoothed delays part from the sketch's by a few dB. That comes from the smoothing, not the port, so test short spreads held still.
