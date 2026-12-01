"""Measure what the h264 step left in the first WebP, and where the original's freeze begins. Writes noise-v1.json."""
import json, subprocess
from pathlib import Path
import numpy as np
from PIL import Image
HERE = Path(__file__).parent
out = {}
im = Image.open(HERE / "order-decides.webp"); fr = []
for i in range(im.n_frames):
    im.seek(i); fr.append(np.asarray(im.convert("RGB")).astype(int))
UNIT = 1000 / (8.0 * 2000 / 760); x0 = int(500 - 7.0 * UNIT); y0 = int(190 - 0.25 * UNIT); r = int(1.5 * UNIT)
crop = lambda f: f[y0 - r:y0 + r, x0 - r:x0 + r]
d = [int(np.abs(crop(f) - crop(fr[0])).max()) for f in fr[1:]]
out["v1_left_dial_max_delta_vs_frame0"] = max(d)
out["v1_left_dial_frames_differing_at_any_delta"] = sum(x > 0 for x in d)
t = [int(np.abs(f[0:60] - fr[0][0:60]).max()) for f in fr[1:]]       # title band, static text
out["v1_title_band_max_delta_vs_frame0"] = max(t)
# the original kill-test render: frame-to-frame change in the dial row, frames 0..14
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(HERE / "kill-test/original.mp4"), "-frames:v", "15",
                      "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
v = np.frombuffer(raw, np.uint8).reshape(15, 480, 854, 3).astype(int)[:, 168:240, 105:750]
out["original_row_changed_px_vs_previous_frame_(>16)"] = {f"{n-1}->{n}": int((np.abs(v[n] - v[n-1]).max(axis=2) > 16).sum()) for n in range(1, 15)}
(HERE / "noise-v1.json").write_text(json.dumps(out, indent=1)); print(json.dumps(out, indent=1))
