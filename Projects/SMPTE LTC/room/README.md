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
- `read.html` — the Read stop, five steps: crossings (the pulses a reader times, from a frame that opens on
  1s, so it can be watched mishearing them until the first 0; hear it at full speed or sixteen times slower);
  short and long (every pulse against the reader's running measure of a bit and the band that counts as
  long); the register (a slider through every bit heard, the eighty-bit register and its sync window, the
  first sync word arriving with 79 bits heard and not read); a frame late (frames as sent against the sample
  each was named, and the time now); wrong, and checked (three damaged runs: one bit, two bits with the 0s
  kept even, two frames wrong in a row; the room's two checks, the run of checked frames, and a desk that
  waits for one, two or three). Built by `make.mjs` from `read.src.html`, `read-core.js` and `ltc.js`.
- `break.html` — the Break it stop, five steps: one damage, a dial (noise, too hot, too quiet, DC, hum, low-pass,
  high-pass, an EQ boost, speed, on two seconds of 30 fps, three readers re-reading at every move); the gauntlet's
  files (all 26, each rebuilt from its own recipe, the two MP3 ones fetched, and "run all 26"); wrong, or silent
  (13-eq-peak: GoButton's eight first frames, what was sent, the two checks, and one frame's eighty bits against
  what was sent); where it breaks (the gauntlet's six sweeps, run live, three readers); the challenge (five readers'
  recorded scores, and how to take the gauntlet). Built by `make.mjs` from `break.src.html` and ltc.js, with the
  gauntlet lifted in by `break-lift.mjs`.
- `break-lift.mjs` — cuts the gauntlet's recipes, damage, scorer and sweeps, and the careful and matched readers,
  out of `../hostile/` at build time and wraps them for the browser. It writes nothing about LTC itself: change a
  recipe or a reader in `hostile/`, run make, and the stop follows.
- `break-check.mjs` — holds the lifted copy to the real one: 24 files rebuilt sample for sample, the 2 MP3 files
  scored from disk, all 78 reader scores equal to the gauntlet's recorded run, every careful sweep row equal to its
  record, and each sweep timed (noise, the slowest, about 4.5 s for all three readers in Node).
- `read-core.js` — runs ltc.js's own decodeSample and writes down, at every flip, the pulse, what it was
  taken for, the measure before and after, the register and any frame. The two checks are its one addition,
  set beside the reader (the careful reader's third change).
- `read-check.mjs` — 21 claims the Read stop rests on, including that the trace's bits are the register's
  and its frames are decode()'s, from four different starts.
- `wave-core.js` — hands ltc.js's own encoder any eighty bits at each frame's start, measures the flips,
  and reads the result back with ltc.js's own reader. Nothing about LTC is written here.
- `check.mjs` — 21 claims the page's words rest on, run in Node through the same core; fails if one moves.
- `wave — a frame.png`, `wave — six rates.png`, `wave — the edge.png` — the piece, headless, 2026-11-18.
- `read — crossings.png` and four more, one a step — the Read stop, headless, 2026-11-18.
- `break — one damage, a dial.png` and four more, one a step — the Break it stop, headless, 2026-11-29.

Measured: a frame's pitch is fps × (80 + ones) / 2; 01:00:00:00 at 30 fps is 1410 Hz. With the polarity
bit left alone after one flip, frames start alternately up and down, and GoButton's reader still reads
them: the bit is for the eye and the scope, not this reader.

Measured in Read: a reader that begins on a 1 takes its first half-pulse for a bit and hears the next
halves as 0s until the first real 0 resets it; those bits never reach a frame, because the reset starts
the count of bits heard again. Two frames damaged in a row can pass both checks: the second follows the
first. Only the count of checked frames in a row stops it.

Measured in Break it: in a headless Chromium served from the palace root, "run all 26" passes 22, 22 and 23,
the gauntlet's own numbers, and the 32 kbps MP3 file fetches and reads 88, 70 and 90 of 100. The +12 dB EQ's
second frame keeps its sync word whole and gets six bits wrong ahead of it, which is why a reader trusts it.

Not checked: by ear, any of the three stops. `conform.mjs --browser` gives each one warning, play-silent: its click
lands on the first step button, not a play button; a play button does start sound headless.
Next here: the three stops go to the rich face through Enrichment, beside Count and Bits.
