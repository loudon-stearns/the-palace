# The words were already there

## Caption

The words were already in the prompt. Every frame here was asked for a "dramatic low angle", and the negative prompt asked for no "centered front-facing portrait". Asked in words alone, ten of ten seeds still turned the figure to face the camera, and none showed it from below; the words lowered the camera a little in three of them, seed 7 among them, by a rule the maker wrote before rendering. Over a block made in Blender, with the same prompt, seed and steps, the camera went below and behind the figure. That is the page's claim: the drama came from where the camera was put, not from the adjectives. The block held the composition but not every limb: one of the clay's two legs came back as a sword blade, and the clay has no sword.

## What is real and what is a choice

- **Real.** Every frame was rendered by ComfyUI from the kept workflows of the 2026-06-13 keystone test (Shop/Blender/tests, copied at commit d571eb7f), with SDXL base 1.0, 768×1024, 28 steps, dpmpp_2m karras, cfg 7. The prompt-only workflow was changed only in its seed. The block is that test's Blender clay and its geometric OpenPose skeleton. The blocked frame also used the test's depth and canny passes, which are not drawn.
- **Re-rendered today, and checked.** The blocked fill at seed 7 came out pixel for pixel the same as June's (`blocked-not-prompted-check.json`). So did prompt-only seed 42. The blocked render took 567.9 s on this Mac's MPS; each prompt-only seed took 61 to 102 s.
- **Not reproduced: June's prompt-only seed 7.** June kept a side-on silhouette in fog for seed 7. Today the same workflow at seed 7 gives a different frame, a hooded figure on a ridge facing the camera, with 88.6% of pixels changed by more than 16 of 255. Its PNG metadata carries the same graph. Today's frame came out byte-identical on three server starts, including one run straight after the blocked render, so render order does not explain the change. I do not know why. The strip pairs the blocked fill with *today's* seed 7, because that is the frame this workflow gives now. June's frame is kept in `kept/` and not drawn.
- **"Same prompt, seed and steps" is not "identical except the block."** A ControlNet render takes a different sampling path. The same seed starts from the same noise, but three conditionings then steer every step. The blocked side also kept its second pass out of the picture: the strip shows the fill, not the 1.5× refine, so both frames are single 28-step passes.
- **The selection.** The seeds were written down before any render (`preregistration.md`): 1 to 9, then 42, with seed 7 and seed 42 re-rendering the two June frames. All ten are drawn. None was dropped or picked. Seed 7 is the large one because it is the blocked frame's seed, not because of how it looks.
- **The judging is my rule, applied by my eye.** I wrote it before the renders and applied it to each frame at full size (`judgments.json`).
  - *Frontal* (the front of the torso faces the camera): 10 of 10 prompt-only frames; the blocked frame, no.
  - *Seen from below*: 0 of 10 prompt-only frames; the blocked frame, yes.
  - *Centred* (bounding-box centre in the middle third): 10 of 10, **and the blocked frame too**. So centring is not what the block changed, and the strip does not claim it.
  - *Camera height*: by my reading, 3 of the 10 prompt-only frames (seeds 1, 4 and 7) have a horizon below the figure's belt, which is a mildly low camera, a hero angle. The other 7 have no legible horizon, only haze, so I counted them unreadable. No frame qualified as eye-level, so none met the rule's full "default" of eye-level, centred and frontal.
  - *A call made after looking*, and mine: under the rule's strict wording ("where the ground texture vanishes into distance"), all ten read as low, because every figure stands on ground that fades into haze at or below its hips. That reading measures the haze, not the camera. Either way the count of worm's-eye frames is 0.
  - So the words did move the camera a little in some seeds. What they never did was turn the figure away or put the camera beneath it.
- **The earlier verdict, corrected.** The 2026-06-13 gotchas file reads "a worm's-eye over-the-shoulder warrior with the sword foreshortened toward the lens". The sword was not authored. The clay is a bare figure in a lunge, and the fill drew a blade where one of its legs was. The pose's line and the camera came through; that limb did not. The same file calls both June prompt-only seeds "centered, eye-level, frontal". June's seed 7 is side-on, not frontal, and by my rule neither frame's camera height can be read through the haze.
- **Where the frame ends.** One prompt, one model, one block, one pose. This shows the page's claim for this case. It does not measure how often SDXL defaults to anything.
- **Inside the picture.** 49 words, counting the nine seed numbers. The prompt is quoted in part, with "…" marking the cuts. The full prompt is in the check file.
- **The phone.** At 390 px the nine small frames are about 38 px wide: they read as a row of standing figures, and the numbers are small.

## Leaking in

From [[Shop/Blender/toyxyz-conditioning-recipe]], the page's own pointer for the mechanism: "proven against a prompt-only control at two seeds (both centered/eye-level/frontal; blocked produced the worm's-eye OTS foreshortening neither seed reached)". This piece re-renders that control at ten seeds, and qualifies it as above.

## Anchor

"you put the camera at the worm's-eye and the model renders the drama you built"

## Made with

The kept Blender clay and passes of 2026-06-13 (read, not rerun) → ComfyUI (ten prompt-only seeds, the blocked fill re-rendered, two seed-7 checks) → Drawn SVG (`make.py`, rasterised through headless Chrome).

## Not for the bundle

`kept/` (the copies from Shop/Blender/tests), `renders/` (every full-size render and its report), `preregistration.md`, `judgments.json`, `render.py`, `rerun_blocked.py`, `jobs.json`. Only `blocked-not-prompted.png` travels, with this caption.
