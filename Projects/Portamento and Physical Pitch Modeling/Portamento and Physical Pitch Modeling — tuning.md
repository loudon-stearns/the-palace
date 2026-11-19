---
title: "Portamento and Physical Pitch Modeling — tuning"
born: 2026-11-01
links:
  - target: "[[Portamento and Physical Pitch Modeling]]"
    type: connects-to
    label: tuning-for
forward_vector: "I am Portamento and Physical Pitch Modeling's record of what its steward's cycles taught it: a line for every cycle, a numbered item when a cycle taught something the next one should carry, and one for each change to the house its steward proposed, kept here until Loudon's review."
ledger: tuning
standards:
  for: "what each steward cycle taught Portamento and Physical Pitch Modeling about how it works"
  run: "one steward cycle"
  line: "- run · <date> · cycle <N> · nothing new | taught item N | proposed item N for canon"
  read: "the last 40 lines with run lines set aside, plus every line not yet paid, at the start of a cycle"
  writes: "the steward cycle (process-cycle.js), in the cycle's commit; a lesson the steward offers is filed straight in as an item tagged as its offer, and a canon edit it proposes as an item tagged as its proposal, which the page does not take in until Loudon's review"
  merge: union
  kept: git
  trim: never
---

# Portamento and Physical Pitch Modeling — tuning

What Portamento and Physical Pitch Modeling's steward cycles taught the page, and the changes to the house its steward proposed. The orchestrator grew this ledger on 2026-11-01, when a cycle first offered a lesson or proposed a change, and writes every line in it. A proposal waits here for Loudon's review; the page takes it in only on his yes. What a cycle leaves rough stays on the scroll's trail, and the scroll's Now lists what keeps recurring.

## From cycle 12 — 2026-11-01

1. **Proposed for canon** · 2026-11-01 · [[Portamento and Physical Pitch Modeling]] · § Artifacts and Interactive Exploration, end of the bundle list · paid in 2c81cc3a on 2026-11-09 07:07 *(proposed by the steward, cycle 12)*
   Why: The entry lists what the bundle holds, and this is the first tool that measures a listener rather than teaching one.
   Path: `Projects/Portamento and Physical Pitch Modeling.md`
   > - `threshold/` — the overshoot threshold test: it finds the smallest overshoot a listener can hear on a glide up a fifth, and where an overshoot turns from alive to sour, the page's second open question, measured one listener at a time.

- run · 2026-11-01 · cycle 12 · proposed item 1 for canon

## From cycle 13 — 2026-11-01

2. A change in damping is audible only while the pitch is moving: dropping it after the note has settled changes nothing, so every damping-over-time study has to time its change against the motion, not against the clock. *(offered by the steward, cycle 13)*
3. **Proposed for canon** · 2026-11-01 · [[Portamento and Physical Pitch Modeling]] · § Open Questions → Composition and Control, under question 1 · paid in 80fa1665 on 2026-11-09 11:38 *(proposed by the steward, cycle 13)*
   Why: The question now has sound and one measured answer, and that answer reframes the question.
   Path: `Projects/Portamento and Physical Pitch Modeling.md`
   >    - Progressed (2026-11-02, the scroll's cycle 13): `zeta-over-time/` renders seven glides whose damping changes during the glide: caught gradually, grabbed at the crest, grabbed mid-swing, let go while moving, let go after arriving. The last sounds identical to a clean glide: damping acts only on motion, so ζ(t) is a gesture of the glide, not of the note. A jump at the crest is the singer's arrive-sharp-and-settle. Nobody has listened yet.
4. **Proposed for canon** · 2026-11-01 · [[Portamento and Physical Pitch Modeling]] · § Artifacts and Interactive Exploration, end of the bundle list (after the threshold/ line) · paid in 2c81cc3a on 2026-11-09 07:07 *(proposed by the steward, cycle 13)*
   Why: The entry lists what the bundle holds.
   Path: `Projects/Portamento and Physical Pitch Modeling.md`
   > - `zeta-over-time/` — the first open question, rendered: seven glides whose damping changes while they move, with a listening page and an exercise that asks what happened to the damping.

- run · 2026-11-01 · cycle 13 · taught item 2, proposed items 3, 4 for canon

## From cycle 14 — 2026-11-19

5. An ear that hears late must be compared against what it meant to hear, not against the note: a bare ear integrates the old error through its whole delay and flies past, so any controller model of a singer needs the plan's expected pitch inside the error. *(offered by the steward, cycle 14)*
6. **Proposed for canon** · 2026-11-19 · [[Portamento and Physical Pitch Modeling]] · § Artifacts and Interactive Exploration, end of the bundle list (after the model-fitter/ line) · canon change owed *(proposed by the steward, cycle 14)*
   Why: The entry lists what the bundle holds, and this is the plan's move from the passive spring to the controller.
   Path: `Projects/Portamento and Physical Pitch Modeling.md`
   > - `controller/` — the spring given a player: a plan, a muscle that follows it, and an ear that hears 120 ms late. Nine glides beside the passive spring, and a loop to steer. Delay alone overshoots by hundreds of cents, or lands in over a second, so a 0.15-second glide has to be planned; the ear can only correct it afterward, as a scoop into the note or a sink down onto it.

- run · 2026-11-19 · cycle 14 · taught item 5, proposed item 6 for canon

## From cycle 15 — 2026-11-19

7. A damping ratio fitted to a glide made by a player is a description of the curve, not of its cause: a short aim reads as deep overdamping and an aim past the note reads as ringing, so a real glide must be fitted with the player as well as the spring before its ζ means anything. *(offered by the steward, cycle 15)*
8. **Proposed for canon** · 2026-11-19 · [[Portamento and Physical Pitch Modeling]] · § Open Questions → Analysis and Listening, question 6, after its existing 'Progressed' line · canon change owed *(proposed by the steward, cycle 15)*
   Why: The question's measurement now has a second model, and the first result changes what a fitted ζ can be taken to mean.
   Path: `Projects/Portamento and Physical Pitch Modeling.md`
   >    - Progressed (2026-11-19, the scroll's cycle 15): `model-fitter/fit_controller.py` fits the player too, a plan, a muscle and a late ear. On the controller's own glides it recovers the aim within 5 cents and the ear's delay within 12 ms, and it shows the spring misreading a player: a scoop fits as ζ ≈ 3, an aim past the note as ζ = 0.5, though nothing rings. A ζ fitted to a singer describes the curve, not its cause. No real glide has been fitted yet.

- run · 2026-11-19 · cycle 15 · taught item 7, proposed item 8 for canon
