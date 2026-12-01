"""Measure the WebP after assembly: frames, loop, timing, and each arrow's angle in every frame."""
import json, hashlib, subprocess
from pathlib import Path
import numpy as np
from PIL import Image

HERE = Path(__file__).parent
W, H = 1000, 380                     # the WebP's size
UNIT = W / (8.0 * 2000 / 760)        # px per scene unit
XS, Y = (-7.0, 0.0, 7.0), 0.25
NAMES = ("left", "middle", "right")

im = Image.open(HERE / "order-decides.webp")
frames, durs = [], []
for i in range(im.n_frames):
    im.seek(i)
    frames.append(np.asarray(im.convert("RGB")).astype(int))
    durs.append(im.info.get("duration"))

def angle(fr, cx):
    x0, y0 = W / 2 + cx * UNIT, H / 2 - Y * UNIT
    r = int(1.3 * UNIT)
    sub = fr[int(y0 - r):int(y0 + r), int(x0 - r):int(x0 + r)]
    # amber #e8b84a: red high, blue low
    m = (sub[..., 0] > 150) & (sub[..., 2] < 140) & (sub[..., 1] > 100)
    ys, xs = np.nonzero(m)
    dx, dy = xs.mean() - r, -(ys.mean() - r)
    return float(np.degrees(np.arctan2(dx, dy)) % 360), int(m.sum())   # clockwise from twelve

ang = {n: [] for n in NAMES}
for fr in frames:
    for n, cx in zip(NAMES, XS):
        ang[n].append(angle(fr, cx)[0])

def steps(a):
    a = np.array(a); d = (np.diff(np.r_[a, a[0]]) + 180) % 360 - 180
    return d
res = {
    "webp": "order-decides.webp",
    "webp_sha256": hashlib.sha256((HERE / "order-decides.webp").read_bytes()).hexdigest(),
    "webp_bytes": (HERE / "order-decides.webp").stat().st_size,
    "mp4_sha256": hashlib.sha256((HERE / "order-decides.mp4").read_bytes()).hexdigest(),
    "size": list(im.size), "frames": im.n_frames, "loop": im.info.get("loop"),
    "durations_ms": sorted(set(durs)), "loop_seconds": sum(durs) / 1000,
}
for n in NAMES:
    d = steps(ang[n])
    res[n] = {"first_deg": round(ang[n][0], 2), "last_deg": round(ang[n][-1], 2),
              "spread_deg": round(float(np.ptp(ang[n])), 2),
              "step_deg_min": round(float(d[:-1].min()), 2), "step_deg_max": round(float(d[:-1].max()), 2),
              "seam_step_deg": round(float(d[-1]), 2)}
res["middle_vs_right_max_deg"] = round(float(np.max(np.abs((np.array(ang["middle"]) - np.array(ang["right"]) + 180) % 360 - 180))), 2)
# frames in which the left arrow differs at all from frame 0, by pixels in its dial
x0 = int(W / 2 + XS[0] * UNIT); y0 = int(H / 2 - Y * UNIT); r = int(1.5 * UNIT)
crop = lambda f: f[y0 - r:y0 + r, x0 - r:x0 + r]
res["left_frames_differing_from_frame0"] = int(sum((np.abs(crop(f) - crop(frames[0])).max() > 16) for f in frames))
(HERE / "check.json").write_text(json.dumps(res, indent=1))
print(json.dumps(res, indent=1))
