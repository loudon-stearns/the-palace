#!/bin/sh
# Figure Rig, 2026-11-29: the depth plate's range fitted to the figure, against the old fixed 2.0 to 5.5 m.
# Loudon, 2026-11-29, of the 2026-11-15 reach: "your depth shows the entire body at basically a single depth,
# refning the depth range around the figure would help resolve the pose properly".
# Same reach pose, same two bodies, each rendered with --depth-range fixed and fit; and a third body pushed
# to the ends of the dials, because he asked for "a more dramatic difference".
# Run from the palace root (main checkout). A maker who can do better another way does so, and leaves the
# comparison on the scroll.
HERE="Shop/Figure Rig/proofs/2026-11-29-depth-fit"
MAIN="$(cd "$(git rev-parse --path-format=absolute --git-common-dir)/.." && pwd)"
REACH='{"spine03":[6,0,0],"spine02":[4,0,0],
 "upperleg01.L":[-40,0,6],"lowerleg01.L":[55,0,0],"foot.L":[-14,0,0],
 "upperleg01.R":[22,0,-8],"lowerleg01.R":[18,0,0],"foot.R":[-8,0,0],
 "upperarm01.R":[0,0,-120],"lowerarm01.R":[-10,0,0],
 "upperarm01.L":[0,0,-30],"lowerarm01.L":[-40,0,0]}'
# gender age weight muscle height label
while read -r g a w m h label; do
  for mode in fixed fit; do
    /usr/bin/time -p /opt/homebrew/bin/blender -b -P "$HERE/pose_rig_mpfb_v3.py" -- \
      --pose-json "$REACH" --gender "$g" --age "$a" --weight "$w" --muscle "$m" --height "$h" \
      --depth-range "$mode" --label "${label}_${mode}" 2>&1 \
      | grep -E "===|visible|depth span|Error|^real" || exit 1
  done
done <<EOF
1.0 0.5 0.5 0.5 0.55 reach_male
0.0 0.875 0.85 0.5 0.55 reach_female_older_heavier
0.0 1.0 1.0 0.15 0.25 reach_female_old_heavy_short
EOF
