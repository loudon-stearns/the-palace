#!/usr/bin/env python3
"""Re-render the kept blocked fill today, then prompt-only seed 7 on the same server after it.

Two questions, one run, decided before running:
  1. Like for like: does today's stack give the June blocked fill at seed 7 (kept/blocked_sdxl_fill.png)?
  2. Why does today's prompt-only seed 7 differ from June's kept one while seed 42 matches exactly?
     June's driver (Shop/Blender/tests/blocking/run_comfy.py) ran BLOCKED before CONTROL on one
     server. If a prompt-only render after a ControlNet render gives June's frame, order explains it.

The kept passes are uploaded under their own names (bnp_*.png), since ComfyUI's input folder holds
other jobs' openpose.png and depth.png today (their hashes differ from the kept ones).
Workflow: kept/blocked-two-pass.json unchanged but for the three LoadImage names.
Run with ComfyUI's venv python, a fresh server on --host.
"""
import argparse, hashlib, json, sys, time, urllib.parse, urllib.request, uuid
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "renders/check"


def req(host, path, data=None, headers=None):
    r = urllib.request.Request(f"http://{host}{path}", data=data, headers=headers or {},
                               method="POST" if data is not None else "GET")
    with urllib.request.urlopen(r, timeout=120) as f:
        return f.read()


def upload(host, src, name):
    b = uuid.uuid4().hex
    body = (f"--{b}\r\nContent-Disposition: form-data; name=\"image\"; filename=\"{name}\"\r\n"
            f"Content-Type: image/png\r\n\r\n").encode() + src.read_bytes() + \
           f"\r\n--{b}\r\nContent-Disposition: form-data; name=\"overwrite\"\r\n\r\ntrue\r\n--{b}--\r\n".encode()
    return json.loads(req(host, "/upload/image", body, {"Content-Type": f"multipart/form-data; boundary={b}"}))


def run(host, graph, timeout=1800):
    pid = json.loads(req(host, "/prompt", json.dumps({"prompt": graph}).encode(),
                         {"Content-Type": "application/json"}))["prompt_id"]
    t0 = time.time()
    while time.time() - t0 < timeout:
        h = json.loads(req(host, f"/history/{pid}")).get(pid)
        if h and h.get("status", {}).get("completed"):
            return h, round(time.time() - t0, 1)
        if h and h.get("status", {}).get("status_str") == "error":
            sys.exit("ComfyUI error: " + json.dumps(h["status"])[:600])
        time.sleep(2)
    sys.exit("timed out")


def fetch(host, h, node, out):
    img = h["outputs"][node]["images"][0]
    q = urllib.parse.urlencode({"filename": img["filename"], "subfolder": img.get("subfolder", ""),
                                "type": img.get("type", "output")})
    data = req(host, "/view?" + q)
    out.write_bytes(data)
    return hashlib.sha256(data).hexdigest()


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--host", default="127.0.0.1:8189")
    a = ap.parse_args(); OUT.mkdir(parents=True, exist_ok=True)
    have = [OUT / n for n in ("blocked_seed7_fill_today.png", "blocked_seed7_refined_today.png",
                              "prompt_only_seed7_after-blocked.png", "rerun_blocked.report.json")]
    if all(p.exists() for p in have):
        # Already rendered (about 10 min of MPS); delete these four to render again.
        print(json.dumps({p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in have}, indent=1))
        return
    names = {}
    for ch in ("openpose", "depth", "canny"):
        names[ch] = upload(a.host, HERE / f"kept/{ch}.png", f"bnp_{ch}.png")["name"]
    g = {k: v for k, v in json.loads((HERE / "kept/blocked-two-pass.json").read_text()).items() if not k.startswith("_")}
    for node, ch in (("10", "openpose"), ("11", "depth"), ("12", "canny")):
        g[node]["inputs"]["image"] = names[ch]
    h, t = run(a.host, g)
    report = {"blocked_seconds": t,
              "blocked_fill_today": fetch(a.host, h, "70", OUT / "blocked_seed7_fill_today.png"),
              "blocked_refined_today": fetch(a.host, h, "71", OUT / "blocked_seed7_refined_today.png")}
    p = {k: v for k, v in json.loads((HERE / "kept/control-prompt-only-s7.json").read_text()).items() if not k.startswith("_")}
    h, t = run(a.host, p)
    report["prompt_only_after_blocked_seconds"] = t
    report["prompt_only_seed7_after_blocked"] = fetch(a.host, h, "70", OUT / "prompt_only_seed7_after-blocked.png")
    (OUT / "rerun_blocked.report.json").write_text(json.dumps(report, indent=1) + "\n")
    print(json.dumps(report, indent=1))


if __name__ == "__main__":
    main()
