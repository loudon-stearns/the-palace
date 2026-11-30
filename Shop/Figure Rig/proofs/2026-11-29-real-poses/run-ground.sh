#!/bin/sh
# Figure Rig, 2026-11-29: planted feet and a seat. Each recorded pose rendered with the old ground rule
# (lowest point to the floor) and the new one (every foot the recording had planted goes to the floor),
# and the seated pose with a box under it. Run from the palace root.
HERE="Shop/Figure Rig/proofs/2026-11-29-real-poses"; M="_tools/mocap/cmu"
while read -r clip frame label extra; do
  [ -z "$clip" ] && continue
  /opt/homebrew/bin/blender -b -P "$HERE/pose_rig_mpfb_v3.py" -- --pose-from-bvh "$M/$clip.bvh" --frame "$frame" \
    --gender 1.0 --label "$label" $extra 2>&1 | grep -E "ground:|visible /18|WARN|Error|Traceback|line [0-9]" | sed "s/^/$label: /"
done <<EOF
08_05 242 ground_stride_old --no-plant
08_05 242 ground_stride_new
69_70 362 ground_squat_old --no-plant
69_70 362 ground_squat_new
13_04 2114 ground_seated_old --no-plant
13_04 2114 ground_seated_new --seat
EOF
