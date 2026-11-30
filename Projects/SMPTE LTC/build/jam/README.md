# jam — jam sync, the regenerator

Workshop, not an entry. The page's "Every form" names jam sync among LTC's cousins: the regenerator that
rebuilds a damaged signal and runs on through a dropout. This is it, in plain C++ on the core (`../ltc.hpp`),
built 2026-11-30 and checked against the plain encoder, the careful reader and the gauntlet.

- `jam.hpp` — `ltc::Jam`: the careful reader feeding GoButton's encoder. Every checked frame the reader names
  tells it where the source is (the frame that begins at this sample) and how fast it runs (the samples since
  the last frame). It follows the speed outright, so varispeed passes through, and steers its count by the
  writer's law: never set, only move. Once locked it tears no frame: a whole-frame move or a new rate waits
  for the frame boundary and changes the number there, and the fraction is chased by leaning the speed, up to
  10 %. It knows the rate from the bits (the drop flag), the numbers (a roll from 24 to 00 says 25; a frame 24
  says at least 25) and, before a roll, the frame length, which a tape at the wrong speed fools. Quiet, it
  freewheels at the speed it last heard for as many of its own frames as allowed (30 by default), then falls
  silent. Two rules beyond a plain regenerator, both from the chase room's lesson that a wrong number is
  worse than a short silence: when a frame read whole does not follow and disagrees with the count by a
  frame or more, it **doubts** and goes quiet until the next checked frame; and between hearing a new rate
  and the boundary that takes it, the wire is quiet.
- `jam-cli.cpp` — `jam-cli <sampleRate> [startRate] [freewheelFrames] [level]`: float32 in, float32 out, one
  line an event on stderr (lock, move, rerate, freewheel, silent, doubt) with the sample, the frame, the
  speed, the error and the encoder's phase after it.
- `jam-reader.mjs` — the regenerator as a gauntlet reader: every file goes through `jam-cli`, and GoButton's
  plain reader (ltc.js, the one that reads 125 wrong frames in these files alone) reads what comes out.
- `check-jam.mjs` — 11 claims, all holding on 2026-11-30. Clean LTC in, the regenerated signal is byte-equal
  (up to sign, since biphase mark carries nothing in its level) to `ltc-cli encode` from the frame it locked
  on, at 30, 25 and 29.97 drop across the minute: it sounds nothing it did not hear checked. Behind it,
  GoButton's reader names every frame exactly two later than the careful reader alone does (one frame is the
  regenerator's own check, one is the reader behind it needing eighty bits), on 18 of the 19 files the careful
  reader reads cleanly; the half-speed tape loses one more, because 12.5 frames a second is counted in 24
  until a frame 24 is heard. The dropout: alone the careful reader reads 108 of 120; behind the regenerator
  GoButton's reads 115, every frame the silence ate on the wire again, and the regenerator freewheeled once
  and never moved. A two-second hole with a 30-frame freewheel ends in silence 1.05 s in and relocks when the
  signal returns; with a 90-frame freewheel the clock never stops. The cut from 25 to 29.97 drop: the
  regenerator doubts 33 ms after the cut, falls silent, and locks again two frames later; no wrong frame
  behind it. The 32 kbps MP3 the careful reader reads 70 of 100: behind the regenerator, 91, none wrong, the
  pairs it missed filled by freewheel. And the one it cannot know: 25 fps at 4× is 100 frames a second, and
  nothing but the roll tells it from 30 at 3.33×, so one frame, 02:00:00:25, is on the wire before the roll.
  In all 26 files GoButton's reader reads 125 wrong frames alone and that 1 behind the regenerator.
- `out/gauntlet-behind-the-jam.json` — the table: every file, GoButton alone, the careful reader alone,
  GoButton behind the regenerator, and the regenerator's events.
- `../../hostile/results-jam-reader.json`, `sweeps-jam-reader.json` — the gauntlet's own run and sweeps.
  The gauntlet's bar (three missed frames, none wrong) scores the chain 1 of 26, since the chain costs two
  frames at every lock: it passes only the dropout, which it reads better than any reader. Read the sweeps
  against the careful reader's: the same floors (8 kHz, a 1.2 kHz low-pass, 6 dB of noise), and where the
  careful reader starts to miss, the regenerator's freewheel fills: 49 % at 8 dB of noise where the careful
  reader alone reads 26 %, 95 % at a 2 kHz high-pass under noise where it reads 82 %.
- `make-demo.mjs` → `out/`: three stereo files, the gauntlet's file in the left ear and the regenerated
  signal in the right (the dropout, the 32 kbps MP3, the rate change), and `the dropout.html` (`the dropout.png`),
  the two signals drawn around the hole with the frames each reader names beneath. WAVs stay on this Mac.

Measured: 4 s of 30 fps at 48 kHz regenerates in 0.03 s; the 26 files in 0.4 s.

What this does not say: that a hardware reader behind it reads it (none has heard any file of this project),
or how a real regenerator's output stage softens the edges (this one writes the encoder's square wave; the
gauntlet's `softEdges` is the standard's 25 µs). The plugin form of it is the writer's path: when VST Template
carries the playhead, LTC Writer gets a jam input beside it.
