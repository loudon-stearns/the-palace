---
title: "Working Backward — loudness and a moving pitch"
born: 2026-11-25
---

# Working Backward — loudness and a moving pitch (2026-11-25, cycle 11)

The fourth instrument works backward from a target sound: solve for the wavetable surface that turns a plain input into that sound. Its first proof ([[Working Backward — first proof]]) showed the solve is a lookup. Its second ([[Working Backward — every note]]) read the taps in pitch periods, so one solved surface plays every held note. Two things were still loose, and this proof closes both. The target loudness had always copied the sawtooth, and every note had been held still. Rebuild with `/usr/local/bin/python3 inverse/moving_pitch.py` (about 50 seconds), then `inverse/moving_pitch_figure.py`. The numbers are in `inverse/moving_pitch_report.json`.

## Loudness by design, from any input

Each target now carries its own loudness. The piano is struck at 1/7 of the string, so partials 7, 14 and 21 are silent and the rest follow |sin(πk/7)|/k. The glockenspiel bar's second mode is nearly as loud as its first, and the rest fall unevenly. The design divides by what the input actually has at each harmonic. It works for a sawtooth, and for a square wave, which has no even harmonics.

A square wave has only 15 harmonics below the fold, and the piano wants 21 sounding partials, so the one-harmonic-one-partial rule from the first proof had to go. Now a harmonic can feed several partials: the same tap-band carries several modes, each on its own rung of the scan. That rule was never needed. The filter is linear, so the modes just add.

| held G3 | worst level vs the design | silent partials | power off the design |
|---|---|---|---|
| piano · saw | 0.02 dB | 139 dB or more under the loudest | 0.0002 % |
| piano · square | 0.10 dB | 127 dB or more under | 0.02 % |
| bar · saw | 0.005 dB | — | 0.0003 % |
| bar · square | 0.005 dB | — | 0.0003 % |

The square input costs a little. Its shared harmonics move partials up to a whole harmonic, 32 rungs, against 15 for the sawtooth. It still lands within a tenth of a dB.

## A pitch that moves

Vibrato, and a glide up an octave and back, with the scan following the pitch's phase. There are two ways to place the taps when the period changes on every sample:

- **now:** tap k reads k/64 of the period as it is *now*. This is a delay line retuned on every sample.
- **history:** tap k reads the moment the note's phase was k/64 of a period ago. This is a delay line that remembers the path the note took.

To measure, the output is resampled onto an even grid of the pitch's phase. That makes the moving note a held one again, because every designed line is a fixed multiple of the pitch.

| piano · saw | taps by history: worst level / off | taps by now: worst level / off |
|---|---|---|
| held G3 | 0.02 dB / 0.0002 % | the same |
| vibrato ±30 cents, 5.5 Hz | 0.25 dB / 0.0005 % | 11.6 dB / 11 % |
| vibrato ±100 cents, 6 Hz | 0.25 dB / 0.0006 % | 21 dB / 44 % |
| octave glide, 2 s round trip | 0.33 dB / 0.0009 % | 10.5 dB / 1.2 % |

The history taps hold through any of it, and the retuned taps fall apart under even a light vibrato. The reason is in what a tap means. A mode reads harmonic h only if its taps sample that harmonic at the same phase offsets every time. If the taps are spaced by the period as it is now, the phase steps between them are wrong by the amount the pitch has moved since then. So the reader has to be a delay line indexed by phase, not by time. In a codebox that means keeping a running pitch phase and a short table of when each phase step was passed, and reading taps from that table.

## To hear

- `renders/G3_piano_struck.wav`: the piano with its silent 7th, 14th and 21st, from a sawtooth.
- `renders/G3_bar_voiced.wav`: the voiced bar.
- `renders/piano_vibrato_100c.wav`: a whole-tone vibrato, taps by history.
- `renders/piano_glide_octave.wav`: the octave glide, taps by history.
- `renders/reel_9_loudness_and_moving_pitch.wav` (29 s): the four held cases (piano and bar, saw then square), then the vibrato and the glide, each by history and then by now. The "now" takes should sound smeared.

## Left open

Nobody has heard these yet. The anti-fold low-pass is idealised here: the input is built with only harmonics 1 to 31. A real pitch-following low-pass will leak a little, and that is unmeasured. The pitch is known exactly, the way a synth voice knows it, so a tracked voice would add the tracker's error (see the third instrument's tracker budget). Partials that stray far from any harmonic, the open part of the inverse problem, are still untouched.
