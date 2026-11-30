#!/bin/sh
# Figure Rig, 2026-11-29: the body's dials passed to the redraw's prompt as words.
# Two bodies in the recorded squat, each redrawn with the words and without (FIGURE_WORDS=0). Same seed.
# Needs the ComfyUI server up for the redraws. Run from the palace root.
HERE="Shop/Figure Rig/proofs/2026-11-29-real-poses"; M="_tools/mocap/cmu"; R="$HERE/renders/mpfb-v3"
PY=_tools/ComfyUI/venv/bin/python; DRAW=Projects/BLUELINE/proofs/blender-handdrawn/followups/rig-openpose/draw_openpose.py
while read -r g a w m h label; do
  [ -z "$g" ] && continue
  /opt/homebrew/bin/blender -b -P "$HERE/pose_rig_mpfb_v3.py" -- --pose-from-bvh "$M/69_70.bvh" --frame 362 \
    --gender "$g" --age "$a" --weight "$w" --muscle "$m" --height "$h" --label "$label" 2>&1 | grep -E "figure:|visible /18|Error|Traceback" | sed "s/^/$label: /"
  $PY "$DRAW" "$R/pose_$label" 2>&1 | tail -1 | cut -c1-90
done <<EOF
1.0 0.5 0.5 0.5 0.55 who_man
0.0 1.0 1.0 0.15 0.25 who_old_woman
EOF
[ "$1" = "plates" ] && exit 0
for label in who_man who_old_woman; do
  $PY "$HERE/redraw_test.py" "$R/pose_$label" "$R/pose_$label" redraw_with_words.png | grep -E "prompt says|done|timeout|rror"
  FIGURE_WORDS=0 $PY "$HERE/redraw_test.py" "$R/pose_$label" "$R/pose_$label" redraw_without_words.png | grep -E "done|timeout|rror"
done
