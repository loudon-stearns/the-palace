---
title: "SMPTE LTC — tuning"
born: 2026-11-05
links:
  - target: "[[SMPTE LTC]]"
    type: connects-to
    label: tuning-for
forward_vector: "I am SMPTE LTC's record of what its steward's cycles taught it: a line for every cycle, a numbered item when a cycle taught something the next one should carry, and one for each change to the house its steward proposed, kept here until Loudon's review."
ledger: tuning
standards:
  for: "what each steward cycle taught SMPTE LTC about how it works"
  run: "one steward cycle"
  line: "- run · <date> · cycle <N> · nothing new | taught item N | proposed item N for canon"
  read: "the last 40 lines with run lines set aside, plus every line not yet paid, at the start of a cycle"
  writes: "the steward cycle (process-cycle.js), in the cycle's commit; a lesson the steward offers is filed straight in as an item tagged as its offer, and a canon edit it proposes as an item tagged as its proposal, which the page does not take in until Loudon's review"
  merge: union
  kept: git
  trim: never
---

# SMPTE LTC — tuning

What SMPTE LTC's steward cycles taught the page, and the changes to the house its steward proposed. The orchestrator grew this ledger on 2026-11-05, when a cycle first offered a lesson or proposed a change, and writes every line in it. A proposal waits here for Loudon's review; the page takes it in only on his yes. What a cycle leaves rough stays on the scroll's trail, and the scroll's Now lists what keeps recurring.

## From cycle 1 — 2026-11-05

1. A reader that never checks its frames will lock onto sync words through a resonant EQ and report the wrong time every frame. So score a reader on wrong frames first and frames read second: silence is safe at a desk, a wrong time is not. *(offered by the steward, cycle 1)*
2. **Proposed for canon** · 2026-11-05 · [[SMPTE LTC]] · § The builds, a new bullet after 'The specification and its tests' · superseded by item 5 *(proposed by the steward, cycle 1)*
   Why: The page promises hostile test files; they exist now, and what they found about wrong frames is the most teachable fact the project has made.
   Path: `Projects/SMPTE LTC.md`
   > - **The hostile gauntlet** (`hostile/`) — twenty-six LTC files, each broken one way, with an answer key and a scorer any reader can take: the teaching room's challenge, made. GoButton's reader passes 22 and reads 297 wrong frames across the files and sweeps, 119 of them through one +12 dB EQ. A careful reader, the same code with hysteresis, a gap rule and two free checks (even 0s, and the frame after the last), passes 22 and reads none.
3. **Proposed for canon** · 2026-11-05 · [[SMPTE LTC]] · § Open questions, the 'Resampling' bullet · paid in 11d48abd on 2026-11-08 09:49, on Loudon's "yes to all four", refitted to four readers *(proposed by the steward, cycle 1)*
   Why: The gauntlet's sample-rate sweep answers most of the question; what remains is narrower.
   Path: `Projects/SMPTE LTC.md`
   > - **Resampling.** At 30 fps both readers in the gauntlet read every frame from 8 kHz up, 3.3 samples a bit, and nothing below; 44.1 kHz's 18.375-sample bit costs nothing, and a card clock 8% off only reads as a different speed. What is still open is resampling *after* encoding: how a sample-rate converter's filter treats the edges.

- run · 2026-11-05 · cycle 1 · taught item 1, proposed items 2, 3 for canon

## From cycle 2 — 2026-11-05

4. Check every hostile file's length and rate against its answer key before believing what it defeats: lame silently halved the 32 kbps file's rate, and a wrong test file read for a cycle as a codec loss. *(offered by the steward, cycle 2)*
5. **Proposed for canon** · 2026-11-05 · [[SMPTE LTC]] · § The builds, a new bullet after 'The specification and its tests' · paid in 11d48abd on 2026-11-08 09:49, on Loudon's "yes to all four", the careful reader's three changes named *(proposed by the steward, cycle 2)*
   Why: The gauntlet now holds the room's own reader, and its finding (the even-zeros check is not enough, the order check is) is the most teachable thing the project has made; this updates the counts after the MP3 fix.
   Path: `Projects/SMPTE LTC.md`
   > - **The hostile gauntlet** (`hostile/`): twenty-six LTC files, each broken one way, with an answer key and a scorer any reader can take. It is the teaching room's challenge, made. GoButton's reader passes 22 of them and reads 300 wrong frames across the files and the sweeps, 119 of them through a single +12 dB EQ. The room's own reader reads a tape played backward, which GoButton's cannot, and still reads 102 wrong frames. It checks that every frame has an even count of 0s, and at 7 kHz that check let through 98 frames with even 0s, all of them wrong. Add the second free check, that every frame follows the one before, and both readers read none wrong. Of the two checks, the order check is the one that holds.

- run · 2026-11-05 · cycle 2 · taught item 4, proposed item 5 for canon

## From cycle 3 — 2026-11-17

6. Two free checks are not proof: of 119 frames misread through a boosted EQ, 4 had even 0s and followed the frame before by chance. So a reader should report how many checked frames have come in a row, and the device should decide how many it needs. *(offered by the steward, cycle 3)*
- run · 2026-11-17 · cycle 3 · taught item 6

## From cycle 4 — 2026-11-17

7. A run of 0s is a square wave at the 1s' half speed, so a reader learning the bit must wait until it has heard both short and long pulses, which the sync word guarantees every frame, or it locks at double the bit and never notices. *(offered by the steward, cycle 4)*
8. **Proposed for canon** · 2026-11-17 · [[SMPTE LTC]] · § The builds, the hostile gauntlet bullet, appended after its last sentence · canon change owed *(proposed by the steward, cycle 4)*
   Why: The stopwatch-versus-clock contrast is the deepest reading lesson the project has found, and the page's gauntlet bullet stops at four readers.
   Path: `Projects/SMPTE LTC.md`
   > A fifth reader times no crossing at all: the matched reader keeps a clock that ticks every half bit and adds up the signal over each one, the filter matched to the bit. It reads the file buried 6 dB under noise, which no other reader does, still reads more than half its frames at 1 dB, and reads no wrong frame anywhere. The resonant EQ still beats every reader.

- run · 2026-11-17 · cycle 4 · taught item 7, proposed item 8 for canon

## From cycle 5 — 2026-11-17

9. Timed the way a show uses them, the readers differ by one frame and the desks by ten, so teaching how LTC is used starts at the desk's settings (trust, running on alone, the late frame), not at the reader. *(offered by the steward, cycle 5)*
10. **Proposed for canon** · 2026-11-17 · [[SMPTE LTC]] · a new section, ## In a show, after § Every form · superseded by item 11 *(proposed by the steward, cycle 5)*
    Why: The standing order asks the page to show LTC used, and the page has no section on what happens downstream of the cable; this one starts from Loudon's own rig and carries only what the chase room measured.
    Path: `Projects/SMPTE LTC.md`
    > ## In a show
    >
    > In Loudon's rig the clock comes from GoButton's TIMECODE track: a clip named with a time sends that time, and a clip named Pre-Roll right before it counts up into it. Every desk downstream asks three things of the signal, and its answers, not the reader, decide whether a cue lands. **How many good frames before it trusts the clock.** Every reader names nothing for two or three frames after the signal starts, and the desk waits for its own run on top, so a cue on a song's first frame with no Pre-Roll is late on every desk. **How long it runs on alone** when the clock goes quiet. Freewheel rides a dropout, and the same freewheel carries a desk through a real stop and fires a cue into a silent room. **Whether it adds the frame every reader is late.** Without it every cue is a frame late. A cut from one song's time straight into the next costs every desk its trust again. Timed through the hostile files, the readers differ by a frame; the desks' settings differ by ten.

- run · 2026-11-17 · cycle 5 · taught item 9, proposed item 10 for canon

## From cycle 6 — 2026-11-17

11. **Proposed for canon** · 2026-11-17 · [[SMPTE LTC]] · a new section, ## In a show, after § Every form · canon change owed *(proposed by the steward, cycle 6)*
    Why: Loudon asked on 2026-11-18 for how timecode reaches projection, sound and lights and how each uses it; this leads the proposed section with that, and keeps everything else as item 10 had it.
    Path: `Projects/SMPTE LTC.md`
    > ## In a show
    >
    > In Loudon's rig the clock comes from GoButton's TIMECODE track: a clip named with a time sends that time, and a clip named Pre-Roll right before it counts up into it. It leaves the interface on an output of its own, a distribution amp sends a separate copy to each department, and the same cable means three different jobs. **Lights fire moments:** each cue is stored at a time and goes when the clock passes it. **Projection chases a timeline:** the video stays locked to the clock the whole time, so its frame rate must match and it wants the longest pre-roll. **Sound is where the clock lives:** the band plays to the tracks the clock comes from, so sound's job is to keep the buzz out of the mix and anything that thinks it is music off the line.
    >
    > Every desk asks three things of the signal, and its answers, not the reader, decide whether a cue lands. **How many good frames before it trusts the clock.** Every reader names nothing for two or three frames after the signal starts, and the desk waits for its own run on top, so a cue on a song's first frame with no Pre-Roll is late on every desk. **How long it runs on alone** when the clock goes quiet. Freewheel rides a dropout, and the same freewheel carries a desk through a real stop and fires a cue into a silent room. **Whether it adds the frame every reader is late.** Without it every cue is a frame late. A cut from one song's time straight into the next costs every desk its trust again. Timed through the hostile files, the readers differ by a frame; the desks' settings differ by ten.

- run · 2026-11-17 · cycle 6 · proposed item 11 for canon
- run · 2026-11-17 · cycle 7 · nothing new

## From cycle 8 — 2026-11-17

12. A reader that begins on a 1 hears its halves as 0s until the first real 0 resets its measure, and it is the reset of the count of bits heard, not the sync word, that keeps those wrong bits from ever becoming a frame. *(offered by the steward, cycle 8)*
- run · 2026-11-17 · cycle 8 · taught item 12

## From cycle 9 — 2026-11-29

13. Lift a test into a teaching page at build time, cut from its source rather than copied, and hold the lifted copy to the recorded scores: then the page cannot drift from the tests it teaches. *(offered by the steward, cycle 9)*
14. **Proposed for canon** · 2026-11-29 · [[SMPTE LTC]] · § The teaching room, the paragraph's first two sentences ('Count and Bits are built … through [[Enrichment]].') · superseded by item 22 *(proposed by the steward, cycle 9)*
    Why: All three middle stops now exist and are checked, so the page's account of the room is behind.
    Path: `Projects/SMPTE LTC.md`
    > Count and Bits are built into the rich face. Wave, Read and Break it are built in the workshop (`room/`), each on GoButton's own ltc.js, Break it on the hostile gauntlet's own recipes and readers, and wait to join them through [[Enrichment]]. Build is still to make.

- run · 2026-11-29 · cycle 9 · taught item 13, proposed item 14 for canon

## From cycle 10 — 2026-11-29

15. When porting ltc.js, its constants are part of the specification: TINY at 1e-12 instead of 1e-9 makes the 30 fps encoder miss a frame's end by 4e-11 of a bit and slip a whole frame within three seconds, so a port copies every constant exactly and the check breaks each one on purpose. *(offered by the steward, cycle 10)*
16. **Proposed for canon** · 2026-11-29 · [[SMPTE LTC]] · § The builds, the bullet that begins 'Next: a VST3/AU plugin and a standalone app', put just before it · superseded by item 18 *(proposed by the steward, cycle 10)*
    Why: The third copy now exists in part and is checked; the page still lists it only as next.
    Path: `Projects/SMPTE LTC.md`
    > - **The C++ core** (`build/ltc.hpp`), the plugin's to be: ltc.js's counting, frame, encoder and reader ported line for line, and the careful reader beside them. It agrees with ltc.js on every sample of 38 encoder runs, every frame of a 29.97 drop day, and every frame both readers name in the 26 hostile files, and it scores the gauntlet exactly as they do.

- run · 2026-11-29 · cycle 10 · taught item 15, proposed item 16 for canon

## From cycle 11 — 2026-11-29

17. A reader plugin is an insert on the timecode track, so it must pass its input through by default. The host check's rule that a plugin sounds at its defaults is right here: a reader that mutes cuts the clock to every desk downstream. *(offered by the steward, cycle 11)*
18. **Proposed for canon** · 2026-11-29 · [[SMPTE LTC]] · § The builds, the bullet that begins 'Next: a VST3/AU plugin and a standalone app', put just before it · canon change owed *(proposed by the steward, cycle 11)*
    Why: The third copy now includes a plugin that has been checked; item 16 named only the core.
    Path: `Projects/SMPTE LTC.md`
    > - **The C++ core** (`build/ltc.hpp`) and **the reader plugin** (`build/reader/`). The core is ltc.js's counting, frame, encoder and reader ported line for line, with the careful reader beside them. It agrees with ltc.js on every sample of 38 encoder runs, every frame of a 29.97 drop day, and every frame both readers name in the 26 hostile files. LTC Reader wraps the careful reader as a VST3, AU and standalone app from [[VST Template]], with a desk's trust count beside it. Its real processBlock names every frame the C++ reader names, on the same sample, in all 26 files at three block sizes, and it passes pluginval and auval. It passes its input through by default: on the timecode track, a reader that muted would cut the clock to every desk.

- run · 2026-11-29 · cycle 11 · taught item 17, proposed item 18 for canon

## From cycle 12 — 2026-11-29

19. A sub-frame correction to a running LTC encoder must be a speed trim, not a bit move: every nudge tears the frame it lands in and costs a reader that frame, so a host clock 0.05 % fast loses 139 frames a minute by bits and none by speed. *(offered by the steward, cycle 12)*
20. **Proposed for canon** · 2026-11-29 · `Projects/VST Template/VST Template — tuning.md` · a new owed line from SMPTE LTC, appended after the last run line (Projects/VST Template/VST Template — tuning.md) · canon change owed *(proposed by the steward, cycle 12; urgent, asked as smpte-ltc-steward-029-urgent-1)*
    Why: Loudon asked on 2026-11-29 for a note on VST Template's ledger requesting the playhead; another page's ledger is house, so it is proposed here and posted to VST Template on the board.
    Path: `Projects/VST Template/VST Template — tuning.md`
    > - from SMPTE LTC · 2026-11-29 · Loudon chose (smpte-ltc-steward-027, VST-TEMPLATE) that VST Template adds the host playhead to its machinery for every plugin. Asked: a `Playhead { double seconds; bool playing; }` handed to the Algorithm once a block, before its samples, through an optional hook (`void transport (const Playhead&)`) read from `getPlayHead()->getPosition()` in processBlock, so plugins without the hook are untouched; a playhead track for `Harness engine|plugin` beside paths.f64; and a HostCheck control render that plays from 0. The full draft, with the writer it was built against, is `Projects/SMPTE LTC/build/writer-core/playhead-request.md`. · owed

- run · 2026-11-29 · cycle 12 · taught item 19, proposed item 20 for canon

## From cycle 13 — 2026-11-29

21. A reader must test for the sync word only when a bit lands, never at every flip: the first half of a 1 leaves the register unchanged, and a check made there names every odd-numbered frame twice, which looks like a reader that works. *(offered by the steward, cycle 13)*
22. **Proposed for canon** · 2026-11-29 · [[SMPTE LTC]] · § The teaching room, the paragraph's first two sentences ('Count and Bits are built … through [[Enrichment]].') · canon change owed *(proposed by the steward, cycle 13)*
    Why: Build now exists and is checked, so item 14's 'Build is still to make' is behind.
    Path: `Projects/SMPTE LTC.md`
    > Count and Bits are built into the rich face. Wave, Read, Break it and Build are built in the workshop (`room/`), each on GoButton's own ltc.js: Break it on the hostile gauntlet's own recipes and readers, Build on the three copies' own source and the compiled C++ encoder's record, and all four wait to join the face through [[Enrichment]].

- run · 2026-11-29 · cycle 13 · taught item 21, proposed item 22 for canon

## From cycle 14 — 2026-11-29

23. A codebox can be held to its specification without its host: run the codebox text itself through a translator for the subset it uses, and the open question moves from the lines inside the box to the host's own semantics, which is a much smaller thing to check when the host is finally opened. *(offered by the steward, cycle 14)*
24. **Proposed for canon** · 2026-11-29 · [[SMPTE LTC]] · § The builds, the bullet that begins 'A gen~ encoder and reader in a Max for Live device', appended after its last sentence · canon change owed *(proposed by the steward, cycle 14)*
    Why: The gen~ bullet says the device ran once in Live and nothing about whether its copies agree with the specification; now they are shown to, and the page's rule that every copy is held to the first should name it.
    Path: `Projects/SMPTE LTC.md`
    > The two codeboxes are held to ltc.js without Max: a small translator runs their text in Node one sample at a time, and the encoder agrees with ltc.js on every sample of 38 runs, the reader on every frame of the 26 hostile files and on its lock at every sample. What remains open about them is gen~'s own semantics, not the lines.

- run · 2026-11-29 · cycle 14 · taught item 23, proposed item 24 for canon

## From cycle 15 — 2026-11-29

25. The Shop's Live Set writer rides only continuous parameters, so a plugin's toggles and choices reach a Set as a starting state, never a lane; design the ride around the one knob that can move. *(offered by the steward, cycle 15)*
- run · 2026-11-29 · cycle 15 · taught item 25

## From cycle 16 — 2026-11-29

26. A regenerator may change a frame's number only at a frame boundary and its phase only by speed: a correction applied mid-frame tears the frame it lands in, and the reader behind reads the torn frame as a wrong one, so the rate-change file read one wrong frame when the move was immediate and none when it waited for the boundary. *(offered by the steward, cycle 16)*
27. **Proposed for canon** · 2026-11-29 · [[SMPTE LTC]] · § The builds, a new bullet after the C++ core and reader plugin bullet · canon change owed *(proposed by the steward, cycle 16)*
    Why: The page names jam sync among LTC's cousins and the builds list has nothing for it; now one exists, is checked against the specification, and carries a measured lesson the chase room only implied.
    Path: `Projects/SMPTE LTC.md`
    > - **A jam sync** (`build/jam/`): the careful reader feeding GoButton's encoder, so a damaged signal leaves clean and the clock runs on through a dropout. Once locked it tears no frame: a number changes only at a frame boundary, and anything under a frame is chased by speed. It learns the rate from the drop flag and the roll, freewheels thirty frames and then falls silent, and when the source cuts to another time it goes quiet rather than write a time nobody is at. Behind it, GoButton's plain reader reads one wrong frame in the 26 hostile files where it reads 125 alone, and the dropout 115 of 120 where every reader reads 108. The price is two frames at every lock: every reader is one frame late, and every regenerator in the chain adds two.

- run · 2026-11-29 · cycle 16 · taught item 26, proposed item 27 for canon

## From cycle 17 — 2026-11-29

28. Measure a rendered edge only on a flip a whole bit from both its neighbours and inside a window shorter than half the bit, or the measure reads the next edge's rise as this edge's ringing; my first run called a clean edge 15 % wrong for that reason. *(offered by the steward, cycle 17)*
29. **Proposed for canon** · 2026-11-29 · [[SMPTE LTC]] · § The fine points, the 'Level and edge' bullet, appended after its last sentence · canon change owed *(proposed by the steward, cycle 17)*
    Why: The page asks for the standard's rise and says nothing about what a sample rate can carry; the stage measured it, and the number changes which sample rate a timecode output should run at.
    Path: `Projects/SMPTE LTC.md`
    > The 25 µs edge is a 96 kHz fact: at 48 kHz it is barely more than one sample, a 25 µs ask plays as 30 µs, and the softest edge that rate carries cleanly rises in 52 µs. An encoder that wants the standard's edge places each flip at its exact moment inside the sample and shapes it there (`build/edge/`); the bare square, played by a converter, overshoots every step and buzzes above 10 kHz. The same stage is what lets a chaser time an edge to a microsecond instead of a sample.

- run · 2026-11-29 · cycle 17 · taught item 28, proposed item 29 for canon
