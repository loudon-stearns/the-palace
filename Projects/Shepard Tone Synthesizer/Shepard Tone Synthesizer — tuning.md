---
title: "Shepard Tone Synthesizer — tuning"
born: 2026-10-18
links:
  - target: "[[Shepard Tone Synthesizer]]"
    type: connects-to
    label: tuning-for
forward_vector: "I am Shepard Tone Synthesizer's record of what its steward's cycles taught it: a line for every cycle, and a numbered item when a cycle taught something the next one should carry."
ledger: tuning
standards:
  for: "what each steward cycle taught Shepard Tone Synthesizer about how it works"
  run: "one steward cycle"
  line: "- run · <date> · cycle <N> · nothing new | taught item N"
  read: "the last 40 lines with run lines set aside, plus every line not yet paid, at the start of a cycle"
  writes: "the steward cycle (process-cycle.js), in the cycle's commit; a lesson the steward offers is filed straight in as an item tagged as its offer"
  merge: union
  kept: git
  trim: never
---

# Shepard Tone Synthesizer — tuning

What Shepard Tone Synthesizer's steward cycles taught the page. The orchestrator grew this ledger on 2026-10-18, when a cycle first offered a lesson, and writes every line in it. What a cycle leaves rough stays on the scroll's trail, and the scroll's Now lists what keeps recurring.

## From cycle 10 — 2026-10-18

1. Measure fusion while the stack is moving, not only when it arrives: a lag on a continuous climb is permanent, so per-voice timing differences turn into a fixed mistuning of rate × Δτ, not just a smear between notes. *(offered by the steward, cycle 10)*
- run · 2026-10-18 · cycle 10 · taught item 1

## From cycle 11 — 2026-10-18

2. Every equivalence proven with sine voices needs checking again once voices carry overtones: a filter on the sum and a window on each voice were the same for sines and very different for sawtooths. *(offered by the steward, cycle 11)*
- run · 2026-10-18 · cycle 11 · taught item 2

## From cycle 12 — 2026-11-03

3. Stage 4's 'track the note' failure has to take the cutoff from the played note folded into one octave, one value for every voice. Computing it from each voice's own wrapped octave gives back exactly the voice's pitch and breaks nothing. *(offered by the steward, cycle 12)*
4. **Proposed for canon** · 2026-11-03 · [[Shepard Tone Synthesizer]] · § The Synthesizer Architecture, a new last paragraph after the Global Shepard Filter measurement note · superseded by item 10 *(proposed by the steward, cycle 12)*
   Why: The page's forward vector asks to become a staged teaching instrument, and now there is one to play. The architecture section should say where it lives and what it holds.
   Path: `Projects/Shepard Tone Synthesizer.md`
   > **The plugin (2026-11-03).** All four stages now play in Live as one instrument, Shepard Tone (VST3 and AU, built with [[VST Template]], in the bundle's `plugin/`). It runs one glide on pitch before the stack, ten voices from C0 to C10, the window on each voice, and each voice's filter following that voice. A Climb knob turns it into the endless glissando. Two switches break it on purpose, the way Stages 3 and 4 found it breaks: Drift gives each octave its own glide time, and Track the note takes the cutoff from the played note. Its screen draws Shepard's helix as a staircase and tilts between the side view, which is finite and shows the wrap, and the view from above, which is Escher's endless circle and the one the ear hears.

- run · 2026-11-03 · cycle 12 · taught item 3, proposed item 4 for canon

## From cycle 13 — 2026-11-04

5. Measure every break-it demo on the plugin's own render before showing it: Drift spreads only the glide toward the keys and Climb is added after it, so a held note on Climb never drifts, and a ride drawn from the theory alone would have played a healthy climb under the word 'break'. *(offered by the steward, cycle 13)*
- run · 2026-11-04 · cycle 13 · taught item 5

## From cycle 14 — 2026-11-23

6. Check a claim about the seam against the stack's own symmetry first: a stack spaced by any interval repeats every interval, so a stretched octave moves the seam onto the keyboard and into the overtones, never into the wrap. *(offered by the steward, cycle 14)*
7. **Proposed for canon** · 2026-11-23 · [[Shepard Tone Synthesizer]] · § Theory — Octave Equivalence, a new subsection after Stage 4 and before 'Where the Theory Still Has an Edge' · canon change owed *(proposed by the steward, cycle 14)*
   Why: The forward vector pairs every stage of the instrument with a theory section, and the Interval knob is the next stage. Its measurement also overturns a sentence in the current Edge list.
   Path: `Projects/Shepard Tone Synthesizer.md`
   > ### Stage 5 — The Stretched Octave, and What the Loop Really Needs
   >
   > Pair with the plugin's Interval knob, measured in `proofs/stage5_stretch_proof.py`.
   >
   > Stages 1 to 4 assumed the voices sit an octave apart. Stage 5 lets the distance move: a few cents wide like a piano's octaves, or a different cycle altogether, fifths or twelfths. The natural guess is that the wrap breaks, because a dropped voice would no longer land on its own pitch class. It doesn't. A voice that wraps drops ten intervals and lands exactly one interval below the bottom voice, so the stack keeps its shape at any spacing. One interval higher, the stack is the same sound (spectra correlate at 1.000000 from 700 to 1902 cents). The loop holds. It just closes every interval instead of every octave.
   >
   > Two other things break. The first is the keyboard. Twelve keys climb 1200 cents, and the stack now repeats every interval, so twelve keys leave it off by the shorter way round:
   >
   > > offset = min(1200 mod I, I − 1200 mod I)
   > > (cents off after twelve keys) = the shorter distance from 1200 to a whole number of intervals
   >
   > That's 12 cents at a piano-like 1212, and 204 with fifths. C stops being C. The second is fusion, and only when voices carry overtones. Sine voices are equally smooth at every spacing. Harmonic saws have a sharp notch at exactly 1200: their roughness doubles by 1205 cents and quadruples by 1230, because each voice's second overtone now beats against the voice above it. Stretch each voice's overtones by the same amount and the notch is gone. So the illusion doesn't need the octave. It needs the timbre and the spacing to agree. The octave is just the spacing a harmonic timbre agrees with.
8. **Proposed for canon** · 2026-11-23 · [[Shepard Tone Synthesizer]] · § Where the Theory Still Has an Edge, the 'Inharmonic timbres' bullet, replacing it · canon change owed *(proposed by the steward, cycle 14)*
   Why: Stage 5's measurement shows the bullet's guess, that the dropped voice misses its pitch class and the seam shows, is wrong for this stack.
   Path: `Projects/Shepard Tone Synthesizer.md`
   > - **Inharmonic timbres.** In stretched-partial instruments (see [[Piano String Inharmonicity]]), octave 'sameness' becomes approximate rather than exact. Stage 5 found the wrap survives a stretch; what fails is the agreement between a voice's overtones and the spacing. Whether a real piano's stretch, which grows across the keyboard rather than staying constant, can be matched by one Interval setting is still open.

- run · 2026-11-23 · cycle 14 · taught item 6, proposed items 7, 8 for canon

## From cycle 15 — 2026-11-23

9. A break measured in a proof has to be measured again on the instrument: how far the stack reaches below hearing sets how loud the window-on-the-mix leak is, and the plugin's 16 Hz floor made it 31 dB rather than the proof's 104. *(offered by the steward, cycle 15)*
10. **Proposed for canon** · 2026-11-23 · [[Shepard Tone Synthesizer]] · § The Synthesizer Architecture, a new last paragraph after the Global Shepard Filter measurement note · canon change owed *(proposed by the steward, cycle 15)*
    Why: The plugin now has an Interval knob and a third break-it switch, and the architecture paragraph should name what the instrument holds.
    Path: `Projects/Shepard Tone Synthesizer.md`
    > **The plugin (2026-11-03).** All four stages now play in Live as one instrument, Shepard Tone (VST3 and AU, built with [[VST Template]], in the bundle's `plugin/`). It runs one glide on pitch before the stack, ten voices from C0 to C10, the window on each voice, and each voice's filter following that voice. A Climb knob turns it into the endless glissando, and an Interval knob sets the distance between voices. Three switches break it on purpose, the ways Stages 3 and 4 found it breaks: Drift gives each octave its own glide time, Track the note takes the cutoff from the played note, and Window on the mix moves the window onto the summed audio as a filter. With sines that last one changes nothing; with saws the sound darkens and the voices below hearing leak in through their overtones. Its screen draws Shepard's helix as a staircase and tilts between the side view, which is finite and shows the wrap, and the view from above, which is Escher's endless circle and the one the ear hears.

- run · 2026-11-23 · cycle 15 · taught item 9, proposed item 10 for canon
