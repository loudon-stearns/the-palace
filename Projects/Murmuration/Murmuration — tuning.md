---
title: "Murmuration — tuning"
born: 2026-11-01
links:
  - target: "[[Murmuration]]"
    type: connects-to
    label: tuning-for
forward_vector: "I am Murmuration's record of what its steward's cycles taught it: a line for every cycle, a numbered item when a cycle taught something the next one should carry, and one for each change to the house its steward proposed, kept here until Loudon's review."
ledger: tuning
standards:
  for: "what each steward cycle taught Murmuration about how it works"
  run: "one steward cycle"
  line: "- run · <date> · cycle <N> · nothing new | taught item N | proposed item N for canon"
  read: "the last 40 lines with run lines set aside, plus every line not yet paid, at the start of a cycle"
  writes: "the steward cycle (process-cycle.js), in the cycle's commit; a lesson the steward offers is filed straight in as an item tagged as its offer, and a canon edit it proposes as an item tagged as its proposal, which the page does not take in until Loudon's review"
  merge: union
  kept: git
  trim: never
---

# Murmuration — tuning

What Murmuration's steward cycles taught the page, and the changes to the house its steward proposed. The orchestrator grew this ledger on 2026-11-01, when a cycle first offered a lesson or proposed a change, and writes every line in it. A proposal waits here for Loudon's review; the page takes it in only on his yes. What a cycle leaves rough stays on the scroll's trail, and the scroll's Now lists what keeps recurring.

## From cycle 4 — 2026-11-01

1. A blind test that copies the flock's statistics frame by frame tests only coordination, and coordination alone wasn't audible; what the flock gives lies upstream, in the statistics it produces and how they answer a perturbation, so the wager has to be tested by playing. *(offered by the steward, cycle 4)*
2. **Proposed for canon** · 2026-11-01 · [[Murmuration]] · § Forward Vectors, replacing the line '— progressed: the blind pair is rendered …' · canon change owed *(proposed by the steward, cycle 4)*
   Why: The verdict is in, and the page still says it's waiting.
   Path: `Projects/Murmuration.md`
   > — answered (2026-11-02): Loudon couldn't tell the blind pair apart. The key: X was the flock, Y the hand-jittered cloud that copied the flock's centre, spread, speed and heading agreement frame by frame. Coordination alone isn't audible at this mapping. What the flock gives lies upstream, as a source of those statistics and in how they answer a perturbation, so the sharper test is played: the flock against a cloud dialed by hand, under the same strike.
3. **Proposed for canon** · 2026-11-01 · [[Murmuration]] · § Open Decisions, under 'Voice ceiling' · superseded by item 6 *(proposed by the steward, cycle 4)*
   Why: The first half of the question is answered with numbers.
   Path: `Projects/Murmuration.md`
   > — measured headlessly 2026-11-02 (`engine/ceiling.json`, Node on an M1 Max, one core): grains cost about 0.15% of a core per voice, so about 300 voices before a block risks running late; the flock step takes 4 ms a frame at 480 boids and a whole frame at 960; the pad costs about 1% at any size. Browsers still unmeasured.
4. **Proposed for canon** · 2026-11-01 · [[Murmuration]] · § Status, after the first sentence · canon change owed *(proposed by the steward, cycle 4)*
   Why: Loudon asked for compelling 3D visuals at every stage, and the page doesn't yet name the view that answers that.
   Path: `Projects/Murmuration.md`
   > `murmuration-3d.html` is the same engine seen in 3D: the wavetable as a landscape, each bird's altitude its grain length, so the flock lifts off as one sheet when it orders and sinks when it melts.

- run · 2026-11-01 · cycle 4 · taught item 1, proposed items 2, 3, 4 for canon

## From cycle 5 — 2026-11-01

5. Chrome's AudioWorklet has no performance.now, only whole-millisecond Date.now, so timing inside the worklet can trust only the average over many blocks. Judge a browser's ceiling by that average, Chrome's own dropout count, and the ear, never by the slowest single block. *(offered by the steward, cycle 5)*
6. **Proposed for canon** · 2026-11-01 · [[Murmuration]] · § Open Decisions, under 'Voice ceiling' · superseded by item 17 *(proposed by the steward, cycle 5)*
   Why: The browser half now has a test page and Chrome's first numbers, so the earlier words are out of date.
   Path: `Projects/Murmuration.md`
   > — measured 2026-11-02. Outside the browser (`engine/ceiling.json`, Node on an M1 Max, one core), grains cost about 0.15% of a core per voice, so about 300 voices before a block risks running late. The flock takes 4 ms a frame at 480 birds, and the pad costs about 1% at any size. In the browser, `ceiling-test.html` climbs the flock from 60 to 720 birds until it clicks. Headless Chrome stays clean to about 400 birds and drops out at 720. Firefox and Safari have not been run.

- run · 2026-11-01 · cycle 5 · taught item 5, proposed item 6 for canon

## From cycle 6 — 2026-11-19

7. A chaotic flock can be ported from numpy to C++ sample for sample if the C++ file turns off fused multiply-add (#pragma clang fp contract(off)) and uses sqrt and fmod where the browser used hypot and %; past that, judge the plugin on the order parameter against the scatter the engine shows when the same move lands a few samples later. *(offered by the steward, cycle 6)*
8. **Proposed for canon** · 2026-11-19 · [[Murmuration]] · § Status, a new paragraph at its end · superseded by item 12 *(proposed by the steward, cycle 6)*
   Why: The page still describes only the browser instrument; the plugin is now the main way to play it.
   Path: `Projects/Murmuration.md`
   > Since 2026-11-19 it is also a plugin, **Murmuration** (VST3 and AU, `Murmuration/plugin/` in this bundle), made with [[VST Template]] on Loudon's word of 2026-11-10: "throw max away and build a playable VST plugin with creative interface." It is played from MIDI. All three readings are in it, grains and the pad as two levels and gesture as the strike every note makes and the hawk you drag across its screen. The screen shows the flock in 3D over the wavetable landscape. Its C++ engine matches the numpy sketch sample for sample.
9. **Proposed for canon** · 2026-11-19 · [[Murmuration]] · § Open Decisions, under 'The RNBO crossover' · canon change owed *(proposed by the steward, cycle 6)*
   Why: The decision is made, and the page still lists it as open.
   Path: `Projects/Murmuration.md`
   >   — answered 2026-11-10: Loudon, "throw max away and build a playable VST plugin with creative interface." The DAW native is a JUCE plugin made with [[VST Template]], built 2026-11-19, not an RNBO device.
10. **Proposed for canon** · 2026-11-19 · [[Murmuration]] · frontmatter forward_vector, its last sentence · canon change owed *(proposed by the steward, cycle 6)*
    Why: Loudon dropped RNBO for a plugin; the vector still names RNBO. A forward vector is his to change, so this waits on his yes.
    Path: `Projects/Murmuration.md`
    > And I want to be built twice — in the browser and as a plugin you play in Live — so the palace learns where the browser cousin and the DAW native each win.

- run · 2026-11-19 · cycle 6 · taught item 7, proposed items 8, 9, 10 for canon

## From cycle 7 — 2026-11-19

11. A switch tested on a flock frame fails on timing alone: the plugin lands parameters once a 64-sample block and reads them once a frame, so it catches a toggle thrown on a frame boundary a frame late; throw test toggles between frames. *(offered by the steward, cycle 7)*
12. **Proposed for canon** · 2026-11-19 · [[Murmuration]] · § Status, a new paragraph at its end · canon change owed *(proposed by the steward, cycle 7)*
    Why: The page doesn't yet say the plugin carries the played test of its own wager.
    Path: `Projects/Murmuration.md`
    > Since 2026-11-19 it is also a plugin, **Murmuration** (VST3 and AU, `Murmuration/plugin/` in this bundle), made with [[VST Template]] on Loudon's word of 2026-11-10: "throw max away and build a playable VST plugin with creative interface." It is played from MIDI. All three readings are in it: grains and the pad as two levels, and gesture as the strike every note makes and the hawk you drag across its screen. The screen shows the flock in 3D over the wavetable landscape. A **Hand** switch swaps the flock for a cloud dialed by hand under the same notes, strikes and hawk, so the wager can be played. Rendered, the dialed cloud answers every strike the same way and forgets it within a quarter second, while the flock carries each strike forward. Its C++ engine matches the numpy sketch sample for sample.

- run · 2026-11-19 · cycle 7 · taught item 11, proposed item 12 for canon

## From cycle 8 — 2026-12-01

13. Before reaching for a level gain on a blended table, check whether any corner's fundamental is upside down against the others: here one saw's polarity caused 10 of the 11 dB, and turning it over cut the gain the fix needs from 3.6× to almost nothing. *(offered by the steward, cycle 8)*
- run · 2026-12-01 · cycle 8 · taught item 13

## From cycle 9 — 2026-12-01

14. Chrome won't load Murmuration.html's blob-URL worklet from a file:// page (the page itself fails the same way), so a headless sound test must serve the bundle over http; level/browser/drive_page.mjs expects python3 -m http.server 8765 in the bundle. *(offered by the steward, cycle 9)*
15. **Proposed for canon** · 2026-12-01 · `Projects/Murmuration/Murmuration — rich — one plane.html` · its corner builder (about line 261) and its terrain sampler (about line 315) · canon change owed *(proposed by the steward, cycle 9)*
    Why: The instrument, its engine and its built copies hold their level now; the two rich pieces still dip up to 11 dB between corners, and they are faces, so they wait for your eyes.
    Path: `Projects/Murmuration/Murmuration — rich — one plane.html`
    > Make the saw fall, TR[i] = 1 - 2 * ph and sw = 1 - 2 * ph, and multiply each blended sample by the Gram gain: copy gramOf and levelAt from engine/murmur_engine.js, build G once from the four corners, and apply levelAt(G, u, v) where the piece blends the four corners. Do the same in 'Murmuration — rich — the knee.html' at its corner builder (about line 299). Then check whether one plane's sentence at about line 115, that the timbre changes smoothly, now holds for level too, and re-run 'Murmuration — rich — check.mjs'.

- run · 2026-12-01 · cycle 9 · taught item 14, proposed item 15 for canon

## From cycle 10 — 2026-12-01

16. Playwright's Firefox and WebKit can run ceiling-test.html headless over http and give a real ceiling, but neither has playbackStats, so judge them on the worklet's average load alone; and Firefox's worklet costs about 2.5× Chrome's per bird, so the browser-wide ceiling is set by Firefox, not by Chrome. *(offered by the steward, cycle 10)*
17. **Proposed for canon** · 2026-12-01 · [[Murmuration]] · § Open Decisions, under 'Voice ceiling' · canon change owed *(proposed by the steward, cycle 10)*
    Why: Firefox and Safari's engine are measured now, so 'have not been run' is out of date.
    Path: `Projects/Murmuration.md`
    > — measured 2026-11-02 and 2026-12-01. Outside the browser (`engine/ceiling.json`, Node on an M1 Max, one core), grains cost about 0.15% of a core per voice, so about 300 voices before a block risks running late. The flock takes 4 ms a frame at 480 birds, and the pad costs about 1% at any size. In the browser, `ceiling-test.html` climbs the flock from 60 to 720 birds and counts a step clean while the worklet uses under 60% of each block. Run headless on the same Mac, WebKit (Safari's engine) stays clean to 480 birds, Chrome to 420, and Firefox to 180, which pays about two and a half times Chrome's cost per bird (`ceiling/ceiling-three-engines.png`). 180 is the count that holds everywhere. Nobody has listened to any of them for clicks, and real Safari hasn't been run.

- run · 2026-12-01 · cycle 10 · taught item 16, proposed item 17 for canon
