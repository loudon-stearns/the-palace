"""How much of the grey scale each depth plate spends on the figure. Run from the palace root:
   _tools/ComfyUI/venv/bin/python "Shop/Figure Rig/proofs/2026-11-29-depth-fit/measure.py"
Reads depth_figure_only.png (the figure alone on black) for each render and writes measured.json."""
import json, os, glob
import numpy as np
from PIL import Image
here = os.path.dirname(os.path.abspath(__file__))
out = {"date": "2026-11-29", "what": "grey levels (0-255) of the figure's own pixels in the depth plate", "renders": {}}
for d in sorted(glob.glob(os.path.join(here, "renders", "mpfb-v3", "pose_*"))):
    g = np.asarray(Image.open(os.path.join(d, "depth_figure_only.png")).convert("L")).astype(float)
    m = g > 8                           # background is 0
    for _ in range(3):                  # erode the rim, where antialiasing mixes figure and black
        m = m & np.roll(m, 1, 0) & np.roll(m, -1, 0) & np.roll(m, 1, 1) & np.roll(m, -1, 1)
    fig = g[m]
    span = json.load(open(os.path.join(d, "depth_span.json")))
    p2, p50, p98 = np.percentile(fig, [2, 50, 98])
    out["renders"][os.path.basename(d)[5:]] = {
        "figure_pixels": int(fig.size), "grey_p2": round(p2, 1), "grey_median": round(p50, 1),
        "grey_p98": round(p98, 1), "grey_spread_p2_p98": round(p98 - p2, 1),
        "distinct_levels": int(np.unique(fig.astype(int)).size),
        "near_m": span["near_m"], "far_m": span["far_m"], "depth_range": span["depth_range"]}
json.dump(out, open(os.path.join(here, "measured.json"), "w"), indent=1)
for k, v in out["renders"].items():
    print(f'{k:40s} p2 {v["grey_p2"]:6.1f}  median {v["grey_median"]:6.1f}  p98 {v["grey_p98"]:6.1f}  spread {v["grey_spread_p2_p98"]:6.1f}  levels {v["distinct_levels"]}')
