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

Next here:
- The reader plugin, from VST Template, `--kind effect`: audio in passes through, the careful reader
  listens, and the time now, the rate it hears and whether it trusts the clock go to probes and the CRT.
  Its check: the plugin's processBlock reads the gauntlet's files the same as `ltc-cli decode careful`.
- The writer plugin needs the host's playhead, and the VST Template machinery passes `step()` none
  (`machinery/src/PluginProcessor.cpp`). That is a change to VST Template's machinery, for its own
  project: a playhead (seconds, playing or not) handed to the algorithm once a block. Then the writer
  moves by the difference between the playhead and its own count, never to it.
- gen~ stays paused (Loudon, 2026-10-16); the Build stop's side-by-side can show JavaScript and C++ now
  and take the codebox when the patching standards exist.
