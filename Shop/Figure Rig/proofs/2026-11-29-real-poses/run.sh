#!/bin/sh
# Figure Rig, 2026-11-29: poses from recorded human movement (CMU motion capture) on the MPFB body.
# Frame 0 of any clip is its T-pose: the first line is the check that the two T-poses agree.
# Frames were chosen from `blender -b -P mocap_pose.py -- --scan <files>`. Run from the palace root.
# Needs _tools/mocap/cmu/ (see manifest.json for where each file comes from).
HERE="Shop/Figure Rig/proofs/2026-11-29-real-poses"; M="_tools/mocap/cmu"
while read -r clip frame yaw label; do
  [ -z "$clip" ] && continue
  /opt/homebrew/bin/blender -b -P "$HERE/pose_rig_mpfb_v3.py" -- --pose-from-bvh "$M/$clip.bvh" --frame "$frame" --yaw "$yaw" \
    --gender 1.0 --label "$label" 2>&1 | grep -E "visible|WARN|Error|Traceback" | sed "s/^/$label: /"
done <<EOF
08_05 0 0 tpose_check
08_05 242 0 stride
14_07 1922 0 reach_up
15_06 1646 0 reach_forward
13_04 2114 0 seated
69_70 362 0 squat
15_06 1646 70 reach_forward_turned
EOF
