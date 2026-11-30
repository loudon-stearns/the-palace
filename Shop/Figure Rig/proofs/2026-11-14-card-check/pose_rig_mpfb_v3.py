"""
BLUELINE — Figure Rig, Blender half — MPFB2 NATIVE PIPELINE edition (v3).

THE REBUILD (2026-06-30). v1/v2 force-fit MakeHuman's CC0 base.obj onto a hand-built
FK rig (BONES_DEF) and skinned it with envelope (v1) or a Python proximity-weight +
inner-thigh-seam-split hack (v2). That masked-but-never-fixed the core defect: the
skeleton did not line up with the skin, the legs fused into a skirt, and there was no
real bind. v3 stops force-fitting. It generates the mesh AND its matched skeleton
TOGETHER with MPFB2's own pipeline:

  HumanService.create_human(macro_detail_dict)         # parametric body (gender/age/...)
  HumanService.add_builtin_rig(bm,"default",            # MPFB's own 163-bone rig,
                               import_weights=True)      # with its OWN imported weights

This gives a clean weighted ARMATURE deform (legs stay separated under pose — verified
4.2cm gap in a hard stride) and parametric variation for free: male/female/young/old
are a one-line edit to the macro dict, exposed here as CLI flags.

WHAT IS KEPT (the proven seam): the 18-canonical-OpenPose projection (drawn downstream
by draw_openpose.py with the real comfyui_controlnet_aux draw_bodypose), the keypoints.json
format, the shared camera, Freestyle ink, the depth material, and the D2 redraw recipe.
Only the body+skeleton SOURCE changed — and the OpenPose keypoints are now read from the
MPFB rig's own bone heads/tails via a name map (OPENPOSE_BONE_MAP).

Requires MPFB2 (v2.0.17, blender_version_min 4.2.0) installed as a Blender extension at
  ~/Library/Application Support/Blender/<ver>/extensions/user_default/mpfb
Verified on Blender 5.1.2 / Mac MPS, 2026-06-30.

GOTCHA: do NOT pass --factory-startup (it disables the MPFB addon). Run:
  blender -b -P pose_rig_mpfb_v3.py -- --pose B --gender 1.0 --age 0.25 --label B_male
  blender -b -P pose_rig_mpfb_v3.py -- --pose B --gender 0.0 --age 0.25 --label B_female

Outputs: renders/mpfb-v3/pose_<label>/{ink_plate,depth_plate}.png + keypoints.json
"""
import bpy, math, os, sys, json, argparse, mathutils

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_BASE   = os.path.join(SCRIPT_DIR, "renders", "mpfb-v3")
RES        = (832, 1040)

MPFB_MODULE = "bl_ext.user_default.mpfb"

# ---- camera (shared by all three plates) ----------------------------------------
# Look-at framing tuned for MPFB's ~1.66m default body (v2's fixed-rotation camera
# was set for a 1.96m figure and left the subject small/high in frame — a larger
# subject conditions the gen-AI redraw better). Aims at mid-body; all three plates
# share this exact camera so ink/depth/openpose register.
CAM_LOC    = (1.45, -2.75, 1.05)
CAM_TARGET = (0.0, 0.0, 0.92)
CAM_LENS   = 40

# ---- OpenPose keypoint → MPFB default-rig bone map ------------------------------
# 18 canonical OpenPose keypoints. Index order IS the controlnet_aux limbSeq order:
#   0 nose, 1 neck, 2 RShoulder, 3 RElbow, 4 RWrist, 5 LShoulder, 6 LElbow, 7 LWrist,
#   8 RHip, 9 RKnee, 10 RAnkle, 11 LHip, 12 LKnee, 13 LAnkle, 14 REye, 15 LEye,
#   16 REar, 17 LEar.  (R = subject's right = world -X in MakeHuman convention.)
# Each entry: (bone_name, "head"|"tail"). nose + eyes/ears are derived from the head
# bone's posed frame below, not from this map.
OPENPOSE_BONE_MAP = {
    1:  ("neck01",     "head"),
    2:  ("upperarm01.R", "head"),
    3:  ("lowerarm01.R", "head"),
    4:  ("wrist.R",    "head"),
    5:  ("upperarm01.L", "head"),
    6:  ("lowerarm01.L", "head"),
    7:  ("wrist.L",    "head"),
    8:  ("upperleg01.R", "head"),
    9:  ("lowerleg01.R", "head"),
    10: ("foot.R",     "head"),
    11: ("upperleg01.L", "head"),
    12: ("lowerleg01.L", "head"),
    13: ("foot.L",     "head"),
}

# ---- pose definitions (local XYZ-Euler degrees on MPFB default-rig bones) --------
# Verified convention on this rig: upperleg/lowerleg local-X = sagittal swing
# (negative = forward), local-Z = abduction (spread). Arms local-Z swings the arm
# up/down from the rest pose. Kept deliberately simple; legs are the load-bearing proof.
# 2026-11-29: the rest pose is NOT a T. The default rig rests in an A-pose, upper arm about
# 45 to 49 degrees below level, with the forearm already bent forward at the elbow; MPFB's own
# data/poses/default_fk/t-pose.json lifts and straightens it to reach a T. This comment said
# "from the T-rest" until then, so typed arm angles were reasoned from a rest the rig lacks.
POSE_A = {  # action crouch — weight forward, knees bent, both arms raised
    "spine03": (8, 0, 0), "spine02": (6, 0, 0),
    "upperleg01.L": (-48, 0, 9),  "lowerleg01.L": (72, 0, 0), "foot.L": (-18, 0, 0),
    "upperleg01.R": (-18, 0, -9), "lowerleg01.R": (42, 0, 0), "foot.R": (-12, 0, 0),
    "upperarm01.L": (0, 0, -95), "lowerarm01.L": (-35, 0, 0),
    "upperarm01.R": (0, 0, 95),  "lowerarm01.R": (-35, 0, 0),
}
POSE_B = {  # walking stride — legs split sagittally + slight abduction
    "upperleg01.L": (-35, 0, 8),  "lowerleg01.L": (20, 0, 0), "foot.L": (-10, 0, 0),
    "upperleg01.R": (35, 0, -8),  "lowerleg01.R": (12, 0, 0), "foot.R": (-8, 0, 0),
    "upperarm01.L": (0, 0, -28), "lowerarm01.L": (-20, 0, 0),
    "upperarm01.R": (0, 0, 22),  "lowerarm01.R": (-12, 0, 0),
}
POSE_C = {  # standing, thighs spread, arms out — clean separated-leg reference
    "upperleg01.L": (0, 0, 14), "upperleg01.R": (0, 0, -14),
    "foot.L": (-6, 0, 0), "foot.R": (-6, 0, 0),
    "upperarm01.L": (0, 0, -55), "upperarm01.R": (0, 0, 55),
}
ALL_POSES = {"A": POSE_A, "B": POSE_B, "C": POSE_C}


# ---- args -----------------------------------------------------------------------
def parse_args():
    argv = sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
    p = argparse.ArgumentParser()
    p.add_argument("--pose", default="B")
    p.add_argument("--pose-json", default=None, help='{"upperleg01.L":[-35,0,8],...}')
    p.add_argument("--label", default=None)
    # 2026-11-29: a pose taken from recorded human movement (mocap_pose.py beside this file)
    p.add_argument("--pose-from-bvh", default=None, help="a CMU (cgspeed) BVH; with --frame")
    p.add_argument("--frame", type=int, default=0, help="frame of the BVH; 0 is its T-pose")
    p.add_argument("--yaw", type=float, default=0.0, help="turn the figure, degrees, after its heading is cancelled")
    p.add_argument("--fill", type=float, default=0.82,
                   help="share of the frame the figure fills on its tighter side (0 = the old framing, about half)")
    p.add_argument("--one-brush", action="store_true", help="old ink: one line weight for the whole body, hands and toes included")
    p.add_argument("--no-plant", action="store_true", help="old ground rule: lowest point to the floor, feet not planted")
    p.add_argument("--seat", action="store_true", help="put a plain box under the pelvis, for a pose recorded sitting")
    # parametric body (macro detail) — male/female/young/old come from here
    p.add_argument("--gender", type=float, default=0.5)  # 0=female 1=male (MPFB macro.json; fixed 2026-11-14)
    p.add_argument("--age",    type=float, default=0.5)  # 0=baby .25=young 1=old
    p.add_argument("--muscle", type=float, default=0.5)
    p.add_argument("--weight", type=float, default=0.5)
    p.add_argument("--height", type=float, default=0.55)
    p.add_argument("--race", choices=("mix", "asian", "caucasian", "african"), default="mix",
                   help="MPFB's race dial; mix is its even blend, which the figure's words then leave unsaid")
    # 2026-11-29: the depth plate's range. "fit" spans the posed figure's own nearest and
    # farthest point from the camera; "fixed" is the old 2.0 to 5.5 m, kept for comparison.
    p.add_argument("--depth-range", choices=("fit", "fixed"), default="fit")
    p.add_argument("--depth-headroom", type=float, default=0.15,
                   help="share of the grey scale, at the white end, kept for ground nearer than the figure (0 = none: such ground clips to white)")
    p.add_argument("--depth-floor", type=float, default=0.12,
                   help="grey the figure's farthest point gets under fit (0 = black); above 0 keeps it off the background")
    return p.parse_args(argv)


# ---- MPFB native human + rig ----------------------------------------------------
def enable_mpfb():
    import addon_utils
    addon_utils.enable(MPFB_MODULE, default_set=True, persistent=True)

def clear_scene():
    # Do NOT use --factory-startup / read_factory_settings — that disables MPFB.
    # Remove every object from the default scene instead.
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete()
    for coll in (bpy.data.meshes, bpy.data.armatures, bpy.data.materials):
        for blk in list(coll):
            if blk.users == 0:
                coll.remove(blk)

def make_human(a):
    from bl_ext.user_default.mpfb.services.humanservice import HumanService
    macro = {
        "gender": a.gender, "age": a.age, "muscle": a.muscle, "weight": a.weight,
        "proportions": 0.5, "height": a.height, "cupsize": 0.5, "firmness": 0.5,
        "race": ({"asian": 0.33, "caucasian": 0.34, "african": 0.33} if getattr(a, "race", "mix") == "mix"
                 else {k: (1.0 if k == a.race else 0.0) for k in ("asian", "caucasian", "african")}),
    }
    bm = HumanService.create_human(macro_detail_dict=macro)
    arm = HumanService.add_builtin_rig(bm, "default", import_weights=True)
    bpy.context.view_layer.update()
    print(f"  human: {len(bm.data.vertices)} verts | rig: {len(arm.data.bones)} bones "
          f"| gender={a.gender} age={a.age}")
    return bm, arm


def describe_figure(a):
    """2026-11-29: who the figure is, in plain words, from the same dials that built the body.
    Loudon, of the redraws: "in the future we need to be more specific with basic human details:
    age, sex, build, race, etc..." The generator was choosing these itself (a female chest on a
    body dialled male). The bands are this script's reading of MPFB's dials: age 0.19 is a child,
    0.5 a young adult, 1.0 old; gender 0 is female, 1 male; weight and muscle 0.5 are average."""
    age, g = a.age, a.gender
    child = age < 0.3
    sex = ("boy" if child else "man") if g > 0.65 else ("girl" if child else "woman") if g < 0.35 else ("child" if child else "person")
    band = ("small" if age < 0.12 else "young" if age < 0.3 else "teenage" if age < 0.42 else "young adult" if age < 0.6
            else "middle-aged" if age < 0.75 else "older" if age < 0.9 else "elderly")
    if child: band = "small" if age < 0.12 else "young"
    build = []
    if a.weight < 0.3: build.append("thin")
    elif a.weight > 0.7: build.append("heavy-set")
    if a.muscle > 0.7: build.append("muscular")
    elif a.muscle < 0.3 and a.weight <= 0.7: build.append("slight")
    if a.height < 0.35: build.append("short")
    elif a.height > 0.75: build.append("tall")
    race = {"asian": "East Asian", "caucasian": "white", "african": "Black"}.get(getattr(a, "race", "mix"))
    words = " ".join(x for x in (band, race, sex) if x)
    words = ("an " if words[0] in "aeiou" else "a ") + words
    words += ", " + (" and ".join(build) if build else "of average build")
    return {"words": words, "dials": {"gender": a.gender, "age": a.age, "weight": a.weight, "muscle": a.muscle,
                                      "height": a.height, "race": getattr(a, "race", "mix")}}


# ---- posing (local Euler) -------------------------------------------------------
def capture_head_frame(arm):
    """Capture the head bone's REST world frame, and the bone-LOCAL directions that
    point world-forward(-Y) / up(+Z) / subject-right(-X) at rest. After posing,
    facing = posed_head_matrix @ face_local — so the face tracks head turns."""
    bpy.context.view_layer.update()
    rest = (arm.matrix_world @ arm.pose.bones["head"].matrix).to_3x3()
    inv = rest.inverted()
    return {
        "face":  inv @ mathutils.Vector((0, -1, 0)),
        "up":    inv @ mathutils.Vector((0,  0, 1)),
        "right": inv @ mathutils.Vector((-1, 0, 0)),  # subject's right
    }

def apply_pose(arm, pd):
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode='POSE')
    for bn, r in pd.items():
        pb = arm.pose.bones.get(bn)
        if pb:
            pb.rotation_mode = 'XYZ'
            pb.rotation_euler = tuple(math.radians(x) for x in r)
        else:
            print(f"  WARN: pose bone not found: {bn}")
    bpy.ops.object.mode_set(mode='OBJECT')
    bpy.context.view_layer.update()


# ---- materials / world / render (keepers from v2) -------------------------------
def eevee():
    items = [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items]
    for c in ('BLENDER_EEVEE_NEXT', 'BLENDER_EEVEE'):
        if c in items:
            return c
    return items[0]

def set_world(v):
    w = bpy.data.worlds.new('W'); bpy.context.scene.world = w; w.use_nodes = True
    bg = w.node_tree.nodes.get('Background')
    bg.inputs['Color'].default_value = (v, v, v, 1)
    bg.inputs['Strength'].default_value = 1

def toon_mat():
    m = bpy.data.materials.new("toon"); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    d  = nt.nodes.new('ShaderNodeBsdfDiffuse');  d.inputs['Color'].default_value = (0.9, 0.9, 0.9, 1)
    s  = nt.nodes.new('ShaderNodeShaderToRGB')
    r  = nt.nodes.new('ShaderNodeValToRGB');     r.color_ramp.interpolation = 'CONSTANT'
    e  = r.color_ramp.elements
    e[0].position = 0;    e[0].color = (0.05, 0.05, 0.06, 1)
    e[1].position = 0.42; e[1].color = (0.96, 0.96, 0.96, 1)
    em = nt.nodes.new('ShaderNodeEmission')
    o  = nt.nodes.new('ShaderNodeOutputMaterial')
    nt.links.new(d.outputs['BSDF'],      s.inputs['Shader'])
    nt.links.new(s.outputs['Color'],     r.inputs['Fac'])
    nt.links.new(r.outputs['Color'],     em.inputs['Color'])
    nt.links.new(em.outputs['Emission'], o.inputs['Surface'])
    return m

def figure_depth_span(cam, body):
    """Nearest and farthest distance of the posed body from the camera plane, in metres
    (the same quantity the Camera Data node calls View Z Depth)."""
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    me = body.evaluated_get(dg)
    inv = cam.matrix_world.inverted()
    zs = [-(inv @ (body.matrix_world @ v.co)).z for v in me.data.vertices]
    return min(zs), max(zs)

def visible_depth_span(path, near, black_at):
    """Read a figure-only raw depth render back and return the nearest and farthest depth
    the camera actually sees on the figure (metres). Rim pixels, which antialiasing mixes
    with the black behind, are eroded away first."""
    import numpy as np
    img = bpy.data.images.load(path, check_existing=False)
    w, h = img.size
    g = np.array(img.pixels[:], dtype=np.float32).reshape(h, w, 4)[:, :, 0]
    bpy.data.images.remove(img)
    m = g > 0.02
    for _ in range(3):
        m = m & np.roll(m, 1, 0) & np.roll(m, -1, 0) & np.roll(m, 1, 1) & np.roll(m, -1, 1)
    v = g[m]
    z = near + (1.0 - v) * (black_at - near)      # undo the linear map
    lo, hi = np.percentile(z, [0.2, 99.8])
    return float(lo), float(hi), int(v.size)

def depth_mat_headroom(gnear, vnear, black_at, top):
    """Fitted depth with headroom: the figure's nearest visible point sits at `top`, not white,
    and ground nearer than the figure climbs from `top` to white at `gnear`, so it keeps a
    gradient instead of clipping. Two clamped ramps, added."""
    m = bpy.data.materials.new("depth_headroom"); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    cd = nt.nodes.new('ShaderNodeCameraData')
    def ramp(a, b, to_a, to_b):
        mr = nt.nodes.new('ShaderNodeMapRange'); mr.clamp = True
        mr.inputs['From Min'].default_value = a; mr.inputs['From Max'].default_value = b
        mr.inputs['To Min'].default_value = to_a; mr.inputs['To Max'].default_value = to_b
        nt.links.new(cd.outputs['View Z Depth'], mr.inputs['Value']); return mr
    fig = ramp(vnear, black_at, top, 0.0)
    gnd = ramp(gnear, vnear, 1.0 - top, 0.0)
    add = nt.nodes.new('ShaderNodeMath'); add.operation = 'ADD'
    nt.links.new(fig.outputs['Result'], add.inputs[0]); nt.links.new(gnd.outputs['Result'], add.inputs[1])
    em = nt.nodes.new('ShaderNodeEmission'); o = nt.nodes.new('ShaderNodeOutputMaterial')
    nt.links.new(add.outputs[0], em.inputs['Color']); nt.links.new(em.outputs['Emission'], o.inputs['Surface'])
    return m

def depth_mat(near=2.0, far=5.5, floor=0.0):
    m = bpy.data.materials.new("depth"); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    cd = nt.nodes.new('ShaderNodeCameraData')
    mr = nt.nodes.new('ShaderNodeMapRange')
    mr.inputs['From Min'].default_value = near; mr.inputs['From Max'].default_value = far
    mr.inputs['To Min'].default_value  = 1.0; mr.inputs['To Max'].default_value  = floor
    mr.clamp = True
    em = nt.nodes.new('ShaderNodeEmission')
    o  = nt.nodes.new('ShaderNodeOutputMaterial')
    nt.links.new(cd.outputs['View Z Depth'], mr.inputs['Value'])
    nt.links.new(mr.outputs['Result'],       em.inputs['Color'])
    nt.links.new(em.outputs['Emission'],      o.inputs['Surface'])
    return m

def add_lights():
    for nm, e, rot in (("Key", 5.5, (48, 15, -40)), ("Rim", 1.8, (52, -12, 140))):
        d = bpy.data.lights.new(nm, 'SUN'); d.energy = e
        o = bpy.data.objects.new(nm, d); bpy.context.collection.objects.link(o)
        o.rotation_euler = tuple(math.radians(a) for a in rot)

def add_camera():
    cd = bpy.data.cameras.new('Cam'); cd.lens = CAM_LENS
    c  = bpy.data.objects.new('Cam', cd); bpy.context.collection.objects.link(c)
    c.location = CAM_LOC
    direction = mathutils.Vector(CAM_TARGET) - mathutils.Vector(CAM_LOC)
    c.rotation_euler = direction.to_track_quat('-Z', 'Y').to_euler()
    bpy.context.scene.camera = c; return c

def frame_camera(cam, body, margin=1.12):
    """Height-adaptive framing: aim the hero-diagonal camera at the posed body's
    bbox center, at a distance that fits its extent. Keeps children and adults both
    well-framed (a fixed camera tuned for 1.66m leaves a 1.1m child tiny/low)."""
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    me = body.evaluated_get(dg)
    pts = [body.matrix_world @ v.co for v in me.data.vertices]
    xs = [p.x for p in pts]; ys = [p.y for p in pts]; zs = [p.z for p in pts]
    center = mathutils.Vector(((min(xs)+max(xs))/2, (min(ys)+max(ys))/2, (min(zs)+max(zs))/2))
    extent = max(max(zs)-min(zs), (max(xs)-min(xs))*1.25, (max(ys)-min(ys))*1.25)
    # hero-diagonal direction, calibrated k≈1.9 (adult 1.66m → ~3.1m looked right)
    d = (mathutils.Vector(CAM_LOC) - mathutils.Vector(CAM_TARGET)).normalized()
    cam.location = center + d * (extent * 1.9 * margin)
    cam.rotation_euler = (center - cam.location).to_track_quat('-Z', 'Y').to_euler()

def fit_camera(cam, body, fill=0.82, passes=4):
    """2026-11-29: frame by what the camera sees. frame_camera() above sizes the shot from the body's
    box in world axes, which left a figure about half the frame's height. This keeps its viewing
    direction, then moves the camera along it and re-aims until the figure's own outline, projected,
    fills `fill` of the frame on its tighter side and sits centred."""
    from bpy_extras.object_utils import world_to_camera_view
    sc = bpy.context.scene
    sc.render.resolution_x, sc.render.resolution_y = RES
    for _ in range(passes):
        bpy.context.view_layer.update()
        dg = bpy.context.evaluated_depsgraph_get(); ob = body.evaluated_get(dg)
        pts = [ob.matrix_world @ v.co for v in ob.data.vertices]
        ndc = [world_to_camera_view(sc, cam, p) for p in pts]
        x0, x1 = min(n.x for n in ndc), max(n.x for n in ndc); y0, y1 = min(n.y for n in ndc), max(n.y for n in ndc)
        frac = max(x1 - x0, y1 - y0)
        fwd = cam.matrix_world.to_quaternion() @ mathutils.Vector((0, 0, -1))
        centre = sum(pts, mathutils.Vector()) / len(pts)
        dist = (centre - cam.location).dot(fwd)
        # shift so the outline's centre is the frame's centre: move the camera sideways and up by the offset at that depth
        right = cam.matrix_world.to_quaternion() @ mathutils.Vector((1, 0, 0))
        up = cam.matrix_world.to_quaternion() @ mathutils.Vector((0, 1, 0))
        half_w = dist * (cam.data.sensor_width / 2) / cam.data.lens * (RES[0] / max(RES)); half_h = half_w * RES[1] / RES[0]
        cam.location += right * (((x0 + x1) / 2 - 0.5) * 2 * half_w) + up * (((y0 + y1) / 2 - 0.5) * 2 * half_h)
        cam.location += fwd * (dist * (1 - frac / fill))
    bpy.context.view_layer.update()

def add_ground(mat):
    bpy.ops.mesh.primitive_plane_add(size=20, location=(0, 0, -0.01))
    g = bpy.context.active_object
    g.data.materials.clear(); g.data.materials.append(mat)

def configure_freestyle():
    sc = bpy.context.scene; sc.render.use_freestyle = True
    sc.render.line_thickness_mode = 'ABSOLUTE'
    vl = sc.view_layers[0]; vl.use_freestyle = True
    fs = vl.freestyle_settings
    if len(fs.linesets) == 0:
        fs.linesets.new('LS')
    ls = fs.linesets[0]; ls.linestyle = bpy.data.linestyles.new('Ink')
    for at, v in (('select_silhouette', True), ('select_border', True),
                  ('select_crease', True), ('select_external_contour', True)):
        try: setattr(ls, at, v)
        except Exception: pass
    try: fs.crease_angle = math.radians(134)
    except Exception: pass
    st = ls.linestyle; st.color = (0, 0, 0); st.thickness = 2.8; st.use_chaining = True
    try: st.chaining = 'PLAIN'
    except Exception: pass
    g = st.geometry_modifiers
    try: g.new(name='samp', type='SAMPLING'); g[-1].sampling = 3.0
    except Exception: pass
    try: g.new(name='bz', type='BEZIER_CURVE'); g[-1].error = 2.5
    except Exception: pass
    t = st.thickness_modifiers
    try:
        t.new(name='c', type='CALLIGRAPHY'); cm = t[-1]
        cm.orientation = math.radians(38); cm.thickness_min = 0.8; cm.thickness_max = 7.0
    except Exception: pass

FINE_PREFIXES = ("finger", "metacarpal", "wrist", "toe")

def fine_line_on_extremities(body):
    """2026-11-29: hands and toes get their own, thinner ink line. One brush for the whole body
    (up to 7 px) is wider than a finger, so a hand inked as a black knot. Faces weighted to the
    finger, metacarpal, wrist and toe bones are given a Freestyle face mark; the main line set
    leaves marked faces out, and a second, fine one draws only them."""
    idx = {g.index for g in body.vertex_groups if g.name.startswith(FINE_PREFIXES)}
    me = body.data
    fine = {v.index for v in me.vertices if sum(g.weight for g in v.groups if g.group in idx) >= 0.5}
    # Blender 5 keeps the mark as a face attribute, `freestyle_face`; before 5.0 it was
    # MeshPolygon.use_freestyle_mark (checked on 5.1.2, 2026-11-29).
    marks = [all(v in fine for v in poly.vertices) for poly in me.polygons]
    n = sum(marks)
    if hasattr(me.polygons[0], "use_freestyle_mark"):
        for poly, m in zip(me.polygons, marks): poly.use_freestyle_mark = m
    else:
        at = me.attributes.get("freestyle_face") or me.attributes.new("freestyle_face", 'BOOLEAN', 'FACE')
        at.data.foreach_set("value", marks)
    fs = bpy.context.scene.view_layers[0].freestyle_settings
    main = fs.linesets[0]
    main.select_by_face_marks = True; main.face_mark_negation = 'EXCLUSIVE'; main.face_mark_condition = 'ONE'
    ls = fs.linesets.new('LS_fine'); ls.linestyle = bpy.data.linestyles.new('InkFine')
    for at, v in (('select_silhouette', True), ('select_border', True), ('select_crease', False), ('select_external_contour', True)):
        try: setattr(ls, at, v)
        except Exception: pass
    ls.select_by_face_marks = True; ls.face_mark_negation = 'INCLUSIVE'; ls.face_mark_condition = 'BOTH'
    st = ls.linestyle; st.color = (0, 0, 0); st.thickness = 1.6; st.use_chaining = True
    try: st.chaining = 'PLAIN'
    except Exception: pass
    g = st.geometry_modifiers
    try: g.new(name='samp', type='SAMPLING'); g[-1].sampling = 2.0
    except Exception: pass
    print(f"  fine line: {n} faces marked on hands and toes")
    return n

def render_to(path, freestyle, worldval, raw=False):
    sc = bpy.context.scene; sc.render.engine = eevee()
    try:
        # raw=True (2026-11-29, the fitted depth plate): no display curve, so a pixel's grey is
        # the mapped depth itself. 'Standard' bends it (0.5 comes out 0.73), which crowds a
        # figure's depth toward white.
        sc.view_settings.view_transform = 'Raw' if raw else 'Standard'; sc.view_settings.look = 'None'
    except Exception: pass
    sc.render.use_freestyle = freestyle; set_world(worldval)
    sc.render.resolution_x, sc.render.resolution_y = RES
    sc.render.image_settings.file_format = 'PNG'
    try: sc.eevee.taa_render_samples = 24
    except Exception: pass
    sc.render.filepath = path; bpy.ops.render.render(write_still=True)
    print("  wrote", path)


# ---- 18 canonical OpenPose keypoints from the MPFB rig --------------------------
def openpose_keypoints(arm, cam, head_frame):
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    ae = arm.evaluated_get(dg)
    mw = ae.matrix_world

    def world_of(bone, end):
        pb = ae.pose.bones[bone]
        return mw @ (pb.tail if end == "tail" else pb.head)

    neck     = world_of("neck01", "head")
    head_top = mw @ ae.pose.bones["head"].tail
    head_c   = neck + (head_top - neck) * 0.6

    head_mat = (mw @ ae.pose.bones["head"].matrix).to_3x3()
    facing     = (head_mat @ head_frame["face"]).normalized()
    up_dir     = (head_mat @ head_frame["up"]).normalized()
    subj_right = (head_mat @ head_frame["right"]).normalized()
    rr = 0.11

    world = [None] * 18
    world[0] = head_c + facing * rr                                            # nose
    for idx, (bone, end) in OPENPOSE_BONE_MAP.items():
        world[idx] = world_of(bone, end)
    world[14] = head_c + facing * rr * 0.85 + subj_right * 0.045 + up_dir * 0.04  # REye
    world[15] = head_c + facing * rr * 0.85 - subj_right * 0.045 + up_dir * 0.04  # LEye
    world[16] = head_c + subj_right * 0.075                                       # REar
    world[17] = head_c - subj_right * 0.075                                       # LEar

    from bpy_extras.object_utils import world_to_camera_view
    sc = bpy.context.scene; out = []
    for wp in world:
        co  = world_to_camera_view(sc, cam, mathutils.Vector(wp))
        vis = 1 if co.z > 0 else 0
        out.append([round(co.x, 5), round(1.0 - co.y, 5), vis])
    return out


# ---- main -----------------------------------------------------------------------
def main():
    a = parse_args()
    enable_mpfb()
    clear_scene()

    if a.pose_json:
        pd = {k: tuple(v) for k, v in json.loads(a.pose_json).items()}
        label = a.label or "JSON"
    else:
        key = a.pose.upper(); pd = ALL_POSES.get(key, POSE_B)
        label = a.label or key

    out = os.path.join(OUT_BASE, f"pose_{label}")
    os.makedirs(out, exist_ok=True)
    print(f"=== POSE {label} (MPFB2 NATIVE v3) -> {out} ===")
    who = describe_figure(a)
    json.dump(who, open(os.path.join(out, "figure.json"), "w"), indent=1)
    print("  figure:", who["words"])

    body, arm = make_human(a)
    arm.display_type = 'WIRE'
    head_frame = capture_head_frame(arm)   # capture BEFORE posing
    if a.pose_from_bvh:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import mocap_pose
        ground = {}
        used = mocap_pose.retarget(body, arm, a.pose_from_bvh, a.frame, a.yaw, plant=not a.no_plant, report=ground)
        if a.seat: ground["seat"] = mocap_pose.add_seat(body, arm)
        print("  ground:", {k: v for k, v in ground.items()})
        json.dump({"bvh": os.path.basename(a.pose_from_bvh), "frame": a.frame, "yaw": a.yaw, "ground": ground, "pose": used},
                  open(os.path.join(out, "pose_from_mocap.json"), "w"), indent=1)
    else:
        apply_pose(arm, pd)

    mt = toon_mat()
    body.data.materials.clear(); body.data.materials.append(mt)
    bpy.context.view_layer.objects.active = body
    bpy.ops.object.shade_smooth()

    add_ground(mt)
    seat = bpy.data.objects.get("seat")           # 2026-11-29: a seated pose's box wears the same ink
    if seat: seat.data.materials.clear(); seat.data.materials.append(mt)
    add_lights()
    cam = add_camera()
    frame_camera(cam, body)        # height-adaptive: frame children + adults alike
    if a.fill > 0: fit_camera(cam, body, a.fill)
    configure_freestyle()
    if not a.one_brush: fine_line_on_extremities(body)

    render_to(os.path.join(out, "ink_plate.png"), True, 1.0)

    near, far = figure_depth_span(cam, body)
    old = lambda z: max(0.0, min(1.0, 1.0 - (z - 2.0) / 3.5))
    span = {"near_m": round(near, 4), "far_m": round(far, 4), "depth_range": a.depth_range,
            "fixed_grey_near": round(old(near), 4), "fixed_grey_far": round(old(far), 4)}
    def set_all(mat):
        for o in bpy.data.objects:
            if o.type == 'MESH':
                o.data.materials.clear(); o.data.materials.append(mat)
    if a.depth_range == "fit":
        # Pass 1: fit to every vertex, render the figure alone, and read back what the camera
        # sees. The body's far vertices are on its hidden back, so fitting to them spends
        # most of the grey scale on surface nobody sees.
        ground = [o for o in bpy.data.objects if o.type == 'MESH' and o is not body]
        set_all(depth_mat(near, far, 0.0))
        for o in ground: o.hide_render = True
        probe = os.path.join(out, "_depth_probe.png")
        render_to(probe, False, 0.0, raw=True)
        vnear, vfar, npx = visible_depth_span(probe, near, far)
        os.remove(probe)
        for o in ground: o.hide_render = False
        # Pass 2: the nearest visible point is white, the farthest visible point lands on
        # --depth-floor, and what lies behind runs on down to black over the same slope, so
        # the ground keeps a gradient and the figure never sinks into the background.
        top = 1.0 - a.depth_headroom
        slope = (top - a.depth_floor) / (vfar - vnear)
        black_at = vnear + top / slope
        if a.depth_headroom > 0:
            # nearest ground the camera sees: the whole scene once more, on a wide ramp
            wide_near = 0.2
            set_all(depth_mat(wide_near, far, 0.0))
            render_to(probe, False, 0.0, raw=True)
            gnear, _, _ = visible_depth_span(probe, wide_near, far)
            os.remove(probe)
            gnear = min(gnear, vnear - 1e-3)
            md = depth_mat_headroom(gnear, vnear, black_at, top)
            span.update(ground_near_m=round(gnear, 4))
        else:
            md = depth_mat(vnear, black_at, 0.0)
        span.update(visible_near_m=round(vnear, 4), visible_far_m=round(vfar, 4), probe_pixels=npx,
                    fit_grey_near=round(top, 4), fit_grey_far=round(a.depth_floor, 4),
                    headroom=a.depth_headroom, black_at_m=round(black_at, 4))
    else:
        md = depth_mat()
    json.dump(span, open(os.path.join(out, "depth_span.json"), "w"), indent=1)
    print("  depth span:", span)
    set_all(md)
    fit = a.depth_range == "fit"
    render_to(os.path.join(out, "depth_plate.png"), False, 0.0, raw=fit)
    # the figure alone on black, so a script can measure how much of the grey scale it uses
    for o in bpy.data.objects:
        if o.type == 'MESH' and o is not body: o.hide_render = True
    render_to(os.path.join(out, "depth_figure_only.png"), False, 0.0, raw=fit)

    kpts = openpose_keypoints(arm, cam, head_frame)
    json.dump({"res": RES, "keypoints": kpts},
              open(os.path.join(out, "keypoints.json"), "w"), indent=1)
    print("  wrote keypoints.json:", sum(k[2] for k in kpts), "visible /18")
    print(f"=== POSE {label} DONE ===")


# Blender runs a `-P` script as __main__, so this still fires headless; guarding it
# lets sibling proofs (e.g. text_anchor_proof.py) import the camera/pose/depth helpers
# from here instead of duplicating the proven constants.
if __name__ == "__main__":
    main()
