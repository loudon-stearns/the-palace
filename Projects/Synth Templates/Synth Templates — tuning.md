---
title: "Synth Templates — tuning"
born: 2026-11-05
links:
  - target: "[[Synth Templates]]"
    type: connects-to
    label: tuning-for
forward_vector: "I am Synth Templates's record of what its steward's cycles taught it: a line for every cycle, a numbered item when a cycle taught something the next one should carry, and one for each change to the house its steward proposed, kept here until Loudon's review."
ledger: tuning
standards:
  for: "what each steward cycle taught Synth Templates about how it works"
  run: "one steward cycle"
  line: "- run · <date> · cycle <N> · nothing new | taught item N | proposed item N for canon"
  read: "the last 40 lines with run lines set aside, plus every line not yet paid, at the start of a cycle"
  writes: "the steward cycle (process-cycle.js), in the cycle's commit; a lesson the steward offers is filed straight in as an item tagged as its offer, and a canon edit it proposes as an item tagged as its proposal, which the page does not take in until Loudon's review"
  merge: union
  kept: git
  trim: never
---

# Synth Templates — tuning

What Synth Templates's steward cycles taught the page, and the changes to the house its steward proposed. The orchestrator grew this ledger on 2026-11-05, when a cycle first offered a lesson or proposed a change, and writes every line in it. A proposal waits here for Loudon's review; the page takes it in only on his yes. What a cycle leaves rough stays on the scroll's trail, and the scroll's Now lists what keeps recurring.

## From cycle 1 — 2026-11-05

1. A synth's resonance knob has no shared unit with the reference voice's filter Q, so a mapping row for resonance has to describe the sound and give a starting point, not convert the number. *(offered by the steward, cycle 1)*
- run · 2026-11-05 · cycle 1 · taught item 1

## From cycle 2 — 2026-11-05

2. A synth whose envelope stage ends at its set time needs about 1.8× our time word on release to ring the same, because the vocabulary's times are Moog 95 % points that keep ringing; fit the release against the reference's loudness line, don't copy the number. *(offered by the steward, cycle 2)*
- run · 2026-11-05 · cycle 2 · taught item 2

## From cycle 3 — 2026-11-17

3. A preset for a synth I can't host can still be grounded in files on this Mac: the wavetable's own WAV gives the frame order, and the defaults every factory preset carries (velocity on the amp at 50 %, bend on pitch at 1/24) name the hidden modulation slots. *(offered by the steward, cycle 3)*
- run · 2026-11-17 · cycle 3 · taught item 3

## From cycle 4 — 2026-11-17

4. Serum 2's state is readable CBOR, so a routing can be written as data and proved by rendering; Serum 1's routing is opaque, and borrowing a factory preset's slot by guesswork found the wrong slot twice. *(offered by the steward, cycle 4)*
- run · 2026-11-17 · cycle 4 · taught item 4

## From cycle 5 — 2026-11-17

5. Match every take to the reference's loudness before an ear A/B, by one gain and nothing else; our Serum take ran 11 dB under, and a quieter take reads as a worse sound whatever its shape. *(offered by the steward, cycle 5)*
6. **Proposed for canon** · 2026-11-17 · `Shop/Shopkeeper/probes/2026-10-20-ableton-session/live-set.mjs` · the export line at the end of the file · superseded by item 8 *(proposed by the steward, cycle 5)*
   Why: a maker that needs a Set shaped differently from plugin or library (here: rendered takes in Samplers plus a native-device preset) can build it from the writer's own parts; today it has to patch the source in memory, which breaks silently if the internals change
   Path: `Shop/Shopkeeper/probes/2026-10-20-ableton-session/live-set.mjs`
   > export { pluginJob, libraryJob, check, parseSfz, wavFacts, juceParamId, vst3Uid, normalise, ridePoints, juceState, blankSet, finishSet, midiTrack, samplerDevice, limiterDevice, midiClip, element, readSet, writeSet, renumber };

- run · 2026-11-17 · cycle 5 · taught item 5, proposed item 6 for canon

## From cycle 6 — 2026-11-29

7. A Live Set can carry a third-party plugin with its preset loaded by taking the state bytes straight from a JUCE host (pedalboard's IComponent and IEditController are Live's ProcessorState and ControllerState); check them against a Set Loudon saved himself, then prove a fresh plugin plays them back. *(offered by the steward, cycle 6)*
8. **Proposed for canon** · 2026-11-29 · `Shop/Shopkeeper/probes/2026-10-20-ableton-session/live-set.mjs` · the export line at the end of the file · canon change owed *(proposed by the steward, cycle 6)*
   Why: the earlier proposal left out pluginDevice, which a Set of third-party plugins with their presets (this cycle's) also needs from the writer's own parts
   Path: `Shop/Shopkeeper/probes/2026-10-20-ableton-session/live-set.mjs`
   > export { pluginJob, libraryJob, check, parseSfz, wavFacts, juceParamId, vst3Uid, normalise, ridePoints, juceState, blankSet, finishSet, midiTrack, pluginDevice, samplerDevice, limiterDevice, midiClip, element, readSet, writeSet, renumber };
9. **Proposed for canon** · 2026-11-29 · `Shop/Shopkeeper/probes/2026-10-20-ableton-session/live-set.mjs` · line 48, the VST3_DIR constant, and the two installed checks at lines 428 and 662 · canon change owed *(proposed by the steward, cycle 6)*
   Why: check reports a third-party plugin NOT INSTALLED when it is in the system plug-in folder, or when its bundle drops the spaces in its name (Serum2.vst3); it said so of Vital and Serum 2 this cycle, both installed
   Path: `Shop/Shopkeeper/probes/2026-10-20-ableton-session/live-set.mjs`
   > const VST3_DIRS = [path.join(os.homedir(), 'Library', 'Audio', 'Plug-Ins', 'VST3'), '/Library/Audio/Plug-Ins/VST3'];
   > const vst3Installed = (name) => VST3_DIRS.some((d) => fs.existsSync(path.join(d, name + '.vst3')) || fs.existsSync(path.join(d, name.replace(/\s+/g, '') + '.vst3')));
   > // and at 428 and 662: const installed = vst3Installed(meta.name) / vst3Installed(pname);

- run · 2026-11-29 · cycle 6 · taught item 7, proposed items 8, 9 for canon

## From cycle 7 — 2026-11-29

10. On a locked screen Live's log is the only proof a Set opened. A freshly written Set asks to be saved on quit, keys can't reach that dialog in a background Live, and a terminate signal after the log says OnQuit ends it cleanly. *(offered by the steward, cycle 7)*
- run · 2026-11-29 · cycle 7 · taught item 10

## From cycle 8 — 2026-11-29

11. A short window on a low saw lies twice: a centroid over a few milliseconds is the window's leakage, and a tapered window erases the saw's jump when a cycle puts it on the edges. Judge a pluck by its energy above a split in an untapered window, with every oscillator restarting at the reference's phase. *(offered by the steward, cycle 8)*
- run · 2026-11-29 · cycle 8 · taught item 11

## From cycle 9 — 2026-11-29

12. A spectrum's peak over its median does not measure resonance on a low saw, because the harmonics are a comb that reads 15 to 30 dB on every take whatever the knob; sample the harmonics at the note's pitch and judge one against the harmonics around it, and measure a level step over a cycle or more, never 4 ms. *(offered by the steward, cycle 9)*
- run · 2026-11-29 · cycle 9 · taught item 12

## From cycle 10 — 2026-12-01

13. A forced quit of a headless Live can leave its crash marker set, and the next open then stops on a recovery question no background key can reach; watch the log for it and stop, and leave the answer to Loudon in his own Live. *(offered by the steward, cycle 10)*
14. **Proposed for canon** · 2026-12-01 · [[Synth Templates]] · frontmatter, forward_vector · canon change owed *(proposed by the steward, cycle 10)*
    Why: the vector's last sentence asked for the house bass alone before a second card; three cards are now heard on three synths, so the vector points at a step already taken
    Path: `Projects/Synth Templates.md`
    > I am a catalog of base presets that teach: house bass, super saw, pad, pluck, each a card that says what makes the sound that sound and what is yours to move. I want one vocabulary that holds across Vital, Serum and Wavetable, a reference render a learner can set beside their own, and a signal-flow sheet in the house style for every card, its blocks drawing what is essential about them. Three cards stand proven on three synths and heard by Loudon; I want each next card to add one idea to the last, proven the same way, until the whole bass family can be read as one climb.

- run · 2026-12-01 · cycle 10 · taught item 13, proposed item 14 for canon

## From cycle 11 — 2026-12-01

15. A rhythm the voice misreads also misleads the fit: four even eighths never reach a note's held part, so the decay and sustain fitted on them were fitted to the attack alone, and the written quarters moved Serum's amp decay by 225 ms. *(offered by the steward, cycle 11)*
- run · 2026-12-01 · cycle 11 · taught item 15

## From cycle 12 — 2026-12-01

16. Check a change to the voice's reader by running the voice's own function over every card, before and after, and diffing what each card plays; a rule loose enough to fix one card silently broke another that no eye would have caught. *(offered by the steward, cycle 12)*
- run · 2026-12-01 · cycle 12 · taught item 16
