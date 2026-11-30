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

## From cycle 2 — 2026-11-29

5. A stored-energy check that divides one reading by the last has to stop once the energy reaches exactly zero. The engine flushes tiny values to nothing, and 0/0 turns the worst rise into NaN, which fails the check falsely. *(offered by the steward, cycle 2)*
6. **Proposed for canon** · 2026-11-29 · [[Reverb Design]] · § The dish as an algorithm, the third bullet ('Inside the threads'): replace 'This is the idea behind the plate below. Not built, not checked.' · canon change owed *(proposed by the steward, cycle 2)*
   Why: the bullet says not built, not checked; it is now built and run, and its numbers belong where the claim is made
   Path: `Projects/Reverb Design.md`
   > This is the idea behind the plate below. The piece *knots inside the threads* builds it: every thread carries its own knot, 0.6 to 4.4 ms long. On twelve colonies of 170 threads, knots from −0.9 to 0.9 never once let the energy the dish holds rise. With damping off, the wash came at a median 45 ms with knots inside at 0.6, against 100 ms with four in front and 303 ms with none. The tail rang 1.03 times as long once each knot's length was counted in its thread's loss, and 1.28 times as long when it was not. The knots thicken the tail but barely change its colour: it still rings faintly at a pitch.
7. **Proposed for canon** · 2026-11-29 · [[Reverb Design]] · § What is checked and what is not: in 'Not checked', delete 'that knots inside the threads would keep the dish stable;' and add to 'Run on this page's own code' the clause shown · canon change owed *(proposed by the steward, cycle 2)*
   Why: the stability claim moved from reasoned to run; the honesty section should say so, and say it is run on these colonies, not proved
   Path: `Projects/Reverb Design.md`
   > that knots inside every thread, from −0.9 to 0.9, never let the dish's stored energy rise (twelve colonies, 20 s each, by running, not proof; workshop/2026-11-30-knots-inside/check.mjs, 2026-11-30)
8. **Proposed for canon** · 2026-11-29 · [[Reverb Design — rich]] · sections[]: a piece added to the section 'The dish as an algorithm'; the file moves from workshop/2026-11-30-knots-inside/knots inside the threads.html to 'Reverb Design — rich — knots inside the threads.html' (it finds the dish's engine and tie a knot from either place), and its check joins the face's check · canon change owed *(proposed by the steward, cycle 2)*
   Why: it builds the third of the three places the page names for a knot, beside the bullet that names it
   Path: none yet (a new page)
   > { "file": "Reverb Design — rich — knots inside the threads.html", "origin": "made", "by": "Reverb Design's steward · the dish's engine with a knot in every thread, rendered before it plays · sketch", "place": "band", "height": 1320, "near": "**Inside the threads**", "title": "knots inside the threads · the third place a knot can go", "caption": "**A knot in every thread.** Knock on a grown colony with no knots, four in front, a knot inside every thread, or both, and watch the line of everything the dish holds: it only falls. Inside, the wash comes in about 45 ms. No agent has heard it." }

- run · 2026-11-29 · cycle 2 · taught item 5, proposed items 6, 7, 8 for canon

## From cycle 3 — 2026-11-29

9. A repeat measure has to look as far ahead as the loop is long: the 1–60 ms search gave the plate's untied loop 7% while it came round 100% every 725 ms. *(offered by the steward, cycle 3)*
10. **Proposed for canon** · 2026-11-29 · [[Reverb Design]] · § The reverbs everyone uses, the paragraph '**The allpass loop: Dattorro's plate (1997).**': add after its last sentence · canon change owed *(proposed by the steward, cycle 3)*
    Why: the last of the four families is now built, and its central finding belongs beside the paragraph that names it
    Path: `Projects/Reverb Design.md`
    > The piece *the plate* builds it from this page's own knots, with Dattorro's numbers. With the knots in the loop untied it is two combs feeding each other, and one trip later (725 ms) the tail matches itself 100%. Tie them and it falls to 20%. In *combs then knots*, knots after the combs left the repeat at 30% → 28%: a knot outside a loop cannot stop it repeating, and a knot inside is part of what repeats. With the knots tied, at decay 1 the loop loses nothing over 20 s. By the dish's measure it blurs late, at 330 ms, and the page does not yet know why.
11. **Proposed for canon** · 2026-11-29 · [[Reverb Design]] · § What is checked and what is not: in 'Not checked', replace the sentence 'Dattorro's plate is often credited to an earlier design by Griesinger; no source was found for that today, so the page does not say it.' and add one line under 'Checked on the web' · canon change owed *(proposed by the steward, cycle 3)*
    Why: the Griesinger credit the page held back is in the paper's own figure caption, and the plate's numbers are now read from the source
    Path: `Projects/Reverb Design.md`
    > Under Checked on the web: Dattorro, "Effect Design, Part 1", Figure 1 and Tables 1 and 2, read from the scan on 2026-11-30. The delay lengths at 29,761 Hz are 142, 107, 379, 277 in front; 672 and 908 (modulated), 4453 and 4217, 1800 and 2656, 3720 and 3163 in the tank. The coefficients are decay 0.50, decay diffusion 0.70 (sign reversed) and 0.50 (decay + 0.15, between 0.25 and 0.50), input diffusion 0.75 and 0.625, bandwidth 0.9995 and damping 0.0005, with an excursion of 16 samples. Footnote 14 gives 'a rate on the order of 1 Hz' at a peak of about 8 samples. Table 2 gives fourteen output taps × 0.6. The figure's caption calls it a topology 'in the style of Griesinger'. Remove the Not-checked sentence.
12. **Proposed for canon** · 2026-11-29 · [[Reverb Design — rich]] · sections[]: a second piece in the section 'The reverbs everyone uses' (proposed in item 3), after combs then knots; the file moves from workshop/2026-11-30-plate/the plate.html to 'Reverb Design — rich — the plate.html', and its check joins the face's check · canon change owed *(proposed by the steward, cycle 3)*
    Why: it builds the fourth of the four families the section names, beside combs then knots
    Path: none yet (a new page)
    > { "file": "Reverb Design — rich — the plate.html", "origin": "made", "by": "Reverb Design's steward · Web Audio, rendered before it plays · sketch", "place": "band", "height": 1500, "near": "**The allpass loop: Dattorro's plate (1997).**", "title": "the plate · knots in front, then knots inside a loop", "caption": "**Dattorro's plate, built from this page's knots.** Four knots in front, then a figure-of-eight loop; untie its knots and it comes round every 725 ms, tie them and it stops. His numbers, his fourteen taps, his wobble. No agent has heard it." }
13. **Proposed for canon** · 2026-11-29 · [[Reverb Design]] · § Where this goes: replace the whole paragraph · canon change owed *(proposed by the steward, cycle 3)*
    Why: the paragraph lists the plate as the road ahead; it is built, and what is left is the diagram reader
    Path: `Projects/Reverb Design.md`
    > All four families are playable now: Schroeder's plan and Freeverb in *combs then knots*, the dish as a network in *the colony is a matrix*, and Dattorro's plate in *the plate*. The next playable thing is a diagram reader: the plate's block diagram, and the dish, Schroeder and Freeverb drawn the same way, so one picture can be read four times. Two questions the plate left open come with it: why it blurs late by the dish's measure, and what its wobble does that these measures cannot see.

- run · 2026-11-29 · cycle 3 · taught item 9, proposed items 10, 11, 12, 13 for canon
