---
title: "Floquet Time-Modulated Loops — tuning"
born: 2026-11-03
links:
  - target: "[[Floquet Time-Modulated Loops]]"
    type: connects-to
    label: tuning-for
forward_vector: "I am Floquet Time-Modulated Loops's record of what its steward's cycles taught it: a line for every cycle, a numbered item when a cycle taught something the next one should carry, and one for each change to the house its steward proposed, kept here until Loudon's review."
ledger: tuning
standards:
  for: "what each steward cycle taught Floquet Time-Modulated Loops about how it works"
  run: "one steward cycle"
  line: "- run · <date> · cycle <N> · nothing new | taught item N | proposed item N for canon"
  read: "the last 40 lines with run lines set aside, plus every line not yet paid, at the start of a cycle"
  writes: "the steward cycle (process-cycle.js), in the cycle's commit; a lesson the steward offers is filed straight in as an item tagged as its offer, and a canon edit it proposes as an item tagged as its proposal, which the page does not take in until Loudon's review"
  merge: union
  kept: git
  trim: never
---

# Floquet Time-Modulated Loops — tuning

What Floquet Time-Modulated Loops's steward cycles taught the page, and the changes to the house its steward proposed. The orchestrator grew this ledger on 2026-11-03, when a cycle first offered a lesson or proposed a change, and writes every line in it. A proposal waits here for Loudon's review; the page takes it in only on his yes. What a cycle leaves rough stays on the scroll's trail, and the scroll's Now lists what keeps recurring.

## From cycle 1 — 2026-11-03

1. Run a codebox's own text in Node against its reference before trusting its comments. Here the arithmetic matched to 1e-15 while the test list's threshold, Q, tongue width and default noise were all off, because the comments were written from the plan, not measured from the code. *(offered by the steward, cycle 1)*
2. **Proposed for canon** · 2026-11-03 · [[Floquet Time-Modulated Loops]] · § Open Questions, the bullet 'Does the tanh saturation in Stage 1 distort the Strutt picture?', a new progressed line after the existing one · superseded by item 8 *(proposed by the steward, cycle 1)*
   Why: The open question asked whether a different saturation is the right sound; now there is a measured, audible answer to choose from.
   Path: `Projects/Floquet Time-Modulated Loops.md`
   >   — progressed (2026-11-03): heard three ways to stop the growth: the build's state clip with tanh, damping that grows with the ring's energy, and a stiffening spring. All three hold the pitch at exactly half the pump, because the tongue locks it. They differ in overtones: tanh's odd harmonics land on the Floquet ladder's own frequencies and hide it, while energy-dependent damping leaves the ladder as the linear theory makes it ([[Mathieu Resonator — offline check|the offline check]]).

- run · 2026-11-03 · cycle 1 · taught item 1, proposed item 2 for canon

## From cycle 2 — 2026-11-03

3. Name a render after measuring it, not before: I titled the 2× comb 'octave' from the theory, and it measured as odd harmonics at the same pitch, because the noise chose which pulses fill the slots. *(offered by the steward, cycle 2)*
4. **Proposed for canon** · 2026-11-03 · [[Floquet Time-Modulated Loops]] · § Stages 2–5 — the development arc, ### Stage 2 — Floquet Comb, a new paragraph after the first · superseded by item 6 *(proposed by the steward, cycle 2)*
   Why: The Stage 2 sketch predicted tongues and comb peaks that shift, but not where the tongues are or how narrow. Now that is measured, and it changes the instrument's knob design and its cross-domain hook.
   Path: `Projects/Floquet Time-Modulated Loops.md`
   > First proof (2026-11-03, Python, [[Pumped Comb — first proof|the proof note]]): pumping only the loop gain of a dying Karplus-Strong string makes it grow only when the pump runs at a whole-number multiple of the loop rate. The tongues sit at n, not at the resonator's 2/n, and they are a few cents wide, wider for a darker loop filter. Inside a tongue the ring narrows into pulses riding the gain peak, which is active mode-locking, the laser's way of making short pulses: a closer cross-domain hook for this stage than plasma decay. At 2× and 3× the seed noise picks which pulse slots fill, so the same knobs can give different timbres.

- run · 2026-11-03 · cycle 2 · taught item 3, proposed item 4 for canon

## From cycle 3 — 2026-11-03

5. A tongue has two widths, and you have to measure both before setting a knob's range: the narrow range where a ring grows out of noise, and the wider range where a ring that's already loud keeps holding (here ±1.7 versus about ±8 cents). *(offered by the steward, cycle 3)*
6. **Proposed for canon** · 2026-11-03 · [[Floquet Time-Modulated Loops]] · § Stages 2–5 — the development arc, ### Stage 2 — Floquet Comb, a new paragraph after the first · canon change owed *(proposed by the steward, cycle 3)*
   Why: Adds what the two-pump proof measured to the Stage 2 sketch, and corrects the tongue width to its two meanings.
   Path: `Projects/Floquet Time-Modulated Loops.md`
   > First proofs (2026-11-03, Python and the browser; [[Pumped Comb — first proof|the first note]], [[Pumped Comb — two pumps|the two-pump note]]): pumping only the loop gain of a dying Karplus-Strong string makes it grow only when the pump runs at a whole-number multiple of the loop rate. The tongues sit at n, not at the resonator's 2/n. A ring grows out of noise only within a few cents, though a ring that's already loud keeps holding to about ±8 cents without following the pump. Inside a tongue the ring narrows into pulses riding the gain peak. That is active mode-locking, the laser's way of making short pulses, and a closer cross-domain hook for this stage than plasma decay. Add a length pump and the two together make a sustained tone with partials between the harmonics, which neither makes alone. It survives deep length wobble only when the length rate is a whole number (or a half) times the loop rate, so the pulse meets the gain peak each pass. At stray rates the tone dies.

- run · 2026-11-03 · cycle 3 · taught item 5, proposed item 6 for canon

## From cycle 4 — 2026-11-03

7. Check whether an off-theory result is physics or the integrator by changing the step size: the gentle tongue's lean grew at 55 Hz and shrank at 880 Hz, so it is the Mathieu tongue's own second-order bend. *(offered by the steward, cycle 4)*
8. **Proposed for canon** · 2026-11-03 · [[Floquet Time-Modulated Loops]] · § Open Questions, the bullet 'Does the tanh saturation in Stage 1 distort the Strutt picture?', a new progressed line after the existing one · canon change owed *(proposed by the steward, cycle 4)*
   Why: The question asked which saturation is the right sound; Loudon answered it, and the measured level law is the reason it teaches well.
   Path: `Projects/Floquet Time-Modulated Loops.md`
   >   — settled (2026-11-04): Loudon chose damping that grows with the ring's energy over the build's state clip and tanh. Heard three ways, all three held the pitch at half the pump, but tanh's odd harmonics land on the Floquet ladder and hide it. With the gentle damping, the ring settles at E = (q/2 − ζ)/g, so its level follows the pump depth (measured within 3 %), and the ladder stays as the linear theory makes it ([[Gentle Resonator — what the codebox needs|the measurements]]).

- run · 2026-11-03 · cycle 4 · taught item 7, proposed item 8 for canon

## From cycle 5 — 2026-11-03

9. Check a surface's power on its unmoved rung before using it as a filter: it says up front whether the filter keeps the input's pitch (Theta 38 %) or gives it all away once the scan is fast (Membrane 0 %). *(offered by the steward, cycle 5)*
10. **Proposed for canon** · 2026-11-03 · [[Floquet Time-Modulated Loops]] · § Stages 2–5 — the development arc, ### Stage 3 — Floquet Kernel (wavetable as filter), a new paragraph after the first · superseded by item 12 *(proposed by the steward, cycle 5)*
    Why: The Stage 3 sketch claims a surface's synthesis character returns as a filter character; the first proof measured how, and named the three kinds.
    Path: `Projects/Floquet Time-Modulated Loops.md`
    > First proof (2026-11-04, Python; [[Floquet Kernel — first proof|the note]]): read a surface's fast axis as 512 taps and scan its slow axis at f_mod, and a surface mode (m, n) becomes a passband at m × 93.75 Hz whose output is moved by n × f_mod. The surface's 2D spectrum is the filter's map, and a sine test matches it to 0.0001 dB. The surfaces turn out to be different kinds of filter: Theta keeps the input's pitch, Membrane has nothing on its unmoved rung and gives the pitch away once the scan is fast, and Penrose splits the input into five bands, each moved its own distance.

- run · 2026-11-03 · cycle 5 · taught item 9, proposed item 10 for canon

## From cycle 6 — 2026-11-03

11. Before porting a heavy filter that changes over time, take the 2D Fourier transform of its kernel. If the energy sits on a few modes, a bank of band-pass and frequency-shift pairs is exact and cheap, and the shape of the modes can say what the filter is (Knot Shadow's diagonal is a pitch shifter). *(offered by the steward, cycle 6)*
12. **Proposed for canon** · 2026-11-03 · [[Floquet Time-Modulated Loops]] · § Stages 2–5 — the development arc, ### Stage 3 — Floquet Kernel (wavetable as filter), a new paragraph after the first · superseded by item 14 *(proposed by the steward, cycle 6)*
    Why: The Stage 3 sketch claims a surface's synthesis character returns as a filter character. Two proofs now say how, and how to run it cheaply.
    Path: `Projects/Floquet Time-Modulated Loops.md`
    > First proofs (2026-11-04, Python and the browser; [[Floquet Kernel — first proof|the first note]], [[Floquet Kernel — mode bank|the mode bank]]): read a surface's fast axis as 512 taps and scan its slow axis at f_mod, and a surface mode (m, n) becomes a passband at m × 93.75 Hz whose output is moved by n × f_mod. The surface's 2D spectrum is the filter's map. Because of this, the filter can run as a small bank of band-pass and frequency-shift pairs, exact for the modes it keeps. Five of the nine surfaces need 4 to 32 modes. Stiff String and Chladni Ghost need hundreds. The surfaces are different kinds of filter. Theta keeps the input's pitch. Membrane gives the pitch away once the scan is fast. Penrose splits the input into five bands, each moved its own distance. Knot Shadow, whose modes lie on one diagonal, is a pitch shifter: the sliding-delay kind, reached from a surface.

- run · 2026-11-03 · cycle 6 · taught item 11, proposed item 12 for canon

## From cycle 7 — 2026-11-03

13. Test an effect on real material with a measure before naming it: Knot Shadow measured as a pitch shifter on sines at its band centres, and on a voice it shifts each band by hertz, so it is only a pitch shifter once its scan is locked to the pitch. *(offered by the steward, cycle 7)*
14. **Proposed for canon** · 2026-11-03 · [[Floquet Time-Modulated Loops]] · § Stages 2–5 — the development arc, ### Stage 3 — Floquet Kernel (wavetable as filter), a new paragraph after the first · superseded by item 16 *(proposed by the steward, cycle 7)*
    Why: Item 12 called Knot Shadow a pitch shifter; on a voice that holds only with the scan locked to the pitch, and the locked scan is the finding that makes the filter playable.
    Path: `Projects/Floquet Time-Modulated Loops.md`
    > First proofs (2026-11-04, Python and the browser; [[Floquet Kernel — first proof|the first note]], [[Floquet Kernel — mode bank|the mode bank]], [[Floquet Kernel — on real sounds|on real sounds]]): read a surface's fast axis as 512 taps and scan its slow axis at f_mod, and a surface mode (m, n) becomes a passband at m × 93.75 Hz whose output is moved by n × f_mod. The surface's 2D spectrum is the filter's map, so the filter can run as a small bank of band-pass and frequency-shift pairs, exact for the modes it keeps. Five of the nine surfaces need 4 to 32 modes; Stiff String and Chladni Ghost need hundreds. The surfaces are different kinds of filter: Theta keeps the input's pitch, Membrane gives it away once the scan is fast, Penrose splits the input into five bands each moved its own distance, and Knot Shadow moves its three bands in proportion to their centres. It goes over any sound. Its musical form is a scan locked to the input's pitch, f_mod = r × f0: a partial moved n steps lands at (h + n·r) × f0, so when n·r is whole the output stays in tune as the pitch moves (a plucked melody through Theta, locked at 2× the pitch, keeps 0.95 of its energy on harmonics; fixed at the same rate, 0.53). On a voice, Knot Shadow with a fixed scan is part pitch shift, part ring modulation; locked, it stays harmonic.

- run · 2026-11-03 · cycle 7 · taught item 13, proposed item 14 for canon

## From cycle 8 — 2026-11-03

15. Before blaming a part, build an input whose truth you know: the voice rebuilt at a known pitch showed the 'tracker failure' was mostly my measure smearing a gliding pitch, and that a pitch error costs rung × ratio harmonics, so each surface has its own tracker budget. *(offered by the steward, cycle 8)*
16. **Proposed for canon** · 2026-11-03 · [[Floquet Time-Modulated Loops]] · § Stages 2–5 — the development arc, ### Stage 3 — Floquet Kernel (wavetable as filter), a new paragraph after the first · canon change owed *(proposed by the steward, cycle 8)*
    Why: Item 14 left the voice case open; the known-pitch test shows when the locked scan can follow a live voice and when it can't, and that sets the codebox's pitch input.
    Path: `Projects/Floquet Time-Modulated Loops.md`
    > First proofs (2026-11-04, Python and the browser; [[Floquet Kernel — first proof|the first note]], [[Floquet Kernel — mode bank|the mode bank]], [[Floquet Kernel — on real sounds|on real sounds]], [[Floquet Kernel — on a voice|on a voice]]): read a surface's fast axis as 512 taps and scan its slow axis at f_mod, and a surface mode (m, n) becomes a passband at m × 93.75 Hz whose output is moved by n × f_mod. The surface's 2D spectrum is the filter's map, so the filter can run as a small bank of band-pass and frequency-shift pairs, exact for the modes it keeps. Five of the nine surfaces need 4 to 32 modes; Stiff String and Chladni Ghost need hundreds. The surfaces are different kinds of filter: Theta keeps the input's pitch, Membrane gives it away once the scan is fast, Penrose splits the input into five bands each moved its own distance, and Knot Shadow moves its three bands in proportion to their centres. It goes over any sound. Its musical form is a scan locked to the input's pitch, f_mod = r × f0: a partial moved n steps lands at (h + n·r) × f0, so when n·r is whole the output stays in tune as the pitch moves (a plucked melody through Theta, locked at 2× the pitch, keeps 0.95 of its energy on harmonics; fixed at the same rate, 0.53). A pitch error is multiplied by n·r too, so each surface has its own tracker budget: Theta and Knot Shadow follow a voice through any ordinary pitch tracker, while Penrose, which moves partials 12 and 20 harmonics, needs its pitch within about 0.25 % and belongs on a synth voice, where the pitch is the note.

- run · 2026-11-03 · cycle 8 · taught item 15, proposed item 16 for canon

## From cycle 9 — 2026-11-03

17. Before treating an inverse problem as a search, check whether the forward map is a transform you already measured: here the surface's 2D spectrum was the filter's map, so solving backward was an inverse 2D Fourier series plus one rounding. *(offered by the steward, cycle 9)*
18. **Proposed for canon** · 2026-11-03 · [[Floquet Time-Modulated Loops]] · § Stages 2–5 — the development arc, ### Stage 4 — Floquet Engineering instrument, a new paragraph after the first · superseded by item 20 *(proposed by the steward, cycle 9)*
    Why: The Stage 4 sketch calls the inverse problem thesis-scale; the first proof shows the tractable case and names where the hard part actually begins.
    Path: `Projects/Floquet Time-Modulated Loops.md`
    > First proof (2026-11-04, Python; [[Working Backward — first proof|the note]]): built on the Stage 3 surface filter, the inverse problem is a lookup, not a search. The surface's 2D spectrum is the filter's map, so each target partial becomes one mode: feed it from the nearest input harmonic, take that harmonic's tap-band, and round the move it needs into rungs of the scan rate. Over a sawtooth at G3, with the scan locked at the pitch ÷ 32, all 24 piano partials (B = 0.0004) and a glockenspiel bar's six land where the design put them. The only error is the rounding, 5.5 cents at worst (1.4 at ÷128). That rounding is the nature of the thing: every line sits on harmonics plus whole scan steps, so the inharmonic result is exactly periodic at the scan rate. The choice of nearest harmonic folds each move into half a harmonic either way, the design-side image of a Brillouin zone. A Hann window over the taps cuts the stray power tenfold. One surface serves about a semitone, because its bands are fixed in hertz. Reading the taps in pitch periods would free it, which brings the Stage 2 string back as the loop. Arbitrary targets, the open part of the question, start where partials stray far from any harmonic.

- run · 2026-11-03 · cycle 9 · taught item 17, proposed item 18 for canon

## From cycle 10 — 2026-11-25

19. When a filter designed in hertz should hold across notes, index its taps in pitch periods: the design becomes a table in harmonic numbers, the same at every note, and the only new part is a low-pass that follows the pitch against folding. *(offered by the steward, cycle 10)*
20. **Proposed for canon** · 2026-11-25 · [[Floquet Time-Modulated Loops]] · § Stages 2–5 — the development arc, ### Stage 4 — Floquet Engineering instrument, a new paragraph after the first · superseded by item 22 *(proposed by the steward, cycle 10)*
    Why: Item 18 told the page that one surface serves a semitone; the period-read taps lift that limit, and the paragraph should say so.
    Path: `Projects/Floquet Time-Modulated Loops.md`
    > First proofs (2026-11-04 and 2026-11-25, Python; [[Working Backward — first proof|the first note]], [[Working Backward — every note|every note]]): built on the Stage 3 surface filter, the inverse problem is a lookup, not a search. The surface's 2D spectrum is the filter's map, so each target partial becomes one mode: feed it from the nearest input harmonic, take that harmonic's tap-band, and round the move it needs into rungs of the scan rate. Over a sawtooth with the scan locked at the pitch ÷ 32, all 24 piano partials (B = 0.0004) and a glockenspiel bar's six land where the design put them. The only error is the rounding, 5.5 cents at worst (1.4 at ÷128). That rounding is the nature of the thing: every line sits on harmonics plus whole scan steps, so the inharmonic result is exactly periodic at the scan rate. Choosing the nearest harmonic folds each move into half a harmonic either way, the design-side image of a Brillouin zone. Read the taps in samples and one surface serves about a semitone. Read them in pitch periods (64 a period, through a low-pass at 32 harmonics that follows the pitch) and one surface, written in harmonic numbers alone, plays C2 to C5 with 0.0002 % of its power off the design. A filter a few periods long is a delay line tuned to the note, so the Stage 2 string returns as the reader. Arbitrary targets, the open part of the question, start where partials stray far from any harmonic.

- run · 2026-11-25 · cycle 10 · taught item 19, proposed item 20 for canon

## From cycle 11 — 2026-11-25

21. When a filter reads its taps in pitch periods and the pitch moves, place each tap by the note's phase history, not the current period: retuned taps break under a light vibrato, while phase-indexed ones hold through an octave glide. *(offered by the steward, cycle 11)*
22. **Proposed for canon** · 2026-11-25 · [[Floquet Time-Modulated Loops]] · § Stages 2–5 — the development arc, ### Stage 4 — Floquet Engineering instrument, a new paragraph after the first · canon change owed *(proposed by the steward, cycle 11)*
    Why: Item 20 described the solve with the target loudness copied from the sawtooth and the note held still; both are now measured, and the phase-indexed reader is the codebox's key constraint.
    Path: `Projects/Floquet Time-Modulated Loops.md`
    > First proofs (2026-11-04 and 2026-11-25, Python; [[Working Backward — first proof|the first note]], [[Working Backward — every note|every note]], [[Working Backward — loudness and a moving pitch|loudness and a moving pitch]]): built on the Stage 3 surface filter, the inverse problem is a lookup, not a search. The surface's 2D spectrum is the filter's map, so each target partial becomes one mode: feed it from the nearest harmonic the input has, take that harmonic's tap-band, round the move it needs into rungs of the scan rate, and set its gain to the target loudness over the input's. A piano struck at 1/7 (7, 14 and 21 silent) and a voiced glockenspiel bar land within 0.1 dB from a sawtooth or a square wave, one harmonic feeding several partials where the input is sparse. The only pitch error is the rounding, 5.5 cents at worst with the scan at the pitch ÷ 32: every line sits on harmonics plus whole scan steps, so the inharmonic result is exactly periodic at the scan rate. Read the taps in pitch periods (64 a period, behind a low-pass at 32 harmonics that follows the pitch) and one surface, written in harmonic numbers alone, plays C2 to C5. When the pitch moves, each tap must read where the note's phase was, not the current period: phase-indexed taps hold through vibrato and an octave glide, and retuned ones break under a light vibrato. A filter a few periods long is a delay line tuned to the note, so the Stage 2 string returns as the reader. Arbitrary targets, the open part of the question, start where partials stray far from any harmonic.

- run · 2026-11-25 · cycle 11 · taught item 21, proposed item 22 for canon
