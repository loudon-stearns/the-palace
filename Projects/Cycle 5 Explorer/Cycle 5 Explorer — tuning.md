---
title: "Cycle 5 Explorer — tuning"
born: 2026-10-30
links:
  - target: "[[Cycle 5 Explorer]]"
    type: connects-to
    label: tuning-for
forward_vector: "I am Cycle 5 Explorer's record of what its steward's cycles taught it: a line for every cycle, a numbered item when a cycle taught something the next one should carry, and one for each change to the house its steward proposed, kept here until Loudon's review."
ledger: tuning
standards:
  for: "what each steward cycle taught Cycle 5 Explorer about how it works"
  run: "one steward cycle"
  line: "- run · <date> · cycle <N> · nothing new | taught item N | proposed item N for canon"
  read: "the last 40 lines with run lines set aside, plus every line not yet paid, at the start of a cycle"
  writes: "the steward cycle (process-cycle.js), in the cycle's commit; a lesson the steward offers is filed straight in as an item tagged as its offer, and a canon edit it proposes as an item tagged as its proposal, which the page does not take in until Loudon's review"
  merge: union
  kept: git
  trim: never
---

# Cycle 5 Explorer — tuning

What Cycle 5 Explorer's steward cycles taught the page, and the changes to the house its steward proposed. The orchestrator grew this ledger on 2026-10-30, when a cycle first offered a lesson or proposed a change, and writes every line in it. A proposal waits here for Loudon's review; the page takes it in only on his yes. What a cycle leaves rough stays on the scroll's trail, and the scroll's Now lists what keeps recurring.

## From cycle 1 — 2026-10-30

1. The page's sound can be checked without speakers. Swap window.AudioContext for an OfflineAudioContext in a Playwright init script, then call the page's own playScale and playChord. A legato scale needs a 'which note grew across this onset' test, because the last note is still ringing. *(offered by the steward, cycle 1)*
- run · 2026-10-30 · cycle 1 · taught item 1

## From cycle 2 — 2026-10-30

2. A teaching sheet can be rehearsed on the page by pressing its own keys in Playwright and building the sheet only from what the page showed back. Layout faults that the theory audit can't see, like grids hiding a column at projector widths, show up in the stills. *(offered by the steward, cycle 2)*
- run · 2026-10-30 · cycle 2 · taught item 2

## From cycle 3 — 2026-11-03

3. A grid inside an overflow-x box hides columns silently. Test it by comparing the scroll box's scrollWidth with its clientWidth across a width sweep, not by eye at one width. *(offered by the steward, cycle 3)*
- run · 2026-11-03 · cycle 3 · taught item 3

## From cycle 4 — 2026-11-03

4. CSS zoom doesn't show up in getComputedStyle's font size, so a legibility probe has to multiply by el.currentCSSZoom or it undercounts every zoomed label. *(offered by the steward, cycle 4)*
5. **Proposed for canon** · 2026-11-03 · [[Cycle 5 Explorer]] · § What is on the page, end of the paragraph that begins 'Five **guided moments** for class' · canon change owed *(proposed by the steward, cycle 4)*
   Why: The page now has a mode a teacher needs to know about, and the measurement says honestly what it does and doesn't fix.
   Path: `Projects/Cycle 5 Explorer.md`
   > A **room view** for the projector (press R, or open with `?room`): the wheel sized to the screen's height and whole beside the inspector on one screen, with the type around it one and a half to two times larger. It was measured from the back row on 2026-11-04, where the wheel, the tonic and mode and the chord symbol read and the grids read only from the middle of the room.

- run · 2026-11-03 · cycle 4 · taught item 4, proposed item 5 for canon

## From cycle 5 — 2026-11-03

6. Upright labels on a ring need depth of half the width times |sin θ| plus half the height times |cos θ|, so at 3 and 9 o'clock a stack along the radius runs out of room. Stacking a slot's labels as one block, which turns sideways there, fits them without shrinking the wheel. *(offered by the steward, cycle 5)*
- run · 2026-11-03 · cycle 5 · taught item 6
- from Loudon · 2026-11-17 · Excellent work, some adjustments: 1. remove "decoder ring of harmony" that is unnecessary and an old reference young people might not get. 2. when ever audio is playing because I pushed a button stop previous playing audio nicely right now chords are allowed to play over each other if I play sound to quickly. 3. please explain to me the grey part of the wheel and where you are getting the "from mode" like b2 maj seven from phrygian. These chords in the grey areas of the wheel make no sense to me, I would like to either really understand your logic, or remove them entirely. I find modal interchange comes more naturally from the grid, where I can find a function like IV minor from aeolian and use it in an ionian context. I think that perhaps you adding the grey area of the wheel was from me mentioning modal interchange, but i don't understand your logic there. So in your next round fix the issues and answer this question. Then we can move to showing how pentatonic shows up in the wheels and the grids. · paid in cycle 6

## From cycle 6 — 2026-11-17

7. Stopping old sound on a new press needs one gain node per press rather than per voice: a scale's later notes are already scheduled into the audio engine, so only fading the gain they all pass through cuts them, and the reverb fed from that gain still rings out on its own. *(offered by the steward, cycle 6)*
8. **Proposed for canon** · 2026-11-17 · [[Cycle 5 Explorer]] · the line under the hero image, 'A decoder ring for harmony. Turn the rings, hear the change.' · canon change owed *(proposed by the steward, cycle 6)*
   Why: Loudon, 2026-11-17: remove 'decoder ring', an old reference young people might not get.
   Path: `Projects/Cycle 5 Explorer.md`
   > Every key is seven notes on the line of fifths. Turn the rings, hear the change.
9. **Proposed for canon** · 2026-11-17 · [[Cycle 5 Explorer]] · frontmatter forward_vector, its first clause 'I am a decoder ring for harmony, and I want' · canon change owed *(proposed by the steward, cycle 6)*
   Why: The same order: the phrase goes from the page's own voice too.
   Path: `Projects/Cycle 5 Explorer.md`
   > I am harmony made turnable, and I want
10. **Proposed for canon** · 2026-11-17 · [[Cycle 5 Explorer]] · § What is on the page, the wheel paragraph, the sentence beginning 'The five notes outside the key sit in a hatched sector' · canon change owed *(proposed by the steward, cycle 6)*
    Why: Loudon found the per-note 'from mode' chords made no sense; they showed one maj7 chord per note out of the grid's whole set, so they were removed in 0.4.0.
    Path: `Projects/Cycle 5 Explorer.md`
    > The five notes outside the key sit in a hatched sector marked OUTSIDE THE KEY, with no chords on them. Borrowing is done from the grids, and when you pick a borrowed chord there, the outside notes it brings in light up on the dial.
11. **Proposed for canon** · 2026-11-17 · `Projects/Cycle 5 Explorer/Cycle 5 Explorer — Context.md` · § The core model, the 'Wheel slots' paragraph, its last sentence · canon change owed *(proposed by the steward, cycle 6)*
    Why: Keeps the reason, so no later agent puts the 'from mode' labels back.
    Path: `Projects/Cycle 5 Explorer/Cycle 5 Explorer — Context.md`
    > Slots 7 to 11 are the five outside notes. They carry no chord (removed 2026-11-18 at Loudon's question): the old rule showed, for each, the chord on that note in the first darker parallel mode that contains it, which was always the maj7 one and never a chord like iv–7 whose root is diatonic. `outside()` still picks each outside note's spelling.

- run · 2026-11-17 · cycle 6 · taught item 7, proposed items 8, 9, 10, 11 for canon

## From cycle 7 — 2026-11-17

12. Function declarations in the page's script are properties of window, so a browser check can wrap voice() to record the exact MIDI notes a button plays and test sound without listening. *(offered by the steward, cycle 7)*
13. **Proposed for canon** · 2026-11-17 · [[Cycle 5 Explorer]] · § What is on the page, a new paragraph after the one on the three grids · superseded by item 15 *(proposed by the steward, cycle 7)*
    Why: Version 0.5.0 added a layer a teacher needs to know about, built on Loudon's 2026-11-17 ask.
    Path: `Projects/Cycle 5 Explorer.md`
    > A **pentatonic** switch (Off, Major, Minor; key M) draws the five-note window inside the seven: a band on the note ring, an inner frame on the line of fifths, and underlines in the Scale Tones grid, with a dot on the three modes that hold all five (Lydian, Ionian and Mixolydian for major; Dorian, Aeolian and Phrygian for minor). A half step is five fifths apart, so five notes in a row never reach one, and that is why the pentatonic has no clashing notes. Where it runs outside the key, as the minor pentatonic does over a major key, the notes it brings in light up in the hatched sector. A guided moment, Five inside seven, plays it through the modes that hold it.

- run · 2026-11-17 · cycle 7 · taught item 12, proposed item 13 for canon

## From cycle 8 — 2026-11-17

14. The Chord Tones grid lists its columns and rows in line-of-fifths order (F C G D A E B in C), not scale order, so a check that reads them must expect that order. *(offered by the steward, cycle 8)*
15. **Proposed for canon** · 2026-11-17 · [[Cycle 5 Explorer]] · § What is on the page, a new paragraph after the one on the three grids · canon change owed *(proposed by the steward, cycle 8)*
    Why: Version 0.6.0 carried the pentatonic onto the chords, so the paragraph proposed last cycle should say so.
    Path: `Projects/Cycle 5 Explorer.md`
    > A **pentatonic** switch (Off, Major, Minor; key M) draws the five-note window inside the seven: a band on the note ring, an inner frame on the line of fifths, and underlines in the Scale Tones and Chord Tones grids, with a dot on the three modes that hold all five (Lydian, Ionian and Mixolydian for major; Dorian, Aeolian and Phrygian for minor). A half step is five fifths apart, so five notes in a row never reach one, and that is why the pentatonic has no clashing notes. Where it runs outside the key, as the minor pentatonic does over a major key, the notes it brings in light up in the hatched sector. It also reaches the chords. A dot in the Chord Function and Chord Tones grids marks every chord it sits on, meaning no note of it is an avoid note or outside the chord's scale. In C major that is Imaj7, II–7, IVmaj7 and VI–7. The chord readout names each pentatonic note's role over the selected chord, and ▸ Over this chord plays it there. A guided moment, Five inside seven, plays it through the modes that hold it.

- run · 2026-11-17 · cycle 8 · taught item 14, proposed item 15 for canon
