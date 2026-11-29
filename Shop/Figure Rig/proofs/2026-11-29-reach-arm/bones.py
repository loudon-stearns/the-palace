# list the default rig's right-arm chain with parents and rest directions (run inside Blender)
import bpy, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pose_rig_mpfb_v3 as R
class A: gender=1.0; age=0.5; muscle=0.5; weight=0.5; height=0.55
R.enable_mpfb(); R.clear_scene(); bm, arm = R.make_human(A)
for b in arm.data.bones:
    n=b.name
    if n.endswith(".R") and any(k in n for k in ("clav","should","upperarm","lowerarm","wrist")):
        d=(b.tail_local-b.head_local).normalized()
        print("BONE", n, "| parent", b.parent.name if b.parent else None, "| dir", [round(x,2) for x in d], "| len", round(b.length,3))
