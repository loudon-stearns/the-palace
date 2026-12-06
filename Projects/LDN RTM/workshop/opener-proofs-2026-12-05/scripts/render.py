"""Render the opener proofs: an overlay PNG (transparent where the camera shows) and the
frame as OBS would composite it, with one real webcam frame under the overlay.

Usage: python3 -I render.py <variant> [<variant> ...]     (variants: split field night)
Writes, in the opening folder:
  opener-<v>.png           the frame: webcam under the overlay (what Loudon judges)
  opener-<v>-glitch.png    the same frame mid-glitch
  overlays/opener-<v>-overlay.png   the browser source alone, alpha intact
and prints a JSON report: timings, the camera rectangle, the page's own checks, alpha measured.
"""
import json, re, subprocess, sys, time, urllib.parse
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent.parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
WEBCAM = HERE / "extract" / "webcam.png"
LABEL = {"split": "wb-split", "field": "wb-field", "night": "ns-night"}
BASE = {"num": "30.1", "title": "Arpeggiator", "series": "LDN RTM · Live 12", "kind": "midi effect", "page": "691"}
FRAMES = {"split": (2.30, "tear", 33), "field": (1.10, "scramble", 0), "night": (3.05, "tear", 24)}


def layouts():
    s = (HERE / "opener.html").read_text()
    return json.loads(re.search(r'<script type="application/json" id="layouts">(.*?)</script>', s, re.S).group(1))


def chrome(url, out=None, dom=False):
    args = [CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
            "--window-size=1920,1080", "--force-device-scale-factor=1", "--default-background-color=00000000",
            "--virtual-time-budget=4000", "--run-all-compositor-stages-before-draw"]
    args += ["--dump-dom"] if dom else [f"--screenshot={out}"]
    r = subprocess.run(args + [url], capture_output=True, text=True, timeout=90)
    return r.stdout


def composite(overlay_png, cam, out):
    x, y, w, h = cam
    wc = Image.open(WEBCAM).convert("RGB")
    k = max(w / wc.width, h / wc.height)                    # OBS: scale to outer bounds
    sw, sh = round(wc.width * k), round(wc.height * k)
    wc = wc.resize((sw, sh), Image.LANCZOS).crop(((sw - w) // 2, (sh - h) // 2, (sw - w) // 2 + w, (sh - h) // 2 + h))  # crop to bounds
    base = Image.new("RGBA", (1920, 1080), (0, 0, 0, 255))
    base.paste(wc, (x, y))
    ov = Image.open(overlay_png).convert("RGBA")
    Image.alpha_composite(base, ov).convert("RGB").save(out)


def alpha_report(overlay_png, cam):
    a = np.asarray(Image.open(overlay_png).convert("RGBA"))[..., 3].astype(float) / 255
    x, y, w, h = cam
    inner = a[y + 40:y + h - 40, x + 40:x + w - 40]
    mask = np.ones_like(a, bool); mask[y - 30:y + h + 30, x - 30:x + w + 30] = False
    return {"size": list(a.shape[::-1]), "alpha_mean_inside_cam": round(float(inner.mean()), 3),
            "alpha_max_inside_cam": round(float(inner.max()), 3), "alpha_min_outside_cam": round(float(a[mask].min()), 3)}


def run(v):
    L = layouts()[v]; cam = L["cam"]; name = LABEL[v]
    (HERE / "overlays").mkdir(exist_ok=True)
    t, glitch, at = FRAMES[v]
    rep = {"variant": name, "camera_rect_xywh": cam}
    for tag, g in (("", "none"), ("-glitch", glitch)):
        params = dict(BASE, layout=v, t=str(t), glitch=g, at=str(at))
        url = (HERE / "opener.html").as_uri() + "?" + urllib.parse.urlencode(params, quote_via=urllib.parse.quote)
        ov = HERE / "overlays" / f"opener-{name}{tag}-overlay.png"
        t0 = time.time(); chrome(url, ov); shot = time.time() - t0
        composite(ov, cam, HERE / f"opener-{name}{tag}.png")
        rep[f"frame{tag or '-calm'}"] = {"chrome_s": round(shot, 2), "overlay": str(ov), "png": str(HERE / f"opener-{name}{tag}.png"),
                                         "alpha": alpha_report(ov, cam)}
        if True:                                            # the page's own checks, on both frames
            dom = chrome(url, dom=True)
            body = (re.search(r"<body([^>]*)>", dom) or re.search("", "")).group(0)
            m = {k: re.search(rf'data-{k}="([^"]*)"', body) for k in ("check", "notes", "boxes", "cam", "name", "steps", "fonts")}
            rep["page" + tag] = {k: (x.group(1).replace("&amp;", "&") if x else None) for k, x in m.items()}
    return rep


if __name__ == "__main__":
    t0 = time.time()
    out = [run(v) for v in sys.argv[1:]]
    print(json.dumps({"seconds": round(time.time() - t0, 1), "variants": out}, indent=1, ensure_ascii=False))
