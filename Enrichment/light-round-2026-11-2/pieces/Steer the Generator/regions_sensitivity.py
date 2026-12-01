#!/usr/bin/env python3
"""Exploratory, written AFTER looking at regions.json and region-masks.png, so it is not part of the
preregistered verdict. How the figure gap at 96 px moves with the box's padding. Uses regions.py's
functions unchanged. Run: ../../../../_tools/ComfyUI/venv/bin/python regions_sensitivity.py -> regions-sensitivity.json"""
import json, os, sys, io, contextlib
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); D = lambda *p: os.path.join(HERE, "data", *p)
src = open(os.path.join(HERE, "regions.py")).read().split("A = cv2.imread")[0]
g = {"__file__": os.path.join(HERE, "regions.py")}; exec(compile(src, "regions_head", "exec"), g)
A = cv2.imread(D("renders-sweep/A.png")); S = cv2.imread(D("renders-sweep/B_t020_seedlock.png")); W = cv2.imread(D("renders-sweep/B_t020_warped.png"))
def box(path, up, side, down):
    p = cv2.imread(path); ys, xs = np.where(p.max(axis=2) > 20); x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max(); w, h = x1-x0, y1-y0
    return (max(0, int(round(x0-side*w))), max(0, int(round(y0-up*h))), min(831, int(round(x1+side*w))), min(1215, int(round(y1+down*h))))
def m(bx):
    f = np.zeros((1216, 832), np.uint8); f[bx[1]:bx[3]+1, bx[0]:bx[2]+1] = 255; return f
rows = []
for up in (0.0, 0.15, 0.30):
    for side in (0.0, 0.15, 0.35):
        bA, bB = box(D("pose/A_coil_openpose.png"), up, side, 0.05), box(D("pose/pose_t020.png"), up, side, 0.05)
        mA, mB = m(bA), m(bB)
        fig = g["score"](A, mA, W, mB) - g["score"](A, mA, S, mB)
        bg = g["score"](A, 255-mA, W, 255-mB) - g["score"](A, 255-mA, S, 255-mB)
        rows.append({"pad_up": up, "pad_side": side, "box_96": bB, "figure_gap": fig, "background_gap": bg})
json.dump(rows, open(os.path.join(HERE, "regions-sensitivity.json"), "w"), indent=2)
for r in rows: print(r["pad_up"], r["pad_side"], round(r["figure_gap"], 3), round(r["background_gap"], 3))
