#!/bin/sh
# Figure Rig, 2026-11-29: the figure filling the frame, and a finer ink line on hands and toes.
# Each pose with the old framing and one brush (--fill 0 --one-brush) and with the new. Run from the palace root.
HERE="Shop/Figure Rig/proofs/2026-11-29-real-poses"; M="_tools/mocap/cmu"
while read -r clip frame label extra; do
  [ -z "$clip" ] && continue
  /opt/homebrew/bin/blender -b -P "$HERE/pose_rig_mpfb_v3.py" -- --pose-from-bvh "$M/$clip.bvh" --frame "$frame" \
    --gender 1.0 --label "$label" $extra 2>&1 | grep -E "visible /18|WARN|Error|Traceback" | sed "s/^/$label: /"
done <<EOF
14_07 1922 frame_reach_up_old --fill 0 --one-brush
14_07 1922 frame_reach_up_new
69_70 362 frame_squat_old --fill 0 --one-brush
69_70 362 frame_squat_new
13_04 2114 frame_seated_old --fill 0 --one-brush --seat
13_04 2114 frame_seated_new --seat
EOF
