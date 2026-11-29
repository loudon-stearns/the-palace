---
title: README
born: 2026-11-07
links:
  - target: "[[Neural Granular Synthesis]]"
    type: connects-to
    label: plugin-of
forward_vector: "I am the front door of Neural Granular, the crowd of neurons made playable in Live: what it does, what it was checked against, and what nobody has heard yet."
---

# Neural Granular

A VST3 and AU instrument made from [[VST Template]], in Neural Granular Synthesis's own bundle. Up to four crowds of 32 to 256 phase neurons, one per held note, fire spikes at the notes you play. How much the crowd agrees is the timbre: hiss when it is scattered, a tone when it locks.

- **Tightness** (hero): coupling per unit of spread. With no pacemakers the crowd locks at 1.0; with a share p of pacemakers, at 1/(1 − p).
- **Life** (hero): the pacemaker share. Pacemakers ignore the pull, move the lock point, and make the crowd surge just under it.
- **Spread**, **Lumpiness** (how evenly the crowd covers its spread: 0 locks like a switch, 1 arrives softly), **Crowd** (32 / 64 / 128 / 256, restarts the crowds).
- **Chord pull** (0 to 1, default 0): crowds a simple ratio apart pull on each other. It works on the harmonic series: a note that is a whole multiple of another held note (an octave, a twelfth, two octaves) is pulled into agreement with it, and open voicings lock well under the line. Fifths, thirds and sixths barely move; tritones and seconds not at all (`check/chord-pull/README.md`).
- **Voices** (1 / 2 / 3 / 4, default 4): how many crowds. Each held note gets its own crowd, with its own phases, pitch, amplifier and level; all share the knobs. 1 is the old mono instrument, last note priority, bit for bit.
- **Spike width**, **Glide**, **Attack**, **Release**; **Velocity**, **Even level** (holds loudness through the lock; off, the lock is also a swell), **Level**.

**Which knob moves which part of the sound** (measured 2026-11-29 on 0.3.0, `check/timbre/README.md`): Tightness takes the sound from hiss to tone, and the lock darkens it. Spike width sets how bright, from about 1500 Hz to 200 Hz, and leaves the crowd's agreement exactly as it was. Life moves the lock and caps how far it goes. Spread roughens the locked tone without moving the lock. Lumpiness sets how hard the lock hits, not where it ends up.

With more than one voice, a new note takes the crowd silent longest, else the one released longest ago, else steals the oldest held note. A crowd woken from silence lands on its note; a stolen or released one glides from its last pitch. A repeated note returns to its own crowd. Every crowd keeps running between notes, silent, so a note lands on a crowd already in motion. Tightness is measured against each crowd's own pitch, so crowds of one size cross the lock together: below the line each surges on its own, above it the chord is locked.

**The CRT: the crowd tunnel** (`ui/visualizer.js`). The raster plot rolled into a tube. The ring at the mouth is the crowd now, each neuron at its phase from the crowd's mean (top = agreement), followers green, pacemakers amber; old rings recede. A locked crowd draws one filament down the top of the tunnel. With more than one voice, every crowd gets its own tunnel, nested inside the next, each in its own colour (green, blue, violet, rose), and a locked chord draws a column of filaments at the top. The newest note's crowd shows its pacemakers in amber. Drag on the glass: sideways is Tightness, up and down is Life.

**Checked** (2026-11-29, version 0.3.0, with chord pull): seven paths, the six below plus `chord-pull`, which matches the sketch exactly for 2 s and then by loudness (the crowds under the lock are chaotic; `reference/paths.py` says why). With the pull at 0 the instrument is 0.2.0. Strict codesign, pluginval at strictness 5, auval and the host check pass. With the pull on, four crowds of 128 cost about 16 % of one core.

**Checked** (2026-11-29, version 0.2.0, with voices): six paths, the four old mono ones plus a four-note chord and a voice-stealing phrase. The engine matches the sketch to 4.9e-8 of peak on all six. With one voice the new engine and plugin are bit-identical to 0.1.0 (`check/voices/mono_regression.py`). The plugin is within 1.06 dB of the sketch's loudness. Strict codesign, pluginval at strictness 5, auval and the host check all pass. Cost: about 10 % of one core for four crowds of 128, 16 % for four of 256, every crowd running (`check/voices/bench-2026-11-29.tsv`). What each crowd did, and why, is in `check/voices/README.md`.

**Checked before voices** (2026-11-07): the engine matches `reference/sketch.py` to 5.5e-8 of peak on all four paths, full length. The real plugin keeps the sketch's loudness within 1.06 dB (the paths allow 1.5: the crowd near its lock is sensitive to when smoothed automation lands). Strict codesign, pluginval at strictness 5, auval, host check (all four moves heard). Cost on this Mac: 1.9 % of one core at 128 neurons, 3.7 % at 256 (`check/bench.cpp`).

**Not yet:** nobody has played it in Live or heard it. The real editor opens in a host at both sizes, but its photograph fails on this Mac (`./plugin.sh editor`: NO PICTURE); the pictures in `proofs/` are the mock page in Chrome, fed by a harness phrase.
