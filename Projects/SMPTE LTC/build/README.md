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

Next here:
- The writer plugin needs the host's playhead, and the VST Template machinery passes `step()` none
  (`machinery/src/PluginProcessor.cpp`). That is a change to VST Template's machinery, for its own
  project: a playhead (seconds, playing or not) handed to the algorithm once a block. Then the writer
  moves by the difference between the playhead and its own count, never to it.
- The reader in Live: on the TIMECODE track beside GoButton, reading what GoButton sends.
- gen~ stays paused (Loudon, 2026-10-16); the Build stop's side-by-side can show JavaScript and C++ now
  and take the codebox when the patching standards exist.
