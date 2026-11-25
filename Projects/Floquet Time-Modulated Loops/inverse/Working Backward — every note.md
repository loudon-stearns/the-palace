---
title: "Working Backward — every note"
born: 2026-11-25
---

# Working Backward — every note (2026-11-25, cycle 10)

The first proof of the fourth instrument ([[Working Backward — first proof]]) solved a wavetable for one target sound, and a sawtooth through it put every partial where the design said. But the surface was solved for G3, and it held for only about a semitone. Its filter bands are fixed in hertz, so a moved note walks its harmonics off them. This proof reads the filter's taps in pitch periods instead of samples. Now one solved surface plays every note. Rebuild with `/usr/local/bin/python3 inverse/pitch_taps.py` (about 40 seconds), then `inverse/pitch_taps_figure.py`. The numbers are in `inverse/pitch_taps_report.json`.

## The change

Before, tap k read the input k samples back. Now it reads k·T0/64 back, where T0 is the note's period: 64 taps a period, 512 taps spanning 8 periods. Harmonic h then sits exactly on band 8h at every note, so the design never mentions a frequency at all. It is written once in harmonic numbers: feed partial k from harmonic h, move it n rungs of the scan, and undo the band's gain. That gain is now the same constant for every band and every note.

A filter whose taps are a few pitch periods long is a delay line tuned to the note, which is the second instrument's string coming back as the thing that reads the input. The taps fall between samples, so each one is a cubic (Catmull-Rom) read.

One new part is needed. Reading 64 times a period samples the input at 64 × the pitch, so harmonic h and harmonic h ± 64 can't be told apart. The input has to be low-passed at 32 harmonics first. Without that, 0.86 % of the power at G3 lands off the design; with it, 0.0002 %. In this proof the low-pass is an offline brick wall per note. In the codebox it would be a low-pass whose cutoff follows the pitch.

## What it measured

The same three targets as before (harmonic as the check, the piano with B = 0.0004, a glockenspiel bar) at seven notes from C2 to C5, scan locked at the pitch ÷ 32:

| target | notes | worst landing vs the design | design rounding | power off the designed partials |
|---|---|---|---|---|
| harmonic | C2 – C5 | 0.73 cents (C2), else ≤ 0.03 | 0 | 0.0002 % at every note |
| piano | C2 – C5 | 0.73 cents (C2), else ≤ 0.06 | 5.5 cents | 0.0002 % at every note |
| bar | C2 – C5 | 0.73 cents (C2), else ≤ 0.11 | 4.5 cents | 0.0005 % at every note |

The 0.73 cents at C2 is my measure's resolution at 65 Hz, not the filter. The rounding is the same as the first proof's, the scan rate's own grid, and it doesn't move with the note.

For comparison, the first proof's surface, which I measured only upward last time, now measured both ways from G3:

| moved from G3 | −200 | −100 | −50 | 0 | +50 | +100 | +200 cents |
|---|---|---|---|---|---|---|---|
| power off the partials | 7.2 % | 4.3 % | 1.4 % | 0.10 % | 1.3 % | 4.1 % | 9.4 % |

It breaks evenly in both directions. The surface read in periods is 500 times cleaner even at G3, because its harmonics sit on band centres instead of between them (the first proof's 187.5 Hz case, now at every note).

## To hear

- `renders/melody_piano_one_surface.wav` (11 s): one solved piano surface, a sawtooth melody from C2 up to C5 and back.
- `renders/melody_bar_one_surface.wav` (11 s): the same tune on the bar surface.
- `renders/reel_8_one_surface_every_note.wav` (33 s): both melodies, then the old G3 surface a whole tone down, at G3 and a whole tone up (you should hear it go grey at the edges), then the new surface at the same three notes.

## Left open

Nobody has heard these yet. Every note here is held: a glide moves the tap spacing on every sample, and that is untested. 512 cubic reads a sample is heavy for a codebox. The mode-bank form (one shift per mode, about 24 here) should carry over, with each band's centre now following the pitch; that is unbuilt. Target amplitudes still copy the sawtooth, and the targets still stay close to harmonics; arbitrary targets remain the open part of the question.
