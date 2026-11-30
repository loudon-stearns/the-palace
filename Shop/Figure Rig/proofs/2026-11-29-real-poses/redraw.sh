#!/bin/sh
# Figure Rig, 2026-11-29: the redraw from a recorded pose, the squat, on the old fixed depth and the fitted one.
# Same ink, same OpenPose, seed 4242, BLUELINE D2 recipe. Needs the ComfyUI server up. Run from the palace root.
HERE="Shop/Figure Rig/proofs/2026-11-29-real-poses"; R="$HERE/renders/mpfb-v3"; PY=_tools/ComfyUI/venv/bin/python
$PY "$HERE/redraw_test.py" "$R/pose_squat" "$R/pose_squat_fixed" redraw_D2_depth_fixed.png || exit 1
$PY "$HERE/redraw_test.py" "$R/pose_squat" "$R/pose_squat"       redraw_D2_depth_fit.png
