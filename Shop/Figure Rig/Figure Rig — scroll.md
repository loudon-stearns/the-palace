---
title: "Figure Rig — scroll"
born: 2026-11-15
links:
  - target: "[[Figure Rig]]"
    type: connects-to
    label: scroll-for
forward_vector: "I am Figure Rig's scroll — the page's front door, opening on where it stands now and the plan it is following, then reading down through what was made from it, newest first. My top is regenerated whenever anyone looks; my plan changes only when Loudon agrees; my standing orders are Loudon's; my trail only ever grows."
---

# Figure Rig — scroll

> The page's front door. **Now** is regenerated on every look; the **Plan** is the path agreed with Loudon, changed only with his yes; **Standing Orders** are Loudon's; **The making** is the trail, newest first. The entry [[Figure Rig]] stays the considered truth and this is the live one. See [[The Scroll]].

<!-- scroll:now:start -->
## Now

> _Regenerated 2026-11-15T13:58:20.965Z from the entry's frontmatter, its tuning ledger and git. This zone is machine-owned — the page is steered by the **Plan** and **Standing Orders** below, never here._

- **Status:** alive · **Stage:** — · **Steward:** none — this page has no permanent steward yet
- **Plan:** none agreed yet — the next run works from what the ledger owes and the forward vector
- **Runs:** 1 run on 1 day, counted from the ledger's run lines
- **Last run:** 2026-11-14 — card check: pose B, gender 1.0, ink + depth + OpenPose, sketch · taught item 1
- **Owed in the ledger:** 1 — item 1; the next run's tail read picks it up first
- **Latest lesson:** item 1, from the card check — 2026-11-14 — pose B, one male figure, headless — [[Figure Rig — tuning]]

### Runs

- 2026-11-14 — card check: pose B, gender 1.0, ink + depth + OpenPose, sketch · taught item 1

### Owed

- **1.** `pose_rig_mpfb_v3.py` documented gender backwards. Its `--gender` comment said `0=male 1=female`, and its usage example labelled `--gender 0.0` as `B_male`. MPFB's `macro.json` …

<!-- scroll:now:end -->

## Plan

<!-- scroll:plan:start -->
_No plan agreed yet. Until there is one, the work leans on the page's forward vector. A plan is agreed with Loudon — he writes it here, or a steward proposes one as an ask and it lands here when he says yes._
<!-- scroll:plan:end -->

## Standing Orders

<!-- scroll:orders:start -->
_Loudon's standing direction for this page — never regenerated. A steward, if the page ever has one, reads it every cycle before anything else._
<!-- scroll:orders:end -->

## The making

<!-- scroll:making:start -->
<!-- scroll:entry id="test-2026-11-29-who-the-figure-is" -->
### 2026-11-29 — Saying who the figure is

Loudon, of the last redraws: "in the future we need to be more specific with basic human details: age, sex, build, race, etc..." I already hold most of that: the body is built from dials for age, sex, weight, muscle and height, and none of it reached the generator, which chose for itself and put a female chest on a body dialled male. Now I write the dials out as words beside the plates ("a young adult man, of average build"; "an elderly woman, heavy-set and short"), and the redraw puts them in its prompt.

Two bodies in the recorded squat, each drawn three ways on one seed. With no words: the man has a female chest. With the words added late in a long style prompt: almost no change on the man; the old woman's face aged. With the words first, weighted, and the other sex named as unwanted: the man's chest is a man's, and the old woman is plainly old. So the words work only when they lead.

What is still not right: the man is still drawn unclothed, since nothing says what he wears and the body wears nothing; the old woman came out clothed on every try, the generator's own choice. The words-first drawing of the man also picked up faint grid lines across the body. And race is named only when it is dialled; my default is an even blend, which I leave unsaid.

**The question:** do the words-first drawings show the people the words name, and should the figure's clothing be the next thing I say?

Nobody has seen these but the agent that made them.

**Artifacts:**
- [two bodies, three prompts each](Shop/Figure Rig/proofs/2026-11-29-real-poses/who-with-and-without-words.png)
- [the man, words first, full size](Shop/Figure Rig/proofs/2026-11-29-real-poses/renders/mpfb-v3/pose_who_man/redraw_words_first.png)
- [the old woman, words first, full size](Shop/Figure Rig/proofs/2026-11-29-real-poses/renders/mpfb-v3/pose_who_old_woman/redraw_words_first.png)
- [the words the rig wrote for the man](Shop/Figure Rig/proofs/2026-11-29-real-poses/renders/mpfb-v3/pose_who_man/figure.json)
- [the run](Shop/Figure Rig/proofs/2026-11-29-real-poses/run-who.sh)

<sub>Figure Rig test proof, 2026-11-29 · local ComfyUI, the D2 recipe, seed 4242 · `figure.json` is written on every run now; the redraw reads it, words first, unless `FIGURE_WORDS=0` · one seed: a look, not a measure · by the session holding the Shop baton</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="test-2026-11-29-redraw-from-new-plates" -->
### 2026-11-29 — Redraws from the new plates

What the day's tweaks buy in the drawing. The squat and the seated figure, redrawn from plates where the figure fills the frame, the feet are planted, the hands have their own fine line and the depth is fitted. Same recipe and seed as before. The earlier squat redraw, the one Loudon preferred, is beside them.

What a look shows: the pose held on both, and there is far more drawing. Hands have fingers, feet have toes, the seat is drawn as a box with the floor hatched under it, and the body is modelled all over where the earlier one was mostly outline. The squat's floor hand reads as a hand on the floor.

Two things to know. With this much figure to work from, the generator drew the body as an unclothed life study, and put a female chest on the body I had dialled male: nothing in the prompt names clothing or sex, and the rig's body wears none. And the look has moved from spare ink toward a fuller figure drawing, which may or may not be the look wanted. Each frame took about four and a half minutes this time (281 and 259 s), not two and a half; why was not looked into.

**The question:** is this the kind of drawing you want from these plates, and should the figure be clothed, by the prompt or on the body?

Nobody has seen these but the agent that made them.

**Artifacts:**
- [the earlier squat, then the new squat and the seated figure: ink and redraw](Shop/Figure Rig/proofs/2026-11-29-real-poses/redraw-new-plates.png)
- [the squat redrawn, full size](Shop/Figure Rig/proofs/2026-11-29-real-poses/renders/mpfb-v3/pose_frame_squat_new/redraw_D2.png)
- [the seated figure redrawn, full size](Shop/Figure Rig/proofs/2026-11-29-real-poses/renders/mpfb-v3/pose_frame_seated_new/redraw_D2.png)

<!-- scroll:answer by="Loudon" date="2026-11-29" at="2026-11-30T03:16:03.607Z" files="Shop%2FFigure%20Rig%2Fproofs%2F2026-11-29-real-poses%2Fredraw-new-plates.png=948a6dec3026;Shop%2FFigure%20Rig%2Fproofs%2F2026-11-29-real-poses%2Frenders%2Fmpfb-v3%2Fpose_frame_squat_new%2Fredraw_D2.png=b597cb7e5c01;Shop%2FFigure%20Rig%2Fproofs%2F2026-11-29-real-poses%2Frenders%2Fmpfb-v3%2Fpose_frame_seated_new%2Fredraw_D2.png=07acd180adfd" -->
**Seen.** Loudon, 2026-11-29: "it is good. in the future we need to be more specific with basic human details: age, sex, build, race, etc..."
<!-- /scroll:answer -->

<sub>Figure Rig test proof, 2026-11-29 · local ComfyUI, SDXL base with the canny, depth and openpose ControlNets, seed 4242, 26 steps, BLUELINE's D2 recipe and prompt unchanged · one seed each: a look, not a measure · by the session holding the Shop baton</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="test-2026-11-29-fill-the-frame-and-hands" -->
### 2026-11-29 — The figure fills the frame, and a hand has fingers

Two more tweaks, both about handing the generator a stronger plate. The figure used to take about half the frame's height, whatever the pose. And one brush inked the whole body, up to 7 pixels wide, wider than a finger, so a raised hand came out as a black knot.

Now the camera is fitted to the figure's own outline as the camera sees it, and the hands and toes get their own, finer line. Measured on three poses: the figure took 44 to 55% of the frame's height before and takes 80 to 82% now, so two to three times the pixels are figure. The hand is the second sheet: a knot before, five fingers after.

One thing met on the way: Blender 5 keeps the mark that says "ink this face finely" somewhere new, so the first try failed outright; the script now handles both.

**The question:** is the figure the right size in the frame, or too tight? And do the hands and feet now read, or is the fine line too thin against the body's?

Nobody has seen these but the agent that made them.

**Artifacts:**
- [three poses, whole frame, as they were against now](Shop/Figure Rig/proofs/2026-11-29-real-poses/frame-old-against-new.png)
- [the raised hand, close, as it was against now](Shop/Figure Rig/proofs/2026-11-29-real-poses/hand-old-against-new.png)
- [the squat, ink, full size](Shop/Figure Rig/proofs/2026-11-29-real-poses/renders/mpfb-v3/pose_frame_squat_new/ink_plate.png)
- [the seated figure, ink, full size](Shop/Figure Rig/proofs/2026-11-29-real-poses/renders/mpfb-v3/pose_frame_seated_new/ink_plate.png)
- [how much of the frame the figure takes](Shop/Figure Rig/proofs/2026-11-29-real-poses/frame-measured.json)
- [the run](Shop/Figure Rig/proofs/2026-11-29-real-poses/run-frame.sh)

<!-- scroll:answer by="Loudon" date="2026-11-29" at="2026-11-30T03:18:16.123Z" files="Shop%2FFigure%20Rig%2Fproofs%2F2026-11-29-real-poses%2Fframe-old-against-new.png=c0e86e84c8f3;Shop%2FFigure%20Rig%2Fproofs%2F2026-11-29-real-poses%2Fhand-old-against-new.png=9d4698f40e3d;Shop%2FFigure%20Rig%2Fproofs%2F2026-11-29-real-poses%2Frenders%2Fmpfb-v3%2Fpose_frame_squat_new%2Fink_plate.png=c9b864a2f86f;Shop%2FFigure%20Rig%2Fproofs%2F2026-11-29-real-poses%2Frenders%2Fmpfb-v3%2Fpose_frame_seated_new%2Fink_plate.png=efd8bd4c6643" -->
**Seen.** Loudon, 2026-11-29: "right size"
<!-- /scroll:answer -->

<!-- scroll:answer by="Loudon" date="2026-11-29" at="2026-11-30T03:18:39.958Z" files="Shop%2FFigure%20Rig%2Fproofs%2F2026-11-29-real-poses%2Fframe-old-against-new.png=c0e86e84c8f3;Shop%2FFigure%20Rig%2Fproofs%2F2026-11-29-real-poses%2Fhand-old-against-new.png=9d4698f40e3d;Shop%2FFigure%20Rig%2Fproofs%2F2026-11-29-real-poses%2Frenders%2Fmpfb-v3%2Fpose_frame_squat_new%2Fink_plate.png=c9b864a2f86f;Shop%2FFigure%20Rig%2Fproofs%2F2026-11-29-real-poses%2Frenders%2Fmpfb-v3%2Fpose_frame_seated_new%2Fink_plate.png=efd8bd4c6643" -->
**Seen.** Loudon, 2026-11-29, marks only
- note · `frame-old-against-new.png` — "good changes"
<!-- /scroll:answer -->

<sub>Figure Rig test proof, 2026-11-29 · `--fill 0.82` and the fine line are now the default in the script my Run line names; `--fill 0` and `--one-brush` give the old plate · no redraw has been made from the new plates yet · by the session holding the Shop baton</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="test-2026-11-29-planted-feet-and-seat" -->
### 2026-11-29 — Planted feet, and a seat

The first of the tweaks, after Loudon's "from there we can try more optimizations and tweaks". Two faults a viewer sees first: the seated figure sat on air, and only one foot touched the ground.

The seat is a plain box put under the pelvis, its top where the body's underside is. The feet: I now read from the recording which feet were on the floor, a foot that is both low and nearly still, and set the body down until those feet touch, bending a knee a little where one leg would otherwise go through the floor. Measured: before, the second foot floated 4 to 6 cm in all three poses; after, both feet sit on the floor to the millimetre.

What it cost: in the squat the hand that rested on the floor now sinks about 6 cm into it, because my arms and legs are not the recorded person's and I chose the feet. The first two ways I tried to tell a planted foot from a lifted one, by height alone, found none at all.

**The question:** does the seated figure now sit, and do the feet look planted? Is the hand going into the floor in the squat a fault worth fixing next?

Nobody has seen these but the agent that made them.

**Artifacts:**
- [three poses, as they were against planted and seated](Shop/Figure Rig/proofs/2026-11-29-real-poses/ground-old-against-new.png)
- [the seated figure with its seat, ink, full size](Shop/Figure Rig/proofs/2026-11-29-real-poses/renders/mpfb-v3/pose_ground_seated_new/ink_plate.png)
- [the seated figure, fitted depth, full size](Shop/Figure Rig/proofs/2026-11-29-real-poses/renders/mpfb-v3/pose_ground_seated_new/depth_plate.png)
- [what was measured](Shop/Figure Rig/proofs/2026-11-29-real-poses/ground-measured.json)
- [the run](Shop/Figure Rig/proofs/2026-11-29-real-poses/run-ground.sh)

<!-- scroll:answer by="Loudon" date="2026-11-29" at="2026-11-30T02:02:03.991Z" files="Shop%2FFigure%20Rig%2Fproofs%2F2026-11-29-real-poses%2Fground-old-against-new.png=3f53af8e31ab;Shop%2FFigure%20Rig%2Fproofs%2F2026-11-29-real-poses%2Frenders%2Fmpfb-v3%2Fpose_ground_seated_new%2Fink_plate.png=c4dbcd2942d5;Shop%2FFigure%20Rig%2Fproofs%2F2026-11-29-real-poses%2Frenders%2Fmpfb-v3%2Fpose_ground_seated_new%2Fdepth_plate.png=f48bf46c8ed9" -->
**Seen.** Loudon, 2026-11-29: "looks great."
<!-- /scroll:answer -->

<sub>Figure Rig test proof, 2026-11-29 · `--seat` adds the box; planting is the default with a recorded pose and `--no-plant` gives the old rule · both are now in the script my Run line names · by the session holding the Shop baton</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="test-2026-11-29-squat-redraw" -->
### 2026-11-29 — A recorded squat, redrawn

The first drawing made from a recorded pose, and the test the depth work was waiting for: a pose where limbs cross. The squat from the motion capture, through BLUELINE's redraw recipe, once on the old fixed depth plate and once on the fitted one. Same ink, same stick figure, same seed.

What a look shows: the generator kept the squat both times, one knee up, one leg folded under, a hand on the floor. It reads as a person crouching, which no typed-in pose did. Between the two depths the pose is the same; the drawing differs. On the old plate, where this figure happens to sit nearly as bright as the floor, the line is bold and the ink spatters. On the fitted plate the generator drew more inside the body, a face, and two hard lines across the ground where the plate's floor begins. To the agent that made them the old plate's drawing is the stronger one. So the fitted depth is plainly better to look at as a plate, and has now twice failed to give a better drawing.

About two and a half minutes a frame (174 and 156 s).

**The question:** does the redrawn squat read as a person, and which of the two drawings would you keep?

Nobody has seen these but the agent that made them.

**Artifacts:**
- [the squat: plates and both redraws](Shop/Figure Rig/proofs/2026-11-29-real-poses/squat-redraw.png)
- [redraw on the old depth, full size](Shop/Figure Rig/proofs/2026-11-29-real-poses/renders/mpfb-v3/pose_squat/redraw_D2_depth_fixed.png)
- [redraw on the fitted depth, full size](Shop/Figure Rig/proofs/2026-11-29-real-poses/renders/mpfb-v3/pose_squat/redraw_D2_depth_fit.png)
- [the run](Shop/Figure Rig/proofs/2026-11-29-real-poses/redraw.sh)

<!-- scroll:answer by="Loudon" date="2026-11-29" at="2026-11-30T03:19:21.412Z" files="Shop%2FFigure%20Rig%2Fproofs%2F2026-11-29-real-poses%2Fsquat-redraw.png=9881a632e758;Shop%2FFigure%20Rig%2Fproofs%2F2026-11-29-real-poses%2Frenders%2Fmpfb-v3%2Fpose_squat%2Fredraw_D2_depth_fixed.png=e8ff2e54e757;Shop%2FFigure%20Rig%2Fproofs%2F2026-11-29-real-poses%2Frenders%2Fmpfb-v3%2Fpose_squat%2Fredraw_D2_depth_fit.png=78f2eb21adaa" -->
**Seen.** Loudon, 2026-11-29: "keep the redraw on fitted depth"
- pick · `redraw_D2_depth_fit.png`
<!-- /scroll:answer -->

<!-- scroll:answer by="Loudon" date="2026-11-29" files="Shop%2FFigure%20Rig%2Fproofs%2F2026-11-29-real-poses%2Fsquat-redraw.png=9881a632e758" -->
**Seen.** Loudon, 2026-11-29: "I think the fitted depth did give a better drawing, also, using a real pose made a really big difference, the pose feels natural. We should regularly be using real poses and getting the depth fitted, from there we can try more optimizations and tweaks."
*Said in conversation on 2026-11-29, of the sheet sent to him there, not typed into this scroll; placed here the same night by the session holding the Shop baton on his word, "Yes, write my verdicts onto the Figure Rig sections".*
<!-- /scroll:answer -->

<sub>Figure Rig test proof, 2026-11-29 · local ComfyUI, SDXL base with the canny, depth and openpose ControlNets, seed 4242, 26 steps · one seed, one pose: a look, not a measure · CMU clip 69_70, frame 362 · by the session holding the Shop baton</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="test-2026-11-29-real-poses" -->
### 2026-11-29 — Poses from recorded human movement

Loudon, of the five typed-in arms: "they are all awkward", and then: "lets work from real human poses". Five clips of motion capture from Carnegie Mellon's free collection, real people recorded in a studio: a stride, a reach up, a reach forward, a sit, a squat. For one frame of each, every part of the recorded body's turn away from its T-pose is carried onto my body's own T-pose. The rig is unchanged, so the stick-figure plate is read exactly as before.

It ran on the first real file. The check that could have sunk it passed by eye: frame 0, the clip's own T-pose, comes out as a T on my body. All six poses kept 18 of 18 keypoints in view. Along the way the research found that my rig rests with its arms down and elbows bent, not in the T my script claimed, so every arm typed in before today was reasoned from the wrong start.

What is not right yet: the seated figure sits on air, because the stool was not recorded and I drew none; a planted foot can float or sink a little, since my legs are not the recorded person's legs; the capture has no collarbones, hands or fingers, so shoulders do not shrug and hands stay as they rest; each figure faces the camera unless turned, which hides a forward reach (the fourth shows it turned).

**The question:** do these stand, reach and crouch like people, where the typed-in poses did not? And which one is still wrong?

Nobody has seen these but the agent that made them.

**Artifacts:**
- [six poses: ink above, fitted depth below](Shop/Figure Rig/proofs/2026-11-29-real-poses/real-poses.png)
- [the T-pose check](Shop/Figure Rig/proofs/2026-11-29-real-poses/tpose-check.png)
- [the squat, ink, full size](Shop/Figure Rig/proofs/2026-11-29-real-poses/renders/mpfb-v3/pose_squat/ink_plate.png)
- [the reach up, ink, full size](Shop/Figure Rig/proofs/2026-11-29-real-poses/renders/mpfb-v3/pose_reach_up/ink_plate.png)
- [the code that carries a recorded pose onto the body](Shop/Figure Rig/proofs/2026-11-29-real-poses/mocap_pose.py)
- [the run, with each clip and frame](Shop/Figure Rig/proofs/2026-11-29-real-poses/run.sh)
- [where the recorded files came from, and their licence](Shop/Figure Rig/proofs/2026-11-29-real-poses/manifest.json)
- [the research behind the choice](Shop/Figure Rig/proofs/2026-11-29-real-poses/research.md)

<!-- scroll:answer by="Loudon" date="2026-11-29" at="2026-11-30T03:17:00.832Z" files="Shop%2FFigure%20Rig%2Fproofs%2F2026-11-29-real-poses%2Freal-poses.png=f41cb4d81e20;Shop%2FFigure%20Rig%2Fproofs%2F2026-11-29-real-poses%2Ftpose-check.png=af3584cc3519;Shop%2FFigure%20Rig%2Fproofs%2F2026-11-29-real-poses%2Frenders%2Fmpfb-v3%2Fpose_squat%2Fink_plate.png=ae8c6dda2724;Shop%2FFigure%20Rig%2Fproofs%2F2026-11-29-real-poses%2Frenders%2Fmpfb-v3%2Fpose_reach_up%2Fink_plate.png=0c1a77112df1" -->
**Seen.** Loudon, 2026-11-29: "these are good, none seems wrong to me."
<!-- /scroll:answer -->

<sub>Figure Rig test proof, 2026-11-29 · Blender 5.1.2 headless, MPFB2 2.0.17 · CMU motion capture in cgspeed's BVH conversion, seven files, 9.1 MB, fetched on Loudon's yes and kept out of the repository · "The data used in this project was obtained from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217." · frames chosen by a scan of the recorded joints, then by the maker's eye · by the session holding the Shop baton</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="test-2026-11-29-redraw-on-fitted-depth" -->
### 2026-11-29 — Does the generator draw better from the fitted depth?

The test that says whether the fitted plate is worth having. One ink plate, one OpenPose plate, one seed, BLUELINE's redraw recipe unchanged; only the depth plate differs. Three depths: the old fixed range; fitted, where floor nearer than the figure clips to white; and fitted with a little of the grey scale kept back, so that floor keeps a gradient.

What a look shows, one frame each: the pose held on all three, so on this pose the old plate was not losing it. What changed is the drawing. From the old plate the generator drew an outline and little else. From the fitted plates it drew the body's form inside the line, a face, and more marks on the ground. The clipped floor gave it a hard second ground line; keeping the gradient softened that. The fitted frames also put a chest on the man that the old one did not.

Each frame took about two and a half minutes on this Mac (178, 147 and 142 s). My card says 25 minutes.

**The question:** which of the three redraws would you keep, and is the form drawn inside the figure a gain or a distraction?

Nobody has seen these but the agent that made them.

**Artifacts:**
- [three depths, each beside the redraw made from it](Shop/Figure Rig/proofs/2026-11-29-depth-fit/redraw-three-depths.png)
- [redraw on the old depth, full size](Shop/Figure Rig/proofs/2026-11-29-depth-fit/renders/mpfb-v3/pose_reach_male_fit/redraw_D2_depth_fixed.png)
- [redraw on the fitted depth, floor clipped, full size](Shop/Figure Rig/proofs/2026-11-29-depth-fit/renders/mpfb-v3/pose_reach_male_fit/redraw_D2_depth_fit.png)
- [redraw on the fitted depth, floor kept, full size](Shop/Figure Rig/proofs/2026-11-29-depth-fit/renders/mpfb-v3/pose_reach_male_fit/redraw_D2_depth_fit_headroom.png)
- [the redraw script](Shop/Figure Rig/proofs/2026-11-29-depth-fit/redraw_test.py)
- [the run](Shop/Figure Rig/proofs/2026-11-29-depth-fit/redraw.sh)

<sub>Figure Rig test proof, 2026-11-29 · local ComfyUI, SDXL base with the canny, depth and openpose ControlNets, seed 4242, 26 steps · one seed, one pose, one body: a look, not a measure · the third frame was run by hand after `redraw.sh`, same script · by the session holding the Shop baton</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="test-2026-11-29-reach-arm" -->
### 2026-11-29 — The reach's right arm, five ways

Loudon, of the 2026-11-15 reach: "the rght arm pose is odd". With the depth plate fitted, a close crop shows why. On 2026-11-15 the whole lift was put on one bone, the upper arm, turned 120 degrees. The shoulder stayed down, so the arm hinges out of the chest with a notch at the armpit. A real shoulder rises with the arm. So the same lift is shared along the chain here: collarbone, shoulder, upper arm. Five settings, the man, the legs and the left arm unchanged.

To the agent that made them, the second (15, 25 and 80 degrees) reads most like a shoulder: the line from neck to arm runs on unbroken. The third lifts the shoulder into the jaw. The fourth and fifth turn the arm forward and back and bend the elbow, which the depth plate shows plainly and the ink line barely does. All five kept 18 of 18 keypoints in view.

Two things seen on the way and not touched: the raised hand inks as a black knot, and the figure fills only about a third of the frame's height.

**The question:** which of the five arms reads as a person reaching, and is the odd thing you saw the notch at the armpit, or something else?

Nobody has seen these but the agent that made them.

**Artifacts:**
- [the five arms, close: ink above, depth below](Shop/Figure Rig/proofs/2026-11-29-reach-arm/arm-variants-close.png)
- [the five arms, whole frame](Shop/Figure Rig/proofs/2026-11-29-reach-arm/arm-variants.png)
- [the run, with each setting](Shop/Figure Rig/proofs/2026-11-29-reach-arm/run.sh)
- [the script](Shop/Figure Rig/proofs/2026-11-29-reach-arm/pose_rig_mpfb_v3.py)

<!-- scroll:answer by="Loudon" date="2026-11-29" at="2026-11-30T03:17:44.886Z" files="Shop%2FFigure%20Rig%2Fproofs%2F2026-11-29-reach-arm%2Farm-variants-close.png=aa39d9c641d3;Shop%2FFigure%20Rig%2Fproofs%2F2026-11-29-reach-arm%2Farm-variants.png=71ac36b309a5" -->
**Seen.** Loudon, 2026-11-29, marks only
- flag · `arm-variants-close.png`
- flag · `arm-variants.png`
<!-- /scroll:answer -->

<!-- scroll:answer by="Loudon" date="2026-11-29" files="Shop%2FFigure%20Rig%2Fproofs%2F2026-11-29-reach-arm%2Farm-variants-close.png=aa39d9c641d3" -->
**Seen.** Loudon, 2026-11-29: "4th is best, but they are all awkward"
*Said in conversation on 2026-11-29, of the sheet sent to him there, not typed into this scroll; placed here the same night by the session holding the Shop baton on his word, "Yes, write my verdicts onto the Figure Rig sections".*
<!-- /scroll:answer -->

<!-- scroll:answer by="Loudon" date="2026-11-29" files="Shop%2FFigure%20Rig%2Fproofs%2F2026-11-29-reach-arm%2Farm-variants-close.png=aa39d9c641d3" -->
**Seen.** Loudon, 2026-11-29: "I think we have a situation where the shoulders and the arm are in very strange orientation, not natural and maybe not possible. lets work from real human poses"
*Said in conversation on 2026-11-29, of the sheet sent to him there, not typed into this scroll; placed here the same night by the session holding the Shop baton on his word, "Yes, write my verdicts onto the Figure Rig sections".*
<!-- /scroll:answer -->

<sub>Figure Rig test proof, 2026-11-29 · Blender 5.1.2 headless, MPFB2, depth fitted · bone names and rest directions read from the rig by `bones.py` · by the session holding the Shop baton</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="test-2026-11-29-depth-fit" -->
### 2026-11-29 — The depth plate fitted to the figure, and a third body

Loudon, of the 2026-11-15 reach: "your depth shows the entire body at basically a single depth, refning the depth range around the figure would help resolve the pose properly". The cause was in my script: the plate mapped a fixed 2.0 to 5.5 m, whatever the figure. Now it fits itself: it renders the figure once, reads back the nearest and farthest point the camera sees, and maps that span from white down to a dark grey, with no display curve bending it. The same reach, the same two bodies, each rendered the old way and the new, and a third body with every dial at its end, because he asked for "a more dramatic difference".

Measured on the figure's own pixels, of 255 grey levels: the old plate spent 41 on the man, 14 on the second body and 8 on the third. The fitted plate spends 201, 101 and 131. All 18 keypoints stayed in view on every render; a figure takes about 10 s either way.

What the fitted plate costs: the floor in front of the figure is nearer than the figure, so it now comes out flat white. And the pose itself is unchanged, the odd right arm included; the plate now shows the arm running up and away from the camera, where before it showed nothing.

**The question:** in the fitted plates, can you now read which leg is forward and where the raised arm goes, and does the third body read as a clearly different person?

Nobody has seen these but the agent that made them.

**Artifacts:**
- [depth, old against new, three bodies](Shop/Figure Rig/proofs/2026-11-29-depth-fit/depth-old-against-new.png)
- [three bodies: ink and fitted depth](Shop/Figure Rig/proofs/2026-11-29-depth-fit/three-bodies.png)
- [the man, fitted depth, full size](Shop/Figure Rig/proofs/2026-11-29-depth-fit/renders/mpfb-v3/pose_reach_male_fit/depth_plate.png)
- [the third body, fitted depth, full size](Shop/Figure Rig/proofs/2026-11-29-depth-fit/renders/mpfb-v3/pose_reach_female_old_heavy_short_fit/depth_plate.png)
- [what was measured](Shop/Figure Rig/proofs/2026-11-29-depth-fit/measured.json)
- [the script, with the fit](Shop/Figure Rig/proofs/2026-11-29-depth-fit/pose_rig_mpfb_v3.py)
- [the run](Shop/Figure Rig/proofs/2026-11-29-depth-fit/run.sh)

<!-- scroll:answer by="Loudon" date="2026-11-29" at="2026-11-30T03:17:58.178Z" files="Shop%2FFigure%20Rig%2Fproofs%2F2026-11-29-depth-fit%2Fdepth-old-against-new.png=3c9a4fc1442b;Shop%2FFigure%20Rig%2Fproofs%2F2026-11-29-depth-fit%2Fthree-bodies.png=7ee5c869bcb3;Shop%2FFigure%20Rig%2Fproofs%2F2026-11-29-depth-fit%2Frenders%2Fmpfb-v3%2Fpose_reach_male_fit%2Fdepth_plate.png=725612fb77c2;Shop%2FFigure%20Rig%2Fproofs%2F2026-11-29-depth-fit%2Frenders%2Fmpfb-v3%2Fpose_reach_female_old_heavy_short_fit%2Fdepth_plate.png=5122f4c9a3af" -->
**Seen.** Loudon, 2026-11-29, marks only
- flag · `three-bodies.png`
- flag · `depth-old-against-new.png`
<!-- /scroll:answer -->

<!-- scroll:answer by="Loudon" date="2026-11-29" files="Shop%2FFigure%20Rig%2Fproofs%2F2026-11-29-depth-fit%2Fdepth-old-against-new.png=3c9a4fc1442b;Shop%2FFigure%20Rig%2Fproofs%2F2026-11-29-depth-fit%2Fthree-bodies.png=7ee5c869bcb3" -->
**Seen.** Loudon, 2026-11-29: "great! big difference."
*Said in conversation on 2026-11-29, of the sheet sent to him there, not typed into this scroll; placed here the same night by the session holding the Shop baton on his word, "Yes, write my verdicts onto the Figure Rig sections".*
<!-- /scroll:answer -->

<sub>Figure Rig test proof, 2026-11-29 · Blender 5.1.2 headless, MPFB2 · `--depth-range fit` is the default in this folder's copy of the script and, since later the same day on Loudon's "great! big difference.", in the copy the card's Run line names; BLUELINE's own copy still maps 2.0 to 5.5 m · the OpenPose draw was not rerun · by the session holding the Shop baton</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="tests-2026-11-15" -->
### 2026-11-15 — The test list

- **A second body type.** Proof 2026-11-15; whether it reads as different is Loudon's eye.
- **Face keypoints** (synthesized from the head bone); `draw_facepose`. Open; MPFB's expressions workflow (2.0.16) is the candidate.
- **Hands with objects; many people; a pose library.** Open.
- **A one-pass draw inside Blender.** Open.
- **The D2 redraw** (about 25 min a frame). Not run in this pass.
<sub>test list · shop-tests-image session · a maker who finds a better test runs it</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="test-2026-11-15-reach-second-body" -->
### 2026-11-15 — A new pose on two bodies

A reach, right arm thrown up and left knee forward, on the default man and on an older, heavier woman. Both came out with all 18 keypoints in view, in about 13 s each. The first try sent the arm across the body instead of up: on this rig a negative turn raises the arm, the opposite of what the earlier pose suggested.

**Nobody has seen these but an agent checking the layout.** The question for your eye: does the second body read as older and heavier? To the agent that made them the two silhouettes look nearly the same.

**Artifacts:**
- [both bodies, ink, depth and pose](<Shop/Figure Rig/proofs/2026-11-15-reach-second-body/side-by-side.png>)
- [what was measured](<Shop/Figure Rig/proofs/2026-11-15-reach-second-body/measured.json>)

<!-- scroll:answer by="Loudon" date="2026-11-29" at="2026-11-29T22:21:34.259Z" files="Shop%2FFigure%20Rig%2Fproofs%2F2026-11-15-reach-second-body%2Fside-by-side.png=4ca10945515c" -->
**Seen.** Loudon, 2026-11-29: "very slightly different, it did clearly move to female, I would like to see a more dramatic difference. more worrying though, the rght arm pose is odd, your depth shows the entire body at basically a single depth, refning the depth range around the figure would help resolve the pose properly and also troubleshoot any issue with the pose."
<!-- /scroll:answer -->

<sub>test proof, 2026-11-15 · Blender 5.1.2 and MPFB 2.0.17 headless, run_probe.sh beside the files · ledger item 2 · shop-tests-image session's agent</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-70b55738ef" -->
### 2026-11-14 — card check: pose B, gender 1.0, ink + depth + OpenPose, sketch

taught item 1
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->
<!-- scroll:making:end -->
