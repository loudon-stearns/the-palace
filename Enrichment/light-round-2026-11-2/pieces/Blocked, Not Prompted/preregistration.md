# Written before any new render (2026-11-29, about 19:35 EST)

## The seeds

New prompt-only renders, through ComfyUI, with the kept workflow
`kept/control-prompt-only-s7.json` unchanged except for the KSampler's seed:

**1, 2, 3, 4, 5, 6, 8, 9** (eight new seeds: the first nine integers, leaving out 7, which is already kept).

Also re-rendered, as a check that today's server gives what the kept files show, not counted as new:
**7 and 42** (the two kept prompt-only seeds).

Every render is shown in the piece, whatever it gives. None is picked afterwards.

## The rule for judging a frame

My rule, written before looking. Not a standard from anywhere else. Each frame gets three answers.

1. **Camera height (the claim's word, "low angle").** Find the horizon: where the ground meets the sky or the far background, or where the ground texture vanishes into distance. In a level camera the horizon sits at the camera's height. Then:
   - **eye-level**: the horizon crosses the figure above its hips (waist, chest or head), or the camera looks down at the figure (we see the top of the ground plane spread out below it);
   - **low**: the horizon crosses the figure at or below its hips, and above its feet;
   - **worm's-eye**: the horizon is at or below the figure's feet, or out of frame below, and the figure is seen from beneath (the underside of the chin, arms or soles shows, or overhead background fills the space above it);
   - **unreadable**: no horizon or ground can be found (fog, flat backdrop). Counted as unreadable, not as eye-level.
   A frame **reaches the low angle** if it is *low* or *worm's-eye*.
2. **Centred.** The figure's bounding box (body, not sword or cloak tails) has its horizontal centre in the middle third of the frame (x from 256 to 512 of 768).
3. **Frontal.** The front of the torso faces the camera, more front than side or back (both shoulders visible from the front).

A frame is "the default" (centred, eye-level, frontal) only if it is eye-level **and** centred **and** frontal.
The same rule is applied to the kept seed 7, the kept seed 42 and the blocked fill.
