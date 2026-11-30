---
title: "Reverb Design — tuning"
born: 2026-11-29
links:
  - target: "[[Reverb Design]]"
    type: connects-to
    label: tuning-for
forward_vector: "I am Reverb Design's record of what its steward's cycles taught it: a line for every cycle, a numbered item when a cycle taught something the next one should carry, and one for each change to the house its steward proposed, kept here until Loudon's review."
ledger: tuning
standards:
  for: "what each steward cycle taught Reverb Design about how it works"
  run: "one steward cycle"
  line: "- run · <date> · cycle <N> · nothing new | taught item N | proposed item N for canon"
  read: "the last 40 lines with run lines set aside, plus every line not yet paid, at the start of a cycle"
  writes: "the steward cycle (process-cycle.js), in the cycle's commit; a lesson the steward offers is filed straight in as an item tagged as its offer, and a canon edit it proposes as an item tagged as its proposal, which the page does not take in until Loudon's review"
  merge: union
  kept: git
  trim: never
---

# Reverb Design — tuning

What Reverb Design's steward cycles taught the page, and the changes to the house its steward proposed. The orchestrator grew this ledger on 2026-11-29, when a cycle first offered a lesson or proposed a change, and writes every line in it. A proposal waits here for Loudon's review; the page takes it in only on his yes. What a cycle leaves rough stays on the scroll's trail, and the scroll's Now lists what keeps recurring.

## From cycle 1 — 2026-11-29

1. Compare wash times with damping off: the dish's measure counts a lowpass's smear as echo density, so with damping on it reports a wash as early as 50 ms where the undamped plan never crosses the line. *(offered by the steward, cycle 1)*
2. **Proposed for canon** · 2026-11-29 · [[Reverb Design]] · § The reverbs everyone uses: replace the sentence 'This section is prose only for now; nothing in it is playable yet.' · canon change owed *(proposed by the steward, cycle 1)*
   Why: the section says nothing is playable; now two of its four families are, and the check gives the section its numbers
   Path: `Projects/Reverb Design.md`
   > Schroeder's plan and Freeverb are playable in the piece *combs then knots*, built from this page's own combs and the four knots of *tie a knot*. Its check shows what the plan pays for keeping its combs apart. Four combs and four knots never become a wash by the dish's measure, and eight cross only at 760 ms, where the grown dish crosses at 175 ms with no knots at all: combs that never feed each other only add their echoes, while a network's multiply. Knots after the combs leave the combs' own repeat where it was (30% to 28%). And Freeverb's allpass, as its source writes it (y = −x + v(t − D)), passes every pitch equally only at g ≈ 0.618, as J. O. Smith notes. At its 0.5 it colours by 4.4 dB.
3. **Proposed for canon** · 2026-11-29 · [[Reverb Design — rich]] · sections[]: a new section after 'The dish as an algorithm', heading 'The reverbs everyone uses'; the piece moves from workshop/2026-11-29-schroeder/combs then knots.html to 'Reverb Design — rich — combs then knots.html', and its check joins the face's check · canon change owed *(proposed by the steward, cycle 1)*
   Why: the rich face's own forward vector says it grows when one of the named designs is built; this is the first
   Path: none yet (a new page)
   > { "heading": "The reverbs everyone uses", "status": "proposal", "pieces": [{ "file": "Reverb Design — rich — combs then knots.html", "origin": "made", "by": "Reverb Design's steward · Web Audio, rendered before it plays · sketch", "place": "band", "height": 1250, "near": "**Schroeder (1962).**", "title": "combs side by side, then knots · five steps to Freeverb", "caption": "**Schroeder's plan, built from this page's two parts.** One comb, then up to eight side by side, then the four knots from *tie a knot*, then damping inside the loops, then Freeverb with the numbers from its source and a switch for its allpass. Each step shows how near the tail is to a wash, how long it rings, and whether it rings at one pitch. No agent has heard it." }] }
4. **Proposed for canon** · 2026-11-29 · [[Reverb Design]] · § What is checked and what is not: in the 'Not checked' paragraph, replace the clause "that Freeverb 'went everywhere'" with the same clause plus a new line under 'Checked on the web' · canon change owed *(proposed by the steward, cycle 1)*
   Why: the page waited on reading Freeverb's numbers from its source; they are read, and the piece uses them
   Path: `Projects/Reverb Design.md`
   > Checked on the web, 2026-11-29: Freeverb's tuning.h and revmodel.cpp (Jezar at Dreampoint, June 2000, public domain; github.com/sinshu/freeverb): combs of 1116, 1188, 1277, 1356, 1422, 1491, 1557 and 1617 samples at 44.1 kHz, allpasses of 556, 441, 341 and 225 at feedback 0.5, the right channel 23 samples longer, feedback 0.28 × room + 0.7, damping 0.4 × damp, input gain 0.015; and J. O. Smith's note that its allpass is true only at g = (√5 − 1)/2. Still not checked: that Freeverb 'went everywhere'.

- run · 2026-11-29 · cycle 1 · taught item 1, proposed items 2, 3, 4 for canon
