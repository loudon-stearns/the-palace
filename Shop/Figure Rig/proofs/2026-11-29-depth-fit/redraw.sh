#!/bin/sh
# Figure Rig, 2026-11-29: does the generator hold the pose better on the fitted depth plate?
# One ink plate, one OpenPose plate, one seed (4242), BLUELINE's D2 recipe unchanged
# (canny 0.30, depth 0.60, openpose 0.70, denoise 0.92). Only the depth plate differs.
# Needs the ComfyUI server up (Shop/ComfyUI.md, Run). Run from the palace root.
HERE="Shop/Figure Rig/proofs/2026-11-29-depth-fit"
R="$HERE/renders/mpfb-v3"
PY=_tools/ComfyUI/venv/bin/python
$PY "$HERE/redraw_test.py" "$R/pose_reach_male_fit" "$R/pose_reach_male_fixed" redraw_D2_depth_fixed.png || exit 1
$PY "$HERE/redraw_test.py" "$R/pose_reach_male_fit" "$R/pose_reach_male_fit"   redraw_D2_depth_fit.png
