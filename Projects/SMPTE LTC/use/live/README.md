# use/live — LTC Reader in Live

Workshop, not an entry. The reader plugin on a Live track, reading a tape: the first time any copy of this
project's readers is put in front of Loudon's ears inside Live. Made 2026-11-30.

- `LTC Reader in Live.als` — open in Live 12, press play. One MIDI track: Live's Sampler holds the tape and
  LTC Reader is the insert after it, so you hear LTC and watch the reader's clock. Three sections of 13 bars
  at 100 bpm; each clip's one held note plays the tape once (28.8 s) and leaves a bar of silence, in which
  the clock goes dim. The one lane rides **Trust after**: 3, then 10, then 1. Silent on open; the plugin
  wakes a beat into play. Nothing to install: LTC Reader is in `~/Library/Audio/Plug-Ins/VST3`.
- `ltc-tape.wav` — 29.97 drop from 00:00:50;00, 48 kHz, half scale, rendered by the C++ encoder
  (`../../build/ltc-cli`). At ten seconds the count passes the minute and skips two numbers:
  `00:00:59;29` is followed by `00:01:00;02`. Stays on this Mac, not in git.
- `ltc-tape.sfz` — the tape as a one-key instrument (C3, one shot, no velocity) for the Shopkeeper's writer.
- `ride.json` — the three sections and the Trust after lane.
- `make-set.mjs` — makes all of it: renders the tape, has the Shopkeeper's `live-set.mjs` write a Sampler
  Set from the .sfz and a plugin Set from `../../build/reader`, lifts the Sampler ahead of the plugin
  (Blood Compressor's craft, pointee ids renumbered, volume to 0 dB), checks the Set, and runs the plugin's
  real processBlock over the tape through VST Template's harness.
- `what-the-reader-should-show.json` — what that run says Live should show, per section: 861 frames read of
  the tape's 863; the first frame named at 0.100 s is `00:00:50;02`, showing `00:00:50;03` now; trusted at
  0.167 s (trust 3), 0.400 s (trust 10), 0.100 s (trust 1); the minute reads `…59;28 …59;29 01:00;02 01:00;03`;
  the last frame `00:01:18;24`.

Not yet done: nobody has opened the Set in Live. What is unproved there is Live's side, the Sampler's
one-shot playing the whole tape at unity and the plugin's editor on a live track; the reader's side is
proved by the harness run above.
