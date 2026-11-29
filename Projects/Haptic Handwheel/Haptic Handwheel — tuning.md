---
title: "Haptic Handwheel — tuning"
born: 2026-10-20
links:
  - target: "[[Haptic Handwheel]]"
    type: connects-to
    label: tuning-for
forward_vector: "I am Haptic Handwheel's record of what its steward's cycles taught it: a line for every cycle, a numbered item when a cycle taught something the next one should carry, and one for each change to the house its steward proposed, kept here until Loudon's review."
ledger: tuning
standards:
  for: "what each steward cycle taught Haptic Handwheel about how it works"
  run: "one steward cycle"
  line: "- run · <date> · cycle <N> · nothing new | taught item N | proposed item N for canon"
  read: "the last 40 lines with run lines set aside, plus every line not yet paid, at the start of a cycle"
  writes: "the steward cycle (process-cycle.js), in the cycle's commit; a lesson the steward offers is filed straight in as an item tagged as its offer, and a canon edit it proposes as an item tagged as its proposal, which the page does not take in until Loudon's review"
  merge: union
  kept: git
  trim: never
---

# Haptic Handwheel — tuning

What Haptic Handwheel's steward cycles taught the page, and the changes to the house its steward proposed. The orchestrator grew this ledger on 2026-10-20, when a cycle first offered a lesson or proposed a change, and writes every line in it. A proposal waits here for Loudon's review; the page takes it in only on his yes. What a cycle leaves rough stays on the scroll's trail, and the scroll's Now lists what keeps recurring.

## From cycle 8 — 2026-10-20

1. Give the pretend motor sticking friction and its raw bumps whenever you test a feel for box day: the smooth model passed the soft centring spring, and the sticky one showed it stopping 18° short. *(offered by the steward, cycle 8)*
- run · 2026-10-20 · cycle 8 · taught item 1

## From cycle 9 — 2026-10-20

2. Read a speed as angle travelled over time, never as one sample: the motor's 84 bumps a turn make a single reading land anywhere in a ±14% wobble, which is how the pretend turntable seemed to run at 28–31 rpm while holding 33⅓. *(offered by the steward, cycle 9)*
- run · 2026-10-20 · cycle 9 · taught item 2

## From cycle 10 — 2026-11-07

3. Every number the bench reports scales with the one reference it trusts, the disc's inertia, so measure that reference directly (hang it and time it) and never compute it from a shape you assumed. *(offered by the steward, cycle 10)*
- run · 2026-11-07 · cycle 10 · taught item 3

## From cycle 11 — 2026-11-07

4. A feel that cancels the motor's own brake is only as safe as the kt it cancels with: a kt reading 1–2% high turns the brake into a push, so cancel nothing until the bench has measured kt, and leave room for it to drift. *(offered by the steward, cycle 11)*
5. **Proposed for canon** · 2026-11-07 · [[Haptic Handwheel]] · § What the hand should feel, the struck-spring bullet, after "a pendulum quickens as it settles." · canon change owed *(proposed by the steward, cycle 11)*
   Why: the page's spring-versus-pendulum claim now has an independent check and a number, and the number says only a big strike shows the difference.
   Path: `Projects/Haptic Handwheel.md`
   > Checked against the exact period of a real pendulum, the model agrees: from a swing of about 130° it settles nearly half again as fast, and from a small swing the two can't be told apart.

- run · 2026-11-07 · cycle 11 · taught item 4, proposed item 5 for canon

## From Loudon — 2026-11-07

- from Loudon · 2026-11-07 · "I have a handful of arduinos and a beagle bone, I think i have 2 esp32s yes a bench supply , I don't have a 3D printer, but I have a wide range of carpentry and metal working tools and I am very comfortable making things. I don't have a lathe or bridgeport." · paid in cycle 12

## From cycle 12 — 2026-11-29

6. Check the free disk before installing a toolchain: this laptop had 1.4 GB free, and the ESP32 core install ran out of room partway through. *(offered by the steward, cycle 12)*
7. **Proposed for canon** · 2026-11-29 · [[Haptic Handwheel]] · § The body, after the sentence ending "the weight modelled by the motor." · superseded by item 9 *(proposed by the steward, cycle 12)*
   Why: the shop decides the first body, and the three-weight cap turns one of the page's open questions into something a hand can test.
   Path: `Projects/Haptic Handwheel.md`
   > The first caps are made in Loudon's shop, with no printer or lathe: hole-saw plugs trued on the motor itself. A 3 mm aluminium or 1/2" walnut plug matches the cap the simulation was tuned on. A maple plug with eight holes for steel pins plays at three weights, so the lean toward a light cap whose weight the motor fakes can be tested against real weight in the same hand.

- run · 2026-11-29 · cycle 12 · taught item 6, proposed item 7 for canon

## From cycle 13 — 2026-11-29

8. Score any cap change against the whole moving part, the motor's bell included, and across the bell's band: a heavy bell can hide a step the cap seemed to make. *(offered by the steward, cycle 13)*
9. **Proposed for canon** · 2026-11-29 · [[Haptic Handwheel]] · § The body, after the sentence ending "the weight modelled by the motor." · superseded by item 11 *(proposed by the steward, cycle 13)*
   Why: the sweep says the middle weight may be under what touch can notice if the bell is as heavy as its parts add up to; the two-weight test holds across the whole band.
   Path: `Projects/Haptic Handwheel.md`
   > The first caps are made in Loudon's shop, with no printer or lathe: hole-saw plugs trued on the motor itself. A 3 mm aluminium or 1/2" walnut plug matches the cap the simulation was tuned on. A maple plug with eight holes for steel pins plays light or heavy, so the lean toward a light cap whose weight the motor fakes can be tested against real weight in the same hand. Bare against all eight pins is the jump to try first: the motor's own bell may be heavy enough that a middle weight can't be told from its neighbours.

- run · 2026-11-29 · cycle 13 · taught item 8, proposed item 9 for canon

## From cycle 14 — 2026-11-29

10. Read the source paper before you build on a number from a search summary: the 28 % touch threshold was really 13–22 %, depending on how hard the hand twists, and it reversed a cycle's worth of caution. *(offered by the steward, cycle 14)*
11. **Proposed for canon** · 2026-11-29 · [[Haptic Handwheel]] · § The body, after the sentence ending "the weight modelled by the motor." · canon change owed *(proposed by the steward, cycle 14)*
    Why: the paper puts touch's threshold at 13–22 %, not the 28 % from summaries, so the middle weight is no longer doubtful when the hand twists firmly
    Path: `Projects/Haptic Handwheel.md`
    > The first caps are made in Loudon's shop, with no printer or lathe: hole-saw plugs trued on the motor itself. A 3 mm aluminium or 1/2" walnut plug matches the cap the simulation was tuned on. A maple plug with eight holes for steel pins plays light or heavy, so the lean toward a light cap whose weight the motor fakes can be tested against real weight in the same hand. Touch tells two twisted weights apart at about 13 % with a firm push and 22 % with a light one (Debats and colleagues, 2012), so all three weights should part if the hand twists hard, even if the motor's own bell is heavy. Bare against all eight pins is the jump to try first.

- run · 2026-11-29 · cycle 14 · taught item 10, proposed item 11 for canon
