---
title: "Semantic Delay — tuning"
born: 2026-11-01
links:
  - target: "[[Semantic Delay]]"
    type: connects-to
    label: tuning-for
forward_vector: "I am Semantic Delay's record of what its steward's cycles taught it: a line for every cycle, a numbered item when a cycle taught something the next one should carry, and one for each change to the house its steward proposed, kept here until Loudon's review."
ledger: tuning
standards:
  for: "what each steward cycle taught Semantic Delay about how it works"
  run: "one steward cycle"
  line: "- run · <date> · cycle <N> · nothing new | taught item N | proposed item N for canon"
  read: "the last 40 lines with run lines set aside, plus every line not yet paid, at the start of a cycle"
  writes: "the steward cycle (process-cycle.js), in the cycle's commit; a lesson the steward offers is filed straight in as an item tagged as its offer, and a canon edit it proposes as an item tagged as its proposal, which the page does not take in until Loudon's review"
  merge: union
  kept: git
  trim: never
---

# Semantic Delay — tuning

What Semantic Delay's steward cycles taught the page, and the changes to the house its steward proposed. The orchestrator grew this ledger on 2026-11-01, when a cycle first offered a lesson or proposed a change, and writes every line in it. A proposal waits here for Loudon's review; the page takes it in only on his yes. What a cycle leaves rough stays on the scroll's trail, and the scroll's Now lists what keeps recurring.

## From cycle 10 — 2026-11-01

1. **Proposed for canon** · 2026-11-01 · [[Semantic Delay]] · § Status, its first paragraph · superseded by item 3 *(proposed by the steward, cycle 10)*
   Why: the Status still says the next move is putting the real model behind the helper, which landed in October
   Path: `Projects/Semantic Delay.md`
   > Where it stands now is on the [[Semantic Delay — scroll|scroll]]. The real model runs behind the helper, the Python instrument's echoes change voice, and each echo has its own melody knob (helper contract v0.2). The next move is the plugin. Nobody has yet heard an echo from the real model.

- run · 2026-11-01 · cycle 10 · proposed item 1 for canon

## From cycle 11 — 2026-11-01

2. Sing the echo due soonest, not phrase by phrase: with one helper and several phrases in flight, phrase order puts a new phrase's first echo behind an old phrase's last one, and it comes late. *(offered by the steward, cycle 11)*
3. **Proposed for canon** · 2026-11-01 · [[Semantic Delay]] · § Status, its first paragraph · superseded by item 6 *(proposed by the steward, cycle 11)*
   Why: the plugin landed this cycle, so the Status I proposed last cycle (next move: the plugin) is already out of date
   Path: `Projects/Semantic Delay.md`
   > Where it stands now is on the [[Semantic Delay — scroll|scroll]]. The real model runs behind the helper, each echo has its own melody knob (helper contract v0.2), and the first plugin is built: a VST3 and AU in `plugin/`, whose echoes the real model sings on time in a real-time test. The next move is hearing it in Live, then locking the echoes to the song's tempo.

- run · 2026-11-01 · cycle 11 · taught item 2, proposed item 3 for canon

## From cycle 12 — 2026-11-19

4. A tempo-synced phrase delay has to move every phrase by the same distance: fitting each phrase to its own fewest bars makes a short phrase's echo land on a long one's. *(offered by the steward, cycle 12)*
5. **Proposed for canon** · 2026-11-19 · `Projects/VST Template/machinery/src/PluginProcessor.cpp` · processBlock, after the reset block; and PluginProcessor.h, beside HasNotes · canon change owed *(proposed by the steward, cycle 12)*
   Why: Semantic Delay's Sync knob is built and tested, but the shared machinery has no way to pass Live's tempo to the plugin, so it follows its own Tempo knob instead
   Path: `Projects/VST Template/machinery/src/PluginProcessor.cpp`
   > A HasTransport hook in the same shape as HasNotes: an algorithm that has transport(bpm, numerator, denominator) gets the host's tempo and time signature from getPlayHead() once per block; one without it never compiles the call. The full code is in Projects/Semantic Delay/plugin/machinery-transport-hook.md.
6. **Proposed for canon** · 2026-11-19 · [[Semantic Delay]] · § Status, its first paragraph · superseded by item 8 *(proposed by the steward, cycle 12)*
   Why: the tempo lock landed this cycle, so the Status I proposed last cycle is a step behind
   Path: `Projects/Semantic Delay.md`
   > Where it stands now is on the [[Semantic Delay — scroll|scroll]]. The real model runs behind the helper, each echo has its own melody knob (helper contract v0.2), and the first plugin is built: a VST3 and AU in `plugin/`, whose echoes the real model sings on time in a real-time test, and whose Sync knob locks them to whole beats or bars of the song's tempo. The next move is packaging, with the helper installed on its own; hearing it in Live is still owed.

- run · 2026-11-19 · cycle 12 · taught item 4, proposed items 5, 6 for canon

## From cycle 13 — 2026-11-19

7. Test an installer under its own label, socket and folders: proving it works must never be the act of installing it. *(offered by the steward, cycle 13)*
8. **Proposed for canon** · 2026-11-19 · [[Semantic Delay]] · § Status, its first paragraph · superseded by item 10 *(proposed by the steward, cycle 13)*
   Why: the package landed this cycle, so the Status I proposed last cycle is a step behind
   Path: `Projects/Semantic Delay.md`
   > Where it stands now is on the [[Semantic Delay — scroll|scroll]]. The real model runs behind the helper, each echo has its own melody knob (helper contract v0.2), and the first plugin is built: a VST3 and AU in `plugin/`, whose echoes the real model sings on time in a real-time test, and whose Sync knob locks them to whole beats or bars of the song's tempo. It is packaged, as a zip with the plugin and an installer that runs the helper from login (`package/`). Hearing it in Live is still owed.

- run · 2026-11-19 · cycle 13 · taught item 7, proposed item 8 for canon

## From cycle 14 — 2026-11-29

9. A fresh install's singer registry is empty, and the plugin has no voice until one is registered; installing the helper is not done until a singer is in it. *(offered by the steward, cycle 14)*
10. **Proposed for canon** · 2026-11-29 · [[Semantic Delay]] · § Status, its first paragraph · superseded by item 13 *(proposed by the steward, cycle 14)*
    Why: the helper is installed for real this cycle, so the Status I proposed last cycle is a step behind
    Path: `Projects/Semantic Delay.md`
    > Where it stands now is on the [[Semantic Delay — scroll|scroll]]. The real model runs behind the helper, each echo has its own melody knob (helper contract v0.2), and the first plugin is built: a VST3 and AU in `plugin/`, whose echoes the real model sings on time in a real-time test, and whose Sync knob locks them to whole beats or bars of the song's tempo. It is packaged (`package/`) and, since 2026-11-29, installed on Loudon's Mac: the helper starts at login with one singer registered, and the plugin is in the plug-in folders. Hearing it in Live is still owed, and is Loudon's to do.

- run · 2026-11-29 · cycle 14 · taught item 9, proposed item 10 for canon

## From cycle 15 — 2026-11-29

11. A palette is checked by singing one phrase through every voice in it, not by counting the list: the shifts and spectrograms are what tell four voices apart from four copies. *(offered by the steward, cycle 15)*
- run · 2026-11-29 · cycle 15 · taught item 11

## From cycle 16 — 2026-11-29

12. A voice tool is proven with a voice like the one it will get, not with the examples already in the palette: a spoken male stand-in showed the -11 semitone shift and the trimming that a sung female example never would have. *(offered by the steward, cycle 16)*
13. **Proposed for canon** · 2026-11-29 · [[Semantic Delay]] · § Status, its first paragraph · canon change owed *(proposed by the steward, cycle 16)*
    Why: the Status I proposed earlier today says one singer; the palette now holds five and his own voice is one command away
    Path: `Projects/Semantic Delay.md`
    > Where it stands now is on the [[Semantic Delay — scroll|scroll]]. The real model runs behind the helper, each echo has its own melody knob (helper contract v0.2), and the first plugin is built: a VST3 and AU in `plugin/`, whose echoes the real model sings on time in a real-time test, and whose Sync knob locks them to whole beats or bars of the song's tempo. It is packaged (`package/`) and, since 2026-11-29, installed on Loudon's Mac: the helper starts at login with five voices registered, and `package/add_singer.py` adds a new one from any recording in one command. The plugin is in the plug-in folders. Hearing it in Live, and recording his own voice for it, are still owed and are Loudon's to do.

- run · 2026-11-29 · cycle 16 · taught item 12, proposed item 13 for canon
