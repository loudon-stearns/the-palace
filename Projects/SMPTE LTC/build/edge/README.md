# edge — the output stage

Workshop, not an entry. The page's fine points say the standard asks for a square wave with softened
edges, a rise of about 25 µs, and that a chasing machine reads its phase from the edges. Until now every
copy here wrote the encoder's square as it stands: a flip on the first sample after each bit boundary, as
hard as a sample allows. This folder is the stage between that encoder and the cable.

- `edge.hpp` — `ltc::Edged`, wrapping `ltc.hpp`'s encoder. It works out where inside the last sample
  each flip really fell (from the phase before the sample and the step, the numbers encodeSample uses),
  and renders every step as an error-function edge centred on that moment, with the 10–90 % rise asked
  for (sigma = rise / 2.5631). The edge begins before its centre, so the output runs `delay` samples
  behind the encoder: three at 48 kHz, five at 96, nine at 192. The gate (silence outside from/to) stays
  on its sample, as ltc.js promises a clip's first and last frames. Nothing allocates after construction;
  the one transcendental is std::erf. `cleanRise(sr)` is the softest edge a sample rate carries with its
  spectrum 40 dB down at Nyquist.
- `edge-cli.cpp` — the stage on the command line: shaped float32 out, every edge's exact time on stderr.
- `check-edge.mjs` — 45 claims, all holding on 2026-11-30. Writes `out/edge.json`.
- `make-edge.py` — the two files to hear and the figure, through the Shop's Matplotlib
  (`/usr/local/bin/python3`, 3.10.9, `palace.mplstyle`).

## What it measured

The rendered samples are sinc-interpolated 64×, which is what a converter plays, and the 10–90 % rise is
measured on flips a whole bit from their neighbours.

| sample rate | asked 25 µs: played as | off the ideal | clean rise | square rises in |
|---|---|---|---|---|
| 44.1 kHz | 28.1 µs | 8.1 % | 56.1 µs | 17 µs, rings 99 % |
| 48 kHz | 29.7 µs | 5.3 % | 51.6 µs | 16 µs, rings 99 % |
| 88.2 kHz | 24.9 µs | 0.2 % | 28.1 µs | 8.5 µs |
| 96 kHz | 25.0 µs | 0.1 % | 25.8 µs | 7.8 µs |
| 192 kHz | 25.0 µs | 0.0 % | 12.9 µs | 3.9 µs |

- **The standard's edge needs 96 kHz.** At 48 kHz a 25 µs rise is barely more than a sample; the stage
  asks for it and the converter plays 29.7 µs with a 5 % wobble, because the shape has energy past
  Nyquist. The softest edge 48 kHz carries cleanly rises in 52 µs, twice the standard. 96 kHz carries
  the standard's edge to 0.1 %. A 48 kHz LTC output is really specifying its converter's filter.
- **The square rings.** As a converter plays it, the encoder's own square overshoots the step by 99 %
  either side (Gibbs), and at 48 kHz it carries 5.5 dB more energy above 10 kHz than the 25 µs edge and
  13 dB more than the clean one: the harsh buzz and the bleed the page warns of.
- **The edges are on the boundaries.** Every one of 2899 flips in a second at 30 fps is a half-bit or a bit
  from the last to within a millionth of a sample, and 29 of them sit exactly on a frame's start. The
  square's flips are late by up to a sample: at 44.1 kHz (18.375 samples a bit) 0.45 on average, 0.94 at
  most. At 48 kHz and 30 fps a bit is exactly 20 samples, so there the square happens to be on time.
- **The readers hear the same tape.** GoButton's and the careful reader name every frame from the shaped
  tape that they name from the square, with the same times, `delay` samples later, at 44.1, 48, 96 and
  192 kHz, at 30, 29.97 drop and 25 fps.
- **A chaser can time it finer.** A crossing timer that interpolates between the two samples around a zero
  crossing is 6.7 µs RMS from the true edge on the square at 44.1 kHz (11 µs at worst: the edge is only
  known to the sample) and 1.3 µs on the shaped tape. The page's "to within a bit, about 0.4 ms" is the
  frame reader's resolution; a chaser reading edges does twenty times better, and the output stage is
  what lets it.
- Broken on purpose (`-DEDGE_BREAK`, the one-pole's 2.2 for the erf's 2.5631), the 96 kHz rise plays 29 µs
  and the claim fails.

## To hear and see

- `out/edge — square left, 25 µs right.wav` — 48 kHz, 30 fps, six seconds from 01:00:00:00, the two lined
  up (the stage's delay taken out). `… (96 kHz).wav` the same where the edge is really carried.
- `out/the edge.png` — one flip at 48 and 96 kHz as a converter plays it, against the ideal, and the rise
  each sample rate can carry.

## What is still open

A real converter is not a Blackman-windowed sinc: its own filter sits on top of this. Nobody has put the
shaped tape through a hardware reader. The jam regenerator and the writer core still write the square;
the stage drops in where they call encodeSample, and belongs in the writer plugin when VST Template
carries the playhead.
