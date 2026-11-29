---
title: "Neural Granular Synthesis — tuning"
born: 2026-10-18
links:
  - target: "[[Neural Granular Synthesis]]"
    type: connects-to
    label: tuning-for
forward_vector: "I am Neural Granular Synthesis's record of what its steward's cycles taught it: a line for every cycle, and a numbered item when a cycle taught something the next one should carry."
ledger: tuning
standards:
  for: "what each steward cycle taught Neural Granular Synthesis about how it works"
  run: "one steward cycle"
  line: "- run · <date> · cycle <N> · nothing new | taught item N"
  read: "the last 40 lines with run lines set aside, plus every line not yet paid, at the start of a cycle"
  writes: "the steward cycle (process-cycle.js), in the cycle's commit; a lesson the steward offers is filed straight in as an item tagged as its offer"
  merge: union
  kept: git
  trim: never
---

# Neural Granular Synthesis — tuning

What Neural Granular Synthesis's steward cycles taught the page. The orchestrator grew this ledger on 2026-10-18, when a cycle first offered a lesson, and writes every line in it. What a cycle leaves rough stays on the scroll's trail, and the scroll's Now lists what keeps recurring.

## From cycle 15 — 2026-10-18

1. Wrapping noise back into range keeps a crowd's overall spread fixed while changing only how evenly it's covered. That's how to separate 'where the lock is' from 'how hard it hits' in this engine. *(offered by the steward, cycle 15)*
- run · 2026-10-18 · cycle 15 · taught item 1

## From cycle 16 — 2026-10-18

2. The crowd's synchrony moves no faster than a few hertz below the lock, so a 10 ms snapshot meter is safe; jitter in its trace is the crowd surging, not the meter aliasing. *(offered by the steward, cycle 16)*
- run · 2026-10-18 · cycle 16 · taught item 2

## From cycle 17 — 2026-11-07

3. Streaming two histograms of where the followers and the pacemakers sit around the crowd's mean phase is enough for the screen to draw every neuron, so a plugin's picture of a population needs no per-neuron state on the probe feed. *(offered by the steward, cycle 17)*
4. **Proposed for canon** · 2026-11-07 · [[Neural Granular Synthesis]] · § Staged Development, after the Phase 3 paragraph · superseded by item 8 *(proposed by the steward, cycle 17)*
   Why: The entry still describes the population stage as a future Faust build; it now exists as a plugin, in a different tool.
   Path: `Projects/Neural Granular Synthesis.md`
   > **Where it stands (November 2026)**: Phase 3 is playable as **Neural Granular**, a VST3/AU instrument made from [[VST Template]] (`plugin/` in this bundle). A crowd of 32 to 256 phase neurons with Kuramoto coupling, played by MIDI. Tightness and Life are the two big knobs, and its screen draws the raster plot as a tunnel the crowd falls down. Its engine matches the numpy sketch sample for sample, and it costs under 4 % of one core at 256 neurons. It was built in C++ through the template, not in Faust.

- run · 2026-11-07 · cycle 17 · taught item 3, proposed item 4 for canon

## From cycle 18 — 2026-11-07

5. Crowd size sets the lock's character, not just its steadiness: with the default lumpiness, small crowds agree well before the line 1/(1 − life) and big crowds hold it sharp, so that line is exact only for crowds of 512 or more. *(offered by the steward, cycle 18)*
6. **Proposed for canon** · 2026-11-07 · [[Neural Granular Synthesis]] · § Open Questions, under 'What is the minimum population size for perceptually stable timbres?' · canon change owed *(proposed by the steward, cycle 18)*
   Why: The open question now has a measured answer, and the answer reframes it: size changes how the lock behaves, not whether the sound is stable.
   Path: `Projects/Neural Granular Synthesis.md`
   >   — progressed on [[Neural Granular Synthesis — scroll]] (2026-11-07): measured on the plugin's own engine from 32 to 1024 neurons. There is no single minimum, because size changes the lock's character. A steady locked tone settles by 128. Small crowds agree early and softly, well before the line. Crowds of 512 or more hold the line sharp, and they surge hardest right on it. Size is a character knob. Nobody has listened yet.

- run · 2026-11-07 · cycle 18 · taught item 5, proposed item 6 for canon

## From cycle 19 — 2026-11-29

7. Tightness is measured against each crowd's own pitch, so the lock line doesn't depend on the note: a polyphonic chord of same-size crowds locks as one, and making notes lock in their own time needs something that differs between the crowds. *(offered by the steward, cycle 19)*
8. **Proposed for canon** · 2026-11-29 · [[Neural Granular Synthesis]] · § Staged Development, after the Phase 3 paragraph · superseded by item 10 *(proposed by the steward, cycle 19)*
   Why: The plugin now plays chords; the earlier proposal describes one crowd only.
   Path: `Projects/Neural Granular Synthesis.md`
   > **Where it stands (November 2026)**: Phase 3 is playable as **Neural Granular**, a VST3/AU instrument made from [[VST Template]] (`plugin/` in this bundle). Up to four crowds of 32 to 256 phase neurons, one per held note, with Kuramoto coupling, played by MIDI; one voice is the mono instrument. Tightness and Life are the two big knobs. Its screen draws the raster plot as a tunnel the crowd falls down, one tunnel per crowd, nested. Its engine matches the numpy sketch sample for sample, and four crowds of 128 cost about 10 % of one core. It was built in C++ through the template, not in Faust.

- run · 2026-11-29 · cycle 19 · taught item 7, proposed item 8 for canon

## From cycle 20 — 2026-11-29

9. A pull at ratio a:b with a above 1 splits a phase crowd into a clumps that cancel, so only a partner a whole-number fraction below (a = 1) raises a crowd's agreement: the harmonic series sets how a chord of crowds locks, not consonance. *(offered by the steward, cycle 20)*
10. **Proposed for canon** · 2026-11-29 · [[Neural Granular Synthesis]] · § Staged Development, after the Phase 3 paragraph · canon change owed *(proposed by the steward, cycle 20)*
    Why: The plugin's crowds now pull on each other through the harmonic series. That ties the page's link to Harmonicity and Inharmonicity to something you can play.
    Path: `Projects/Neural Granular Synthesis.md`
    > **Where it stands (November 2026)**: Phase 3 is playable as **Neural Granular**, a VST3/AU instrument made from [[VST Template]] (`plugin/` in this bundle). Up to four crowds of 32 to 256 phase neurons, one per held note, with Kuramoto coupling, played by MIDI; one voice is the mono instrument. Tightness and Life are the two big knobs. **Chord pull** lets crowds hear each other, and it follows the harmonic series: a note that is a whole multiple of another held note is pulled into agreement with it, so open voicings lock well under the line while thirds and tritones stay hiss. Its screen draws the raster plot as a tunnel the crowd falls down, one tunnel per crowd, nested. Its engine matches the numpy sketch sample for sample, and four crowds of 128 cost about 8 % of one core, 16 % with the pull on. It was built in C++ through the template, not in Faust.

- run · 2026-11-29 · cycle 20 · taught item 9, proposed item 10 for canon

## From cycle 21 — 2026-11-29

11. The harness writes every probe after the audio, about 40 MB for each second rendered, so on a nearly full disk a long render fails as a reshape error. Check free space first, or measure in short engine cells and take long renders as audio alone. *(offered by the steward, cycle 21)*
12. **Proposed for canon** · 2026-11-29 · [[Neural Granular Synthesis]] · § Open Questions, under 'Does coupling strength correlate with a dimension of timbre space?' · canon change owed *(proposed by the steward, cycle 21)*
    Why: The open question has a measured answer, and it tells the forward vector which knobs are its control surface.
    Path: `Projects/Neural Granular Synthesis.md`
    >   — progressed on [[Neural Granular Synthesis — scroll]] (2026-11-29): measured on the plugin's own engine. Coupling is the tone axis. It takes the crowd from hiss to a harmonic tone, and the lock also darkens the sound, so brightness dips just where agreement arrives. Brightness has a knob of its own: the spike's width changes how bright it is and leaves the crowd's agreement exactly as it was. Nobody has listened yet.
13. **Proposed for canon** · 2026-11-29 · [[Neural Granular Synthesis]] · § Open Questions, under 'Can we tune threshold variance to target specific regions of timbre space?' · canon change owed *(proposed by the steward, cycle 21)*
    Why: The measurement answers this question differently from how the page frames it, and the difference is the useful part.
    Path: `Projects/Neural Granular Synthesis.md`
    >   — progressed on [[Neural Granular Synthesis — scroll]] (2026-11-29): partly. In the plugin, spread doesn't move the lock, because tightness is measured against it. Spread roughens the locked tone instead: a wide crowd's tone gets less pure as you tighten past the lock. It aims at roughness, not at where the tone appears.

- run · 2026-11-29 · cycle 21 · taught item 11, proposed items 12, 13 for canon
