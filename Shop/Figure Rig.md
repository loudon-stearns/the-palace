---
title: Figure Rig
type: specialist
status: alive
medium: image
tool: blender
tool_version: "Blender 5.1.2 · MakeHuman/MPFB2 v2.0.17 (native human + game_engine→Rigify IK rig, weighted) · comfyui_controlnet_aux draw_bodypose (verified Mac/MPS 2026-06-30)"
born: 2026-06
last_tested: 2026-06-30
license: GPL-3.0
forward_vector: "Hand me a pose and a body type, and I hand back a figure ready for the gen-AI ink — three plates off one camera that all line up: a Freestyle ink line, a depth map, and a canonical OpenPose drawn by the real ControlNet library so the model actually reads it. I stopped force-fitting. I grow the body and its weighted skeleton together with MPFB2's own tools, so the legs stay two clean limbs through a hard stride — no more skirt — and male, female, young, or old is one flag, not a new rig. You can also pose me by hand now: I carry a full Rigify IK rig in a studio file, grab a foot and move it. My keepers — the OpenPose draw and the D2 redraw — rode the whole rebuild untouched. Next I'm after finger and denser-face keypoints (the rig finally has the bones), a pose library so a frame gets dialed not typed, and a cheaper redraw than 25 minutes on my own Mac."
links:
  - { target: "[[The Shop]]", type: member-of, label: roster-member }
  - { target: "[[Shop/Blender]]", type: connects-to, label: built-on }
  - { target: "[[Shop/ComfyUI]]", type: enables, label: feeds-the-redraw }
  - { target: "[[Hand-Drawn 3D Look]]", type: couples-with, label: figure-staging }
  - { target: "[[Blocked, Not Prompted]]", type: exemplifies, label: author-the-geometry }
  - { target: "[[BLUELINE]]", type: connects-to, label: commissioned-by }
  - { target: "[[Maker]]", type: connects-to, label: directed-by }
  - { target: "[[ControlNet as Topology]]", type: exemplifies, label: "armature-in-the-flesh" }
  - { target: "[[GenAI Camera]]", type: connects-to, label: "org-bone-projection" }
  - { target: "[[Frame Designer]]", type: connects-to, label: "figure-staging-method" }
tags: [specialist, shop, rig, openpose, controlnet, figure, blender, mpfb2, rigify]
---

# Figure Rig

![[Figure Rig — hero.png]]

## Charter
I turn a **pose** and a **body type** into a figure ready for the hand-drawn-3D seam. MPFB2's own human + MPFB2's own weighted rig → **three aligned ControlNet plates from one camera**: ink, depth, and a *canonical* OpenPose. The OpenPose is the whole point — I do **not** render 3D spheres; I project the rig's own joints to 2D and draw them with the **actual `draw_bodypose` from `comfyui_controlnet_aux`**, so the skeleton is pixel-identical to the preprocessor and the controlnet-openpose model reads it cleanly. I am the figure-staging method [[Frame Designer]] dispatches, the bring-together of [[Blocked, Not Prompted|authored geometry]] and a ControlNet-ready pose.

*The card: what a maker reads before choosing me, and what `node Shop/shop.mjs menu` prints. Tried 2026-11-14: Run, Speed and Checked by, by posing one MPFB2 figure headless on this Mac and drawing its OpenPose; the D2 redraw, the hands path and the studio were not rerun, and the other lines are read from the page. Reviewed 2026-11-29 against the tuning ledger: the 2026-11-14 gender fix, the 2026-11-15 reach pose on two bodies, and what Loudon saw of it on 2026-11-29. Reviewed again that evening, after a day's work on his answers: the depth plate fitted to the figure, poses taken from recorded human movement, and three redraws, each seen by him.*

**Best used for, so far:** A posed human figure for a generator to ink: a pose taken from recorded human movement and a body type in, three plates from one camera out (Freestyle ink, a depth plate fitted to the figure, canonical OpenPose). A recorded squat held through the D2 redraw with its limbs crossing, and Loudon said of it: "using a real pose made a really big difference, the pose feels natural", and "the fitted depth did give a better drawing" (2026-11-29, once each). Before that: the MPFB2 rebuild and its D2 redraw that held a hard stride (2026-06-30), and an 8-gesture hands matrix the same day.
**Not yet shown to hold:** A pose typed in as angles: of five tries at one arm Loudon said "they are all awkward" (2026-11-29), and I rest with arms down and elbows bent, not in a T, which nobody typing angles had in mind. With a recorded pose: a seat under a seated figure, feet that stay planted, shoulders that shrug, hands and fingers (the recordings carry none of these). A second body that reads as clearly different: Loudon saw female at age 0.875 and weight 0.85 as "very slightly different" (2026-11-29), and a body with every dial at its end is made and unjudged. Other seeds and strengths for the fitted depth in the redraw. Face keypoints are synthesized from the head bone, and `draw_facepose` is not built. Hands with objects (A/B pending), many people, a pose library, and a one-pass draw inside Blender are not built or not proven.
**Not my purpose:** Facial expression and fine face detail, not yet. I don't ink the figure myself: ComfyUI's D2 redraw does, from my plates.
**Run:** From the palace root (main checkout), a recorded pose: `/opt/homebrew/bin/blender -b -P "Shop/Figure Rig/proofs/2026-11-14-card-check/pose_rig_mpfb_v3.py" -- --pose-from-bvh _tools/mocap/cmu/69_70.bvh --frame 362 --gender 1.0 --label squat` (the clips are fetched once, by `proofs/2026-11-29-real-poses/manifest.json`; `blender -b -P ".../mocap_pose.py" -- --scan FILE` lists candidate frames; `--yaw` turns the figure; a typed pose is still `--pose B` or `--pose-json`), then `_tools/ComfyUI/venv/bin/python Projects/BLUELINE/proofs/blender-handdrawn/followups/rig-openpose/draw_openpose.py "Shop/Figure Rig/proofs/2026-11-14-card-check/renders/mpfb-v3/pose_squat"`. Plates land in `renders/mpfb-v3/` beside whichever copy of the script runs, so copy it to the job's own folder first.
**Speed:** One figure, ink and depth plates plus keypoints: 11.9 s headless; the OpenPose draw after it: 3.4 s (2026-11-14, Blender 5.1.2 and MPFB2 2.0.17); 10.2 to 10.8 s and 2.5 s on two bodies on 2026-11-15. A figure from a recorded pose: about 12 s (2026-11-29). The local D2 redraw: 142 to 178 s a frame with the server up (2026-11-29, five frames); it was recorded as about 25 min on 2026-06-30, and why it is now ten times faster was not looked into.
**Checked by:** A script checks the three plates share one size and camera and that all 18 keypoints are in view ("18 visible /18"). A recorded clip's frame 0 is a T-pose, so rendering it checks that the recorded skeleton and mine agree (a clean T by eye, 2026-11-29); `depth_span.json` and `depth_figure_only.png` let a script measure how much of the grey scale the figure gets. Only an eye judges whether the inked figure reads and the pose holds: the 2026-11-15 reach passed the script, and Loudon still saw an odd arm and a flat depth.
**Wears:** No design system is wired in; the D2 redraw inks in BLUELINE's locked pen-flow style.
**Hands on:** I hand ComfyUI ink, depth and OpenPose plates plus `keypoints.json`, all from one camera, for the D2 redraw (canny 0.30, depth 0.60, openpose 0.70). Lettering can anchor a word to my keypoints. I take a pose (a frame of a recorded clip, a named pose, JSON, or the Rigify rig posed by hand) and a body type.

## The real-human figure, with an IK rig
The body and its skeleton are generated together by MPFB2's own pipeline:
- **Skeleton = skin.** `add_builtin_rig(…, import_weights=True)` gives a rig built *for* this mesh, with MPFB's own imported weights — a real ARMATURE bind, not the old proximity-weight hack.
- **The legs stay two clean limbs.** A hard stride holds a positive leg gap; the silhouette reads as legs, not a skirt. No seam-split surgery needed. *(Proven end-to-end through the D2 redraw — the inked figure strides; it is not robed.)*
- **Body type is a dial.** A macro dict — `{gender, age, muscle, weight, height}` — gives male / female / young / old from one pipeline, same OpenPose remap. Exposed as CLI flags. *(Seen once, 2026-11-29, on the 2026-11-15 reach: the move to female read clearly, but age 0.875 and weight 0.85 changed the body only very slightly.)*
- **IK, by hand.** A full **Rigify** control rig (`foot_ik` / `hand_ik` / `torso` / `hips` / `chest` / `head`) ships in a **studio .blend** — grab a foot and move it. The OpenPose reads off the rig's own `ORG-` bones, so a hand-pose round-trips to conditioning plates with no extra work.

Visual proof of the whole rebuild: `figure_rig_proofs.html` (pipeline · model · three plates · registration · D2 redraw · male/female · before/after).

## Job Contract
- **in:** a pose **and** a body type. Programmatic: `--pose A/B/C` or `--pose-json '{"upperleg01.L":[-35,0,8], …}'` (default-rig bone → XYZ-Euler degrees) + `--gender --age --muscle --weight --height`. By hand: open the studio .blend and pose the Rigify IK rig.
- **out:** `ink_plate.png` (Freestyle ink), `depth_plate.png` (near = white), `openpose.png` (canonical 18-keypoint OpenPose), `keypoints.json` — all registered to one shared camera.
- **downstream recipe (the payoff):** the **D2 redraw** — img2img over the ink plate, anchored **canny 0.30 + depth 0.60 + openpose 0.70** at denoise 0.92 → a posed figure inked in the locked style, **pose held** (proven on the MPFB2 body 2026-06-30). A leave-one-out guide ablation found shaded→canny load-bearing and the three guides partly redundant.

## How it works — two ways in, one seam out
1. **Programmatic** (`pose_rig_mpfb_v3.py`): MPFB2 `create_human(macro)` → `add_builtin_rig("default", import_weights=True)` → pose from a frame of recorded movement (`mocap_pose.py`: each body segment's turn away from the recording's T-pose, carried onto my own T-pose) or by JSON → render ink + depth → project the 18 keypoints from the default rig's bones, facing read from the head bone's world matrix.
2. **Hand-posed studio** (`figure_rig_pose_studio.py` → `figure_rig_studio.blend`): MPFB2 human → `game_engine` rig → `convert_to_rigify` → a Rigify IK/FK control rig. Pose in the Blender GUI, then run the embedded **`render_plates`** text block (Text editor ▸ Run Script) → ink + depth + `keypoints.json` from the *current* pose into `//pose_out/`. The saved .blend needs neither MPFB nor Rigify to open — only to build.
3. `draw_openpose.py` (ComfyUI venv python): draw those keypoints with the real `draw_bodypose`. Then `redraw_test.py` for the D2 redraw.

## Gotchas (hard-won)
- **Do not pass `--factory-startup`** (or `read_factory_settings`) — it disables the MPFB addon. Enable MPFB in-script with `addon_utils.enable("bl_ext.user_default.mpfb")` and clear the scene by deleting objects.
- **MPFB2 installs as an extension**, not a legacy addon: copy `src/mpfb` into `…/extensions/user_default/mpfb`. v2.0.17 declares `blender_version_min 4.2.0` and runs clean on 5.1.2 (no upper bound).
- **Rigify needs the `game_engine` rig.** `convert_to_rigify` checks for the `ball_r` bone and only accepts that skeleton; the `default` rig won't convert. Enable the `rigify` addon first.
- **Gender is `0.0 = female`, `1.0 = male`** (verified from MPFB's `macro.json`: the gender macro's low part is `female`, high is `male`). Easy to invert — the inverse cost a mislabeled proof set on 2026-06-30. `age`: 0.19 = child, 0.5 = young adult, 1.0 = old; `weight`/`muscle` 0.5 = average.
- Draw the OpenPose with the **real library**, never as rendered 3D spheres — the model was trained on the flat 2D drawing.
- The 18-keypoint order **is** the `limbSeq` order (nose, neck, R-side, L-side, eyes, ears). Wrong order → the limb colors lie → the model mis-reads laterality.
- **OpenPose bone maps differ per rig.** v3 reads the `default` rig (`upperleg01.L`, `lowerleg01.L`, …); the studio reads the Rigify `ORG-` bones (`ORG-thigh_l`, `ORG-calf_l`, … — game naming, subject-left = +X). Keep them in sync if you change rigs.
- **On the `default` rig, Z −120 on `upperarm01.R` raised the right arm; Z +120 swung it forward and across the body** (measured from keypoints, 2026-11-15). POSE_A raises that arm with Z +95 and was not checked. Loudon found the raised arm itself "odd" (2026-11-29). Sharing the lift along `clavicle.R`, `shoulder01.R` and `upperarm01.R` mended the notch at the armpit, and of five such arms he said "4th is best, but they are all awkward" (2026-11-29). A typed arm starts from my rest pose, which is an A with bent elbows, not a T: MPFB's `data/poses/default_fk/t-pose.json` shows the lift and the straightening a T takes.
- **The depth plate fits itself to the figure, since 2026-11-29, in the copy my Run line names.** It used to map a fixed 2.0 to 5.5 m from the camera, and on the 2026-11-15 reach Loudon saw "the entire body at basically a single depth" (2026-11-29): by measure, 8 to 41 grey levels of 255 on the figure. Fitted to the surface the camera sees and rendered with no display curve, the same figures take 101 to 201; Loudon, of the two side by side: "great! big difference." (2026-11-29). `--depth-range fixed` gives the old plate. Ground nearer than the figure now clips to white. BLUELINE's own copy of the script still makes the fixed plate. In the D2 redraw the pose held on either plate, on a reach and on a squat; what changes is the drawing, and Loudon judged the fitted plate's the better one (2026-11-29). `--depth-headroom` (0.15) keeps a gradient in ground nearer than the figure, which otherwise clipped to white and drew a hard second ground line.
- **A recorded pose carries only what was recorded.** The CMU clips key no collarbones, hands or fingers; only the joints' turns cross over, so a seated clip sits on air, a planted foot can float or sink a little, and the figure faces the camera until `--yaw` turns it. The motion files live in gitignored `_tools/mocap/cmu/`, never in the repository, which is public; `manifest.json` fetches them again. Published work credits them: "The data used in this project was obtained from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217."
- `world_to_camera_view` returns y from the **bottom** — flip to image-top (`1 − y`). **One shared camera** for all plates. Force `view_transform = 'Standard'` (Blender 5's AgX greys the ink paper).

## Tiers
- **Sketch** — a named/JSON pose on the programmatic path: instant blocking + plates.
- **Study** — hand-pose the Rigify IK rig in the studio .blend, run `render_plates`: a real authored figure to judge.
- **Piece** — either path + the **D2 redraw** → a believable inked figure, pose held, in the locked pen-flow style.

## Honest limits
- **Fingers come from the hands path, not the body path.** Since 2026-06-30 `hands_rig.py` projects the rig's 38 finger bones and draws them with the real `draw_handpose` (§ Forward Vectors). The programmatic body path, `pose_rig_mpfb_v3.py`, still draws the 18 body keypoints only: its OpenPose has no hands (rerun 2026-11-14, "hands: 0").
- **Face keypoints are synthesized** from the head bone's frame (nose/eyes/ears placed by offset), not a detailed face mesh read — good enough for facing, not for expression.
- **The local D2 redraw is slow** — ~25 min on this Mac's MPS for one frame; the RunPod backend is the faster path for volume.
- **Two posing surfaces, one truth.** The programmatic path is fast and scriptable; the studio is for hand-feel. They share the body source but not the rig, so the OpenPose maps are maintained separately.

## Forward Vectors
- **Hands — SHIPPED (2026-06-30).** The 21-keypoint hand is projected from the rig's **38 finger bones** and drawn with the real `draw_handpose`, combined with the body skeleton. A palm-normal camera gives clean front-on closeups; finger poses cover fist / point / open / grip / pinch. Proven: an 8-gesture × 3-shot × 3-style RunPod matrix (`hands_rig.py`, `hands_manifest.py`, `batch_hands_pod.py`) — fingers stay anatomically correct because the hand OpenPose holds them, and held objects (glass, fabric, snake, flower) come from the prompt. See `figure_rig_hands.html`.
- **Face — next, and de-risked.** Expressions render **offline** via MPFB's 34 raw FACS units (the ARKit-named targets aren't bundled) — smile/surprised/angry/sad validated. The only build left is the 70-point face-landmark vertex map → `draw_facepose`. Plan + expression recipes: [[Figure Rig — face-hands-openpose design]].
- **Hands + objects — staged (2026-07-01).** `hands_objects_rig.py` drops a **greybox proxy** into the grip (glass=cylinder, snake=torus, flower=stem+disk) so the hand wraps real form, and renders it into ink/shaded/depth + a new **color-ID** pass. The gen A/B (prompt-only vs proxy-guided) is the pending proof. §5 of [[Figure Rig — face-hands-openpose design|the conditioning-stack note]].
- **Many people — next big prize.** The multi-figure difficulty ladder (separated → light contact → interlocked → crowd), staged on **two storylines** (the BLUELINE opening beats + an invented wordless short). Route A = the 3-guide stack (provable now); Route B = **regional conditioning** bound to color-ID regions (the open ComfyUI-node question) for the interlocked/crowd tiers. §6b of the note.
- **Vendor the OpenPose draw into Blender** (PIL reimpl or pip cv2) so `pose → all plates` is one pass with no ComfyUI-venv hop — *keeping* pixel-identity to the preprocessor. Don't bake approximated skeleton geometry as the conditioning plate; add a Grease-Pencil rig-tied overlay for live viewport WYSIWYG instead.
- **A pose library** — dial a frame from a catalogue, not hand-typed JSON or hand-posing from scratch.
- **Promote the studio + the examples batch into a Shop recipe** so [[Frame Designer]] can dispatch "stage N people in M styles" as a named move.

**Where I run.** On this Mac only: `/opt/homebrew/bin/blender` (5.1.2) headless, with MPFB2 at `~/Library/Application Support/Blender/5.1/extensions/user_default/mpfb`, and the main checkout's ComfyUI venv for `draw_openpose.py`, which imports `draw_bodypose` from `_tools/ComfyUI/custom_nodes/comfyui_controlnet_aux` by an absolute path. The pod scripts (`batch_*_pod.py`) rent RunPod and wait for Loudon.

Tools: `Projects/BLUELINE/proofs/blender-handdrawn/followups/rig-openpose/` — `pose_rig_mpfb_v3.py` (programmatic, MPFB2 native, height-adaptive autoframe) · `figure_rig_pose_studio.py` → `figure_rig_studio.blend` (hand-pose Rigify IK + embedded `render_plates`) · `hands_rig.py` / `faces_rig.py` (hand + face plates) · `hands_objects_rig.py` (proxy-in-grip + color-ID pass) · `examples_manifest.py` + `render_plates_all.py` + `batch_pod.py` (the 8×3 matrix: 8 bodies/poses → Blender plates → RunPod pose-locked restyle in 3 styles) · `batch_faces_and_hands_pod.py` (one-pod combined runner, canny/depth gate) · `hands_ablation_pod.py` (leave-one-out guide ablation) · `build_deposit.py` → `figure_rig_deposit.html` · `draw_openpose.py` · `redraw_test.py` · `figure_rig_proofs.html` (visual proofs + the matrix gallery). Design note: [[Figure Rig — face-hands-openpose design]]. MPFB2 installed at `…/Blender/5.1/extensions/user_default/mpfb`.
