"""Re-render the three opener proofs from the rig's own page, with the name treatment it ships
with: the series' name in full on the eyebrow ("Loudon Reads the Manual · Live 12") and its
mark beside it ("LDN RTM"), Loudon's nicknames in the subtle text and the glitches, and the
camera clean -- nothing over it but a vignette in the ground colour at its edges.

Usage: python3 -I render-names.py <variant> [<variant> ...]     (variants: split field night)
Reads opener-rig.html (a copy of Projects/LDN RTM/obs/opener/opener.html as built for OBS),
with the query `rtm.py opener 30.1 --layout <v> --json` gives. Writes, beside the first proofs,
which it leaves alone:
  opener-names-<v>.png           the frame: webcam under the overlay
  opener-names-<v>-glitch.png    the same frame mid-tear, a nickname flashed in the torn band
  overlays/opener-names-<v>[-glitch]-overlay.png   the browser source alone, alpha intact
and prints a JSON report: the page's own checks, the nicknames placed, and the camera's
cleanliness measured on the overlay (alpha at the camera's centre, and in a ring at its edge).
"""
import json, re, subprocess, sys, time, urllib.parse
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent.parent
PAGE = HERE / "opener-rig.html"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
WEBCAM = HERE / "extract" / "webcam.png"
NICKS = ["L-Diggy", "Sonic Sensei", "Trickster", "L-Don", "noduoL", "Professor Compressor", "LDN"]
BASE = {"num": "30.1", "title": "Arpeggiator", "series": "Loudon Reads the Manual · Live 12", "mark": "LDN RTM",
        "kind": "midi effect", "page": "691", "glitches": "both", "nicks": "|".join(NICKS),
        "strip": "RATE 1/16|UP & DOWN|SWING 16"}
DEVICE = {"split": "device/30.1-arpeggiator-trace.svg", "field": "device/30.1-arpeggiator-trace.svg",
          "night": "device/30.1-arpeggiator-neon-trace.svg"}
FRAMES = {"split": (2.30, 33), "field": (1.10, 30), "night": (3.05, 24)}      # frozen time; the tear's height (%)


def layouts():
    s = PAGE.read_text()
    return json.loads(re.search(r'<script type="application/json" id="layouts">(.*?)</script>', s, re.S).group(1))


def chrome(url, out=None, dom=False):
    args = [CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
            "--window-size=1920,1080", "--force-device-scale-factor=1", "--default-background-color=00000000",
            "--virtual-time-budget=4000", "--run-all-compositor-stages-before-draw"]
    args += ["--dump-dom"] if dom else [f"--screenshot={out}"]
    return subprocess.run(args + [url], capture_output=True, text=True, timeout=90).stdout


def composite(overlay_png, cam, out):
    x, y, w, h = cam
    wc = Image.open(WEBCAM).convert("RGB")
    k = max(w / wc.width, h / wc.height)                    # OBS: scale to outer bounds
    sw, sh = round(wc.width * k), round(wc.height * k)
    wc = wc.resize((sw, sh), Image.LANCZOS).crop(((sw - w) // 2, (sh - h) // 2, (sw - w) // 2 + w, (sh - h) // 2 + h))
    base = Image.new("RGBA", (1920, 1080), (0, 0, 0, 255))
    base.paste(wc, (x, y))
    Image.alpha_composite(base, Image.open(overlay_png).convert("RGBA")).convert("RGB").save(out)


def clean_report(overlay_png, cam):
    """The camera is clean when its middle carries nothing (alpha 0) and only its edge is darkened."""
    a = np.asarray(Image.open(overlay_png).convert("RGBA"))[..., 3].astype(float) / 255
    x, y, w, h = cam
    mid = a[y + h // 4:y + 3 * h // 4, x + w // 4:x + 3 * w // 4]
    edge = np.concatenate([a[y + 6:y + 24, x + 40:x + w - 40].ravel(), a[y + h - 24:y + h - 6, x + 40:x + w - 40].ravel()])
    return {"alpha_max_camera_middle": round(float(mid.max()), 3), "alpha_mean_camera_edge": round(float(edge.mean()), 3)}


def run(v):
    cam = layouts()[v]["cam"]; t, at = FRAMES[v]
    (HERE / "overlays").mkdir(exist_ok=True)
    rep = {"variant": v, "camera_rect_xywh": cam}
    for tag, g in (("", "none"), ("-glitch", "tear")):
        params = dict(BASE, layout=v, device=DEVICE[v], t=str(t), glitch=g, at=str(at))
        url = PAGE.as_uri() + "?" + urllib.parse.urlencode(params, quote_via=urllib.parse.quote)
        ov = HERE / "overlays" / f"opener-names-{v}{tag}-overlay.png"
        t0 = time.time(); chrome(url, ov); shot = time.time() - t0
        composite(ov, cam, HERE / f"opener-names-{v}{tag}.png")
        dom = chrome(url, dom=True)
        body = re.search(r"<body([^>]*)>", dom).group(1)
        page = {k: (m.group(1).replace("&amp;", "&") if (m := re.search(rf'data-{k}="([^"]*)"', body)) else None)
                for k in ("check", "notes", "name", "device", "nicks", "fonts")}
        shown = {"burn": re.search(r'class="burn"[^>]*>([^<]*)<', dom),
                 "flash": re.search(r'class="flash on"[^>]*>([^<]*)<', dom)}
        page["nickname_shown"] = {k: m.group(1) for k, m in shown.items() if m}
        rep[f"frame{tag or '-calm'}"] = {"chrome_s": round(shot, 2), "png": f"opener-names-{v}{tag}.png",
                                         "camera": clean_report(ov, cam), "page": page}
    return rep


if __name__ == "__main__":
    t0 = time.time()
    out = [run(v) for v in sys.argv[1:]]
    print(json.dumps({"seconds": round(time.time() - t0, 1), "variants": out}, indent=1, ensure_ascii=False))
