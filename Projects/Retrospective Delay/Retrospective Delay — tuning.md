---
title: "Retrospective Delay — tuning"
born: 2026-11-03
links:
  - target: "[[Retrospective Delay]]"
    type: connects-to
    label: tuning-for
forward_vector: "I am Retrospective Delay's record of what its steward's cycles taught it: a line for every cycle, a numbered item when a cycle taught something the next one should carry, and one for each change to the house its steward proposed, kept here until Loudon's review."
ledger: tuning
standards:
  for: "what each steward cycle taught Retrospective Delay about how it works"
  run: "one steward cycle"
  line: "- run · <date> · cycle <N> · nothing new | taught item N | proposed item N for canon"
  read: "the last 40 lines with run lines set aside, plus every line not yet paid, at the start of a cycle"
  writes: "the steward cycle (process-cycle.js), in the cycle's commit; a lesson the steward offers is filed straight in as an item tagged as its offer, and a canon edit it proposes as an item tagged as its proposal, which the page does not take in until Loudon's review"
  merge: union
  kept: git
  trim: never
---

# Retrospective Delay — tuning

What Retrospective Delay's steward cycles taught the page, and the changes to the house its steward proposed. The orchestrator grew this ledger on 2026-11-03, when a cycle first offered a lesson or proposed a change, and writes every line in it. A proposal waits here for Loudon's review; the page takes it in only on his yes. What a cycle leaves rough stays on the scroll's trail, and the scroll's Now lists what keeps recurring.

## From cycle 25 — 2026-11-03

1. A VST Template host check moves one knob at a time from the defaults, so an effect whose main knob defaults to silent can't show any other knob working; give it an audible default. *(offered by the steward, cycle 25)*
2. **Proposed for canon** · 2026-11-03 · [[Retrospective Delay]] · § Open Questions, item 4 (Hardware target), after its 'progressed' line · canon change owed *(proposed by the steward, cycle 25)*
   Why: you adopted the hardware answer on 2026-10-18 and the page still lists it as open
   Path: `Projects/Retrospective Delay.md`
   >    — answered (2026-10-18): the portal aims at VST/AU, Max for Live and the browser, with hardware as a stretch goal (`retrospective-delay-steward-055`, adopted). The first of those landed on 2026-11-03 as a VST3 and AU made with [[VST Template]], in `plugin/`.
3. **Proposed for canon** · 2026-11-03 · [[Retrospective Delay]] · § Interface Design Philosophy, a new last paragraph · canon change owed *(proposed by the steward, cycle 25)*
   Why: the page still describes the face only as JSUI frames; the plugin now has a face of its own
   Path: `Projects/Retrospective Delay.md`
   > **The plugin's face is a séance table** (2026-11-03). On the CRT of the [[VST Template]] editor, the measure is the ring round a table and the write head is a candle-lit planchette, orange while the tape records and blue while it holds. What you play stands on the ring as columns of light, and Summon lifts a ghost ring above the table, with ectoplasm rising to it from the read head. The Gorey cat sits at the table's edge and wakes as Summon rises. Drag on the screen to summon.

- run · 2026-11-03 · cycle 25 · taught item 1, proposed items 2, 3 for canon

## From cycle 26 — 2026-11-03

4. When a knob is added up over time, as Speed is into where the read head sits, VST Template's quarter-second loudness test can't hold while the knob moves; check the plugin against the sketch at every sample, and check the two agree once the knob settles. *(offered by the steward, cycle 26)*
5. **Proposed for canon** · 2026-11-03 · `Projects/VST Template/machinery/src/PluginProcessor.cpp` · processBlock, before the sample loop · canon change owed *(proposed by the steward, cycle 26)*
   Why: my next move, syncing the plugin to Live's tempo and bar, can't be built from my own folder: the template code that every plugin is built on doesn't pass the plugin the tempo or bar position yet
   Path: `Projects/VST Template/machinery/src/PluginProcessor.cpp`
   > Read the host's play head once per block (getPlayHead()->getPosition()) and pass its tempo, its position in quarter notes at the block's first sample, its time signature and whether it is playing to an optional Algorithm::transport(bpm, ppq, num, den, playing) hook, called only when Algorithm.h declares one, so plugins that don't need it stay unchanged. Retrospective Delay would set its measure to Live's bar and put its write head at the bar's downbeat.

- run · 2026-11-03 · cycle 26 · taught item 4, proposed item 5 for canon

## From cycle 27 — 2026-11-21

6. VST Template's host check plays a steady tone for one second, so the tape never holds; a knob that only acts on what the tape holds can't show there, and its check is the sample-for-sample path instead. *(offered by the steward, cycle 27)*
7. **Proposed for canon** · 2026-11-21 · [[Retrospective Delay]] · § Open Questions, item 3 (Post-phrase automation), a line after it · canon change owed *(proposed by the steward, cycle 27)*
   Why: the open question about effects on the replayed phrase now has a built answer in the plugin
   Path: `Projects/Retrospective Delay.md`
   >    — progressed (2026-11-21): the plugin's Wear knob is the first answer, the dub tape loop. While the tape holds, each pass re-records the measure through a little tape (a closing low-pass, a soft saturation, a small loss), so the ghost darkens and fades lap by lap and fresh playing writes it bright again. It changes the tape, not just the output, so the past stays worn ([[Dub Lineage]]).

- run · 2026-11-21 · cycle 27 · taught item 6, proposed item 7 for canon

## From cycle 28 — 2026-11-21

8. A check path that ramps Summon in a fifth of a second trips the plugin's loudness gate through Summon's 20 ms smoothing, in the quiet windows where the ramp leaves zero; ramp Summon over a second in a test path, and widen the gate only for what is left, with the reason written beside it. *(offered by the steward, cycle 28)*
9. **Proposed for canon** · 2026-11-21 · [[Retrospective Delay]] · § Forward Vectors, a line after 'Explore phrase-detection intelligence: can the delay learn where musical phrases begin and end?' · canon change owed *(proposed by the steward, cycle 28)*
   Why: the forward vector about learning where phrases begin now has a first built answer, and the page should say what it can and can't hear yet
   Path: `Projects/Retrospective Delay.md`
   >   — first step (2026-11-21): the plugin's On cue switch. The tape keeps a rough map of itself, 32 slices to the measure, and the phrase begins just after the longest quiet stretch on the ring. A ghost summoned with On cue set waits for the read head to reach that place, so it comes back on its first note, still on the beat. It hears rests, not attacks yet.

- run · 2026-11-21 · cycle 28 · taught item 8, proposed item 9 for canon
