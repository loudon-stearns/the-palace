---
title: "Inharmonic Wavetable Synthesis — tuning"
born: 2026-10-28
links:
  - target: "[[Inharmonic Wavetable Synthesis]]"
    type: connects-to
    label: tuning-for
forward_vector: "I am Inharmonic Wavetable Synthesis's record of what its steward's cycles taught it: a line for every cycle, a numbered item when a cycle taught something the next one should carry, and one for each change to the house its steward proposed, kept here until Loudon's review."
ledger: tuning
standards:
  for: "what each steward cycle taught Inharmonic Wavetable Synthesis about how it works"
  run: "one steward cycle"
  line: "- run · <date> · cycle <N> · nothing new | taught item N | proposed item N for canon"
  read: "the last 40 lines with run lines set aside, plus every line not yet paid, at the start of a cycle"
  writes: "the steward cycle (process-cycle.js), in the cycle's commit; a lesson the steward offers is filed straight in as an item tagged as its offer, and a canon edit it proposes as an item tagged as its proposal, which the page does not take in until Loudon's review"
  merge: union
  kept: git
  trim: never
---

# Inharmonic Wavetable Synthesis — tuning

What Inharmonic Wavetable Synthesis's steward cycles taught the page, and the changes to the house its steward proposed. The orchestrator grew this ledger on 2026-10-28, when a cycle first offered a lesson or proposed a change, and writes every line in it. A proposal waits here for Loudon's review; the page takes it in only on his yes. What a cycle leaves rough stays on the scroll's trail, and the scroll's Now lists what keeps recurring.

## From cycle 10 — 2026-10-28

1. Under Nearest filing a stiff piano string's upper partials climb past their own slots (Piano C6 fills 32 of 64), so filing is not only a bell question. And with only a few slots sounding, the organ wall's lumpy frames turn the plugin's 20 ms knob smoothing into a 0.7 dB loudness gap against the sketch, so test A-position sweeps on a material that fills all 64 slots. *(offered by the steward, cycle 10)*
2. **Proposed for canon** · 2026-10-28 · [[Inharmonic Wavetable Synthesis]] · § Open Questions, the '— progressed:' line under the question on deriving Wavetable B from recordings · canon change owed *(proposed by the steward, cycle 10)*
   Why: The line still says the filing question is open, but Loudon answered it, and the answer is now a control on a working instrument.
   Path: `Projects/Inharmonic Wavetable Synthesis.md`
   >   — progressed: real piano notes, a bell, a vibraphone, a marimba and a singing bowl are measured into `trajectory-library/`, and all seven play in Bent Line, the plugin in `plugin/`. Filing is a switch there, Rank or Nearest (Loudon, 2026-10-15: both). The pitched half is under way; unpitched sources stay open.

- run · 2026-10-28 · cycle 10 · taught item 1, proposed item 2 for canon

## From cycle 11 — 2026-11-15

3. A plugin screen that needs per-partial state can take a handful of voice numbers as probes and redraw from the engine's own tables inlined into visualizer.js. Per-partial probes cost the check harness probes × samples × 8 bytes, about a gigabyte for 128 probes over a 20 s path. *(offered by the steward, cycle 11)*
4. **Proposed for canon** · 2026-11-15 · [[Inharmonic Wavetable Synthesis]] · § The Glowing Line UI, a new last paragraph · canon change owed *(proposed by the steward, cycle 11)*
   Why: The section describes the display as a design; it now exists on a working instrument, and the next reader should know where to find it.
   Path: `Projects/Inharmonic Wavetable Synthesis.md`
   > Built (2026-11-15): the glowing line is the screen of Bent Line, the plugin in `plugin/`. Partial number runs across, the flat line holds the middle, the measured bend glows off it as bright as each partial is loud, and the material's other frames ghost behind it in amber. A drag up and down bends the line. One line, the newest voice; the bundle of unison lines is not drawn yet.

- run · 2026-11-15 · cycle 11 · taught item 3, proposed item 4 for canon

## From cycle 12 — 2026-11-15

5. At real piano stiffness Sethares' smoothest octave moves only 2 to 8 cents (1208¢ at piano C6's fit), so a teaching slider stopped at piano would show nearly nothing. Run it on to bar stiffness and say so in words. *(offered by the steward, cycle 12)*
- run · 2026-11-15 · cycle 12 · taught item 5

## From cycle 13 — 2026-12-07

6. The organ wavetable build_dual.py reads lives outside git and was rewritten on 15 November, so a full rerun silently changes dual-data.json, the organ wall the plugin is built and checked on. Splice the page from the template alone unless the organ itself is meant to change. *(offered by the steward, cycle 13)*
7. **Proposed for canon** · 2026-12-07 · [[Inharmonic Wavetable Synthesis]] · § Active Baton (the whole section, at the end of the page) · canon change owed *(proposed by the steward, cycle 13)*
   Why: The baton's move is done in all three places it named, plus the screen, and checked against the sketch. Its own checklist says to retire it at close, and I don't write the house or the board.
   Path: `Projects/Inharmonic Wavetable Synthesis.md`
   > (remove the section: the level baton's move has landed. Also delete `Inharmonic Wavetable Synthesis — baton — level.md`, and close its card with `node _ops/stigmergy/close-handoff.mjs "Inharmonic Wavetable Synthesis" --commit <this cycle's commit>`.)
8. **Proposed for canon** · 2026-12-07 · [[Inharmonic Wavetable Synthesis]] · § The Additive Synthesis Engine, step 1 · canon change owed *(proposed by the steward, cycle 13)*
   Why: The page's engine recipe is what a builder copies, and it now differs from what the plugin does in the one place the level baton fixed.
   Path: `Projects/Inharmonic Wavetable Synthesis.md`
   > 1. Read amplitude Aₙ from current position in Wavetable A. Between two frames, blend each partial by power, Aₙ = √((1−t)·aₙ² + t·bₙ²), so the voice's power runs straight between them rather than thinning in the middle.

- run · 2026-12-07 · cycle 13 · taught item 6, proposed items 7, 8 for canon

## From cycle 14 — 2026-12-07

9. The box's stretched cents scale makes a 600¢ miss look nearly on target at the flat end, so a match has to be judged by its score, never by eye. *(offered by the steward, cycle 14)*
10. **Proposed for canon** · 2026-12-07 · [[The Curve Is the Material]] · § Design Implication: Function Library Over Freehand Curve, a new last paragraph · canon change owed *(proposed by the steward, cycle 14)*
    Why: The page claims the library should be the front door. The first measured test supports that for strings and shows where it doesn't hold yet.
    Path: `The Curve Is the Material.md`
    > Tested (2026-12-07, Inharmonic Wavetable Synthesis's editor-studies): with four families (string, log stretch, membrane, bar), the library matches a measured piano string to within a few cents but reaches neither a measured bell nor a vibraphone filed by rank. The closest, the membrane with two nodal diameters, is still about 600¢ off, because their rank-filed lines fall far below the flat line and nearly every family bends up. Until a family crowds its modes in the way a bell's do, or the bell is filed by Nearest, free drawing is the only door to the bell.

- run · 2026-12-07 · cycle 14 · taught item 9, proposed item 10 for canon
