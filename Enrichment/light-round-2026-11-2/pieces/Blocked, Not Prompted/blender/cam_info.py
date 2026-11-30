# Read the authored camera out of the re-emitted scene. Run: blender -b blender/blocking/dramatic-lunge.blend -P blender/cam_info.py
import bpy, json, math, os
from mathutils import Vector
cam = bpy.data.objects["Cam"]
rig = bpy.data.objects["Mannequin_Rig"]
bones = {b.name: [list(b.head_local), list(b.tail_local)] for b in rig.data.bones}
fwd = cam.matrix_world.to_quaternion() @ Vector((0, 0, -1))
out = {"cam_location": list(cam.location), "cam_forward": list(fwd), "lens_mm": cam.data.lens,
       "sensor_width_mm": cam.data.sensor_width, "sensor_fit": cam.data.sensor_fit,
       "cam_pitch_deg": round(math.degrees(math.asin(fwd.z)), 2), "bones": bones,
       "blender": bpy.app.version_string}
p = os.path.join(os.path.dirname(bpy.data.filepath), "..", "authored_camera.json")
open(p, "w").write(json.dumps(out, indent=1))
print("WROTE authored_camera.json")
