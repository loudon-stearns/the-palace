#!/usr/bin/env python3
"""Steer the Generator, the remake: "At 96 px, the warp's one clear lead".

This shows the one test of eight where the warp led by more than its own random fill moves the score:
frame A, then seed-lock and warped at the 96 px step, with their scores. It also carries the whole count
by preregistration.md's rule, the page's claim and BLUELINE's reading, each on a sourced line.

It reads ruler-rerun.json (written by rerun.py: BLUELINE's consistency ruler re-scoring the M3 renders
copied from commit fe9f4873) and three frames in data/renders-sweep/. The first version's files
(make.py, steer-the-generator.*) are kept and untouched.

Run from this folder:  python3 make_v2.py      (Pillow, numpy; Chrome for the PNG)
"""
import base64, io, json, os, subprocess, hashlib
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
D = lambda *p: os.path.join(HERE, *p)
R = json.load(open(D("ruler-rerun.json"))); P = R["pairs"]
STEM = "steer-the-generator-v2"

ROWS = [("naive", "m3_naive", "m3_seedlock"), ("fill1", "m35_fill1", "m35_seedlock"),
        ("fill2", "m36_100_warped", "m36_100_seedlock"), ("290", "m36_060_warped", "m36_060_seedlock"),
        ("169", "m36_035_warped", "m36_035_seedlock"), ("96", "m36_020_warped", "m36_020_seedlock"),
        ("48", "m36_010_warped", "m36_010_seedlock"), ("chain", None, None)]


def count(metric):
    g = []
    for key, w, s in ROWS:
        if key == "chain":
            v = (np.mean([P[f"m37_warped_{i}{i+1}"][metric] for i in range(5)])
                 - np.mean([P[f"m37_seedlock_{i}{i+1}"][metric] for i in range(5)]))
        else:
            v = P[w][metric] - P[s][metric]
        g.append((key, float(v)))
    yard = abs(g[2][1] - g[1][1])
    leads = [(k, v, "within" if abs(v) <= yard else "beyond") for k, v in g if v > 0]
    return {"yardstick_two_fills": yard, "gaps": dict(g), "ahead": len(leads),
            "behind": sum(v < 0 for _, v in g), "leads": leads}


C = {m: count(m) for m in ("embed_cos", "color_corr")}
like, col = C["embed_cos"], C["color_corr"]
assert [k for k, _, _ in like["leads"]] == ["290", "96"] and all(r == "within" for *_, r in like["leads"])
assert [(k, r) for k, _, r in col["leads"]] == [("96", "beyond")]
s96, w96 = P["m36_020_seedlock"], P["m36_020_warped"]


def thumb(rel, w):
    im = Image.open(D("data", rel)).convert("RGB")
    h = round(w * im.height / im.width)
    buf = io.BytesIO(); im.resize((w * 2, h * 2), Image.LANCZOS).save(buf, "JPEG", quality=86)  # no metadata
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode(), h


INK, MUTE, RED, BG = "#1d1d1b", "#6b6a64", "#b8322a", "#f3f1ea"
F = "font-family='Menlo, SFMono-Regular, monospace'"
W = 1000; out = []; add = out.append
x0, y0, tw = 36, 34, 196
add(f"<text x='{x0}' y='{y0}' {F} font-size='15' fill='{MUTE}'>96 px into the motion · one render each</text>")
frames = [("renders-sweep/A.png", ["frame A"], None),
          ("renders-sweep/B_t020_seedlock.png", ["seed-lock:", "A's noise, reused"], s96),
          ("renders-sweep/B_t020_warped.png", ["warped: A's noise,", "moved with the pose"], w96)]
fx = x0; ty = y0 + 14
for rel, lab, sc in frames:
    uri, th = thumb(rel, tw)
    add(f"<image href='{uri}' x='{fx}' y='{ty}' width='{tw}' height='{th}'/>")
    add(f"<rect x='{fx}' y='{ty}' width='{tw}' height='{th}' fill='none' stroke='#888'/>")
    for i, l in enumerate(lab):
        add(f"<text x='{fx}' y='{ty + th + 22 + 19 * i}' {F} font-size='15' fill='{INK}'>{l}</text>")
    if sc:
        c_ = RED if sc is w96 else INK
        add(f"<text x='{fx}' y='{ty + th + 76}' {F} font-size='15' fill='{c_}'>colour match to A</text>")
        add(f"<text x='{fx}' y='{ty + th + 98}' {F} font-size='20' font-weight='bold' fill='{c_}'>{sc['color_corr']:.3f}</text>")
    fx += tw + 16

hx = fx + 8; L = []
L += [("20", RED, "bold", "of 8 tests, the one lead")]
L += [("20", RED, "bold", "bigger than a redraw:")]
L += [("15", RED, "normal", f"colour {col['gaps']['96']:+.3f}; redrawing")]
L += [("15", RED, "normal", "the warp's random cells")]
L += [("15", RED, "normal", f"moved it {col['yardstick_two_fills']:.3f}")]
L += [("10", MUTE, "normal", "")]
L += [("15", INK, "normal", f"colour: {col['ahead']} ahead, {col['behind']} behind")]
L += [("15", INK, "normal", f"likeness to A: {like['ahead']} ahead, {like['behind']} behind;")]
L += [("15", INK, "normal", f"both within a redraw's {like['yardstick_two_fills']:.3f}")]
L += [("10", MUTE, "normal", "")]
L += [("15", MUTE, "normal", "the page: never beat seed-lock")]
yy = y0 + 30
for size, colr, wt, txt in L:
    yy += int(size) + 9 if txt else int(size)
    if txt:
        add(f"<text x='{hx}' y='{yy}' {F} font-size='{size}' font-weight='{wt}' fill='{colr}'>{txt}</text>")
H = max(yy, ty + round(tw * 1216 / 832) + 100) + 40
add(f"<text x='{x0}' y='{H - 14}' {F} font-size='14' fill='{MUTE}'>all 8 tests: one prompt, one starting noise, one pose pair</text>")
doc = (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>"
       f"<rect width='100%' height='100%' fill='{BG}'/>" + "".join(out) + "</svg>")
open(D(STEM + ".svg"), "w").write(doc)
html = D("_render_v2.html"); open(html, "w").write(f"<html><body style='margin:0'>{doc}</body></html>")
subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless=new", "--disable-gpu",
                "--hide-scrollbars", "--force-device-scale-factor=2", f"--window-size={W},{H}",
                f"--screenshot={D(STEM + '.png')}", "file://" + html], check=True, capture_output=True)
os.remove(html)
Image.open(D(STEM + ".png")).convert("RGB").save(D(STEM + ".png"))     # drop any chunks

import re
texts = re.findall(r"<text[^>]*>([^<]*)</text>", doc)
toks = " ".join(texts).split()
words = [t for t in toks if re.search(r"[A-Za-z]", t)]; nums = [t for t in toks if not re.search(r"[A-Za-z]", t)]
check = {"source": "ruler-rerun.json (BLUELINE consistency_ruler.py re-scoring the commit fe9f4873 renders)",
         "preregistration_sha256": hashlib.sha256(open(D("preregistration.md"), "rb").read()).hexdigest(),
         "shown": [f for f, _, _ in frames], "scores_96px": {"seedlock": s96, "warped": w96},
         "counts": C, "face_word_tokens": len(words), "face_number_tokens": len(nums)}
json.dump(check, open(D(STEM + "-check.json"), "w"), indent=2)
print(json.dumps({"words": len(words), "numbers": len(nums), "like": like["leads"], "col": col["leads"]}))
