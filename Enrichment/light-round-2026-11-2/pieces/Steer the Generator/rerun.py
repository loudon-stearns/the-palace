#!/usr/bin/env python3
"""Steer the Generator: copy BLUELINE's M3 records into data/, then re-run its consistency ruler on them.

The files come from the pinned commit through `git show`, so the copy is a second route and not only a cp.
Each one is checked byte for byte against the working tree. Then BLUELINE's own ruler,
Projects/BLUELINE/render-backend/consistency_ruler.py (imported unchanged), scores every pair the M3
scripts scored. The re-run is compared with the four verdict JSONs.

This script never downloads. If ResNet18's weights are not already cached it stops before importing the
ruler, because torchvision would fetch them.

Run from this folder with the ComfyUI venv (torch, torchvision, cv2):
  ../../../../_tools/ComfyUI/venv/bin/python rerun.py
Writes data/ (copies) and ruler-rerun.json.
"""
import json, os, subprocess, sys, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
COMMIT = "fe9f4873"                      # last commit to touch proofs/m3-warped-noise
SRC = "Projects/BLUELINE/proofs/m3-warped-noise"
DATA = os.path.join(HERE, "data")

RENDERS = (["renders/A.png", "renders/B_seedlock.png", "renders/B_warped.png",
            "renders-gtf/A.png", "renders-gtf/B_seedlock.png", "renders-gtf/B_warped_gtf.png",
            "renders-sweep/A.png"]
           + [f"renders-sweep/B_t{t}_{c}.png" for t in ("010", "020", "035", "060", "100") for c in ("seedlock", "warped")]
           + ["renders-seq/A.png"]
           + [f"renders-seq/B_s{i}_{c}.png" for i in range(1, 6) for c in ("seedlock", "warped")])
VERDICTS = ["renders/m3-verdict.json", "renders-gtf/m3-verdict.json",
            "renders-sweep/m3.6-verdict.json", "renders-seq/m3.7-verdict.json"]
NPY = ["N_warped_gtf.npy", "sweep/N_warp_t100.npy", "N_A.npy"]


def git_bytes(rel):
    return subprocess.run(["git", "-C", ROOT, "show", f"{COMMIT}:{SRC}/{rel}"], check=True,
                          capture_output=True).stdout


def copy_all():
    for rel in RENDERS + VERDICTS + NPY:
        b = git_bytes(rel)
        with open(os.path.join(ROOT, SRC, rel), "rb") as f:
            if f.read() != b:
                sys.exit(f"working tree differs from {COMMIT} at {rel}")
        dest = os.path.join(DATA, rel)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        with open(dest, "wb") as f:
            f.write(b)
    print(f"copied {len(RENDERS) + len(VERDICTS) + len(NPY)} files from {COMMIT}, each equal to the working tree")


def main():
    copy_all()
    ckpt = os.path.expanduser("~/.cache/torch/hub/checkpoints/resnet18-f37072fd.pth")
    if not os.path.isfile(ckpt):
        sys.exit("ResNet18 weights are not cached; not re-running (no download). Use the verdict JSONs.")
    sys.path.insert(0, os.path.join(ROOT, "Projects/BLUELINE/render-backend"))
    import consistency_ruler as R
    import numpy as np

    d = lambda rel: os.path.join(DATA, rel)
    out = {"commit": COMMIT, "ruler": "Projects/BLUELINE/render-backend/consistency_ruler.py",
           "weights": os.path.basename(ckpt),
           "weights_sha256_prefix": hashlib.sha256(open(ckpt, "rb").read()).hexdigest()[:16],
           "pairs": {}}

    def sc(name, a, b):
        e, c = R.score(d(a), d(b))
        out["pairs"][name] = {"a": a, "b": b, "embed_cos": e, "color_corr": c}
        return e, c

    sc("m3_seedlock", "renders/A.png", "renders/B_seedlock.png")
    sc("m3_naive", "renders/A.png", "renders/B_warped.png")
    sc("m35_seedlock", "renders-gtf/A.png", "renders-gtf/B_seedlock.png")
    sc("m35_fill1", "renders-gtf/A.png", "renders-gtf/B_warped_gtf.png")
    for t in ("010", "020", "035", "060", "100"):
        sc(f"m36_{t}_seedlock", "renders-sweep/A.png", f"renders-sweep/B_t{t}_seedlock.png")
        sc(f"m36_{t}_warped", "renders-sweep/A.png", f"renders-sweep/B_t{t}_warped.png")
    for cond in ("seedlock", "warped"):
        seq = ["renders-seq/A.png"] + [f"renders-seq/B_s{i}_{cond}.png" for i in range(1, 6)]
        for i in range(5):
            sc(f"m37_{cond}_{i}{i+1}", seq[i], seq[i + 1])

    # the two fills: same function, same N_A, same flow; which cells are equal?
    a = np.load(d("N_warped_gtf.npy")); b = np.load(d("sweep/N_warp_t100.npy"))
    eq = (a == b).all(axis=0)
    out["fills"] = {"cells": int(eq.size), "cells_equal": int(eq.sum()), "fraction_equal": float(eq.mean())}

    # compare with the verdict JSONs
    V = {k: json.load(open(d(k))) for k in VERDICTS}
    m3, m35 = V["renders/m3-verdict.json"], V["renders-gtf/m3-verdict.json"]
    m36, m37 = V["renders-sweep/m3.6-verdict.json"], V["renders-seq/m3.7-verdict.json"]
    kept = {"m3_seedlock": m3["A_vs_B_seedlock"], "m3_naive": m3["A_vs_B_warped"],
            "m35_seedlock": m35["A_vs_B_seedlock"], "m35_fill1": m35["A_vs_B_warped"]}
    for row in m36["deltas"]:
        t = f"{int(round(row['t'] * 100)):03d}"
        kept[f"m36_{t}_seedlock"] = row["seedlock"]; kept[f"m36_{t}_warped"] = row["warped"]
    cmp = {}
    for k, v in kept.items():
        p = out["pairs"][k]
        cmp[k] = {m: {"kept": v[m], "rerun": p[m], "abs_diff": abs(v[m] - p[m])} for m in ("embed_cos", "color_corr")}
    for cond in ("seedlock", "warped"):
        es = [out["pairs"][f"m37_{cond}_{i}{i+1}"]["embed_cos"] for i in range(5)]
        cs = [out["pairs"][f"m37_{cond}_{i}{i+1}"]["color_corr"] for i in range(5)]
        A = m37["adjacent"][cond]
        cmp[f"m37_{cond}_mean"] = {"embed_cos": {"kept": A["embed_cos_mean"], "rerun": float(np.mean(es)),
                                                 "abs_diff": abs(A["embed_cos_mean"] - float(np.mean(es)))},
                                   "color_corr": {"kept": A["color_corr_mean"], "rerun": float(np.mean(cs)),
                                                  "abs_diff": abs(A["color_corr_mean"] - float(np.mean(cs)))}}
    out["against_verdicts"] = cmp
    out["max_abs_diff"] = {m: max(c[m]["abs_diff"] for c in cmp.values()) for m in ("embed_cos", "color_corr")}
    json.dump(out, open(os.path.join(HERE, "ruler-rerun.json"), "w"), indent=2)
    print("max |kept - rerun|:", out["max_abs_diff"])
    print("fills equal in", out["fills"])


if __name__ == "__main__":
    main()
