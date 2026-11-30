#!/usr/bin/env python3
"""Render the prompt-only seeds for "Blocked, Not Prompted", through ComfyUI.

The seeds were written down in preregistration.md before any render. The workflow is the kept
one, kept/control-prompt-only-s7.json, unchanged but for the KSampler seed (comfy_run.py's
--seed override touches only that). Every seed rendered is drawn in the piece.

Run with ComfyUI's venv python, a server up on --host (default 127.0.0.1:8189):
  _tools/ComfyUI/venv/bin/python render.py
It calls the ComfyUI card's own runner, Shop/ComfyUI/proofs/2026-11-14-card-check/comfy_run.py,
in place (it is read, not written), and writes renders/prompt_only_seed<N>.png and its report.
"""
import argparse, json, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
RUNNER = ROOT / "Shop/ComfyUI/proofs/2026-11-14-card-check/comfy_run.py"
WORKFLOW = HERE / "kept/control-prompt-only-s7.json"
NEW_SEEDS = [1, 2, 3, 4, 5, 6, 8, 9]   # preregistration.md
CHECK_SEEDS = [7, 42]                   # the kept two, re-rendered as a check, not counted as new


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--host", default="127.0.0.1:8189")
    ap.add_argument("--only", type=int, nargs="*")
    a = ap.parse_args()
    seeds = a.only or (CHECK_SEEDS[:1] + NEW_SEEDS + CHECK_SEEDS[1:])
    (HERE / "renders").mkdir(exist_ok=True)
    for s in seeds:
        out = HERE / "renders" / f"prompt_only_seed{s}.png"
        if out.exists():
            print("have", out.name); continue
        r = subprocess.run([sys.executable, str(RUNNER), "--workflow", str(WORKFLOW), "--out", str(out),
                            "--seed", str(s), "--host", a.host, "--timeout", "1200"])
        if r.returncode:
            print("failed at seed", s, file=sys.stderr); return r.returncode
    # The stability check: seed 7 again, on a second, freshly started server (2026-11-29 it was
    # started by hand between the two runs; ComfyUI serves an identical graph from cache otherwise).
    chk = HERE / "renders/check/prompt_only_seed7_fresh-server.png"
    if not chk.exists():
        print("restart the server, then rerun: the fresh-server check of seed 7 is missing", file=sys.stderr)
        return subprocess.run([sys.executable, str(RUNNER), "--workflow", str(WORKFLOW), "--out", str(chk),
                               "--seed", "7", "--host", a.host, "--timeout", "1200"]).returncode
    print("have", chk.name)
    return 0


if __name__ == "__main__":
    sys.exit(main())
