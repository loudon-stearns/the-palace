# build — the third copy

Workshop for the plan's Build move: an LTC reader and writer as a plugin, the third copy of GoButton's
ltc.js, held to it sample for sample and put through the gauntlet. Not an entry. This first step is the
core the plugin will wrap, in plain C++ with no JUCE, so it can be checked on its own.

- `ltc.hpp` — ltc.js sections 1 to 5 (rates, counting, the frame, the encoder, GoButton's reader) ported
  line for line, same order, same names, every number a double; and the careful reader
  (`../hostile/careful-reader.mjs`: hysteresis, a gap is a gap, only a checked frame), which is what the
  plugin will listen with. Allocates nothing once made, so it can run on the audio thread.
- `ltc-cli.cpp` — the core on the command line: `encode` (with from, to, a nudge and a set), `decode`
  (GoButton's or the careful reader, float32 on stdin), `frames` and `count`.
- `check.mjs` — 46 claims, all holding on 2026-11-29: every frame number of a day counted the same at
  29.97 drop (every 7th at the other five rates) and back; every encoder sample and end state the same
  across six rates, five sample rates, three speeds, a start below zero, from/to, a nudge and a set; and
  every frame both readers name in all 26 hostile files the same, its sample, fps to the last bit, rate
  and time now. Broken on purpose four ways (the bit's smoothing 0.25 → 0.2501, the polarity bit always
  27, the careful reader's sag 0.002 → 0.0021, TINY 1e-9 → 1e-12), it fails each time.
- `cpp-reader.mjs`, `cpp-careful-reader.mjs` — the C++ readers as gauntlet readers. Through the gauntlet
  (`node ../hostile/gauntlet.mjs run ../build/cpp-reader.mjs`) and its six sweeps, both write results
  and sweeps byte-equal to the JavaScript readers' records: 22 of 26 each.

Measured: ten minutes of 30 fps at 48 kHz encodes in 0.18 s and reads in 0.12 s (GoButton's) or 0.26 s
(careful), well over a thousand times faster than real time. The encoder ends the ten minutes on frame
126000 exactly, phase 0.

The one trap met: TINY. ltc.js's 1e-9 is load-bearing, not tidiness: at 1e-12 the 30 fps encoder misses
the end of a frame by 4e-11 of a bit and drifts a frame in three seconds. A port that "tidies" a constant
breaks the rule that the copies agree.

## The reader plugin (`reader/`), 2026-11-29

LTC Reader: VST3, AU and a standalone app, from VST Template's machinery (`reader/plugin.sh build`,
then `install`, `validate`, `hostcheck`). `reader/src/Algorithm.h` wraps `ltc.hpp`'s careful reader
and adds what a desk has and a reader does not: **run** (checked frames in a row), **trust after**
(how many in a row before the clock is trusted, 1 to 10, default 3), and **show** (the time now, or
as read, a frame late). Audio passes through by default: put on the timecode track as an insert, a
reader that muted would cut the clock to every desk downstream. Its CRT (`reader/ui/visualizer.js`)
is the clock: amber while it waits for trust, green once trusted, dim when the signal goes.

- `plugin-reader.mjs` — the plugin as a gauntlet reader: VST Template's harness runs the real
  processBlock, and every sample its `heard` probe is 1 is a frame.
- `check-plugin.mjs` — 236 claims, all holding on 2026-11-29: in all 26 hostile files, at host blocks
  of 512, 64 and 1, the plugin names every frame `ltc-cli decode careful` names, on the same sample,
  with the same time, time now, rate and fps (2427 frames); run and trusted follow the frames heard;
  listen on passes every sample through unchanged, listen off is silent. Its one break on purpose
  is weak: a frame moved by one sample is caught.
- Through the gauntlet (`node ../hostile/gauntlet.mjs run ../build/plugin-reader.mjs`, and `sweep`):
  `results-plugin-reader.json` and `sweeps-plugin-reader.json` are byte-equal to the C++ careful
  reader's. 22 of 26.
- `reader-validate.log` — pluginval at strictness 5 on the VST3, and auval on the AU: both pass. The
  host check passes on both formats; it moves only `listen`, since show and trust change the picture,
  not the sound.
- `make-replay.mjs` → `reader/out/clock-replay.html`: the plugin's own probes from three hostile
  files (the drop-frame minute, the dropout, the rate change) replayed through its visualizer at 1×
  to 0.01×, with a log of every frame. `?tape=1&t=2.34` opens paused there. In the dropout the
  signal comes back at 2.200 s, the first checked frame is named at 2.300 s, and the clock is
  trusted again at 2.367 s: five frames after the sound returned.
- `reader/out/editor-mock.png` — the editor as the machinery's mock draws it, with no signal.
  `plugin.sh editor` photographs nothing in a headless run.

## The writer's law (`writer-core/`), 2026-11-29

Loudon chose (2026-11-29) that VST Template adds the host playhead to its machinery for every plugin, and
the writer plugin waits for it. The law the writer will follow needs no JUCE, so it is built and checked
here first, in plain C++ against a stand-in host.

- `writer.hpp` — `ltc::Writer`: an encoder that follows a `Playhead { seconds, playing }` handed to it
  once a block. It never sets its count to the playhead: it compares the frame the playhead implies
  with its own and **moves by** the difference through `nudgeEncoder`, in whole frames and bits, and
  only when off by a frame or more. An error under a frame (a bit or more) is **chased**, not moved:
  the encoder's speed leans toward the playhead by up to 0.1 %, which tears no frame. Stopped, it is
  silent. Never `setEncoder`.
- `writer-cli.cpp` — the writer under a stand-in host: segments of blocks, each playing or stopped
  from some second at some clock speed, with optional playhead jitter; float32 out, one line a move.
- `check-writer.mjs` — 18 claims, all holding on 2026-11-29. Steady play at 30, 25 and 29.97 drop, at
  host blocks of 512, 64 and 1, is byte-equal to `ltc-cli encode` from the same frame, one move at play
  start and none after. A stop is silence and the resume picks the playhead up (the careful reader
  re-locks two frames later). A locate from 3 s to 60 s is one move of 1710 frames, one break in the
  frames read, and costs the reader one torn frame and 100 ms. Play from 0.37 s moves by frames and
  bits. Jitter under a bit moves nothing; jitter of two bits leans the speed, tears nothing. A host
  clock 0.05 % fast: with the trim off, 71 single-bit moves tear 139 of 1800 frames; with it on, no
  move, speed leaned to 1.0005 at most, 1798 of 1800 frames read, the writer ending 1.2 bits behind.
  The locate is the same signal with the trim on or off.
- `playhead-request.md` — the note asked for VST Template's ledger: the `Playhead` shape, the hook, what
  the harness and host check need. Proposed, since it is another page's memory.
- `out/locate-stop-resume.wav` — eight seconds at 30 fps: play from 01:00:00:00, a locate to 01:01:00:00
  at 3 s, a stop at 5 s, a resume at 6 s. The moves are audible as a tick where the frame tears.

Next here:
- When VST Template's machinery carries the playhead, `writer/` from `new-plugin.py --into` wraps
  `writer.hpp` as LTC Writer, with offset, rate, deadband and trim as parameters, and `check-writer.mjs`
  runs again through the harness instead of `writer-cli`.
- The reader in Live: `../use/live/LTC Reader in Live.als` (2026-11-30) puts it after a Sampler playing a rendered tape; next, on the TIMECODE track beside GoButton, reading what GoButton sends.
- gen~ stays paused (Loudon, 2026-10-16); the codebox is held to ltc.js below without Max, and the Build
  stop can take that record when the patching standards exist.

## Jam sync (`jam/`), 2026-11-30

The regenerator: the careful reader feeding GoButton's encoder, so a damaged signal leaves clean and the
clock runs on through a dropout. Once locked it tears no frame (whole frames and a new rate change at the
boundary, the fraction is leaned away), it follows varispeed, it learns the rate from the bits and the roll,
it freewheels and then falls silent, and it doubts rather than write a time nobody is at. Eleven claims
(`jam/check-jam.mjs`); through the gauntlet, GoButton's plain reader behind it reads 1 wrong frame where it
reads 125 alone, and the dropout 115 of 120 where every reader reads 108. The whole of it is `jam/README.md`.

## The output stage (`edge/`), 2026-11-30

The encoder's square, flipping on the sample after each boundary, is not what goes down a cable. `edge/edge.hpp`
places every edge at its exact sub-sample moment and renders it as an erf step with the standard's 25 µs rise,
`delay` samples behind (three at 48 kHz). 45 claims (`edge/check-edge.mjs`): the readers hear the same tape; a
crossing timer gets five times closer to the true edge; and the standard's edge needs 96 kHz, since 48 kHz plays
a 25 µs ask as 29.7 µs and carries cleanly only a 52 µs one. The whole of it is `edge/README.md`.

## The gen~ copy, held without Max (`gen/`), 2026-11-30

Max work is paused, but reading a codebox is not Max work. `gen/genexpr.mjs` is a small translator for the
part of GenExpr GoButton's two codeboxes use (Param, History, Data, if, for, peek and poke, floor, pow,
max, the ternary, in1, out1..outN, samplerate): it reads `ltc-encoder.genexpr` and `ltc-decoder.genexpr`
from `GoButton Local/v2/timecode/` and rewrites each into one JavaScript function that runs one sample in
64-bit floating point, as gen~ does. The copy held to ltc.js is the codebox text itself, not a port of it.
Anything outside the subset throws by name rather than guessing.

- `gen/check-gen.mjs` — 44 claims, all holding on 2026-11-30, on the first run: the encoder codebox gives
  the same sample as ltc.js on every sample, and the same end state, over the same 38 runs the C++ check
  uses (six rates, five sample rates, three speeds, a start below zero, from/to, a nudge and a set; the
  codebox has no speed, so a speed is given to it as fps × speed, the same inc). The reader codebox names
  every frame ltc.js's reader names in all 26 hostile files (2594), on the same sample, with the same time,
  time now, fps and drop flag; its eighth outlet is packTime of the time now on every frame; and its
  "hearing timecode" outlet equals ltc.js's locked() on all 4,659,809 samples of the 26 files. Broken on
  purpose three ways (TINY 1e-9 → 1e-12, the polarity bit always at 27, the half-bit flip dropped), the
  encoder parts from ltc.js each time: in 9, 6 and 38 of the 38 runs.
- `gen/gen-reader.mjs` — the reader codebox as a gauntlet reader. Through the gauntlet and its six sweeps,
  `../hostile/results-gen-reader.json` and `sweeps-gen-reader.json` are byte-equal to GoButton's own
  `results.json` and `sweeps.json`: 22 of 26.
- Measured: 38 encoder runs in 0.23 s, the 26 files read twice in 0.41 s.

What this does not say: that Max compiles the codebox, or that gen~'s own peek, poke, `%` and Param
timing behave as the translator assumes. Those are the questions the first working block with the
device answers (`Projects/Project Stewardship System/fleet/max-blocks.md`). What it does say is that the
codebox's logic has no slip against the specification: when the device is opened, a disagreement is
gen~'s semantics or the patch around the box, not the lines inside it.
