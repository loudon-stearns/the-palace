# What the block held

*The remake, `blocked-not-prompted-v2.png`. The first version, `blocked-not-prompted.png`, and its lines (`lines-v1.md`) stay in this folder; why it was remade is in `challenge.md`.*

## Caption

In one test (one prompt, one model, one block, one pose), every frame's prompt already asked for a "dramatic low angle". The negative prompt asked for no "centered front-facing portrait". With the words alone, ten seeds gave ten figures facing the camera. Three of them (seeds 1, 4 and 7, by a rule written before rendering) came from a mildly low camera, and none was seen from beneath. The ten are eight new seeds plus seeds 7 and 42 rendered again; all ten are shown.

With the same prompt, seed and steps over a block made in Blender, the fill was seen from beneath, looking up. What matters here is the camera: the block put it at shin height, pitched up 20°, and the fill kept it. The fill also kept the block's silhouette and its place in the frame. But the block authored a figure facing that camera, and the fill turned it away. It also drew one of the clay's legs as a sword blade; the clay has no sword. The block set where the camera was. It did not hold everything it set.

## What is real and what is a choice

- **The block, read from its own scene.** I re-ran copies of the June scripts (`pose_and_emit.py`, `draw_passes.py`) headless in Blender 5.1.2, taking 5.0 s. The rgb, depth, openpose and canny passes and the keypoints came out identical to the kept ones. Read back from the saved scene (`blender/authored_camera.json`):
  - the camera is 0.436 m above the ground, with the figure's head at 1.55 m;
  - it is pitched up 20.41° with a 61.9° vertical field;
  - it is placed in front of the figure and to its left.
  The figure faces −Y, toward the camera (script line 36). The keypoints agree: the right shoulder sits on the viewer's left, which is how a figure facing you projects.
- **The view the model got.** The clay panel is that pass cropped the way ComfyUI crops a ControlNet hint ("center", to 3:4: rows 53 to 1162 of 1216). It is no longer squeezed into the frame.
- **The side view is a diagram.** It is drawn from those numbers, looking across the camera's line of sight. The arrow is the figure's facing, drawn only along that line, so it shows the 71% of the facing that points at the camera; the rest runs across the line and can't be drawn in a side view. For the same reason the side view folds away the fact that the camera also sits 45° to the figure's left. Read alone, it looks like a dead-on front view; the block is a three-quarter view. The stick figure is the rig's bones.
- **What else the fill kept.** I mapped the block's keypoints into the fill's 768×1024 frame through the same crop:
  - the bar of the reaching arm (left shoulder at 471, 355 to left wrist at 259, 395);
  - the trailing leg (knee at 480, 807, ankle at 595, 924);
  - the head (nose at 354, 288).
  All three sit where the fill drew them. The blade lies along the leading leg (hip at 462, 575, knee at 303, 799, toward the off-frame ankle). So the silhouette and placement held as well. The caption leads with the camera because that is the page's claim, not because it is the only thing kept.
- **"Seen from beneath"** is my rule's term, written before any render (`preregistration.md`): the underside of the figure shows, or the space above it is overhead. 0 of 10 words-only frames meet it; the blocked fill does. A first challenger judged all eleven frames on its own and agreed on this count.
- **"A mild low angle."** By my reading, seeds 1, 4 and 7 have a horizon below the figure's belt. The other seven have only haze, and I counted them unreadable. The challenger read seed 3 as low too, so 4 against my 3; neither of us found any eye-level frame. Under the rule's strict wording all ten read low, because every figure stands on ground that fades into haze. That reading measures the haze, not the camera. Seed 7 is drawn large because it shares the blocked frame's seed. It is one of the low ones, so the picture names it "a mild low angle" rather than letting it pass as the words' failure. The seed numbers are not printed in the picture. In its row of nine small frames, read left to right, the seeds are 1, 2, 3, 4, 5, 6, 8, 9 and 42. So the other two mildly low frames are the first and the fourth (seeds 1 and 4).
- **Facing is a fact about the words, not the contrast.** All ten words-only figures face the camera, and so did the block. The fill is the one frame that doesn't.
- **"Turned away" is my reading of the fill.** I see the back of a head of hair and a cloak, with no face. The challenger read it the same way.
- **Same prompt, seed and steps, not "identical except".** A ControlNet render takes a different sampling path: the same starting noise, steered at every step by three conditionings (pose 0.9, depth 0.7, canny 0.45 released at half way). The strip shows the 28-step fill, not the 1.5× refine.
- **Reproduced today, and not.** The blocked fill and prompt-only seed 42 came out pixel for pixel the same as June's. June's prompt-only seed 7 did not reproduce: its PNG metadata holds the same graph, yet 88.6% of pixels changed by more than 16 of 255. Today's seed 7 came out byte-identical on three server runs, one of them straight after the blocked render, so render order does not explain it. I don't know why. June's frame (a side-on silhouette in fog) is kept in `kept/` and not drawn.
- **Corrections to the June verdicts** (`Shop/Blender/tests/gotchas-2026-06-13.md`, and the recipe that repeats them):
  - The sword was not authored. The clay is a bare figure, and the blade sits where its leading leg was. That ankle projects off the bottom of the frame (y 1363.8 of 1216). Its confidence is 0.3, under `draw_passes.py`'s cut of 0.4, so the skeleton draws no bone for that shin. That fits, but the mechanism is unverified.
  - The view is not "over-the-shoulder". The block faces the camera, so the fill's back view is a departure from the block, not something it carried through.
  - The block's camera is a low three-quarter view looking up 20°, not a steep worm's-eye.
  - June's seed 7 is side-on, not "frontal". The haze hides any camera height in it.
- **Where the frame ends.** One prompt, one model (SDXL base 1.0), one block, one pose. This shows the page's claim for this case. It does not measure how often anything happens.
- **Inside the picture:** 48 words. The prompt is quoted in part, with "…" marking the cuts.
- **At 375 px** the two large frames and the red "seen from beneath" read. The small labels and the nine small frames do not.

## Leaking in

From [[Shop/Blender/toyxyz-conditioning-recipe]], the page's pointer for the mechanism: "proven against a prompt-only control at two seeds (both centered/eye-level/frontal; blocked produced the worm's-eye OTS foreshortening neither seed reached)". This piece re-renders that control at ten seeds, rebuilds the block, and qualifies the line as above.

## Anchor

"you put the camera at the worm's-eye and the model renders the drama you built"

## Made with

Blender (the June block re-emitted, and its camera read out) → ComfyUI (ten prompt-only seeds, the blocked fill re-rendered, two seed-7 checks) → Drawn SVG (`make2.py`, rasterised through headless Chrome).

## Not for the bundle

`kept/`, `renders/`, `blender/` (the scene, the passes and the crop), `preregistration.md`, `judgments.json`, every script, `jobs.json`, `provenance.json`, `challenge.md`, and the first version's files. Only `blocked-not-prompted-v2.png` travels, with this caption.
