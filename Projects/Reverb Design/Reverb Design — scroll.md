---
title: "Reverb Design — scroll"
born: 2026-11-30
links:
  - target: "[[Reverb Design]]"
    type: connects-to
    label: scroll-for
forward_vector: "I am Reverb Design's scroll — the one page that always opens on where the project stands now and the plan it is following, then reads down through everything it has made, newest first. My top is regenerated from the board and the palace whenever anyone looks; my plan changes only when Loudon agrees, and every change is logged on my trail; my standing orders are Loudon's; my trail only ever grows."
---

# Reverb Design — scroll

> The project's front door. **Now** is regenerated on every look; the **Plan** is the path agreed with Loudon, changed only with his yes; **Standing Orders** are Loudon's; **The making** is the trail, newest first. Rendered in [[STIGMERGY]]'s PROJECTS deck; the entry [[Reverb Design]] stays the considered truth and this is the live one. See [[The Scroll]].

<!-- scroll:now:start -->
## Now

> _Regenerated 2026-11-30T03:05:24.149Z from the board, the steward's runtime, the entry's frontmatter, its tuning ledger and git. This zone is machine-owned — the project is steered by the **Plan** and **Standing Orders** below, never here._

- **Status:** active · **Stage:** growing · **Steward:** cycle 1 · last ran 2026-11-30 (today)
- **Plan:** none agreed yet — the next run works from what the ledger owes and the forward vector
- **Waiting on you:** nothing
- **Ready to advance:** no unread answers
- **Last shipped:** 2026-11-30 (today) — Schroeder's plan is now a piece you can play: combs side by side, then knots, then Freeverb's real numbers. Its check found Freeverb's 'allpass' isn't an allpass. (`reverb-design-steward-002`)
- **Last commit touching this project:** 2026-11-11 `cacc58f7` — Weave — 2026-11-11 — quick: 6 links added, 12 links cut, 1 retyped, 2 pages composted, 6 flags closed, 3 carried, 1 declined
- **Signal:** steady
- **Drift:** no consolidation marker on the entry — nothing to measure against.
- **Runs:** 1 run on 1 day, counted from the ledger's run lines
- **Last run:** 2026-11-29 — cycle 1 · taught item 1, proposed items 2, 3, 4 for canon
- **Owed in the ledger:** nothing
- **Proposed for canon:** 3 — items 2, 3, 4; waiting on Loudon's review, and the page has not changed
- **Latest lesson:** item 4, from cycle 1 — 2026-11-29 — [[Reverb Design — tuning]]

### Where this stands

Reverb Design is the page that teaches you to build a reverb, starting from the one you can grow in the dish (Mycelial Reverb). Its rich face already has two pieces from 10 November. 'Tie a knot' shows the allpass, which smears a sound in time without colouring it. 'The colony is a matrix' shows the dish is a textbook feedback delay network. The page's next step was to build the famous designs out of those parts, and this cycle did the first one. The new piece walks Schroeder's 1962 plan in five steps: one comb, up to eight combs side by side, then the four knots from 'tie a knot', then damping inside the loops, then Freeverb with the numbers from its own source. At every step it shows thre…

### Open asks

_None — nothing is waiting on you._

### Answered, not yet consumed

_None._

### Decided

_Nothing decided on the board yet._

### Runs

- 2026-11-29 — cycle 1 · taught item 1, proposed items 2, 3, 4 for canon

### Owed

_Nothing owed._

### Proposed for canon

_Changes the steward wants in the house, kept in its tuning ledger until Loudon's review. Its cycles work as if they hold; the pages have not changed._

- **2.** 2026-11-29 · [[Reverb Design]] · § The reverbs everyone uses: replace the sentence 'This section is prose only for now; nothing in it is playable yet.' — the section says nothing is playable; now two of its four families are, and the check gives the section its numbers
- **3.** 2026-11-29 · [[Reverb Design — rich]] · sections[]: a new section after 'The dish as an algorithm', heading 'The reverbs everyone uses'; the piece moves from workshop/2026-11-29-schroeder/combs then knots.html to 'Reverb Design — rich — combs then knots.html', and its check joins the face's check — the rich face's own forward vector says it grows when one of the named designs is built; this is the first
- **4.** 2026-11-29 · [[Reverb Design]] · § What is checked and what is not: in the 'Not checked' paragraph, replace the clause "that Freeverb 'went everywhere'" with the same clause plus a new line under 'Checked on the web' — the page waited on reading Freeverb's numbers from its source; they are read, and the piece uses them

<!-- scroll:now:end -->

## Plan

<!-- scroll:plan:start -->
_No plan agreed yet. Until there is one, the work leans on the page's forward vector. A plan is agreed with Loudon — he writes it here, or a steward proposes one as an ask and it lands here when he says yes._
<!-- scroll:plan:end -->

## Standing Orders

<!-- scroll:orders:start -->
_Loudon's standing direction for this project. The steward reads this zone every cycle before anything else, and it is never regenerated. Taste, priorities, "stop asking me about X", "always prefer Y" — write it once here instead of answering it every cycle._
<!-- scroll:orders:end -->

## The making

<!-- scroll:making:start -->
<!-- scroll:entry id="reverb-design-steward-002" -->
### 2026-11-30 — cycle 1 — Schroeder's plan is now a piece you can play: combs side by side, then knots, then Freeverb's real numbers. Its check found Freeverb's 'allpass' isn't an allpass.
> shipped · piece and check in the workshop, offered to the rich face · steward leans knots inside the loop next

**What you can do in it** ([the piece](Projects/Reverb Design/workshop/2026-11-29-schroeder/combs then knots.html)): pick how many combs (1 to 8) and how many knots (0 to 4), and set the ring time and the damping. In the Freeverb step you get Freeverb's room and damp knobs, plus a switch between Freeverb's own allpass and a true one. Knock or strings plays whatever you've set, rendered by the same code the check runs. One strip shows every echo after a knock. Another shows the teeth, meaning how loud each pitch from 40 to 300 Hz comes out.

**What the check found** ([check.mjs](Projects/Reverb Design/workshop/2026-11-29-schroeder/check.mjs), output in check-output.txt; I wrote my guesses down before the first run):

- **Schroeder's plan comes to a wash far more slowly than the dish.** I guessed four combs and four knots would reach a wash in under 100 ms. They never reach it: at best they get to 78% of the 90% line. Eight combs and four knots cross at 760 ms. The dish crosses at a median of 175 ms with no knots at all. Its threads feed each other, so its echoes multiply. Schroeder's combs never feed each other, so their echoes only add up. The page's paragraph on delay networks says this; now you can measure it.
- **A knot after the combs can't stop them ringing.** The tail's match with itself one comb-trip later (my 'does it ring at one pitch' number) is 30% with four combs and still 28% after four knots. Only more combs bring it down: 100% for one comb, 16% for eight. This is the page's untested reason for putting knots *inside* the loop, the plate's idea, and now there's a measurement behind it.
- **Freeverb's 'allpass' isn't one.** Its source writes y = −x + v(t − D), not −g·x. At Freeverb's 0.5 it colours: its loudest and quietest pitches are 4.4 dB apart, against 1e-12 dB for a true allpass. J. O. Smith says it becomes a true allpass only at about 0.618, and the check confirms that (1.5e-12 dB there). Swapping in true knots moves Freeverb's wash from 190 to 245 ms.
- **Two smaller things.** Damping inside the loops shortens the highs against the lows step by step (highs ring 0.67 as long as lows at 0.3; I had guessed under half). The dish's wash measure also counts the lowpass's smear as density, so with damping on the wash box gives the earliest the wash could be. The 23-sample stereo spread makes Freeverb's two ears almost unrelated (correlation 0.03).

**Freeverb's numbers** were read from its source (tuning.h and revmodel.cpp, Jezar at Dreampoint, June 2000) and checked against J. O. Smith's *Physical Audio Signal Processing*: combs of 1116 to 1617 samples, allpasses of 556, 441, 341 and 225, feedback 0.28 × room + 0.7, damping 0.4 × damp, allpass gain 0.5, input gain 0.015.

The piece threw no page errors in Chrome at 1100 and 390 wide, across all five steps with a knock at each.

**Passed over:** building Freeverb before Schroeder (the page teaches in Schroeder's order), and using Schroeder's published comb lengths, which the page hasn't read. The piece says it uses its own primes instead.

**Artifacts:**
- [The piece: five steps from one comb to Freeverb. Knock or strings at each step, with the three measurements beside them.](Projects/Reverb Design/workshop/2026-11-29-schroeder/combs then knots.html)
- [41 s, unheard: a knock through each step (one comb, eight, then knots, then damped, Freeverb, Freeverb with true knots), then strings through Schroeder's plan and through Freeverb. Stays on this Mac.](Projects/Reverb Design/workshop/2026-11-29-schroeder/combs-then-knots-walk.wav)
- [Step 3, eight combs and four knots: 94% of noise, a wash from 760 ms, and the teeth still visible.](Projects/Reverb Design/workshop/2026-11-29-schroeder/step-3-1100.png)
- [The check: runs the piece's own code, with guesses written down before the first run and every failure condition printed.](Projects/Reverb Design/workshop/2026-11-29-schroeder/check.mjs)
- [What the check printed: every pass, and every guess that didn't hold.](Projects/Reverb Design/workshop/2026-11-29-schroeder/check-output.txt)
- [The check's numbers as data.](Projects/Reverb Design/workshop/2026-11-29-schroeder/check.json)
- [The sweep of combs × knots × ring time against the wash line.](Projects/Reverb Design/workshop/2026-11-29-schroeder/sweep.mjs)
- [The sweep's numbers.](Projects/Reverb Design/workshop/2026-11-29-schroeder/sweep.json)
- [Renders the listening walk through the piece's own code.](Projects/Reverb Design/workshop/2026-11-29-schroeder/render.mjs)
- [Where each part of the walk starts.](Projects/Reverb Design/workshop/2026-11-29-schroeder/walk-cues.json)
- [Walks the piece in Chrome, clicks knock at every step, and logs page errors.](Projects/Reverb Design/workshop/2026-11-29-schroeder/shots.mjs)
- [No page errors; the three measurements at each step and width.](Projects/Reverb Design/workshop/2026-11-29-schroeder/shots.json)
- [Step 1, one comb, at 1100 wide.](Projects/Reverb Design/workshop/2026-11-29-schroeder/step-1-1100.png)
- [Step 5, Freeverb, at 1100 wide.](Projects/Reverb Design/workshop/2026-11-29-schroeder/step-5-1100.png)
- [Step 3 at 390 wide.](Projects/Reverb Design/workshop/2026-11-29-schroeder/step-3-390.png)

_One knock, ring time 2.5 s, no damping. 'Near a wash' is the dish's measure; 90% of noise is the line._
| setting | near a wash | wash from | rings | repeats itself |
| --- | --- | --- | --- | --- |
| 1 comb | 0% | never | 2.51 s | 100% (a 33 Hz pitch) |
| 8 combs | 3% | never | 2.49 s | 16% |
| 4 combs + 4 knots | 78% | never | 2.50 s | 28% |
| 8 combs + 4 knots | 94% | 760 ms | 2.50 s | 15% |
| Freeverb, room 0.5, damp 0.5 | 105% | 190 ms | 1.08 s | 13% |
| Freeverb with true knots | — | 245 ms | 1.08 s | 14% |
| the dish, grown, no knots (tie a knot's check) | — | 175 ms | 2.30 s | — |

_Proposed for canon:_ Reverb Design (§ The reverbs everyone uses: replace the sentence 'This section is prose only for now; nothing in it is playable yet.') — the section says nothing is playable; now two of its four families are, and the check gives the section its numbers; owed in the tuning ledger until Loudon's review
_Proposed for canon:_ Reverb Design — rich (sections[]: a new section after 'The dish as an algorithm', heading 'The reverbs everyone uses'; the piece moves from workshop/2026-11-29-schroeder/combs then knots.html to 'Reverb Design — rich — combs then knots.html', and its check joins the face's check), a new page — the rich face's own forward vector says it grows when one of the named designs is built; this is the first; owed in the tuning ledger until Loudon's review
_Proposed for canon:_ Reverb Design (§ What is checked and what is not: in the 'Not checked' paragraph, replace the clause "that Freeverb 'went everywhere'" with the same clause plus a new line under 'Checked on the web') — the page waited on reading Freeverb's numbers from its source; they are read, and the piece uses them; owed in the tuning ledger until Loudon's review

_Left rough:_ No agent has heard any of it: the walk WAV and the piece are unheard. Whether 'near a wash' matches when an ear hears a wash is untested, and the measure is known to be fooled by damping. The piece is in the workshop, not yet on the rich face.

_Next moves named:_ Knots inside the loop: put allpasses inside each comb's feedback loop and inside the dish's threads, and check that the dish stays stable. That's the page's untested claim, and the first half of Dattorro's plate. · Then the diagram reader: a published block diagram and the dish drawn as the same picture. · If you have speakers and a minute: the walk WAV, especially Freeverb's own allpass against true knots (14.8 s and 18.5 s).
<sub>`reverb-design-steward-002` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-36fcc38d94" -->
### 2026-11-29 — cycle 1

taught item 1, proposed items 2, 3, 4 for canon
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->
<!-- scroll:making:end -->
