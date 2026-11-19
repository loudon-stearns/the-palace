# Étude No. 1 — "Two Knobs"

A workshop score, not an entry. The first piece for the Quantum Synthesizer's Live device, 75 s long. The device is unbuilt while Max work is paused, so the étude is played on the device's Python twin: `table_voice.py`'s own `voice()` and `render()`, run from that file's source, reading only `partial-tables.json`. Every note is an event Live would send: a MIDI note plus the device's knobs at that moment. Each note gets the spec's fixed gain, 1 / Σ|a|. Only the mix is outside the voice: pan, sum, one normalising gain.

The piece walks the page's argument. One substance, two knobs: the equation decides how a shape becomes a pitch, the walls decide which shapes there are.

**I. String (0–10 s).** An eight-note tune on G3, wave equation, line. The strike walks from near the end of the string to its middle, so the last notes lose every even partial and go hollow.
**II. The same tune, Schrödinger's box (10–20 s).** Nothing changes but the equation. The partials move from 1 · 2 · 3 · 4 to the squares, 1 · 4 · 9 · 16, and the tune turns to glass.
**III. Square drum, square box (20–34 s).** One pitch, struck eight times, alternating the equation, the mallet softening from hard to felt. The drum never repeats; the box's partials are whole numbers over two, so it repeats exactly, an octave below its lowest partial.
**IV. Round drum, the strike walks to the centre (34–50 s).** Eight strikes, each nearer the middle. At dead centre only the round modes ring, 1 · 2.30 · 4.90 · 6.21, and the last strike is held.
**V. The angle of i turns (50–65 s).** A three-note round-box chord struck six times while the angle of i steps from 0.004° to 3°. Every partial keeps the same damping ratio, so the high ones go first, and the bell becomes a thud.
**Coda (65.5–75 s).** One low string note, long.

Re-render: `/usr/local/bin/python3 etude.py` (the system python3 lacks scipy). It writes `etude-two-knobs.wav`, `etude-two-knobs.png` and `etude-checks.txt`.

Not yet known: how it sounds. No one has listened. The score's choices (the tune, the walks, the six angles) are mine and open to Loudon's ear.
