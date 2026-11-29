#!/bin/sh
# Figure Rig, 2026-11-29: the reach's right arm. Loudon, 2026-11-29: "the rght arm pose is odd".
# On 2026-11-15 the whole lift was put on one bone (upperarm01.R, Z -120). Here the same lift is
# shared along the chain (clavicle, shoulder01, upperarm01), with and without a lean forward and
# a bent elbow. Legs and left arm unchanged. Run from the palace root.
HERE="Shop/Figure Rig/proofs/2026-11-29-reach-arm"
BASE='"spine03":[6,0,0],"spine02":[4,0,0],"upperleg01.L":[-40,0,6],"lowerleg01.L":[55,0,0],"foot.L":[-14,0,0],"upperleg01.R":[22,0,-8],"lowerleg01.R":[18,0,0],"foot.R":[-8,0,0],"upperarm01.L":[0,0,-30],"lowerarm01.L":[-40,0,0]'
while IFS='|' read -r label arm; do
  [ -z "$label" ] && continue
  /opt/homebrew/bin/blender -b -P "$HERE/pose_rig_mpfb_v3.py" -- --pose-json "{$BASE,$arm}" --gender 1.0 --label "$label" 2>&1 \
    | grep -E "visible|WARN|Error" | sed "s/^/$label: /"
done <<EOF
v0_one_bone|"upperarm01.R":[0,0,-120],"lowerarm01.R":[-10,0,0]
v1_shared|"clavicle.R":[0,0,-15],"shoulder01.R":[0,0,-25],"upperarm01.R":[0,0,-80],"lowerarm01.R":[-10,0,0]
v2_shared_more_shoulder|"clavicle.R":[0,0,-25],"shoulder01.R":[0,0,-35],"upperarm01.R":[0,0,-60],"lowerarm01.R":[-10,0,0]
v3_shared_xplus|"clavicle.R":[0,0,-15],"shoulder01.R":[0,0,-25],"upperarm01.R":[30,0,-80],"lowerarm01.R":[-25,0,0]
v4_shared_xminus|"clavicle.R":[0,0,-15],"shoulder01.R":[0,0,-25],"upperarm01.R":[-30,0,-80],"lowerarm01.R":[-25,0,0]
EOF
