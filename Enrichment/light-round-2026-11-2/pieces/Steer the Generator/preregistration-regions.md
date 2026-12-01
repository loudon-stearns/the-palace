# Preregistration of the regions — Steer the Generator, v3

Written 2026-12-01, before any score is computed on any region and before any box is drawn or looked at.

I have seen the three frames: frame A, and the 96 px seed-lock and warped frames, at full size in v2. I have read the challenger's region numbers in `challenge.md`. I have not seen its boxes or its code. My boxes are drawn by the rule below from the pose images the renders were conditioned on, never from the rendered pixels. The challenger drew three figure boxes of its own, by a method I do not know, so mine differ in source.

## The frames and their scores

- Frame A: `renders-sweep/A.png`, rendered from pose `passes/A_coil_openpose.png`.
- Seed-lock at 96 px: `renders-sweep/B_t020_seedlock.png`; warped at 96 px: `renders-sweep/B_t020_warped.png`. Both are rendered from pose `sweep/pose_t020.png`.
- The score is BLUELINE's colour score, computed exactly as `consistency_ruler.color_hist`: HSV, hue and saturation channels, 50×60 bins, ranges [0,180] and [0,256], `cv2.normalize`, then `cv2.compareHist` with `HISTCMP_CORREL`. The one change is a mask passed to `cv2.calcHist`, so only the region's pixels count. Each region of a B frame is compared with the same-named region of frame A.
- The gap is the warped score minus the seed-lock score, on that region.

## The regions

1. **Figure box**, from each frame's own pose image:
   - Take the pixels whose maximum channel is above 20: the drawn skeleton.
   - Take their bounding box, with width w and height h.
   - Extend it by 0.30·h upward (a hood or head reaches above the keypoints), by 0.05·h downward, and by 0.35·w on each side (a coat or cloak). Clip to the frame.
   - Frame A uses A's pose; both 96 px frames use pose_t020, so they share one box.
2. **Background:** every pixel outside the figure box.
3. **Top half:** rows 0–607. **Bottom half:** rows 608–1215. These are fixed and do not depend on the box.

## What will count as what

The threshold for "level" is 0.05 on the colour score. It is my choice, a round number a little above the one measured redraw at 482 px (0.043, whole frame). It was not measured at 96 px or on regions, and before relying on it I measure "nothing changed" (below).

- **"The lead is in the background":** background gap > +0.05 and |figure gap| ≤ 0.05.
- **"The lead is in the figure":** figure gap > +0.05 and |background gap| ≤ 0.05.
- **"In both":** both gaps > +0.05.
- **"Neither":** anything else. That includes the figure favouring seed-lock by more than 0.05 while the background favours the warp; that case is named as it is.
- I report the four raw gaps (figure, background, top, bottom) whatever the verdict. I also recount at a threshold of 0.02 and of 0.10, to say whether the verdict depends on 0.05.

## Controls, run before the real measurement is read

- **Zero:** each B frame against itself, and frame A against itself, on every region. The gap must be exactly 0 (lesson 7).
- **Positive control, difference known to be in the background:** make a hybrid. It is the seed-lock frame with every pixel outside the figure box replaced by the warped frame's. Hybrid minus seed-lock must show a background gap equal to the real background gap and a figure gap of exactly 0.
- **Positive control, difference known to be in the figure:** the seed-lock frame with the figure box replaced by the warped frame's. Hybrid minus seed-lock must show the figure gap equal to the real figure gap and a background gap of 0.
- **Control that can fail:** the same two hybrids scored with the masks swapped (figure mask used as background and the reverse). This must give the opposite pattern. If it does not, the mask code is wrong and I stop.

## A second measure (mine, not BLUELINE's)

ResNet18 embedding cosine, as `consistency_ruler.embed`, on crops of the figure box and of the top half. It is reported as mine and is not used for the verdict.
