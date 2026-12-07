# Bent Line — the plugin

Inharmonic Wavetable Synthesis as a VST3 and AU, built on [VST Template](../../VST%20Template/template/README.md)'s shared machinery. Code `Bent`, maker Loudon Live. Born 2026-10-28 (steward cycle 10).

## What it plays

Sixty-four partials a voice, eight voices. Partial n sits at `n · f0 · 2^(Bend · c_n / 1200)`, where `c_n` is **Wavetable B**: the measured bend, in cents per slot, of one of seven real materials from `../trajectory-library/` (three Grand Piano strings, a bell, a vibraphone, a marimba, a singing bowl). How loud each partial is comes from **Wavetable A**: either the organ wall (48 FFT'd frames of the AKWF electric-organ chain, from `../dual-wavetable/dual-data.json`) or the material's own measured levels ("Own").

- **Filing** (Loudon's BOTH, 2026-10-15). *Rank* puts a bell's k-th mode in slot k. *Nearest* puts it in the harmonic slot nearest its real pitch, louder mode winning a shared slot. On the organ wall this decides which organ partial each mode wears, and what Bend 0 flattens to: Rank flattens the bell into a full harmonic series, Nearest flattens it onto the few harmonics it was nearest.
- **Bend clock.** *Note* walks Wavetable B's frames on the recording's own clock from each note-on (Speed scales it). *Manual* parks it at B position.
- **Decay** sets partial 1's decay time; upper partials die faster (`τ_n = Decay / (1 + 0.07 (n − 1))`).

Every 32 samples each voice recomputes its partials' increments, level targets (ramped over the next 32) and decays.

**Levels blend by power** (2026-12-07, steward cycle 13, from the level baton of 2026-11-19). Between two frames of Wavetable A, on either wall, each partial's level is `√((1 − a)·x² + a·y²)`, not the straight line `(1 − a)·x + a·y`. The partials sit at different frequencies, so their powers add, and this keeps the voice's power on the straight line between the two frames. The straight line fell short by `a(1 − a)·Σ(x − y)²`: on the organ wall about 0.47 dB at the middle of a typical pair and 2.1 dB at the worst; on the stiff piano C6's own levels, 2.4 dB. Level here means power, not loudness as the ear weighs it. Wavetable B's cents still blend in a straight line. The same law is in the sketch (`pow_rows`), the engine (`pmix`), the screen (`plerp`) and `../dual-wavetable/`. Measured in `check/level/`.

## The checks (2026-10-28)

`./plugin.sh all` passes: the C++ engine matches the sketch to 3–6 × 10⁻⁸ of peak on all five paths; the real processor keeps the sketch's loudness within 0.38 dB in every quarter second; strict codesign, pluginval at strictness 5, `auval -v aumu Bent Loud`, and the host check (every listed move changes the sound). `ui.py fit` passes at 920×540, 1000×600, 1600×1000.

## The screen: the glowing line (2026-11-15, steward cycle 11)

The CRT draws the page's own picture. Partial number runs across, 1 to 64; the bold line through the middle is zero cents, the harmonic series, always there. The glowing line is Wavetable B now, each partial at its bend (times Bend) on a signed log scale with marks at 10 and 100 cents, one octave and two. Its brightness along its length is Wavetable A, times velocity, envelope and each partial's own decay, so a note lights the line and the top of it dims first. Behind it, in amber, every frame of the material's measured trajectory at this bend, brightest near where the note is now. Empty slots under Nearest filing show as hollow dots on the flat line. Drag on the glass: up and down is Bend, left and right is A position.

- The plugin streams only five numbers about its newest sounding voice (`npos`, `age`, `env`, `vel`, `f0`, after the three check probes). The screen redraws the line from the same tables the engine plays, which `ui/make_visualizer.py` writes into `ui/visualizer.js` from `reference/sketch.py`. Edit `ui/visualizer.template.js`, then rerun the script. 128 per-partial probes would have worked too, but the harness writes every probe for every sample, and that would have been about a gigabyte for a 20 s path.
- The screen assumes 44.1 kHz when it darkens partials above 0.45 × the rate.
- Pictures: `proofs/glowing-line-piano-c6.png` (the stiff string's upward bow), `proofs/glowing-line-bell-nearest.png` (the bell's scatter, empty slots on the flat line), `proofs/glowing-line-piano-a2-flat.png` (Bend 0), and `proofs/glowing-line-crt.html`, the mock page replaying a harness phrase through the real processor.
- Checked 2026-11-15 on the build copy: verify (ALL GATES PASSED), `ui.py fit` at all three sizes, pluginval at strictness 5, the host check. Not installed: Live 11 and 12 were both open. Run `./plugin.sh install` with Live closed, then `validate` for auval. `./plugin.sh editor` could not photograph the real window from a headless run.

## Things learned building it

- The organ wall's frames are lumpy. With only a few slots sounding (the bowl filed Nearest uses seven), the plugin's 20 ms knob smoothing on A position reads as 0.7 dB in a quarter second against the unsmoothed sketch. That is real, not a port error, so the A sweep is tested on the piano path, where 64 slots average it out.
- The host check splits its `hostcheck` moves on spaces, so a menu label with a space can't be reached from `plugin.json`. Hence "Own", not "Its own".

## Open

- The power blend (2026-12-07) is built and verified (ALL GATES PASSED, engine = sketch to 3–6 × 10⁻⁸) but not installed: Live 12 was open. Run `./plugin.sh install` with Live closed.

- Nobody has played it in Live yet.
- The glowing line has been seen only in the mock page, not in Live's own window.
- It is quiet at the defaults (about −35 dBFS RMS on one note at Level −12).
- Wavetable C (per-partial pan) is not in it; the output is mono.
