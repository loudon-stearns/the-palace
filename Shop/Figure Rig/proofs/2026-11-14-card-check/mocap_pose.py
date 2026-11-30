"""mocap_pose.py — Figure Rig, 2026-11-29. Put one frame of recorded human movement on the MPFB body.

Loudon, 2026-11-29: "lets work from real human poses". A CMU motion-capture clip (cgspeed's BVH
conversion) is imported beside the body. cgspeed's frame 0 is a T-pose it added; MPFB ships its own
T-pose for the default rig. For each body segment, the rotation the recorded body made away from
its T is applied, in world space, to this rig's T. The rig stays `default`, so the 18 OpenPose
keypoints are read exactly as before. The method is a research agent's
(research.md, section 5); this file is that method made to run.

Only rotations cross. The hips' travel is dropped and the feet are put on the ground.
CMU does not key the collarbones, hands or fingers.

Used by pose_rig_mpfb_v3.py (--pose-from-bvh FILE --frame N [--yaw DEG]); also:
  blender -b -P mocap_pose.py -- --scan FILE      prints a table of candidate frames, renders nothing
Data: _tools/mocap/cmu/ (gitignored; manifest.json beside this file says where each file came from).
"The data used in this project was obtained from mocap.cs.cmu.edu. The database was created with
funding from NSF EIA-0196217."
"""
import bpy, json, math, os, sys
from mathutils import Matrix, Vector

CMU_TO_DEFAULT = {   # recorded segment -> default-rig bones that carry the same body segment
    "Hips": ["root"], "LowerBack": ["spine05", "spine04"], "Spine": ["spine03", "spine02"],
    "Spine1": ["spine01"], "Neck": ["neck01", "neck02"], "Neck1": ["neck03"], "Head": ["head"],
    "LeftShoulder": ["clavicle.L", "shoulder01.L"], "LeftArm": ["upperarm01.L", "upperarm02.L"],
    "LeftForeArm": ["lowerarm01.L", "lowerarm02.L"], "LeftHand": ["wrist.L"],
    "RightShoulder": ["clavicle.R", "shoulder01.R"], "RightArm": ["upperarm01.R", "upperarm02.R"],
    "RightForeArm": ["lowerarm01.R", "lowerarm02.R"], "RightHand": ["wrist.R"],
    "LeftUpLeg": ["upperleg01.L", "upperleg02.L"], "LeftLeg": ["lowerleg01.L", "lowerleg02.L"],
    "LeftFoot": ["foot.L"], "RightUpLeg": ["upperleg01.R", "upperleg02.R"],
    "RightLeg": ["lowerleg01.R", "lowerleg02.R"], "RightFoot": ["foot.R"],
}

def _wrot(obj, pb): return (obj.matrix_world @ pb.matrix).to_3x3().normalized()
def _whead(obj, n): return obj.matrix_world @ obj.pose.bones[n].head
def _depth(b):
    d = 0
    while b.parent: b, d = b.parent, d + 1
    return d
def _snap(obj, names):
    bpy.context.view_layer.update()
    return {n: _wrot(obj, obj.pose.bones[n]) for n in names if n in obj.pose.bones}
def _heading(v): return math.atan2(v.y, v.x)

def mpfb_tpose(arm):
    """MPFB's own T-pose for the default rig (the rig rests in an A-pose with bent elbows)."""
    from bl_ext.user_default.mpfb.services.rigservice import RigService
    from bl_ext.user_default.mpfb.services.locationservice import LocationService
    p = os.path.join(LocationService.get_mpfb_data("poses"), "default_fk", "t-pose.json")
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode='POSE')
    RigService.set_pose_from_dict(arm, json.load(open(p)))
    bpy.ops.object.mode_set(mode='OBJECT'); bpy.context.view_layer.update()

def import_bvh(path):
    before = set(bpy.data.objects)
    bpy.ops.import_anim.bvh(filepath=path, axis_forward='-Z', axis_up='Y', rotate_mode='NATIVE',
                            frame_start=1, use_fps_scale=False, update_scene_duration=True)
    new = [o for o in bpy.data.objects if o not in before and o.type == 'ARMATURE']
    return new[0]

def _region_low(body, prefixes, min_w=0.3):
    """Lowest world z (and the points) of the visible mesh weighted to bones whose names start with `prefixes`."""
    dg = bpy.context.evaluated_depsgraph_get(); ob = body.evaluated_get(dg); me = ob.data
    idx = {g.index for g in body.vertex_groups if g.name.startswith(prefixes)}
    pts = [ob.matrix_world @ v.co for v in me.vertices if any(g.group in idx and g.weight >= min_w for g in v.groups)]
    return (min(p.z for p in pts) if pts else None), pts

def foot_low(body, side):
    """Lowest point of one foot, toes included: side is 'L' or 'R'."""
    dg = bpy.context.evaluated_depsgraph_get(); ob = body.evaluated_get(dg); me = ob.data
    idx = {g.index for g in body.vertex_groups if g.name.endswith("." + side) and g.name.startswith(("foot", "toe"))}
    zs = [(ob.matrix_world @ v.co).z for v in me.vertices if any(g.group in idx and g.weight >= 0.3 for g in v.groups)]
    return min(zs)

def _raise_foot(tgt, side, dz):
    """Lift one ankle by dz with a two-joint IK (hip and knee bend; the twist bones stay locked),
    then give the foot back the tilt it had, so a flat foot stays flat."""
    chain = [f"upperleg01.{side}", f"upperleg02.{side}", f"lowerleg01.{side}", f"lowerleg02.{side}"]
    foot = tgt.pose.bones[f"foot.{side}"]
    bpy.context.view_layer.update()
    foot_rot = (tgt.matrix_world @ foot.matrix).to_3x3().normalized()
    goal = tgt.matrix_world @ foot.head + Vector((0, 0, dz))
    e = bpy.data.objects.new(f"ik_goal_{side}", None); bpy.context.collection.objects.link(e); e.location = goal
    tip = tgt.pose.bones[chain[-1]]
    for n in (chain[1], chain[3]):
        b = tgt.pose.bones[n]; b.lock_ik_x = b.lock_ik_y = b.lock_ik_z = True
    c = tip.constraints.new('IK'); c.target = e; c.chain_count = 4; c.use_tail = True; c.iterations = 200
    bpy.context.view_layer.update()
    mats = [(n, tgt.pose.bones[n].matrix.copy()) for n in chain]
    tip.constraints.remove(c); bpy.data.objects.remove(e, do_unlink=True)
    for n, m in mats:
        tgt.pose.bones[n].matrix = m; bpy.context.view_layer.update()
    inv = tgt.matrix_world.to_3x3().inverted()
    foot.matrix = Matrix.LocRotScale(foot.matrix.to_translation(), (inv @ foot_rot).to_quaternion(), Vector((1, 1, 1)))
    bpy.context.view_layer.update()

def add_seat(body, tgt, size=0.34):
    """A plain box under the pelvis, its top where the body's underside is: what the sitter was sitting on."""
    low, pts = _region_low(body, ("pelvis", "root"))
    if low is None or low < 0.08: return None
    under = [p for p in pts if p.z < low + 0.03]
    cx = sum(p.x for p in under) / len(under); cy = sum(p.y for p in under) / len(under)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(cx, cy, low / 2))
    seat = bpy.context.object; seat.name = "seat"; seat.scale = (size, size, low)
    bpy.context.view_layer.update()
    return {"top_m": round(low, 4), "centre": [round(cx, 3), round(cy, 3)], "size_m": size}

def retarget(body, tgt, bvh, frame, yaw_deg=0.0, plant=True, report=None):
    """Pose `tgt` (an MPFB default rig, at rest) from frame `frame` of `bvh`. Frame 0 is the T-pose."""
    mpfb_tpose(tgt)
    targets = [t for ts in CMU_TO_DEFAULT.values() for t in ts]
    missing = [t for t in targets if t not in tgt.pose.bones]
    if missing: print("  WARN mocap: rig lacks", missing)
    tgt_ref = _snap(tgt, targets)
    src = import_bvh(bvh); sc = bpy.context.scene
    sc.frame_set(1); bpy.context.view_layer.update()
    # face the recorded body the way the rig faces, from the shoulder line at the T frame
    s_across = _whead(src, "LeftArm") - _whead(src, "RightArm")
    t_across = _whead(tgt, "upperarm01.L") - _whead(tgt, "upperarm01.R")
    src.rotation_mode = 'XYZ'
    src.rotation_euler.z += _heading(t_across) - _heading(s_across)
    src_ref = _snap(src, CMU_TO_DEFAULT)
    # How long the recording's legs are, from its T-pose; and where its floor is, from the clip itself:
    # the lowest each ankle and each toe joint ever gets. (The T-pose frame is no guide to the floor:
    # cgspeed puts it at the origin, not standing where the mover stood.)
    leg_src = _whead(src, "LeftUpLeg").z - _whead(src, "LeftFoot").z
    JOINTS = (("L", "LeftFoot", "LeftToeBase"), ("R", "RightFoot", "RightToeBase"))
    act = src.animation_data.action
    last = int(act.frame_range[1])
    floor_ankle, floor_toe = 1e9, 1e9
    for f in range(3, last + 1, 6):
        sc.frame_set(f); bpy.context.view_layer.update()
        for _, n, t in JOINTS:
            floor_ankle = min(floor_ankle, _whead(src, n).z); floor_toe = min(floor_toe, _whead(src, t).z)
    feet_T = {s: (floor_ankle, floor_toe) for s, _, _ in JOINTS}
    # how fast each foot is moving around this frame: 6 frames either side, 0.1 s at 120 frames a second
    def _pos():
        bpy.context.view_layer.update()
        return {s: (_whead(src, n).copy(), _whead(src, t).copy()) for s, n, t in JOINTS}
    sc.frame_set(max(2, frame + 1 - 6)); a0 = _pos()
    sc.frame_set(min(last, frame + 1 + 6)); a1 = _pos()
    speed = {s: round(min((a1[s][0] - a0[s][0]).length, (a1[s][1] - a0[s][1]).length) / 0.1 / leg_src, 2) for s, _, _ in JOINTS}
    sc.frame_set(frame + 1)
    src_now = _snap(src, CMU_TO_DEFAULT)
    # A foot counts as planted when it is both low and still: its ankle or toe joint within 0.17 leg
    # lengths of the lowest that joint gets in the clip, and moving under 1.2 leg lengths a second (a swinging foot in a walk moves four or five; a foot
    # rolling from heel to toe in a stride moves about one).
    # Height alone is too loose by a few centimetres (a heel strike, a toe-off and a flat foot all differ).
    lift = {s: (round((_whead(src, n).z - feet_T[s][0]) / leg_src, 3), round((_whead(src, t).z - feet_T[s][1]) / leg_src, 3))
            for s, n, t in (("L", "LeftFoot", "LeftToeBase"), ("R", "RightFoot", "RightToeBase"))}
    planted = [s for s in ("L", "R") if min(lift[s]) < 0.17 and speed[s] < 1.2]
    # cancel the mover's heading at this frame, so the figure faces as the rig did; then an asked-for turn
    D_hips = src_now["Hips"] @ src_ref["Hips"].inverted()
    fwd = D_hips @ Vector((0, -1, 0))
    yaw_fix = Matrix.Rotation(_heading(Vector((0, -1, 0))) - _heading(Vector((fwd.x, fwd.y, 0))) + math.radians(yaw_deg), 3, 'Z')
    jobs = []
    for s, ts in CMU_TO_DEFAULT.items():
        if s not in src_now: print("  WARN mocap: clip lacks", s); continue
        D = yaw_fix @ (src_now[s] @ src_ref[s].inverted())
        for t in ts:
            if t in tgt.pose.bones: jobs.append((_depth(tgt.data.bones[t]), t, D))
    jobs.sort(key=lambda j: j[0])                 # parents before children
    inv = tgt.matrix_world.to_3x3().inverted()
    for _, t, D in jobs:
        bpy.context.view_layer.update()
        pb = tgt.pose.bones[t]
        R = inv @ (D @ tgt_ref[t])
        pb.matrix = Matrix.LocRotScale(pb.matrix.to_translation(), R.to_quaternion(), Vector((1, 1, 1)))
    bpy.context.view_layer.update()
    bpy.data.objects.remove(src, do_unlink=True)
    # ground. Before 2026-11-29 evening: drop the figure so its lowest point is at z = 0, which leaves a
    # second planted foot floating. Now: every foot the recording had planted is put on the ground. The
    # body is set down until its HIGHEST planted foot touches; a planted foot that then sits below the
    # ground is lifted back to it by bending its own hip and knee (a leg can always shorten; it cannot
    # always lengthen).
    def lowest():
        dg = bpy.context.evaluated_depsgraph_get(); me = body.evaluated_get(dg)
        return min((body.matrix_world @ v.co).z for v in me.data.vertices)
    info = {"recorded_foot_lift_leg_lengths": lift, "recorded_foot_speed_leg_lengths_per_s": speed, "planted_in_recording": planted, "plant": bool(plant)}
    if plant and planted:
        lows = {s: foot_low(body, s) for s in planted}
        info["foot_low_before_m"] = {s: round(z, 4) for s, z in lows.items()}
        tgt.location.z -= max(lows.values()); bpy.context.view_layer.update()
        for s in ("L", "R"):                        # planted feet come up to the floor; no foot stays under it
            for _ in range(3):                      # the IK lands close; a second pass closes the rest
                z = foot_low(body, s)
                if z > -0.004: break
                _raise_foot(tgt, s, -z)
        info["foot_low_after_m"] = {s: round(foot_low(body, s), 4) for s in ("L", "R")}
        info["lowest_point_after_m"] = round(lowest(), 4)
    else:
        tgt.location.z -= lowest(); bpy.context.view_layer.update()
        info["foot_low_after_m"] = {s: round(foot_low(body, s), 4) for s in ("L", "R")}
    if report is not None: report.update(info)
    return {pb.name: [round(math.degrees(a), 3) for a in pb.matrix_basis.to_euler('XYZ')]
            for pb in tgt.pose.bones if pb.name in set(targets)}

def scan(bvh, step=12):
    """Candidate frames, from the recorded joints alone: no body, no render. Heights in the clip's own units."""
    for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
    src = import_bvh(bvh); sc = bpy.context.scene
    n = int(sc.frame_end) - 1
    sc.frame_set(1); bpy.context.view_layer.update()
    P = lambda b: _whead(src, b)
    hips0 = P("Hips").z; floor = min(P("LeftFoot").z, P("RightFoot").z); leg = hips0 - floor
    rows = []
    for f in range(2, n, step):
        sc.frame_set(f + 1); bpy.context.view_layer.update()
        lf, rf, lh, rh, hp = P("LeftFoot"), P("RightFoot"), P("LeftHand"), P("RightHand"), P("Hips")
        rows.append(dict(frame=f, hand_high=round((max(lh.z, rh.z) - floor) / leg, 2), hips=round((hp.z - floor) / leg, 2),
                         feet_apart=round((Vector((lf.x - rf.x, lf.y - rf.y, 0))).length / leg, 2),
                         foot_low=round((min(lf.z, rf.z) - floor) / leg, 2), foot_high=round((max(lf.z, rf.z) - floor) / leg, 2),
                         hand_out=round(max((Vector((lh.x - hp.x, lh.y - hp.y, 0))).length, (Vector((rh.x - hp.x, rh.y - hp.y, 0))).length) / leg, 2)))
    print("SCAN", os.path.basename(bvh), "frames", n, "(units: leg lengths; floor = the T-pose's feet)")
    for key, rev in (("hand_high", True), ("hand_out", True), ("feet_apart", True), ("hips", False)):
        top = sorted(rows, key=lambda r: r[key], reverse=rev)[:4]
        print("  by", key, [(r["frame"], r[key], "foot_low", r["foot_low"], "hips", r["hips"]) for r in top])
    return rows

if __name__ == "__main__":
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(argv) >= 2 and argv[0] == "--scan":
        for f in argv[1:]: scan(f)
