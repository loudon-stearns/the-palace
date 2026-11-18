# room — the teaching room's middle stops

Workshop for the plan's middle move: the teaching room's Wave, Read and Break it stops, built here and
proposed through Enrichment. Not an entry. Count and Bits already live in the rich face
(`../SMPTE LTC — rich — the teaching room.html`).

- `wave.html` — the Wave stop, five steps: one bit (all 0s sound at 1200 Hz at 30 fps, all 1s at 2400, an
  octave, and neither reads: no sync word); a frame (01:00:00:00's eighty bits, click any to flip it; the
  wave, the count of 0s, the measured pitch, which way each frame starts, and what the reader names);
  upside down (inverted or 40 dB down, the same time); six rates (one frame per rate on one time scale,
  pitch measured, the rate the reader names, 23.976 named 24 first); the edge (one flip sample by sample,
  hard and softened to 25 µs). Silent until a click. Built by `make.mjs` from `wave.src.html`,
  `wave-core.js` and the rich face's `ltc.js`, inlined whole. Edit the source, then make.
- `wave-core.js` — hands ltc.js's own encoder any eighty bits at each frame's start, measures the flips,
  and reads the result back with ltc.js's own reader. Nothing about LTC is written here.
- `check.mjs` — 21 claims the page's words rest on, run in Node through the same core; fails if one moves.
- `wave — a frame.png`, `wave — six rates.png`, `wave — the edge.png` — the piece, headless, 2026-11-18.

Measured: a frame's pitch is fps × (80 + ones) / 2; 01:00:00:00 at 30 fps is 1410 Hz. With the polarity
bit left alone after one flip, frames start alternately up and down, and GoButton's reader still reads
them: the bit is for the eye and the scope, not this reader.

Not checked: by ear. `conform.mjs --browser` gives one warning, play-silent: its click lands on the first
step button, not a play button; a play button does start sound headless.
Next here: Read (one frame walked through the reader), then Break it (the gauntlet's files).
