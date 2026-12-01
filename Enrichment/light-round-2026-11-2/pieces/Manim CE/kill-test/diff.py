"""Apply the rule in prediction.md to the two renders. Writes kill-test.json."""
import json, subprocess, sys, hashlib
from pathlib import Path
import numpy as np
from PIL import Image

HERE = Path(__file__).parent
FRAMES = {"0.0": 0, "0.6": 9, "1.0": 15, "20.0": 300, "35.0": 525}
CROPS = {"row": (105, 168, 750, 240), "R": (355, 300, 500, 444)}
PAIRS = [("1.0", "20.0"), ("20.0", "35.0"), ("0.0", "0.6"), ("0.6", "1.0")]

def frame(mp4, n):
    out = HERE / "frames" / f"{mp4.stem}-{n:04d}.png"
    out.parent.mkdir(exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mp4), "-vf", f"select=eq(n\\,{n})",
                    "-frames:v", "1", str(out)], check=True)
    return np.asarray(Image.open(out).convert("RGB")).astype(int)

def verdict(f):
    return "frozen" if f < 0.001 else "moving" if f > 0.01 else "inconclusive"

res = {"rule_sha256": (HERE / "prediction.sha256").read_text().split()[0], "renders": {}}
for name in ("original", "swapped"):
    mp4 = HERE / f"{name}.mp4"
    probe = subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0",
        "-show_entries", "stream=width,height,r_frame_rate,nb_read_frames", "-of", "json", str(mp4)],
        capture_output=True, text=True, check=True)
    imgs = {t: frame(mp4, n) for t, n in FRAMES.items()}
    r = {"mp4_sha256": hashlib.sha256(mp4.read_bytes()).hexdigest(),
         "stream": json.loads(probe.stdout)["streams"][0], "pairs": {}}
    for crop, (x0, y0, x1, y1) in CROPS.items():
        for a, b in PAIRS:
            A, B = imgs[a][y0:y1, x0:x1], imgs[b][y0:y1, x0:x1]
            f = float((np.abs(A - B).max(axis=2) > 16).mean())
            r["pairs"][f"{crop} {a}s-{b}s"] = {"f": round(f, 5), "reads": verdict(f)}
    res["renders"][name] = r
(HERE / "kill-test.json").write_text(json.dumps(res, indent=1))
print(json.dumps(res, indent=1))
