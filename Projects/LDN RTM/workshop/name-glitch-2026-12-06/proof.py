"""Proofs for 2026-12-06: the series' name large on OPENER and END, END's sigil on a TV, and the
glitches messing up the name. Renders the page headless through Chrome with the URLs rtm.py itself
builds (opener_spec for 30.1, end_spec), puts the webcam still under the camera hole, and makes a
sheet of messed-up names held on END's big line.

    python3 proof.py            # writes the PNGs beside this file
"""
import re, subprocess, sys
from pathlib import Path
from urllib.parse import quote
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).parent
OBS = HERE.parents[1] / "obs"
sys.path.insert(0, str(OBS))
import rtm  # noqa: E402

WEBCAM = HERE.parents[1] / "workshop/opener-proofs-2026-12-05/extract/webcam.png"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def chrome(url, out=None, dom=False):
    args = [CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
            "--window-size=1920,1080", "--force-device-scale-factor=1", "--default-background-color=00000000",
            "--virtual-time-budget=4000", "--run-all-compositor-stages-before-draw"]
    args += ["--dump-dom"] if dom else [f"--screenshot={out}"]
    return subprocess.run(args + [url], capture_output=True, text=True, timeout=90).stdout


def render(sp, name, extra=""):
    url = OBS.joinpath("opener/opener.html").as_uri() + "?" + sp["query"] + "&t=2.3" + extra
    over = HERE / f"{name}-overlay.png"
    chrome(url, out=str(over))
    body = re.search(r"<body[^>]*>", chrome(url, dom=True)).group(0)
    attrs = dict(re.findall(r'data-(\w+)="([^"]*)"', body))
    x, y, w, h = sp["cam"]
    wc = Image.open(WEBCAM).convert("RGB")
    k = max(w / wc.width, h / wc.height); sw, sh = round(wc.width * k), round(wc.height * k)
    wc = wc.resize((sw, sh), Image.LANCZOS).crop(((sw - w) // 2, (sh - h) // 2, (sw - w) // 2 + w, (sh - h) // 2 + h))
    base = Image.new("RGBA", (1920, 1080), (0, 0, 0, 255)); base.paste(wc, (x, y))
    img = Image.alpha_composite(base, Image.open(over).convert("RGBA")).convert("RGB")
    over.unlink()
    img.save(HERE / f"{name}.png")
    print(f"{name}: check={attrs.get('check')} shown={attrs.get('shown')!r} tv={attrs.get('tv')} name={attrs.get('name')}")
    return img, attrs


rs = rtm.rows()
r = rs[rtm._find("30.1", rs)]
op, end = rtm.opener_spec(r), rtm.end_spec()
render(op, "opener-split")
render(op, "opener-split-tear", "&glitch=tear&at=40")
render(end, "end-split")
render(end, "end-split-tear", "&glitch=tear&at=58")

# the sheet: twelve glitch frames of END's big line, each a different messed-up name
tiles = []
for v in range(12):
    img, a = render(end, f"_v{v}", f"&glitch=scramble&v={v}")
    tiles.append((img.crop((960, 560, 1920, 800)), a.get("shown", "").split("|")[0]))
    (HERE / f"_v{v}.png").unlink()
sheet = Image.new("RGB", (960 * 2, 240 * 6), (4, 8, 5))
for i, (t, _) in enumerate(tiles):
    sheet.paste(t, ((i % 2) * 960, (i // 2) * 240))
sheet.save(HERE / "end-name-glitches.png")
print("sheet:", " / ".join(s for _, s in tiles))

# the end card resting on his other names, as a glitch leaves it: every name the pool holds
rests = list(dict.fromkeys(end["versions"] + end["nicknames"]))
tiles = []
for i, n in enumerate(rests):
    img, a = render(end, f"_r{i}", "&rest=" + quote(n))
    tiles.append(img.crop((960, 560, 1920, 900)))
    (HERE / f"_r{i}.png").unlink()
cols, th = 2, 340
sheet = Image.new("RGB", (960 * cols, th * ((len(tiles) + cols - 1) // cols)), (4, 8, 5))
for i, t in enumerate(tiles):
    sheet.paste(t, ((i % cols) * 960, (i // cols) * th))
sheet.save(HERE / "end-name-rests.png")
print("rests:", " / ".join(rests))
