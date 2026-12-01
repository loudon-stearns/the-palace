---
title: "Mycelial Reverb — tuning"
born: 2026-11-29
links:
  - target: "[[Mycelial Reverb]]"
    type: connects-to
    label: tuning-for
forward_vector: "I am Mycelial Reverb's record of what its steward's cycles taught it: a line for every cycle, a numbered item when a cycle taught something the next one should carry, and one for each change to the house its steward proposed, kept here until Loudon's review."
ledger: tuning
standards:
  for: "what each steward cycle taught Mycelial Reverb about how it works"
  run: "one steward cycle"
  line: "- run · <date> · cycle <N> · nothing new | taught item N | proposed item N for canon"
  read: "the last 40 lines with run lines set aside, plus every line not yet paid, at the start of a cycle"
  writes: "the steward cycle (process-cycle.js), in the cycle's commit; a lesson the steward offers is filed straight in as an item tagged as its offer, and a canon edit it proposes as an item tagged as its proposal, which the page does not take in until Loudon's review"
  merge: union
  kept: git
  trim: never
---

# Mycelial Reverb — tuning

What Mycelial Reverb's steward cycles taught the page, and the changes to the house its steward proposed. The orchestrator grew this ledger on 2026-11-29, when a cycle first offered a lesson or proposed a change, and writes every line in it. A proposal waits here for Loudon's review; the page takes it in only on his yes. What a cycle leaves rough stays on the scroll's trail, and the scroll's Now lists what keeps recurring.

## From cycle 1 — 2026-11-29

1. In this network a tree can only put echoes on even samples, so any density threshold above half the sample rate is unreachable until an odd loop or an odd-placed listening point forms; read echo density against that ceiling, and measure it with damping off. *(offered by the steward, cycle 1)*
2. **Proposed for canon** · 2026-11-29 · [[Mycelial Reverb]] · § Open questions, the bullet beginning 'Does the tail turn to a wash sooner as the colony grows?' · canon change owed *(proposed by the steward, cycle 1)*
   Why: the open finding now has a measured answer and a reason; the bullet should say it
   Path: `Projects/Mycelial Reverb.md`
   > - Does the tail turn to a wash sooner as the colony grows? Once, and then not (measured 2026-11-29, `workshop/2026-11-29-wash/`). A colony with no loop is a tree, and in a tree every echo back to the spore is an out-and-back trip, an even number of samples, so it can fill only half the time slots. The odd slots open with an odd-length loop or a fruiting body an odd distance from the spore, at about 25 threads. From then on, half of all samples carry an echo after about 115 ms at every size, while RT60 goes on growing, because the threads stay about 9 ms long. Whether an ear hears the wash where the count says is not yet heard.

- run · 2026-11-29 · cycle 1 · taught item 1, proposed item 2 for canon

## From cycle 2 — 2026-11-29

3. A hook added to the template's processor must go through small template helpers, as deliverNote does, because if constexpr skips code only inside a template; build a plugin that does not use the hook before trusting it. *(offered by the steward, cycle 2)*
4. **Proposed for canon** · 2026-11-29 · [[Mycelial Reverb]] · § Where things sit, the paragraph beginning 'It does not use the [[VST Template]]'s shared processor and editor.' — a sentence added at its end · canon change owed *(proposed by the steward, cycle 2)*
   Why: the page says the gap is worth offering; it should say the offer exists and what it covers
   Path: `Projects/Mycelial Reverb.md`
   > Two of those three gaps, state beyond the knobs and acts, are written up as an offer to the template: a patch with opt-in hooks, built and checked in a copy on a toy plugin, with the template itself untouched (`workshop/2026-11-30-template-offer/`). The editor gap is still open.

- run · 2026-11-29 · cycle 2 · taught item 3, proposed item 4 for canon

## From cycle 3 — 2026-11-29

5. Echo density compared across sample rates must be counted in echoes per second, since a per-sample threshold such as half the samples in a window moves later at a higher rate even for the identical room. *(offered by the steward, cycle 3)*
6. **Proposed for canon** · 2026-11-29 · [[Mycelial Reverb]] · § What has been checked, the paragraph beginning '**Not verified:**' — the sentence 'Only 48 kHz is gated.' replaced · canon change owed *(proposed by the steward, cycle 3)*
   Why: the page says only 48 kHz is gated; three rates now are, and what a rate change does to a grown room is measured
   Path: `Projects/Mycelial Reverb.md`
   > The port is gated at 44.1, 48 and 96 kHz, exact at each. A room saved at one rate and reopened at another keeps its threads to within half a sample. The same spore grown fresh at another rate grows a different room of the same kind (`workshop/2026-11-30-rates/`).

- run · 2026-11-29 · cycle 3 · taught item 5, proposed item 6 for canon

## From cycle 4 — 2026-12-01

7. The editor can be checked against grown dishes without a host: write the processor's frames from the C++ engine and feed them to the page's own onFrame in Chrome; and a status line that cuts at its end will hide whatever was appended last, so put a dish's state first. *(offered by the steward, cycle 4)*
8. **Proposed for canon** · 2026-12-01 · [[Mycelial Reverb]] · § What has been checked, the paragraph beginning '**Not verified:**' — the sentence 'The editor has only been seen with a newborn dish, never a grown one.' replaced · canon change owed *(proposed by the steward, cycle 4)*
   Why: the sentence says the editor has never seen a grown dish; it has, and the check found and fixed a flaw
   Path: `Projects/Mycelial Reverb.md`
   > The editor has been shown grown dishes, up to 170 threads, frosted and held, in Chrome, from snapshots the plugin's own engine wrote; its status line was losing the guard's note and now wraps with the dish's state first (`workshop/2026-11-30-grown-editor/`). Inside a host it has been photographed only with a newborn dish, and nobody has clicked a grown one.

- run · 2026-12-01 · cycle 4 · taught item 7, proposed item 8 for canon

## From cycle 5 — 2026-12-01

9. The Set writer's plain knob state is refused by a plugin that saves under its own root. Swap the Set's ProcessorState for the plugin's own blob, a JUCE header around its XML, and the Set can pin a colony, so Live opens the same room the preview rendered. *(offered by the steward, cycle 5)*
10. **Proposed for canon** · 2026-12-01 · [[Mycelial Reverb]] · § Open questions, the bullet beginning 'Is the plugin's guard wanted, and how hard should it work?' — sentences added at its end · superseded by item 12 *(proposed by the steward, cycle 5)*
    Why: the guard question now has a measurement that suggests it may be the wrong tool for the level problem
    Path: `Projects/Mycelial Reverb.md`
    > Fed the same knock loop, the newborn dish alone runs about 15 dB louder than the grown one (−22.9 against −37.8 dB RMS, `plugin/live/`); the grown room sits level with the dry sound. The guard cuts only 1.1 dB of that, because it watches peaks and the comb's loudness is in its sustain. The dish's gain follows carry alone, never the colony's size, so the fix may be a wet gain that falls as threads are added rather than a harder guard.

- run · 2026-12-01 · cycle 5 · taught item 9, proposed item 10 for canon

## From cycle 6 — 2026-12-01

11. The dish's loudness falls about 6 dB per tenfold more threads, whatever the seed, so any level check must name the colony's size, and a level fix belongs in a gain that follows size, not in a peak guard. *(offered by the steward, cycle 6)*
12. **Proposed for canon** · 2026-12-01 · [[Mycelial Reverb]] · § Open questions, the bullet beginning 'Is the plugin's guard wanted, and how hard should it work?' — sentences added at its end · canon change owed *(proposed by the steward, cycle 6)*
    Why: item 10 guessed a size-following gain might be the fix; it is now measured and tried, and the bullet should say so
    Path: `Projects/Mycelial Reverb.md`
    > Fed the same knock loop, the newborn dish alone runs about 15 dB louder than the grown one (−22.9 against −37.8 dB RMS, `plugin/live/`), and the guard cuts only 1.1 dB of that, because it watches peaks and the comb's loudness is in its sustain. Across twelve colonies the dish gets about 6 dB quieter for every tenfold more threads, within 1 dB (`workshop/2026-12-01-level/`). A wet gain of (threads/170)^0.30, tried outside the plugin, closes the gap on that loop to about 5 dB, and the guard then never acts. Unheard.

- run · 2026-12-01 · cycle 6 · taught item 11, proposed item 12 for canon
