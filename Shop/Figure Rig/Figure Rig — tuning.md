---
title: "Figure Rig — tuning"
born: 2026-11-14
links:
  - target: "[[Figure Rig]]"
    type: connects-to
    label: tuning-for
forward_vector: "I am the Figure Rig page's record of what posing figures has taught it: a line for every job, and a numbered item when a job taught something, naming what changed because of it. The page keeps today's gotchas; I keep where each came from."
ledger: tuning
standards:
  for: "what posing MPFB2 figures and drawing their plates taught the Figure Rig page"
  run: "one job: one or more figures posed and plated, a redraw, or a probe of the rig"
  line: "- run · <date> · <poses and bodies>, <sketch | study | piece | probe> · nothing new | taught item N"
  read: "the last 40 lines with run lines set aside, plus every line not yet paid, before a Piece or a change to the rig"
  writes: "by hand, in the job's commit"
  merge: union
  kept: git
  trim: never
---

# Figure Rig — tuning

What each job taught the Figure Rig page. Opened on 2026-11-14 with the first run recorded here. The page's Gotchas came from BLUELINE's rig work of 2026-06-30 and 2026-07-01, before this ledger existed; their history is in that folder's commits, and no run lines are written back for it.

## From the card check — 2026-11-14 — pose B, one male figure, headless

1. **`pose_rig_mpfb_v3.py` documented gender backwards.** Its `--gender` comment said `0=male 1=female`, and its usage example labelled `--gender 0.0` as `B_male`. MPFB's `macro.json` says the low end is female and the high end male, and a `--gender 1.0` render came out male, as the page's gotcha says. Changed: the comment and the two usage lines in the script were corrected. The page's gender gotcha was already right; whether it should name the script's old mistake waits for the review. Reviewed 2026-11-29 · no change: the gender gotcha was already right and both copies of the script carry the fix, so the old mistake stays here: written by the card-check session, outside a ledger review.
- run · 2026-11-14 · card check: pose B, gender 1.0, ink + depth + OpenPose, sketch · taught item 1

## From the reach-pose test — 2026-11-15 — a new pose on two bodies

2. **On `upperarm01.R` a negative Z raises the arm; age and weight near their ends move the body little.** *Reviewed 2026-11-29 · arm-sign gotcha added; Speed gains the 2026-11-15 times; the body-type note says age and weight moved little: written by the shop-tests-image session outside a ledger review.* `proofs/2026-11-15-reach-second-body/`: a "reach" pose (right arm thrown up, left knee forward) on the default male and on a female at age 0.875 and weight 0.85, each 10 to 11 s of plates and 2.5 s of OpenPose, 18 of 18 keypoints in view. Following POSE_A's pattern, Z +120 swung the arm forward and across the body; a three-way sign probe showed Z −120 raises it (`arm_sign_probe/`). Whether POSE_A's own arms rise was not checked. The two silhouettes look nearly the same to the agent that made them. The D2 redraw (about 25 min) was not run. Zoom out: MPFB 2.0.18 (2026-10-10, asymmetry targets) is out, 2.0.17 is installed; 2.0.16 (2026-06-13) added an expressions workflow that could feed the unbuilt face keypoints (https://static.makehumancommunity.org/mpfb/releases/release_2016.html). Not tried. Changed: nothing on the page.
- run · 2026-11-15 · reach pose on two bodies, probe · taught item 2
- seen by Loudon · 2026-11-29 · `Shop/Figure Rig/proofs/2026-11-15-reach-second-body/` · "very slightly different, it did clearly move to female, I would like to see a more dramatic difference. more worrying though, the rght arm pose is odd, your depth shows the entire body at basically a single depth, refning the depth range around the figure would help resolve the pose properly and also troubleshoot any issue with the pose." · reviewed 2026-11-29 · Not yet shown to hold gains a clearly different body, the odd right arm and a depth that resolves the pose; depth-range gotcha added; Checked by notes the script passed what Loudon faulted
- read · 2026-11-29 · a reach on two bodies · the second body differs only very slightly; it clearly moved to female, and he wants a far more dramatic difference, so the body controls were used too timidly. More worrying to him: the right arm's pose is odd, and the depth image shows the whole body at nearly one depth. Narrowing the depth range to the figure would resolve the pose and help find what is wrong with it. That is a fault in how the rig writes depth, to fix before the next pose test · by the session holding the Shop baton · reviewed 2026-11-29 · no change: the seen line moved the card; "to fix before the next pose test" is the reader's inference, left here
- taken up · 2026-11-29 · `Shop/Figure Rig/proofs/2026-11-15-reach-second-body/` · 2fb17ab7 · ledger: the second body differs too little; the right arm is odd and the depth range must narrow to the figure, a fault to fix before the next pose · by the session holding the Shop baton

## From the depth fit — 2026-11-29 — the reach on three bodies, old range against fitted

3. **A fixed depth range leaves the figure a sliver of the grey scale; fitting to what the camera sees gives it most of it.** *Owed a review: written by the session holding the Shop baton, outside a ledger review.* `proofs/2026-11-29-depth-fit/`. `depth_mat()` mapped 2.0 to 5.5 m. The camera frames each body at its own distance (3.8 m for the man, 2.8 m for a short one), and a figure is under a metre deep, so it got a quarter of the range at best, and a different grey per body. Measured on eroded figure pixels, 2nd to 98th percentile of 255: fixed 41, 14 and 8 levels; fitted 201, 101 and 131. Three things it took, in order. Fitting to every vertex was not enough (the median stayed near 215): the far vertices are on the hidden back, so the fit is to the visible surface, read back from a first render. The 'Standard' view transform bends a linear value (0.5 comes out 0.73) and crowds depth toward white, so the fitted plate renders 'Raw'. And a measure taken without eroding the rim reads antialiasing as depth: my first numbers said the old plate spread 142 levels. The cost: ground nearer than the figure clips to white. Not done: the fit is in this proof's copy of the script only; the D2 redraw has not been run on a fitted plate, so whether the generator holds a pose better with it is a guess. The arm's pose was not changed.
- run · 2026-11-29 · reach on three bodies, depth fixed against fitted, probe · taught item 3
- note · 2026-11-29 · a third body at the ends of the dials (female, age 1.0, weight 1.0, muscle 0.15, height 0.25) is in the same proof, for Loudon's "I would like to see a more dramatic difference" · unseen · owed a review
- from Loudon · 2026-11-29 · on the depth fit (`Shop/Figure Rig/proofs/2026-11-29-depth-fit/`), seen as the two sheets sent to him in conversation, not answered on the scroll: "great! big difference." · he did not speak to the legs, the arm, the white floor or the third body, so the scroll's question stays open on those · owed a review
- note · 2026-11-29 · on Loudon's "great! big difference." the fitted range went into the copy of the script the card's Run line names (`proofs/2026-11-14-card-check/pose_rig_mpfb_v3.py`), where `--depth-range fit` is now the default and `--depth-range fixed` gives the old plate; a run also writes `depth_figure_only.png` and `depth_span.json`. BLUELINE's own copy (`Projects/BLUELINE/proofs/blender-handdrawn/followups/rig-openpose/`) is unchanged: `render_plates_all.py` and two other project scripts lean on it, and changing a project's plates is not this session's call. The three copies are no longer identical · by the session holding the Shop baton · owed a review

## From the reach's arm — 2026-11-29 — one lift, five ways

4. **A raised arm wants its lift shared along the chain, not put on one bone.** *Owed a review: written by the session holding the Shop baton, outside a ledger review.* `proofs/2026-11-29-reach-arm/`. The default rig's right arm runs `clavicle.R` → `shoulder01.R` → `upperarm01.R` → `upperarm02.R` → `lowerarm01.R`, at rest about 45 degrees below level. The 2026-11-15 reach turned `upperarm01.R` alone by Z −120: the shoulder stays down and the mesh creases into a notch at the armpit. Sharing the same lift as `clavicle.R` −15, `shoulder01.R` −25, `upperarm01.R` −80 keeps the neck-to-arm line unbroken, by the maker's eye only; −25, −35, −60 lifts the shoulder into the jaw. An X turn on `upperarm01.R` swings the raised arm toward the camera (+30) or away (−30); the ink line barely shows which, the fitted depth plate does. Seen by nobody else. Also seen, not touched: the raised hand inks as a black knot (Freestyle lines crowd on the fingers), and `frame_camera` leaves the figure about a third of the frame's height.
- run · 2026-11-29 · the reach's right arm, five settings on the man, probe · taught item 4
- from Loudon · 2026-11-29 · on the reach's arm five ways (`Shop/Figure Rig/proofs/2026-11-29-reach-arm/`), seen as the close sheet sent to him in conversation: "4th is best, but they are all awkward" · the fourth is the lift shared along the chain, `upperarm01.R` turned X +30 toward the camera, elbow bent 25. "All awkward" is a verdict on poses typed in as angles, not on one arm: no setting of this arm passed · owed a review

## From the redraw on three depths — 2026-11-29 — one frame each, one seed

5. **The fitted depth changes what the generator draws inside the figure; it did not change whether the pose held.** *Owed a review: written by the session holding the Shop baton, outside a ledger review.* `proofs/2026-11-29-depth-fit/redraw-three-depths.png`. BLUELINE's D2 recipe, seed 4242, the same ink and OpenPose plates, three depth plates. All three held the reach, so on this pose the fixed plate was not losing it; canny and openpose carry the pose. From the fixed plate: an outline and little inside it. From the fitted plates: form inside the line, a face, more ground marks, and a chest on the male body. Fitted with the floor clipping to white drew a hard second ground line along the clip; `--depth-headroom 0.15` (the figure's nearest point at 0.85, nearer ground climbing to white) softened it, and is now the default in the copy the Run line names. One seed, one pose, one body, judged by the maker's eye: a look, not a finding. Not tried: a pose where limbs cross, which is where depth should earn its keep.
6. **The local redraw takes about two and a half minutes, not 25.** *Owed a review.* 178, 147 and 142 s a frame on this Mac, server already up, 2026-11-29; the card's "about 25 min a frame on MPS (2026-06-30, not rerun)" is stale. Why it is ten times faster was not looked into.
- run · 2026-11-29 · D2 redraw on fixed, fitted and fitted-with-headroom depth, the reach on the man, probe · taught items 5–6
- note · 2026-11-29 · zoom-out, from Loudon's "they are all awkward": poses typed in as angles are the limit, not any one arm. MPFB2 2.0.17 ships rigs named `cmu_mb` and `mixamo_unity` and an operator that loads a MakeHuman BVH, so a pose taken from recorded human movement can go straight onto its body; only a T-pose ships in its `data/poses/`. Nothing fetched, nothing tried: fetching a motion library needs Loudon's yes · by the session holding the Shop baton · owed a review
