---
title: "Bayesian Granular Synthesizer — tuning"
born: 2026-10-22
links:
  - target: "[[Bayesian Granular Synthesizer]]"
    type: connects-to
    label: tuning-for
forward_vector: "I am Bayesian Granular Synthesizer's record of what its steward's cycles taught it: a line for every cycle, a numbered item when a cycle taught something the next one should carry, and one for each change to the house its steward proposed, kept here until Loudon's review."
ledger: tuning
standards:
  for: "what each steward cycle taught Bayesian Granular Synthesizer about how it works"
  run: "one steward cycle"
  line: "- run · <date> · cycle <N> · nothing new | taught item N | proposed item N for canon"
  read: "the last 40 lines with run lines set aside, plus every line not yet paid, at the start of a cycle"
  writes: "the steward cycle (process-cycle.js), in the cycle's commit; a lesson the steward offers is filed straight in as an item tagged as its offer, and a canon edit it proposes as an item tagged as its proposal, which the page does not take in until Loudon's review"
  merge: union
  kept: git
  trim: never
---

# Bayesian Granular Synthesizer — tuning

What Bayesian Granular Synthesizer's steward cycles taught the page, and the changes to the house its steward proposed. The orchestrator grew this ledger on 2026-10-22, when a cycle first offered a lesson or proposed a change, and writes every line in it. A proposal waits here for Loudon's review; the page takes it in only on his yes. What a cycle leaves rough stays on the scroll's trail, and the scroll's Now lists what keeps recurring.

## From cycle 4 — 2026-10-22

1. One seeded 32-bit generator shared by the sketch, the C++ and the JavaScript makes even a random grain cloud match sample for sample in all three, so the template's exact gate works on a stochastic instrument. *(offered by the steward, cycle 4)*
2. **Proposed for canon** · 2026-10-22 · [[Bayesian Granular Synthesizer]] · frontmatter forward_vector · paid in 3df81119 on 2026-11-03 18:49 *(proposed by the steward, cycle 4)*
   Why: Loudon's standing order of 2026-10-21 moves the instrument from an RNBO engine to a VST product; the vector still names RNBO.
   Path: `Projects/Bayesian Granular Synthesizer.md`
   > I want to become Belief Cloud, a VST instrument Loudon plays in Live, where the chord a player holds is a hypothesis the cloud slowly comes to believe — MIDI as Bayesian evidence sculpting a pitch posterior in real time, the prior a belief the player paints, and a helix on its screen where you watch the fog condense into the chord. I want to take a stage at Loudon Live.
3. **Proposed for canon** · 2026-10-22 · [[Bayesian Granular Synthesizer]] · § Artifact (replacing its paragraph) · paid in 3df81119 on 2026-11-03 18:49 *(proposed by the steward, cycle 4)*
   Why: The section still says the code is waiting to be pulled from a chat; the instrument now exists in three checked forms.
   Path: `Projects/Bayesian Granular Synthesizer.md`
   > The V8 code from the 2026-05-08 chat was never recovered. The cloud was rebuilt from this spec in October 2026 (bundle: bayes_engine.js, belief-instrument.html). On Loudon's order of 2026-10-21 it is becoming a VST, Belief Cloud: its sketch, C++ port and screen visualizer, the belief helix, live in the bundle's plugin/ folder and match one another sample for sample. They are waiting for VST Template to build plugins inside a steward's bundle.

- run · 2026-10-22 · cycle 4 · taught item 1, proposed items 2, 3 for canon

## From cycle 5 — 2026-10-22

4. The template's editor page can be built from a steward's bundle by calling ui.py's page() with the parameter table from the JUCE-free stand-in, so the whole face can be seen, fit-tested and played before the template can build plugins here. *(offered by the steward, cycle 5)*
5. **Proposed for canon** · 2026-10-22 · `_ops/drafting-table/design-system/dt-controls.js` · knob() and fader(), the line that sets each control's first value (two places, both currently `apply(toNorm(o.value == null ? spec.def : (o.binding ? o.binding.get() : o.value), spec), false);`) · paid in 0b15d837 on 2026-11-03 18:49 *(proposed by the steward, cycle 5; urgent, asked as bgs-steward-013-urgent-1)*
   Why: When the editor builds a bound knob or fader without o.value, it shows the default instead of the parameter's value. The file's own comment says it reads get(). In Live, every saved project's editor would open showing default knob positions. Proven by Belief Cloud's face, where the patched copy follows the painted prior and the original does not.
   Path: `_ops/drafting-table/design-system/dt-controls.js`
   > apply(toNorm(o.binding ? o.binding.get() : (o.value == null ? spec.def : o.value), spec), false);

- run · 2026-10-22 · cycle 5 · taught item 4, proposed item 5 for canon

## From cycle 6 — 2026-11-11

6. A parameter the engine reads only when a grain is born or the belief ticks must not be smoothed in the plugin: smoothing makes the plugin draw different grains from the sketch (3.6 dB apart on the sweeps path), and unsmoothed it stays within 0.19 dB. *(offered by the steward, cycle 6)*
7. **Proposed for canon** · 2026-11-11 · [[Bayesian Granular Synthesizer]] · § Artifact (replacing its paragraph) · canon change owed *(proposed by the steward, cycle 6)*
   Why: The section still says the plugin is waiting for the template to build it; it is now built, checked and installed.
   Path: `Projects/Bayesian Granular Synthesizer.md`
   > The V8 code from the 2026-05-08 chat was never recovered. The cloud was rebuilt from this spec in October 2026 (bundle: bayes_engine.js, belief-instrument.html). On Loudon's order of 2026-10-21 it became a VST, Belief Cloud. It was built with [[VST Template]] in the bundle's plugin/ folder and installed as VST3 and AU on 2026-11-11. Its C++ matches the sketch sample for sample, and the belief helix is on its screen. Nobody has played it in Live yet.
8. **Proposed for canon** · 2026-11-11 · [[Bayesian Granular Synthesizer]] · § The grain spec, a new bullet after the coupling fade-in bullet · canon change owed *(proposed by the steward, cycle 6)*
   Why: The grain spec is the page's record of the instrument's settled shape, and the far hush is now part of it, at Loudon's request.
   Path: `Projects/Bayesian Granular Synthesizer.md`
   > - **Far hush:** once a chord is believed, a grain landing far from every held note is turned down: up to 18 dB by default, scaled by how sure the cloud is. Equal-energy scaling had made each stray short grain a spike, its median peak 14 dB above the chord's grains (Loudon, 2026-11-10: "distant slow random blips far from the beautiful note intended"). With the hush, the strays carry 0.3 % of the energy instead of 12.5 %.

- run · 2026-11-11 · cycle 6 · taught item 6, proposed items 7, 8 for canon

## From cycle 7 — 2026-11-11

9. A new parameter that only touches grains' start phases, appended at the end of the table with a default that changes nothing, keeps every older path matching exactly, so a plugin feature can go in without re-deriving any earlier proof. *(offered by the steward, cycle 7)*
10. **Proposed for canon** · 2026-11-11 · [[Bayesian Granular Synthesizer]] · § Forward Vectors, a sub-bullet under 'Wire the optional grain-entrainment coupling…' · superseded by item 12 *(proposed by the steward, cycle 7)*
    Why: This forward vector has now been built and measured. The page should say how far it got and what is still open.
    Path: `Projects/Bayesian Granular Synthesizer.md`
    >   - Progressed (2026-11-11, [[Bayesian Granular Synthesizer — scroll]]): Belief Cloud has an Entrain knob, off by default. Grains near a believed note start on that note's clock, and at full strength the held chord is 7.5 dB louder and shimmers about 40 % less: fog traded for focus. Each note's clock runs steady, so grains don't yet pull on one another. Whether it adds or muddies is waiting on Loudon's ears.

- run · 2026-11-11 · cycle 7 · taught item 9, proposed item 10 for canon

## From cycle 8 — 2026-12-01

11. The Shop's Live Set writer puts one middle C in every plugin clip; a performance Set gets its chords by rewriting each clip's KeyTracks by clip id in the gzipped XML afterward, and the writer's own check still passes. *(offered by the steward, cycle 8)*
12. **Proposed for canon** · 2026-12-01 · [[Bayesian Granular Synthesizer]] · § Forward Vectors, a sub-bullet under 'Wire the optional grain-entrainment coupling…' · canon change owed *(proposed by the steward, cycle 8)*
    Why: Loudon answered the open question the earlier wording left waiting on his ears.
    Path: `Projects/Bayesian Granular Synthesizer.md`
    >   - Progressed (2026-11-11, [[Bayesian Granular Synthesizer — scroll]]): Belief Cloud has an Entrain knob, off by default. Grains near a believed note start on that note's clock, and at full strength the held chord is 7.5 dB louder and shimmers about 40 % less: fog traded for focus. Each note's clock runs steady, so grains don't yet pull on one another. Loudon kept it as a playable knob, off by default (2026-11-30).
13. **Proposed for canon** · 2026-12-01 · [[Bayesian Granular Synthesizer]] · § Forward Vectors, a sub-bullet under 'Build it as a [[Loudon Live]] stage…' · canon change owed *(proposed by the steward, cycle 8)*
    Why: The stage vector now has a concrete piece behind it; the page should say how far it got.
    Path: `Projects/Bayesian Granular Synthesizer.md`
    >   - Progressed (2026-12-01, [[Bayesian Granular Synthesizer — scroll]]): a stage piece, *A Chord Is a Hypothesis* — a 93-second Live Set for Belief Cloud in seven sections (fog, evidence, doubt, change of mind, lock, let go into a painted prior, a last hypothesis), with the same score rendered through the engine and played beside the belief helix. Not yet heard or performed.

- run · 2026-12-01 · cycle 8 · taught item 11, proposed items 12, 13 for canon

## From cycle 9 — 2026-12-01

14. A knob that jumps at a section boundary is played raw by the engine but smoothed by the plugin, so the score's loudest moment can be an artifact of the jump; two knobs that compensate each other (Entrain and Level) have to ride together, never one stepping while the other holds. *(offered by the steward, cycle 9)*
- run · 2026-12-01 · cycle 9 · taught item 14
