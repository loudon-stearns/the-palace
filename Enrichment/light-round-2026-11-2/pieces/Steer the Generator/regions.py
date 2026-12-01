#!/usr/bin/env python3
"""Steer the Generator, v3: where in the frame the 96 px colour lead comes from.

This follows preregistration-regions.md (sha256 ee3a6de8…) exactly.
- The figure boxes are drawn from the pose images the renders were conditioned on, copied from commit
  fe9f4873.
- BLUELINE's colour score (consistency_ruler.color_hist plus compareHist CORREL), restricted by a mask.
- Controls: zero, and two hybrids where it is known where the difference lives. One guard is run broken
  on purpose (mask ignored) to show that it fails.
- A second measure that is mine, not BLUELINE's: ResNet18 cosine on crops.

Run from this folder with the ComfyUI venv (cv2, torch):  ../../../../_tools/ComfyUI/venv/bin/python regions.py
Writes data/pose/*.png (copies), regions.json, region-masks.png (the boxes drawn, for the lines).
"""
import json, os, subprocess, sys
import numpy as np, cv2

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
COMMIT, SRC = "fe9f4873", "Projects/BLUELINE/proofs/m3-warped-noise"
D = lambda *p: os.path.join(HERE, "data", *p)
for rel, dest in [("passes/A_coil_openpose.png", "pose/A_coil_openpose.png"), ("sweep/pose_t020.png", "pose/pose_t020.png")]:
    b = subprocess.run(["git", "-C", ROOT, "show", f"{COMMIT}:{SRC}/{rel}"], check=True, capture_output=True).stdout
    os.makedirs(os.path.dirname(D(dest)), exist_ok=True); open(D(dest), "wb").write(b)

THR = 0.05


def box_from_pose(path):
    p = cv2.imread(path); H, W = p.shape[:2]
    ys, xs = np.where(p.max(axis=2) > 20)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max(); w, h = x1 - x0, y1 - y0
    bx = (max(0, int(round(x0 - 0.35 * w))), max(0, int(round(y0 - 0.30 * h))),
          min(W - 1, int(round(x1 + 0.35 * w))), min(H - 1, int(round(y1 + 0.05 * h))))
    return bx, (int(x0), int(y0), int(x1), int(y1))


def masks(bx, shape):
    H, W = shape[:2]; fig = np.zeros((H, W), np.uint8)
    fig[bx[1]:bx[3] + 1, bx[0]:bx[2] + 1] = 255
    top = np.zeros((H, W), np.uint8); top[:608] = 255
    return {"figure": fig, "background": 255 - fig, "top": top, "bottom": 255 - top}


def hist(img, m):
    h = cv2.calcHist([cv2.cvtColor(img, cv2.COLOR_BGR2HSV)], [0, 1], m, [50, 60], [0, 180, 0, 256])
    cv2.normalize(h, h); return h


def score(a, ma, b, mb):
    return float(cv2.compareHist(hist(a, ma), hist(b, mb), cv2.HISTCMP_CORREL))


A = cv2.imread(D("renders-sweep/A.png")); S = cv2.imread(D("renders-sweep/B_t020_seedlock.png"))
Wp = cv2.imread(D("renders-sweep/B_t020_warped.png"))
boxA, rawA = box_from_pose(D("pose/A_coil_openpose.png")); boxB, rawB = box_from_pose(D("pose/pose_t020.png"))
MA, MB = masks(boxA, A.shape), masks(boxB, S.shape)
REG = ["figure", "background", "top", "bottom"]


def gaps(warp_img, seed_img, mB=MB):
    return {r: score(A, MA[r], warp_img, mB[r]) - score(A, MA[r], seed_img, mB[r]) for r in REG}


out = {"rule": "preregistration-regions.md", "box_A": boxA, "skeleton_A": rawA, "box_96": boxB, "skeleton_96": rawB}

# whole frame, unmasked: must reproduce the ruler's 0.651 / 0.879
whole = {k: score(A, None, im, None) for k, im in (("seedlock", S), ("warped", Wp))}
out["whole_frame"] = whole

# controls
out["zero"] = {"seed_vs_seed": gaps(S, S), "warp_vs_warp": gaps(Wp, Wp), "A_vs_A": {r: score(A, MA[r], A, MA[r]) for r in REG}}
real = gaps(Wp, S)
fig = MB["figure"].astype(bool)
hyb_bg = S.copy(); hyb_bg[~fig] = Wp[~fig]          # difference known to be in the background
hyb_fig = S.copy(); hyb_fig[fig] = Wp[fig]          # difference known to be in the figure
out["control_bg_known"] = gaps(hyb_bg, S); out["control_fig_known"] = gaps(hyb_fig, S)
sw = {"figure": MB["background"], "background": MB["figure"], "top": MB["top"], "bottom": MB["bottom"]}
out["control_bg_known_masks_swapped"] = {r: score(A, MA[r], hyb_bg, sw[r]) - score(A, MA[r], S, sw[r]) for r in ("figure", "background")}
none = {r: None for r in REG}                        # the guard broken on purpose: masks ignored
out["guard_broken_on_purpose"] = {r: score(A, None, hyb_bg, None) - score(A, None, S, None) for r in ("figure", "background")}

def ok_bg(g): return abs(g["figure"]) < 1e-9 and abs(g["background"] - real["background"]) < 1e-9
def ok_fig(g): return abs(g["background"]) < 1e-9 and abs(g["figure"] - real["figure"]) < 1e-9
out["controls_pass"] = {
    "zero": all(abs(v) < 1e-9 for d in out["zero"].values() for v in (d.values() if "A_vs_A" not in str(d) else [])),
    "zero_A_vs_A_is_1": all(abs(v - 1) < 1e-9 for v in out["zero"]["A_vs_A"].values()),
    "bg_known": ok_bg(out["control_bg_known"]), "fig_known": ok_fig(out["control_fig_known"]),
    "guard_broken_fails_bg_known": not ok_bg({"figure": out["guard_broken_on_purpose"]["figure"], "background": out["guard_broken_on_purpose"]["background"]}),
}
out["zero_pass"] = all(abs(v) < 1e-9 for k in ("seed_vs_seed", "warp_vs_warp") for v in out["zero"][k].values())
if not (out["zero_pass"] and out["controls_pass"]["zero_A_vs_A_is_1"] and out["controls_pass"]["bg_known"]
        and out["controls_pass"]["fig_known"] and out["controls_pass"]["guard_broken_fails_bg_known"]):
    json.dump(out, open(os.path.join(HERE, "regions.json"), "w"), indent=2); sys.exit("a control failed; stopping before the real verdict")

# the real measurement
out["gaps_96px"] = real
out["scores_96px"] = {r: {"seedlock": score(A, MA[r], S, MB[r]), "warped": score(A, MA[r], Wp, MB[r])} for r in REG}
def verdict(g, t):
    f, b = g["figure"], g["background"]
    if b > t and abs(f) <= t: return "the lead is in the background"
    if f > t and abs(b) <= t: return "the lead is in the figure"
    if f > t and b > t: return "in both"
    return "neither"
out["verdict"] = {str(t): verdict(real, t) for t in (0.02, 0.05, 0.10)}

# second measure, mine: ResNet18 cosine on crops
sys.path.insert(0, os.path.join(ROOT, "Projects/BLUELINE/render-backend"))
if os.path.isfile(os.path.expanduser("~/.cache/torch/hub/checkpoints/resnet18-f37072fd.pth")):
    import consistency_ruler as R, tempfile
    from PIL import Image
    def crop_embed(img, bx):
        x0, y0, x1, y1 = bx; c = cv2.cvtColor(img[y0:y1 + 1, x0:x1 + 1], cv2.COLOR_BGR2RGB)
        f = tempfile.NamedTemporaryFile(suffix=".png", delete=False); Image.fromarray(c).save(f.name)
        v = R.embed(f.name); os.unlink(f.name); return v
    top = (0, 0, 831, 607)
    eA_f, eA_t = crop_embed(A, boxA), crop_embed(A, top)
    out["mine_resnet_crops"] = {
        "figure": {"seedlock": float(eA_f @ crop_embed(S, boxB)), "warped": float(eA_f @ crop_embed(Wp, boxB))},
        "top": {"seedlock": float(eA_t @ crop_embed(S, top)), "warped": float(eA_t @ crop_embed(Wp, top))}}

# the boxes drawn on the frames, for looking and for the lines (not placed)
tiles = []
for img, bx in ((A, boxA), (S, boxB), (Wp, boxB)):
    t = img.copy(); cv2.rectangle(t, bx[:2], bx[2:], (40, 50, 200), 4); cv2.line(t, (0, 608), (831, 608), (200, 200, 200), 2); tiles.append(t)
cv2.imwrite(os.path.join(HERE, "region-masks.png"), cv2.resize(np.hstack(tiles), (1248, 608)))
json.dump(out, open(os.path.join(HERE, "regions.json"), "w"), indent=2)
print(json.dumps({k: out[k] for k in ("whole_frame", "controls_pass", "zero_pass", "gaps_96px", "verdict", "box_A", "box_96")}, indent=1))
print(json.dumps(out.get("mine_resnet_crops"), indent=1))
