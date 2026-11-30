---
title: "Blender — tuning"
born: 2026-11-08
links:
  - target: "[[Blender]]"
    type: connects-to
    label: tuning-for
forward_vector: "I am the Blender page's record of what blocking scenes has taught it: a line for every job, and a numbered item when a job taught something, naming what changed because of it. The page keeps today's gotchas; I keep where each came from. Never prune what a real scene taught."
ledger: tuning
standards:
  for: "what blocking scenes and emitting conditioning passes taught the Blender page"
  run: "one job through the Job Contract — a Sketch, Study or Piece — or a probe of the tool itself"
  line: "- run · <date> · <brief or probe>, <sketch | study | piece | probe> · nothing new | taught item N"
  read: "the last 40 lines with run lines set aside, plus every line not yet paid, before a Piece or a change to the pinned version"
  writes: "by hand, in the job's commit — the Maker at delivery, or the elder placing a reviewed proposal"
  merge: union
  kept: git
  trim: never
---

# Blender — tuning

What each job taught the Blender page. Each item names what the job showed and what changed because of it, if anything did. Newest last. The page never had a Gotchas section of its own: its first job's findings sat in that recipe's "Key findings" line and in the job's full report, [gotchas-2026-06-13.md](tests/gotchas-2026-06-13.md). They were moved here on 2026-11-08, when the page's Gotchas were written as present-tense rules. The 2026-06-13 run line is the date the page's `last_tested` kept.

## From the conditioning keystone — 2026-06-13 — BLUELINE Session 1, Study tier

1. **DWPose on the clay greybox render returned a fully black image** (max luminance 0, zero keypoints). The geometric skeleton, the armature's COCO-18 joints projected with `bpy_extras.world_to_camera_view` and drawn as the canonical skeleton, drove the pose channel correctly, exactly and deterministically, with no model download. Changed: emit OpenPose geometrically; DWPose stays the tool for photoreal renders and real footage. The toyxyz Gumroad rig was not acquired (it needs Loudon's checkout); the bespoke script stands in for it.
2. **Depth and normal emitted from the scene were cleaner than estimation**, because they are true geometry: depth from a material-swap emission shader (`CameraData → MapRange → Emission`, near and far auto-ranged from joint distances), normal from `Geometry.Normal → VectorTransform(world→camera) → Emission`. Changed: depth and normal come from Blender, not an estimator. Normal is emitted as an artifact only; the downloaded set had no SDXL normal ControlNet.
3. **Every pass came from one camera, one script run, one resolution, and they registered with no alignment step.** Changed: nothing; this is the property the pipeline rests on.
4. **xinsir's strong per-channel SDXL ControlNets are pose, depth and canny; there is no strong standalone SDXL lineart ControlNet** (lineart lives in ControlNet-Union, SD1.5 or FLUX). Changed: the SDXL triple is pose + depth + canny, with canny carrying the edge channel. `lineart.png` (an XDoG stand-in) is still emitted but not fed. The per-channel route was the one tested; a ControlNet-Union arm is still owed.
5. **The first proxy body, cone capsules, read as disconnected parts.** Fused metaballs read as one clay mannequin in every pass. Changed: build the proxy from metaballs.
6. **A near-frontal camera collapsed the foreshortened lunge** — the legs fused in projection. A 3/4 worm's-eye separated fore and aft limbs and read the drama. Changed: recorded as a staging rule.
7. **SDXL with three ControlNets on MPS ran at ~50 s/it** (28 steps ≈ 23 min for the fill alone): under `vram state: SHARED` with ComfyUI's default smart memory, weights were offloaded and reloaded between steps. Changed: restart the server with `--highvram --use-split-cross-attention` (50 → 15 s/it), fill at 768×1024 instead of 832×1216, and make the 1.5× refine a plain img2img pass with no ControlNet. The blocked two-pass came to ~555 s.
8. **`comfyui_controlnet_aux` pins `onnxruntime-gpu`, which has no macOS arm64 wheel,** so its install fails as written. Changed: install plain `onnxruntime` (1.26.0 went in).
9. **Blocking beat the prompt.** Two prompt-only seeds (7 and 42) both landed centred, eye-level and frontal; the blocked fill held the worm's-eye over-the-shoulder lunge. Changed: the page went stub → alive; SDXL stays the conditioning default and a FLUX-local ControlNet is deferred; the channel strengths went to [[Shop/Blender/toyxyz-conditioning-recipe]].
- run · 2026-06-13 · the conditioning keystone, study · taught items 1–9

## From operator memory, moved into canon — 2026-07-03

10. **ComfyUI's install layout and MPS session drift** were added to the 2026-06-13 report from operator memory (`83222581`). The checkout is at `_tools/ComfyUI/` directly, not nested; a long-idle server often holds :8188, and a second instance on another port with its own `--database-url "sqlite:////tmp/<name>.db"` dodges the database lock. Over a long session MPS slows: single-ControlNet SDXL drifted from ~3 s/it to 12–37 s/it and blew a 900 s render timeout after a few dozen renders in one server lifetime. Killing and relaunching the process restored ~3 s/it at once. Changed: relaunch between long batch sessions.

## From the card check — 2026-11-14 — the keystone's blocking scripts, headless

- run · 2026-11-14 · card check: the keystone's pose_and_emit.py and draw_passes.py rerun headless, passes pixel-identical to 2026-06-13, probe · nothing new

## From the Cycles test — 2026-11-15 — the blocking scene, EEVEE against Cycles on CPU and Metal

11. **Cycles renders the blocking scene headless in seconds, after one slow first Metal render.** *Reviewed 2026-11-29 · Not yet shown narrowed to a dressed Piece; Cycles clay times added to Speed.* `proofs/2026-11-15-cycles-piece/`, `tests/blocking/dramatic-lunge.blend` opened headless and never saved, clay material back on the body, 832×1216, Cycles at 32 samples with adaptive sampling and OpenImageDenoise, Blender 5.1.2: EEVEE 0.6 s, Cycles CPU 3.0 s, Cycles Metal 96.8 s the first time (most likely a kernel compile; the log does not say) and 1.9 s the second. CPU and GPU differ in 0.05% of pixels, at most 20 levels. A blocking render, not a dressed Piece: black world, metaball faceting. Zoom out: Blender 5.2 LTS (2026-07-14, https://www.blender.org/releases/5-2/) and 5.3 (about 2026-11-10, https://phoronix.com/news/Blender-5.3-Released) with Gaussian splats rendered natively; this Mac runs 5.1.2, not updated, since that is an app update on Loudon's machine. Changed: nothing on the page.
- run · 2026-11-15 · Cycles on CPU and Metal against EEVEE, the blocking scene, probe · taught item 11
- seen by Loudon · 2026-11-29 · `Shop/Blender/proofs/2026-11-15-cycles-piece/` · "the differences are too small to matter." · reviewed 2026-11-29 · quoted once in Not yet shown, beside the clay-only Cycles render
- read · 2026-11-29 · the Cycles clay · to his eye Cycles and EEVEE clay differ too little to matter as a ground for ComfyUI, so EEVEE (under a second) stays the default ground and Cycles is not worth its wait there. This says nothing about a dressed, lit piece, which nobody has rendered · by the session holding the Shop baton · reviewed 2026-11-29 · dressed Piece kept in Not yet shown; "EEVEE stays the default" left here as the reader's inference
- taken up · 2026-11-29 · `Shop/Blender/proofs/2026-11-15-cycles-piece/` · 0041ef22 · ledger: Cycles and EEVEE clay differ too little to matter as a ground; EEVEE stays the default · by the session holding the Shop baton
- run · 2026-11-29 · the second light enrichment round (2 jobs: authored-block, what-the-block-held; `Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/`), sketch · nothing new · by the bench
