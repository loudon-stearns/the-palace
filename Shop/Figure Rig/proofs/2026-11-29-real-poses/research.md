# Real human poses for Figure Rig — research report

Read 2026-11-29. Nothing was downloaded. Tags: **[web: URL]** read from a page that day, **[local: path:line]** read from code on this Mac, **[ran]** printed by a headless Blender snippet that only inspected (or posed in memory, no file written, no render), **[inference]** my reasoning.

## 0. Two local findings that change the picture

1. **The `default` rig's rest pose is an A-pose with bent elbows, not a T-pose.** [ran] On a fresh `create_human()` + `add_builtin_rig("default")`, `upperarm01.L` points 49° below horizontal, and `lowerarm01.L` points forward (−Y) and down, so the elbow is bent at rest. MPFB's own `data/poses/default_fk/t-pose.json` agrees: to reach a T it lifts `upperarm01` by Z ±30°, `shoulder01` by ±8°, `clavicle` by ±10°, and straightens `lowerarm01` by X −37° [local: `…/mpfb/data/poses/default_fk/t-pose.json`]. The rig script's comment says "Arms local-Z swings the arm up/down from the T-rest" [local: `Shop/Figure Rig/proofs/2026-11-14-card-check/pose_rig_mpfb_v3.py`:75–77]. That is wrong. Every typed arm angle so far was reasoned from a rest pose the rig doesn't have, and the forearm's built-in bend got added on top. [inference] That probably accounts for part of the "very strange orientation" in the shoulders and arms.
2. **The palace repo is public** (`gh api repos/loudon-stearns/the-palace` → `"visibility": "public"`), and `_tools` is gitignored (`.gitignore`:28). Anything committed to the Figure Rig bundle is redistributed publicly. The licence answers below are read with that in mind.

## 1. What MPFB 2.0.17 can already load

- **MakeHuman BVH, as one still pose, on the `default` rig only.** There are two operators: `mpfb.load_mhbvh_pose` ("Import MH BVH Pose") [local: `mpfb/ui/rigging/applypose/operators/loadmhbvh.py`:14–41] and `mpfb.load_library_pose`, which refuses any rig that isn't `default`: "BVH-style poses only work with default rig" [local: `mpfb/ui/apply_assets/assetlibrary/operators/loadlibrarypose.py`:44–45]. Both call `AnimationService.import_bvh_file_as_pose(armature, path)` [local: `mpfb/services/animationservice.py`:30–96]. That function:
  - imports the BVH with `import_anim.bvh(axis_forward='Y', axis_up='Z', rotate_mode='XYZ')`, so it assumes a Z-up MakeHuman BVH (:46);
  - copies the BVH armature's edit-bone **rolls** onto the destination bones with the same names. That is destructive, and the docstring warns it "will ruin the roll values" (:31, :54–69);
  - copies `rotation_euler` by bone name, rotation only, with no root translation, at whatever frame is current (:74–77);
  - leaves a roll-compensation alternative commented out, with the note "this fails for unknown reasons. The character ends up in a distorted knot" (:79–85). That code is unfinished.
  - **Headless:** it is a plain static method. It needs only an active armature and the bundled `io_anim_bvh` add-on, which is enabled by default here [ran: `IMPORT_ANIM_OT_bvh` registered, module `io_anim_bvh`]. Call the service directly rather than the ImportHelper operator.
- **MPFB pose `.json`** (`bone_rotations`, `bone_translations`, `skeleton_type`) through `RigService.set_pose_from_dict` [local: `mpfb/services/rigservice.py`:1241–1312], from `data/poses/<rig>_fk/*.json` (`mpfb.load_pose`, loadpose.py:40–66). Each rig ships only `t-pose.json`. This function runs pose-mode select operators, so it needs the armature active and in POSE mode. That works headless.
- **`mpfb.load_animation` is a stub.** It reads a hard-coded `/tmp/animation.json` [local: `mpfb/ui/create_assets/makepose/operators/loadanimation.py`:41]. Don't use it.
- **There is no general mocap retargeter in MPFB.** `RigService.copy_pose` copies local Euler values by name [local: rigservice.py:1638–1680]. That is only correct when both rigs share the same rest pose and bone rolls.
- **Rigs:** `rig.cmu_mb.json` has exactly the 31 joints, and the same hierarchy, as the cgspeed "MotionBuilder-friendly" CMU BVH: Hips, LHipJoint, LeftUpLeg … LowerBack, Spine, Spine1, Neck, Neck1, Head, LeftShoulder, LeftArm, LeftForeArm, LeftHand, LThumb, LeftFingerBase, LeftHandFinger1 [ran, hierarchy printed; README joint table in §2]. So the rig is named for that conversion. Its rest is also an A-pose (LeftArm 48° below horizontal) [ran]. `identify_rig` recognises it by `RThumb` (rigservice.py:973). `rig.mixamo_unity.json` uses `mixamorig:*` names (64 bones).
- **MPFB's own OpenPose exporter** (`mpfb.save_openpose`) accepts only the default rig (saveopenpose.py:135–137). It takes Right Shoulder from the **tail** of `upperarm01.R` (`_openposeconstants.py`, entry 2), which is part-way down the upper arm, not the shoulder joint. That looks like a bug. Keep Figure Rig's own `OPENPOSE_BONE_MAP` (heads of `upperarm01`, `lowerarm01`, `wrist`).
- The rig object sits at the origin, scale 1, in metres. The default human is about 1.7 m and its hips are at z 0.87 [ran].

## 2. Candidate sources of real poses

| Source | What / format | Smallest useful download | Licence in plain words | Maintained |
|---|---|---|---|---|
| **CMU Graphics Lab MoCap, cgspeed MotionBuilder-friendly BVH (2010)** | ~2,500 optical-mocap clips, 120 fps, 31-joint BVH; the added T-pose is in frame 0 | **One file.** The GitHub mirror serves each clip on its own: `08_05.bvh` is 228 KB, most are 1–4 MB [web: `gh api repos/una-dinosauria/cmu-mocap/contents/data/008`]. The full cgspeed release comes as numbered zips (sizes not verified). | Quoted from CMU inside the release's READMEFIRST: "free for use in research and commercial projects worldwide". If you publish, CMU "would appreciate" this credit: "The data used in this project was obtained from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217." [web: READMEFIRST.txt in https://github.com/una-dinosauria/cmu-mocap]. Secondary sources quote CMU as also saying you "may not resell this data directly, even in converted form" [web: https://data.4tu.nl/datasets/0448aab2-3332-449f-a8e2-d208cb58c7df, whose metadata confusingly says CC BY-NC 4.0]. **I could not reach mocap.cs.cmu.edu** (TLS "unable to verify the first certificate"), so the primary wording is unverified. Commercial use in published work: yes. Credit: requested. Resale: no. Free redistribution: unclear, though a public GitHub mirror exists. | Frozen since 2010; the mirror's last push was 2024-02-29. The data is stable and doesn't change. |
| **MakeHuman CC0 pose packs** (system poses, Poses01–05) | Hand-made **still** poses by MakeHuman artists. Per the old MakeHuman docs, each pose is .bvh + .meta + thumbnail, made for the MakeHuman `default` skeleton, which is what MPFB's library loader expects. | `makehuman_system_poses_cc0.zip`, 0.7 MB, 17 poses (standing01–06, sit01, run01, fight01–04, gym01 …); Poses01 sitting, 1.1 MB, 18; Poses02 sports, 1.4 MB, 23; Poses03 standing, 2 MB, 36 [web: https://static.makehumancommunity.org/assets/assetpacks/{makehuman_system_poses,poses01,poses02,poses03}.html] | Each pose is listed as **CC0**: any use, commercial included, no credit needed, may be committed and redistributed [web: https://static.makehumancommunity.org/about/license.html]. That licence page speaks for "core assets". The pack pages tag every community pose CC0. | Active: packs released 2026-08-10 and 2026-08-30 [web: assetpacks index]. **These are not recordings.** People posed them by eye in MakeHuman. Better than typed angles, but not mocap. |
| Mixamo | FBX animations, Mixamo skeleton (MPFB `mixamo`/`mixamo_unity` rigs match the names) | Per clip | Royalty-free in commercial films, games and images. You may not distribute the raw files [web: Adobe community FAQ, https://community.adobe.com/t5/mixamo-discussions/mixamo-faq-licensing-royalties-ownership-eula-and-tos/td-p/13234775; helpx FAQ returned 403]. **Needs an Adobe ID, so an agent cannot fetch it.** Loudon would download by hand, and it must never be committed. | Live service |
| AMASS / SMPL family | SMPL-parameter .npz | Registration | Non-commercial research, education or art only; no redistribution [web: https://amass.is.tue.mpg.de/license.html]. **Ruled out.** | — |
| Bandai Namco Research Motiondataset | BVH, 3 actors, styled daily, fight and dance motion | Repo, size not stated | **CC BY-NC 4.0**, no commercial use [web: https://github.com/BandaiNamcoResearchInc/Bandai-Namco-Research-Motiondataset] | 2022–23 |
| 100STYLE | BVH (XSens, 60 fps), 100 locomotion styles | Zenodo / Drive, size not stated | **CC BY 4.0**: commercial use allowed with credit "The 100STYLE Dataset - Ian Mason" [web: https://www.ianxmason.com/100style/] | Static. Locomotion only, so no seated or reach poses. |
| LAFAN1 (Ubisoft) | BVH, 77 clips | `lafan1.zip` 137 MB via Git LFS | **CC BY-NC-ND 4.0**, no commercial use [web: https://github.com/ubisoft/ubisoft-laforge-animation-dataset]. Ruled out. | Static |
| New in 2025–26 | — | — | My search found **no** new CC0 or CC BY BVH library cleared for commercial use. RTK Motion's free tier is CC BY-NC-SA. [web: search 2026-11-29; secondary results only] | — |

## 3. The photo or video route (2D to 3D lifting)

- **MediaPipe Pose Landmarker.** Apache-2.0 code (`google-ai-edge/mediapipe`, pushed 2026-11-26). It gives 33 3D "world landmarks" in metres around the hip midpoint. Lite, Full and Heavy `.task` models are on Hugging Face; the page doesn't give sizes [web: https://developers.google.com/edge/mediapipe/solutions/vision/pose_landmarker]. It needs `pip install mediapipe` into some venv, a second download. Small and permissive. **But it gives positions, not rotations.** You would aim each bone at its next landmark, guess the twist and fix the elbow plane, and monocular depth is weakest at exactly the shoulders and arms that went wrong here. [inference] That is a day or more of retarget work and tuning, against roughly 60 lines for a BVH.
- **SAM 3D Body** (Meta, 2025-11-19). Gives a full mesh and rig (MHR) from one photo. Checkpoints are 631M–840M parameters and gated on Hugging Face. The code and weights are under the "SAM License" (GitHub shows NOASSERTION); the MHR rig is Apache-2.0 [web: https://github.com/facebookresearch/sam-3d-body README; `gh api repos/facebookresearch/MHR` → Apache-2.0]. Secondary sources say commercial use is allowed; I did not read the LICENSE text itself. It is large, I didn't verify that it runs on Apple Silicon, and you would still retarget MHR onto MPFB. Not an afternoon.
- **SMPL fitters** (HMR2/4D-Humans, WHAM, Multi-HMR). The SMPL body model is non-commercial, so these carry the same restriction as AMASS. One line: ruled out by licence.

**Verdict:** worth keeping for later, for "pose this like this photo". It is not the first try.

## 4. Recommendation

**First: CMU mocap (cgspeed BVH), a handful of single files from the GitHub mirror, retargeted onto the existing `default` rig by world-space rotation transfer between two T-poses.** The movement is genuinely recorded, so shoulder, spine and weight come from a real body. The clip list has an exact match for each target. The files are small and single. The licence allows published commercial work with a requested credit. Keeping the `default` rig keeps the 163-bone weights, `OPENPOSE_BONE_MAP` and the head-frame code unchanged. I checked the core transfer math in memory between MPFB's `cmu_mb` and `default` armatures [ran: `scratchpad/inspect/test_retarget_inmemory.py`]. Mapped segments landed within 1–3° of the source direction: upper arm 1.1°, forearm 2.8°, shin 1.5°, chest 0.0°. The short `upperleg01` stub read 14.7° off, which is its rest-axis convention, not the transfer. I have not imported a real CMU file.

**Second: the MakeHuman CC0 pose packs**, loaded with MPFB's own `import_bvh_file_as_pose` onto the `default` rig. There is no retarget code, they are about 1 MB each, CC0, and safe to commit. Sitting and standing are well covered (Poses01, Poses03, system `sit01`/`standing0x`/`run01`). These poses are made by eye, not recorded, and the loader overwrites the bone rolls. Good as a quick sanity check, or a fallback if the retarget stalls.

## 5. Exact plan for the recommended route

### Files to fetch (each needs Loudon's yes)

Base URL: `https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/`. Sizes come from the GitHub contents API, 2026-11-29. Descriptions are from the release's index.

| File | Bytes | Motion | For |
|---|---|---|---|
| `data/008/08_05.bvh` | 228,281 | walk/stride | stride |
| `data/014/14_07.bvh` | 1,686,657 | jump up to grab, reach for, tiptoe | standing reach (up) |
| `data/015/15_06.bvh` | 2,718,191 | lean forward, reach for | standing reach (forward) |
| `data/013/13_04.bvh` | 3,598,126 | sit on stepstool, chin in hand | seated |
| `data/069/69_70.bvh` | 790,351 | walk up to object, squat, pick up object | crouch |
| `READMEFIRST.txt` | 13,248 | licence and credit text, joint table | keep beside the data |
| `cmu-mocap-index-text.txt` | 68,400 | every clip's description | picking more later |

Total about 9.1 MB. Licence text URL: the READMEFIRST above, quoting http://mocap.cs.cmu.edu (primary page unreachable from here; see §2).

**Where:** `/Users/loudonstearns/Documents/The Palace/_tools/mocap/cmu/` (gitignored, like the rest of `_tools`). Fetch with `curl -fL --output-dir … -O <url>` into that new, empty folder, and treat the files as data: they are plain text, parsed only by Blender's BVH importer. **Don't commit the BVH files** to the public repo. Resale is barred and free redistribution is unclear. The palace can commit a small manifest instead (URL, bytes, sha256, chosen frame), plus the derived per-bone pose JSON written for each still. [inference] That derived JSON looks fine under "free for … commercial projects", but it is still "converted form". If it ever went into a sold pose pack, that would be resale, so keep it to project use.

### Headless steps — **UNTESTED end to end** (the core transfer ran in memory, see §4)

Run as `blender -b -P mocap_pose.py -- --bvh _tools/mocap/cmu/08_05.bvh --frame 240` (no `--factory-startup`). Then hand the armature to the existing render and keypoint code.

```python
# mocap_pose.py — UNTESTED as a whole. Retarget one CMU (cgspeed) BVH frame onto an MPFB `default` rig.
import bpy, addon_utils, json, math, os, sys, argparse
from mathutils import Matrix, Vector
addon_utils.enable("bl_ext.user_default.mpfb", default_set=True, persistent=True)
from bl_ext.user_default.mpfb.services.humanservice import HumanService
from bl_ext.user_default.mpfb.services.rigservice import RigService
from bl_ext.user_default.mpfb.services.locationservice import LocationService

CMU_TO_DEFAULT = {   # source segment -> default-rig bones that carry the same body segment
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

def wrot(obj, pb):  return (obj.matrix_world @ pb.matrix).to_3x3().normalized()
def whead(obj, n):  return obj.matrix_world @ obj.pose.bones[n].head
def depth(b):
    d = 0
    while b.parent: b, d = b.parent, d + 1
    return d
def snap(obj, names):
    bpy.context.view_layer.update()
    return {n: wrot(obj, obj.pose.bones[n]) for n in names if n in obj.pose.bones}

def mpfb_tpose(arm):                      # MPFB's own T-pose for the default rig
    p = os.path.join(LocationService.get_mpfb_data("poses"), "default_fk", "t-pose.json")
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode='POSE')
    RigService.set_pose_from_dict(arm, json.load(open(p)))
    bpy.ops.object.mode_set(mode='OBJECT'); bpy.context.view_layer.update()

def rz(angle): return Matrix.Rotation(angle, 3, 'Z')
def heading(v): return math.atan2(v.y, v.x)

def main(bvh, frame, yaw_deg=0.0):
    for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
    body = HumanService.create_human()            # or the macro dict from pose_rig_mpfb_v3.make_human
    tgt = HumanService.add_builtin_rig(body, "default", import_weights=True)
    mpfb_tpose(tgt)
    tgt_ref = snap(tgt, [t for ts in CMU_TO_DEFAULT.values() for t in ts])

    # CMU BVH is Y-up; Blender's defaults (-Z fwd, Y up) convert it. Frame 0 of the BVH (cgspeed's
    # added T-pose) lands on scene frame `frame_start` = 1; motion frame k lands on k+1.
    bpy.ops.import_anim.bvh(filepath=bvh, axis_forward='-Z', axis_up='Y', rotate_mode='NATIVE',
                            frame_start=1, use_fps_scale=False, update_scene_duration=True)
    src = bpy.context.object
    sc = bpy.context.scene

    # Face the source the same way as the target at the T-pose frame (target faces -Y, subject-left = +X).
    sc.frame_set(1); bpy.context.view_layer.update()
    s_across = whead(src, "LeftArm") - whead(src, "RightArm")
    t_across = whead(tgt, "upperarm01.L") - whead(tgt, "upperarm01.R")
    src.rotation_mode = 'XYZ'
    src.rotation_euler.z += heading(t_across) - heading(s_across)
    src_ref = snap(src, CMU_TO_DEFAULT)

    sc.frame_set(frame + 1)
    src_now = snap(src, CMU_TO_DEFAULT)

    # Cancel the walker's heading at this frame so the figure faces the camera; add an explicit yaw.
    D_hips = src_now["Hips"] @ src_ref["Hips"].inverted()
    fwd = D_hips @ Vector((0, -1, 0))
    yaw_fix = rz(heading(Vector((0, -1, 0))) - heading(fwd) + math.radians(yaw_deg))

    jobs = []
    for s, ts in CMU_TO_DEFAULT.items():
        D = yaw_fix @ (src_now[s] @ src_ref[s].inverted())
        for t in ts:
            jobs.append((depth(tgt.data.bones[t]), t, D))
    jobs.sort(key=lambda j: j[0])                 # parents before children
    inv = tgt.matrix_world.to_3x3().inverted()
    for _, t, D in jobs:
        bpy.context.view_layer.update()
        pb = tgt.pose.bones[t]
        R = inv @ (D @ tgt_ref[t])
        pb.matrix = Matrix.LocRotScale(pb.matrix.to_translation(), R.to_quaternion(), Vector((1, 1, 1)))
    bpy.context.view_layer.update()

    # Feet on the ground: drop the rig so the lowest evaluated mesh vertex is at z = 0.
    dg = bpy.context.evaluated_depsgraph_get()
    me = body.evaluated_get(dg)
    zmin = min((me.matrix_world @ v.co).z for v in me.data.vertices)
    tgt.location.z -= zmin; bpy.context.view_layer.update()

    bpy.data.objects.remove(src, do_unlink=True)  # source no longer needed
    # Save the still as a pose dict (bone -> XYZ-Euler degrees) for the manifest / --pose-json reuse.
    pose = {pb.name: [round(math.degrees(a), 3) for a in pb.matrix_basis.to_euler('XYZ')]
            for pb in tgt.pose.bones if pb.name in {t for ts in CMU_TO_DEFAULT.values() for t in ts}}
    return body, tgt, pose
```

**Reading the 18 OpenPose keypoints afterwards:** unchanged. The body still carries the `default` rig, so `capture_head_frame(arm)` and `openpose_keypoints(arm, cam, head_frame)` from `pose_rig_mpfb_v3.py` (:154–164, :355–392) read the same bones. One trap: `capture_head_frame` reads the head's **rest** frame, so call it *before* posing (the script already does this). Moving the root rotates the whole figure, and `frame_camera` re-frames it.

**If the rig were `cmu_mb` instead** (not recommended: 31 bones, coarse weights, no twist bones): neck → `Neck` head; R/L shoulder → `RightArm`/`LeftArm` head; elbow → `RightForeArm`/`LeftForeArm` head; wrist → `RightHand`/`LeftHand` head; hip → `RightUpLeg`/`LeftUpLeg` head; knee → `RightLeg`/`LeftLeg` head; ankle → `RightFoot`/`LeftFoot` head; head frame from `Head`. For `mixamo_unity`, the same names with the `mixamorig:` prefix (`mixamorig:RightArm` …). In both cases `head_top` would come from the `Head`/`mixamorig:Head` tail. That tail was not checked to reach the crown.

### Picking the frame
Before any render, sample the imported source every 12 frames (0.1 s at 120 fps) and print a score per frame, using source joint heads only (fast, no mesh):
- stride: the forward distance between `LeftFoot` and `RightFoot`;
- reach: the highest, or most forward, `RightHand`;
- seated or crouched: the lowest `Hips` with both feet low.

Take the top three frames per clip and draw a contact sheet of the 18-point stick figures through `draw_openpose.py`. Loudon picks by eye, then the full plates are made only for that frame. Avoid frames 0–1, which are the synthetic T-pose and the first captured frame.

## 6. What could go wrong

- **The two T-poses aren't the same T.** The method assumes cgspeed's frame-0 T (upper arms at ±8° Z, legs slightly adjusted; README) matches MPFB's `default_fk/t-pose.json`. Any mismatch becomes a constant offset on that bone in every pose. Expect a few degrees at the shoulders and hips. Check by retargeting frame 0 itself: the result should look like MPFB's T. If it doesn't, correct the reference.
- **Twist and roll.** World-rotation transfer carries twist through. `upperarm02`/`lowerarm02` (the twist bones) get the same rotation as their parent segment, so forearm twist is not spread along the arm, and a strong forearm turn may "candy-wrap" at the wrist [inference]. Don't use MPFB's own loader for CMU files: it copies rolls by name and assumes Z-up.
- **Axis and facing.** CMU BVH is Y-up and faces +Z. The code realigns facing from the shoulder line at the T frame. If the import axes are wrong, the figure ends up lying down; check frame 0 first.
- **Scale.** Only rotations are used. The hips' translation is dropped, then the feet are put on the ground. That is right for a still. A jump frame from 14_07 would then stand on the floor; to keep the airborne height, scale the hip height by the leg-length ratio [inference].
- **Foot contact.** Different bone lengths mean a planted foot can slide or sink a few centimetres. The ground drop only fixes the lowest point. A crouch whose heels are down in the capture may come out on its toes. A two-bone IK pass on the legs to the source's foot height would fix it later.
- **Seated with no seat.** 13_04 sits on a stepstool, so the figure will hover, held up by its feet. Add a box proxy under the pelvis, or accept that the ink plate shows no stool.
- **Spine and neck splits.** CMU's three back segments are spread over MPFB's five spine bones as pairs. Bends concentrate where a pair meets; it should be smooth enough for line drawing [inference].
- **CMU data quality.** Hands and fingers aren't captured (CMU's own note, in the README). Clavicles aren't keyed, so the shoulder shrug stays at its rest value and won't add shoulder lift on the reach. Some clips are noisy.
- **MPFB 2.0.17's own pose code.** `load_animation` reads `/tmp/animation.json`. The roll-compensation path is commented out as broken. `save_openpose` takes the shoulder from the upperarm tail. `set_pose_from_dict` scales translations only when `skeleton_type` contains "default".

## 7. Not verified
- The CMU primary terms page (TLS error). The terms above are quoted from the release's README and secondary pages.
- The internal layout of the MakeHuman pose zips, and whether each pose is a `default`-skeleton `.bvh`. I believe it is, from MPFB's loader and old MakeHuman docs; not checked inside a zip.
- The total size of the cgspeed zips; MediaPipe model sizes; whether SAM 3D Body runs on Apple Silicon; the text of the SAM License itself.
- The full `mocap_pose.py` against a real CMU BVH.
