#!/usr/bin/env python3
"""Check of the challenger's third-verdict claims, after looking; not preregistered. (1) Draws row 608 on the
three 96 px frames at full size. (2) Scores four figure boxes with regions.py's colour score. (4) Its top-half
checks, rerun. Run: ../../../../_tools/ComfyUI/venv/bin/python box_check.py -> box-check.json, row608.png"""
import json, os, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); D = lambda *p: os.path.join(HERE, "data", *p)
src = open(os.path.join(HERE, "regions.py")).read().split("A = cv2.imread")[0]
g = {"__file__": os.path.join(HERE, "regions.py")}; exec(compile(src, "regions_head", "exec"), g)
A, S, W = (cv2.imread(D(f"renders-sweep/{f}.png")) for f in ("A", "B_t020_seedlock", "B_t020_warped"))
tiles = [im.copy() for im in (A, S, W)]
for t in tiles: cv2.line(t, (0, 608), (831, 608), (0, 0, 255), 3)
cv2.imwrite(os.path.join(HERE, "row608.png"), np.hstack(tiles))
boxA = json.load(open(os.path.join(HERE, "regions.json")))["box_A"]
def mask(r0, r1, c0, c1):
    m = np.zeros((1216, 832), np.uint8); m[r0:r1 + 1, c0:c1 + 1] = 255; return m
mA = mask(boxA[1], boxA[3], boxA[0], boxA[2])
def gap(mB, mA_=mA): return g["score"](A, mA_, W, mB) - g["score"](A, mA_, S, mB)
out = {"note": "figure gaps for the challenger's four boxes on the 96 px frames; frame A keeps my preregistered A box"}
for name, (r0, r1, c0, c1) in {"mine 411-1076 x 236-594": (411, 1076, 236, 594), "411-1000 x 236-594": (411, 1000, 236, 594),
                               "411-1076 x 220-720": (411, 1076, 220, 720), "its own 420-1000 x 280-620": (420, 1000, 280, 620)}.items():
    m = mask(r0, r1, c0, c1); out[name] = {"figure": gap(m), "outside": gap(255 - m, 255 - mA)}
top = np.zeros((1216, 832), np.uint8); top[:608] = 255
for c0, c1 in ((236, 594), (280, 620)):
    t = top.copy(); t[:, c0:c1 + 1] = 0; out[f"top half minus columns {c0}-{c1}"] = gap(t, t)
sky = np.zeros((1216, 832), np.uint8); sky[:381] = 255; out["rows 0-380"] = gap(sky, sky)
json.dump(out, open(os.path.join(HERE, "box-check.json"), "w"), indent=2); print(json.dumps(out, indent=1))
# second reading: the same box on frame A as on the 96 px frames (how the challenger's numbers may have been made)
same = {}
for name, (r0, r1, c0, c1) in {"mine 411-1076 x 236-594": (411, 1076, 236, 594), "411-1000 x 236-594": (411, 1000, 236, 594),
                               "411-1076 x 220-720": (411, 1076, 220, 720), "its own 420-1000 x 280-620": (420, 1000, 280, 620)}.items():
    m = mask(r0, r1, c0, c1); same[name] = {"figure": gap(m, m), "outside": gap(255 - m, 255 - m)}
out["same_box_on_A"] = same
json.dump(out, open(os.path.join(HERE, "box-check.json"), "w"), indent=2); print(json.dumps(same, indent=1))
