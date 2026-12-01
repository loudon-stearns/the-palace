#!/usr/bin/env python3
"""Steer the Generator, the second remake (v3): "Where the one lead lives".

Shows frame A and the 96 px seed-lock and warped frames, with my split into a top and a bottom half
drawn on each. Beside the halves it prints the warped-minus-seed-lock gap on BLUELINE's colour score,
restricted to each half (from regions.py, preregistered in preregistration-regions.md). It carries the
eight-test count once, and the page's line and BLUELINE's line, each attributed.

It reads ruler-rerun.json (whole-frame counts), regions.json (the halves) and three frames in data/.
v1 (make.py) and v2 (make_v2.py) are kept and untouched.
Run from this folder:  python3 make_v3.py      (Pillow, numpy; Chrome for the PNG)
"""
import base64, io, json, os, re, subprocess, hashlib
import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__)); D = lambda *p: os.path.join(HERE, *p)
R = json.load(open(D("ruler-rerun.json")))["pairs"]; G = json.load(open(D("regions.json")))
STEM = "steer-the-generator-v3"

# the whole-frame colour count over the eight tests, as in v1 and v2
ROWS = [("m3_naive", "m3_seedlock"), ("m35_fill1", "m35_seedlock"), ("m36_100_warped", "m36_100_seedlock"),
        ("m36_060_warped", "m36_060_seedlock"), ("m36_035_warped", "m36_035_seedlock"),
        ("m36_020_warped", "m36_020_seedlock"), ("m36_010_warped", "m36_010_seedlock")]
gaps = [R[w]["color_corr"] - R[s]["color_corr"] for w, s in ROWS]
gaps.append(np.mean([R[f"m37_warped_{i}{i+1}"]["color_corr"] for i in range(5)])
            - np.mean([R[f"m37_seedlock_{i}{i+1}"]["color_corr"] for i in range(5)]))
ahead = int(sum(g > 0 for g in gaps)); behind = int(sum(g < 0 for g in gaps)); gaps = [float(g) for g in gaps]; lead96 = gaps[5]
assert (ahead, behind) == (1, 7) and max(gaps) == lead96
top, bot = G["gaps_96px"]["top"], G["gaps_96px"]["bottom"]
assert all(G["controls_pass"][k] for k in ("bg_known", "fig_known", "guard_broken_fails_bg_known")) and G["zero_pass"]


def thumb(rel, w):
    im = Image.open(D("data", rel)).convert("RGB"); h = round(w * im.height / im.width)
    im = im.resize((w * 2, h * 2), Image.LANCZOS)
    dr = ImageDraw.Draw(im); y = round(608 / 1216 * h * 2)                     # my split, drawn on the frame
    for x in range(0, w * 2, 18): dr.line([(x, y), (x + 10, y)], fill=(235, 235, 225), width=3)
    buf = io.BytesIO(); im.save(buf, "JPEG", quality=86)                       # re-encoded: no metadata
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode(), h


INK, MUTE, RED, BG = "#1d1d1b", "#6b6a64", "#b8322a", "#f3f1ea"
F = "font-family='Menlo, SFMono-Regular, monospace'"
W = 1000; out = []; add = out.append
x0 = 36; tw = 196
add(f"<text x='{x0}' y='34' {F} font-size='17' fill='{INK}'>8 tests, BLUELINE's colour score: warp behind in {behind}, ahead in {ahead}.</text>")
add(f"<text x='{x0}' y='58' {F} font-size='17' fill='{INK}'>The one lead ({lead96:+.3f}), at 96 px, one render each:</text>")
ty = 80
frames = [("renders-sweep/A.png", ["frame A"]), ("renders-sweep/B_t020_seedlock.png", ["seed-lock:", "A's noise, reused"]),
          ("renders-sweep/B_t020_warped.png", ["warped: A's noise,", "moved with the pose"])]
fx = x0
for rel, lab in frames:
    uri, th = thumb(rel, tw)
    add(f"<image href='{uri}' x='{fx}' y='{ty}' width='{tw}' height='{th}'/>")
    add(f"<rect x='{fx}' y='{ty}' width='{tw}' height='{th}' fill='none' stroke='#888'/>")
    for i, l in enumerate(lab):
        add(f"<text x='{fx}' y='{ty + th + 22 + 19 * i}' {F} font-size='15' fill='{INK}'>{l}</text>")
    fx += tw + 16
half = th / 2; cx = fx + 4
add(f"<text x='{cx}' y='{ty + 12}' {F} font-size='13' fill='{MUTE}'>warp minus seed-lock,</text>")
add(f"<text x='{cx}' y='{ty + 28}' {F} font-size='13' fill='{MUTE}'>colour, each half alone:</text>")
add(f"<text x='{cx}' y='{ty + half / 2 + 14}' {F} font-size='30' font-weight='bold' fill='{RED}'>{top:+.2f}</text>")
add(f"<text x='{cx}' y='{ty + half / 2 + 38}' {F} font-size='15' fill='{RED}'>top half: sky, fog, head</text>")
add(f"<line x1='{x0}' y1='{ty + half}' x2='{cx + 250}' y2='{ty + half}' stroke='{MUTE}' stroke-dasharray='5 5'/>")
add(f"<text x='{cx}' y='{ty + half + half / 2 + 14}' {F} font-size='30' font-weight='bold' fill='{INK}'>{bot:+.2f}</text>")
add(f"<text x='{cx}' y='{ty + half + half / 2 + 38}' {F} font-size='15' fill='{INK}'>bottom half: body, ground</text>")
add(f"<text x='{cx}' y='{ty + th - 4}' {F} font-size='13' fill='{MUTE}'>(the split is mine)</text>")
yb = ty + th + 86
add(f"<text x='{x0}' y='{yb}' {F} font-size='15' fill='{MUTE}'>the page: warped noise never beat seed-lock</text>")
add(f"<text x='{x0}' y='{yb + 22}' {F} font-size='15' fill='{MUTE}'>BLUELINE's report: this lead is \"noise, not signal\"</text>")
add(f"<text x='{x0}' y='{yb + 44}' {F} font-size='15' fill='{MUTE}'>all 8 tests: one prompt, one starting noise, one pose pair</text>")
H = yb + 64
doc = (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>"
       f"<rect width='100%' height='100%' fill='{BG}'/>" + "".join(out) + "</svg>")
open(D(STEM + ".svg"), "w").write(doc)
html = D("_render_v3.html"); open(html, "w").write(f"<html><body style='margin:0'>{doc}</body></html>")
subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless=new", "--disable-gpu",
                "--hide-scrollbars", "--force-device-scale-factor=2", f"--window-size={W},{H}",
                f"--screenshot={D(STEM + '.png')}", "file://" + html], check=True, capture_output=True)
os.remove(html)
Image.open(D(STEM + ".png")).convert("RGB").save(D(STEM + ".png"))
texts = re.findall(r"<text[^>]*>([^<]*)</text>", doc); toks = " ".join(texts).split()
words = [t for t in toks if re.search(r"[A-Za-z]", t)]; nums = [t for t in toks if not re.search(r"[A-Za-z]", t)]
json.dump({"colour_gaps_8": gaps, "ahead": ahead, "behind": behind, "lead_96": lead96, "top_half_gap": top,
           "bottom_half_gap": bot, "regions_rule_sha256": hashlib.sha256(open(D("preregistration-regions.md"), "rb").read()).hexdigest(),
           "face_word_tokens": len(words), "face_number_tokens": len(nums)}, open(D(STEM + "-check.json"), "w"), indent=2)
print(len(words), len(nums), round(top, 3), round(bot, 3))
