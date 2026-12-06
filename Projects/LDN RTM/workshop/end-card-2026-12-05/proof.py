import json, re, subprocess, sys, urllib.parse
from pathlib import Path
from PIL import Image
PAGE = Path("/Users/loudonstearns/Documents/palace-rtm-navigator/Projects/LDN RTM/obs/opener/opener.html")
WEBCAM = Path("/Users/loudonstearns/Documents/The Palace/Projects/LDN RTM/workshop/opener-proofs-2026-12-05/extract/webcam.png")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
NICKS = ["L-Diggy", "Sonic Sensei", "Trickster", "L-Don", "noduoL", "Professor Compressor", "LDN"]
def chrome(url, out=None, dom=False):
    args = [CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
            "--window-size=1920,1080", "--force-device-scale-factor=1", "--default-background-color=00000000",
            "--virtual-time-budget=4000", "--run-all-compositor-stages-before-draw"]
    args += ["--dump-dom"] if dom else [f"--screenshot={out}"]
    return subprocess.run(args + [url], capture_output=True, text=True, timeout=90).stdout
lays = json.loads(re.search(r'<script type="application/json" id="layouts">(.*?)</script>', PAGE.read_text(), re.S).group(1))
for lay in sys.argv[1:]:
    for glitch in ("", "tear"):
        q = {"layout": lay, "card": "end", "num": "END", "title": "Loud’n Live", "line": "see you on the next page",
             "series": "Loudon Reads the Manual · Live 12", "mark": "LDN RTM", "glitches": "both", "nicks": "|".join(NICKS),
             "t": "2.3"}
        if glitch: q.update(glitch=glitch, at="30")
        url = PAGE.as_uri() + "?" + urllib.parse.urlencode(q, quote_via=urllib.parse.quote)
        name = f"end-{lay}{'-' + glitch if glitch else ''}"
        chrome(url, out=f"{name}-overlay.png")
        dom = chrome(url, dom=True)
        m = re.search(r'<body[^>]*>', dom)
        print(name, m.group(0)[:900] if m else "no body")
        x, y, w, h = lays[lay]["cam"]
        wc = Image.open(WEBCAM).convert("RGB")
        k = max(w / wc.width, h / wc.height); sw, sh = round(wc.width * k), round(wc.height * k)
        wc = wc.resize((sw, sh), Image.LANCZOS).crop(((sw - w) // 2, (sh - h) // 2, (sw - w) // 2 + w, (sh - h) // 2 + h))
        base = Image.new("RGBA", (1920, 1080), (0, 0, 0, 255)); base.paste(wc, (x, y))
        Image.alpha_composite(base, Image.open(f"{name}-overlay.png").convert("RGBA")).convert("RGB").save(f"{name}.png")
