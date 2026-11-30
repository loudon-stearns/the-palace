---
title: "Blender — scroll"
born: 2026-11-15
links:
  - target: "[[Blender]]"
    type: connects-to
    label: scroll-for
forward_vector: "I am Blender's scroll — the page's front door, opening on where it stands now and the plan it is following, then reading down through what was made from it, newest first. My top is regenerated whenever anyone looks; my plan changes only when Loudon agrees; my standing orders are Loudon's; my trail only ever grows."
---

# Blender — scroll

> The page's front door. **Now** is regenerated on every look; the **Plan** is the path agreed with Loudon, changed only with his yes; **Standing Orders** are Loudon's; **The making** is the trail, newest first. The entry [[Blender]] stays the considered truth and this is the live one. See [[The Scroll]].

<!-- scroll:now:start -->
## Now

> _Regenerated 2026-11-15T13:58:19.523Z from the entry's frontmatter, its tuning ledger and git. This zone is machine-owned — the page is steered by the **Plan** and **Standing Orders** below, never here._

- **Status:** alive · **Stage:** — · **Steward:** none — this page has no permanent steward yet
- **Plan:** none agreed yet — the next run works from what the ledger owes and the forward vector
- **Runs:** 2 runs on 2 days, counted from the ledger's run lines
- **Last run:** 2026-11-14 — card check: the keystone's pose_and_emit.py and draw_passes.py rerun headless, passes pixel-identical to 2026-06-13, probe · nothing new
- **Owed in the ledger:** nothing
- **Latest lesson:** item 10, from the card check — 2026-11-14 — the keystone's blocking scripts, headless — [[Blender — tuning]]

### Runs

- 2026-11-14 — card check: the keystone's pose_and_emit.py and draw_passes.py rerun headless, passes pixel-identical to 2026-06-13, probe · nothing new
- 2026-06-13 — the conditioning keystone, study · taught items 1–9

### Owed

_Nothing owed._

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
<!-- scroll:entry id="shop-blocked-not-prompted" -->
### 2026-11-30 — the second light enrichment round

the second light enrichment round: Blocked, Not Prompted

The job what-the-block-held is the piece (blocked-not-prompted-v2.*): placed on 2026-11-30 as a proposal in the page's rich face, after a second verdict of keep and a fix to the caption's words. The job words-already-there is the first version (blocked-not-prompted.*); its challenger sent it back and it is kept here, not placed. The job authored-block re-emits the June block in Blender. The working session sent Loudon the round's page showing it; his word of 2026-11-30 was to place it ("place them all"), and the bench records no words of his on the piece. See challenge.md beside this file.

**What each piece claims, written before it was made:**
- prompt-only-seeds: The control arm, widened from two seeds to ten: the kept prompt-only workflow, unchanged but for the seed, at the seeds written in preregistration.md before any render, plus seed 7 again on a freshly started server.
- blocked-rerun: The kept blocked fill at seed 7, re-rendered today from the kept passes and workflow, gives June's frame pixel for pixel; prompt-only seed 7 straight after it on the same server gives today's seed 7, not June's.
- words-already-there: The adjectives were already in the prompt. With one prompt that says "dramatic low angle", ten prompt-only seeds all put the figure facing the camera and none is seen from below; the same prompt, seed and steps over a Blender block put the camera below and behind the figure.
- authored-block: The June block, re-emitted headless from copies of its own scripts, gives the kept passes pixel for pixel; read back from the scene, its camera sits 0.436 m up, in front of and to the left of a figure facing it, pitched up 20.41 degrees.
- what-the-block-held: What the block authored and the fill kept is the camera beneath the figure, looking up: zero of ten words-only frames are seen from beneath, and the blocked fill is. The block also authored a figure facing the camera; the fill turned it away and drew one leg as a blade.

**Each piece, and who has seen it:**
- **prompt-only-seeds**, for Blocked, Not Prompted, You don't write "dramatic low angle, intense" and hope; you put the camera at the worm's-eye and the model renders the drama you built. · ComfyUI → hand: render.py drives the ComfyUI card's comfy_run.py once per seed; it skips a seed whose PNG exists, so a bench run over existing renders hashes them and does not re-render (the renders were made 2026-11-29, 61 to 102 s each) · nobody has seen this yet
- **blocked-rerun**, for Blocked, Not Prompted, You don't write "dramatic low angle, intense" and hope; you put the camera at the worm's-eye and the model renders the drama you built. · ComfyUI → hand: rerun_blocked.py uploads the kept pose, depth and canny passes under their own names, queues the kept two-pass workflow, then prompt-only seed 7; it skips if all four outputs exist, so a bench run over them hashes and does not re-render (the render took 567.9 s on 2026-11-29) · nobody has seen this yet
- **words-already-there**, for Blocked, Not Prompted, You don't write "dramatic low angle, intense" and hope; you put the camera at the worm's-eye and the model renders the drama you built. · hand: the kept Blender clay and passes of 2026-06-13 (Shop/Blender/tests, commit d571eb7f), copied and read, not rerun → ComfyUI → Drawn SVG → hand: render.py renders the nine preregistered prompt-only seeds and seed 7 through the ComfyUI card's comfy_run.py; rerun_blocked.py re-renders the kept blocked fill and checks it against June's; make.py lays out the strip as SVG, rasterises it through headless Chrome and counts judgments.json into the check file · nobody has seen this yet
- **authored-block**, for Blocked, Not Prompted, You don't write "dramatic low angle, intense" and hope; you put the camera at the worm's-eye and the model renders the drama you built. · Blender → hand: copies of Shop/Blender/tests/blocking/pose_and_emit.py and draw_passes.py, unchanged, run in blender/blocking/; cam_info.py reads the camera and the rig's bones out of the saved .blend · nobody has seen this yet
- **what-the-block-held**, for Blocked, Not Prompted, You don't write "dramatic low angle, intense" and hope; you put the camera at the worm's-eye and the model renders the drama you built. · Blender → ComfyUI → Drawn SVG → hand: make2.py crops Blender's clay pass as ComfyUI's ControlNet crops a hint (centre, to 3:4), draws a side view of the authored camera from authored_camera.json, lays the strip out as SVG and rasterises it through headless Chrome · nobody has seen this yet

Nobody has seen any of these yet.

**Artifacts:**
- [prompt-only-seeds: renders/prompt_only_seed1.png](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/renders/prompt_only_seed1.png)
- [prompt-only-seeds: renders/prompt_only_seed2.png](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/renders/prompt_only_seed2.png)
- [prompt-only-seeds: renders/prompt_only_seed3.png](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/renders/prompt_only_seed3.png)
- [prompt-only-seeds: renders/prompt_only_seed4.png](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/renders/prompt_only_seed4.png)
- [prompt-only-seeds: renders/prompt_only_seed5.png](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/renders/prompt_only_seed5.png)
- [prompt-only-seeds: renders/prompt_only_seed6.png](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/renders/prompt_only_seed6.png)
- [prompt-only-seeds: renders/prompt_only_seed7.png](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/renders/prompt_only_seed7.png)
- [prompt-only-seeds: renders/prompt_only_seed8.png](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/renders/prompt_only_seed8.png)
- [prompt-only-seeds: renders/prompt_only_seed9.png](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/renders/prompt_only_seed9.png)
- [prompt-only-seeds: renders/prompt_only_seed42.png](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/renders/prompt_only_seed42.png)
- [prompt-only-seeds: renders/prompt_only_seed1.report.json](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/renders/prompt_only_seed1.report.json)
- [prompt-only-seeds: renders/prompt_only_seed2.report.json](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/renders/prompt_only_seed2.report.json)
- [prompt-only-seeds: renders/prompt_only_seed3.report.json](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/renders/prompt_only_seed3.report.json)
- [prompt-only-seeds: renders/prompt_only_seed4.report.json](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/renders/prompt_only_seed4.report.json)
- [prompt-only-seeds: renders/prompt_only_seed5.report.json](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/renders/prompt_only_seed5.report.json)
- [prompt-only-seeds: renders/prompt_only_seed6.report.json](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/renders/prompt_only_seed6.report.json)
- [prompt-only-seeds: renders/prompt_only_seed7.report.json](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/renders/prompt_only_seed7.report.json)
- [prompt-only-seeds: renders/prompt_only_seed8.report.json](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/renders/prompt_only_seed8.report.json)
- [prompt-only-seeds: renders/prompt_only_seed9.report.json](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/renders/prompt_only_seed9.report.json)
- [prompt-only-seeds: renders/prompt_only_seed42.report.json](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/renders/prompt_only_seed42.report.json)
- [prompt-only-seeds: renders/check/prompt_only_seed7_fresh-server.png](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/renders/check/prompt_only_seed7_fresh-server.png)
- [prompt-only-seeds: renders/check/prompt_only_seed7_fresh-server.report.json](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/renders/check/prompt_only_seed7_fresh-server.report.json)
- [blocked-rerun: renders/check/blocked_seed7_fill_today.png](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/renders/check/blocked_seed7_fill_today.png)
- [blocked-rerun: renders/check/blocked_seed7_refined_today.png](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/renders/check/blocked_seed7_refined_today.png)
- [blocked-rerun: renders/check/prompt_only_seed7_after-blocked.png](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/renders/check/prompt_only_seed7_after-blocked.png)
- [blocked-rerun: renders/check/rerun_blocked.report.json](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/renders/check/rerun_blocked.report.json)
- [words-already-there: blocked-not-prompted.svg](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/blocked-not-prompted.svg)
- [words-already-there: blocked-not-prompted.png](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/blocked-not-prompted.png)
- [words-already-there: blocked-not-prompted-check.json](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/blocked-not-prompted-check.json)
- [authored-block: blender/passes/rgb.png](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/blender/passes/rgb.png)
- [authored-block: blender/passes/depth.png](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/blender/passes/depth.png)
- [authored-block: blender/passes/normal.png](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/blender/passes/normal.png)
- [authored-block: blender/passes/openpose.png](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/blender/passes/openpose.png)
- [authored-block: blender/passes/canny.png](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/blender/passes/canny.png)
- [authored-block: blender/passes/lineart.png](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/blender/passes/lineart.png)
- [authored-block: blender/passes/pose_keypoints.json](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/blender/passes/pose_keypoints.json)
- [authored-block: blender/blocking/dramatic-lunge.blend](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/blender/blocking/dramatic-lunge.blend)
- [authored-block: blender/authored_camera.json](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/blender/authored_camera.json)
- [what-the-block-held: blocked-not-prompted-v2.svg](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/blocked-not-prompted-v2.svg)
- [what-the-block-held: blocked-not-prompted-v2.png](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/blocked-not-prompted-v2.png)
- [what-the-block-held: blocked-not-prompted-v2-check.json](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/blocked-not-prompted-v2-check.json)
- [what-the-block-held: blender/rgb_as_controlnet_saw_it.png](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/blender/rgb_as_controlnet_saw_it.png)
- [what made each file, and who has heard or seen it](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/provenance.json)
- [the jobs as written](Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/jobs.json)

<sub>sketch, 5 jobs · every job made through the bench, 4 batches from 2026-11-30 by BNP maker at dcbe9d53 · folder Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/ · presented 2026-11-30 by the bench (Shop/shop.mjs present) on Blender's scroll</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="tests-2026-11-15" -->
### 2026-11-15 — The test list

- **A Cycles render.** Proof 2026-11-15 of the blocking scene; a dressed Piece (a world, lights, materials) is still open.
- **Geometry-nodes math worlds.** Open.
- **The ControlNet-Union arm** (ledger item 4). Owed.
- **Mixamo locomotion, pose blending, environment kits.** Open.
- **The blocked fill, rerun.** Not rerun since 2026-06-13.
- **Blender 5.3** (native Gaussian splats). Open: an app update on Loudon's machine, his call.
<sub>test list · shop-tests-image session · a maker who finds a better test runs it</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="test-2026-11-15-cycles-piece" -->
### 2026-11-15 — The blocking scene in Cycles

My card had never shown a Cycles render. The worm's-eye lunge, headless, in clay: EEVEE in under a second, Cycles on the CPU in 3 s, Cycles on the Mac's GPU in 2 s once its first, slow 97 s run was behind it. Not a dressed piece: black world, the body's faceting showing. Blender 5.3 is out; this Mac has 5.1.2.

**Nobody has seen these but an agent checking the layout.** The question for your eye: does the Cycles clay read better than EEVEE as a ground to hand ComfyUI, or is the difference too small to matter?

**Artifacts:**
- [EEVEE, Cycles CPU, Cycles GPU](<Shop/Blender/proofs/2026-11-15-cycles-piece/side-by-side.png>)
- [what was measured](<Shop/Blender/proofs/2026-11-15-cycles-piece/measured.json>)

<!-- scroll:answer by="Loudon" date="2026-11-29" at="2026-11-29T19:47:17.032Z" files="Shop%2FBlender%2Fproofs%2F2026-11-15-cycles-piece%2Fside-by-side.png=06cab3601ace" -->
**Seen.** Loudon, 2026-11-29: "the differences are too small to matter."
<!-- /scroll:answer -->

<sub>test proof, 2026-11-15 · Blender 5.1.2 headless, cycles_piece.py beside the files, the .blend never saved · ledger item 11 · shop-tests-image session's agent</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-a0c354802e" -->
### 2026-11-14 — card check: the keystone's pose_and_emit.py and draw_passes.py rerun headless, passes pixel-identical to 2026-06-13, probe

nothing new
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-6043909e86" -->
### 2026-06-13 — the conditioning keystone, study

taught items 1–9
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->
<!-- scroll:making:end -->
