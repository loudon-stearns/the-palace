#!/usr/bin/env python3
"""Steer the Generator: "Eight tests, one gap each". This draws the piece.

It reads ruler-rerun.json, which rerun.py wrote by re-running BLUELINE's consistency ruler on the M3
records copied from commit fe9f4873. It applies preregistration.md's rule, draws an SVG with four small
frames and two dot strips, and rasterises it through headless Chrome at 2x. It writes the counts to
steer-the-generator-check.json.

Run from this folder:  python3 make.py      (Pillow, numpy; Chrome for the PNG)
"""
import base64, io, json, os, subprocess, hashlib
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
D = lambda *p: os.path.join(HERE, *p)
R = json.load(open(D("ruler-rerun.json")))
P = R["pairs"]

ROWS = [  # (key, label, warped pair, seed-lock pair)
    ("naive", "482 px · naive warp", "m3_naive", "m3_seedlock"),
    ("fill1", "482 px · fill 1", "m35_fill1", "m35_seedlock"),
    ("fill2", "482 px · fill 2", "m36_100_warped", "m36_100_seedlock"),
    ("290", "290 px", "m36_060_warped", "m36_060_seedlock"),
    ("169", "169 px", "m36_035_warped", "m36_035_seedlock"),
    ("96", "96 px", "m36_020_warped", "m36_020_seedlock"),
    ("48", "48 px", "m36_010_warped", "m36_010_seedlock"),
    ("chain", "six-frame chain *", None, None),
]


def gaps(metric):
    out = []
    for key, label, w, s in ROWS:
        if key == "chain":
            v = (np.mean([P[f"m37_warped_{i}{i+1}"][metric] for i in range(5)])
                 - np.mean([P[f"m37_seedlock_{i}{i+1}"][metric] for i in range(5)]))
        else:
            v = P[w][metric] - P[s][metric]
        out.append((key, label, float(v)))
    yard = abs(out[2][2] - out[1][2])
    counted = [{"row": k, "gap": v, "side": "ahead" if v > 0 else "behind",
                "fill_rule": "within" if abs(v) <= yard else "beyond"} for k, _, v in out]
    return out, yard, counted


G = {m: gaps(m) for m in ("embed_cos", "color_corr")}


def thumb(rel, w=150):
    im = Image.open(D("data", rel)).convert("RGB")
    h = round(w * im.height / im.width)
    im = im.resize((w * 2, h * 2), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, "JPEG", quality=86)          # re-encoded: no metadata travels
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode(), w, h


INK, MUTE, RED, GRID, BG = "#1d1d1b", "#6b6a64", "#c0392b", "#d8d5cc", "#f3f1ea"
FONT = "font-family='Menlo, SFMono-Regular, monospace'"
W = 1000
svg = []
add = svg.append

# --- four frames -------------------------------------------------------------------------------
frames = [("renders/A.png", "frame A"), ("renders/B_warped.png", "naive warp"),
          ("renders-gtf/B_warped_gtf.png", "fill 1"), ("renders-sweep/B_t100_warped.png", "fill 2")]
x0, y0 = 40, 30
add(f"<text x='{x0}' y='{y0}' {FONT} font-size='15' fill='{MUTE}'>the 482 px jump</text>")
fx = x0
for rel, lab in frames:
    uri, tw, th = thumb(rel, 132)
    add(f"<image href='{uri}' x='{fx}' y='{y0 + 14}' width='{tw}' height='{th}'/>")
    add(f"<rect x='{fx}' y='{y0 + 14}' width='{tw}' height='{th}' fill='none' stroke='#888' stroke-width='1'/>")
    add(f"<text x='{fx}' y='{y0 + 14 + th + 22}' {FONT} font-size='15' fill='{INK}'>{lab}</text>")
    fx += tw + 14
# bracket under fill 1 and fill 2
bx1 = x0 + 2 * (132 + 14); bx2 = x0 + 3 * (132 + 14) + 132; by = y0 + 14 + round(132 * 1216 / 832) + 34
add(f"<path d='M{bx1} {by} v8 H{bx2} v-8' fill='none' stroke='{RED}' stroke-width='2'/>")
add(f"<text x='{(bx1 + bx2) / 2}' y='{by + 28}' text-anchor='middle' {FONT} font-size='15' fill='{RED}'>one warp, two random fills</text>")

# --- headline at right of the frames --------------------------------------------------------------
hx = fx + 16
e_ahead = sum(c["side"] == "ahead" for c in G["embed_cos"][2]); c_ahead = sum(c["side"] == "ahead" for c in G["color_corr"][2])
e = G["embed_cos"][2]; c = G["color_corr"][2]
cnt = lambda cs, side: sum(x["side"] == side for x in cs)
add(f"<text x='{hx}' y='{y0 + 40}' {FONT} font-size='17' fill='{MUTE}'>the page:</text>")
add(f"<text x='{hx}' y='{y0 + 64}' {FONT} font-size='19' fill='{INK}'>warp never beat seed-lock</text>")
add(f"<text x='{hx}' y='{y0 + 112}' {FONT} font-size='17' fill='{MUTE}'>BLUELINE's ruler, re-run, 8 tests:</text>")
add(f"<text x='{hx}' y='{y0 + 142}' {FONT} font-size='20' font-weight='bold' fill='{RED}'>likeness: {cnt(e,'ahead')} ahead, {cnt(e,'behind')} behind</text>")
add(f"<text x='{hx}' y='{y0 + 180}' {FONT} font-size='20' font-weight='bold' fill='{RED}'>colour: {cnt(c,'ahead')} ahead, {cnt(c,'behind')} behind</text>")

# --- two dot strips ---------------------------------------------------------------------------------
top = 330; rowh = 30; labw = 200
panels = [("embed_cos", "likeness (embed_cos)", -0.06, 0.04, 300, 270),
          ("color_corr", "colour (color_corr)", -0.62, 0.30, 660, 260)]
for i, (_, lab, _, _) in enumerate(ROWS):
    y = top + 40 + i * rowh
    add(f"<text x='{x0}' y='{y + 5}' {FONT} font-size='15' fill='{INK}'>{lab}</text>")
for metric, title, lo, hi, px, pw in panels:
    rows, yard, _ = G[metric]
    sx = lambda v: px + (v - lo) / (hi - lo) * pw
    add(f"<text x='{px}' y='{top}' {FONT} font-size='15' fill='{MUTE}'>{title}</text>")
    y_end = top + 40 + 7 * rowh + 14
    add(f"<line x1='{sx(0)}' y1='{top + 18}' x2='{sx(0)}' y2='{y_end}' stroke='{INK}' stroke-width='1.2'/>")
    add(f"<text x='{sx(0) - 6}' y='{y_end + 20}' text-anchor='end' {FONT} font-size='14' fill='{MUTE}'>behind</text>")
    add(f"<text x='{sx(0) + 6}' y='{y_end + 20}' {FONT} font-size='14' fill='{MUTE}'>ahead</text>")
    for i, (key, _, v) in enumerate(rows):
        y = top + 40 + i * rowh
        add(f"<line x1='{px}' y1='{y}' x2='{px + pw}' y2='{y}' stroke='{GRID}' stroke-width='1'/>")
        if v < lo:   # off scale: arrow at the left edge, value written
            add(f"<path d='M{px + 10} {y - 6} L{px} {y} L{px + 10} {y + 6} Z' fill='{INK}'/>")
            add(f"<text x='{px + 16}' y='{y + 5}' {FONT} font-size='13' fill='{INK}'>{v:+.3f}</text>")
        else:
            add(f"<circle cx='{sx(v):.1f}' cy='{y}' r='6' fill='{INK}'/>")
            tx = sx(v) + (10 if v >= 0 else -10)
            add(f"<text x='{tx:.1f}' y='{y + 5}' text-anchor='{'start' if v >= 0 else 'end'}' {FONT} font-size='13' fill='{MUTE}'>{v:+.3f}</text>")
    # the two fills, joined in red
    y1, y2 = top + 40 + rowh, top + 40 + 2 * rowh
    v1, v2 = rows[1][2], rows[2][2]
    add(f"<path d='M{sx(v1):.1f} {y1} L{sx(v2):.1f} {y2}' stroke='{RED}' stroke-width='2.5'/>")
    for v, y in ((v1, y1), (v2, y2)):
        add(f"<circle cx='{sx(v):.1f}' cy='{y}' r='6' fill='{RED}'/>")
    lx = max(sx(v1), sx(v2)) + 14 if metric == "color_corr" else px + pw
    anchor = "start" if metric == "color_corr" else "end"
    add(f"<text x='{lx:.1f}' y='{(y1 + y2) / 2 + 5}' text-anchor='{anchor}' {FONT} font-size='13' fill='{RED}'>{yard:.3f} apart</text>")

H = top + 40 + 7 * rowh + 66
add(f"<text x='{x0}' y='{H}' {FONT} font-size='14' fill='{MUTE}'>each dot: warped minus seed-lock · * neighbour to neighbour</text>")
H += 22
doc = (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>"
       f"<rect width='100%' height='100%' fill='{BG}'/>" + "".join(svg) + "</svg>")
open(D("steer-the-generator.svg"), "w").write(doc)

html = D("_render.html")
open(html, "w").write(f"<html><body style='margin:0'>{doc}</body></html>")
chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=2",
                f"--window-size={W},{H}", f"--screenshot={D('steer-the-generator.png')}", "file://" + html],
               check=True, capture_output=True)
os.remove(html)
im = Image.open(D("steer-the-generator.png")).convert("RGB"); im.save(D("steer-the-generator.png"))  # drop chunks

check = {"source": "ruler-rerun.json (BLUELINE consistency_ruler.py re-run on commit fe9f4873 files)",
         "preregistration_sha256": hashlib.sha256(open(D("preregistration.md"), "rb").read()).hexdigest(),
         "max_abs_diff_rerun_vs_verdicts": R["max_abs_diff"], "fills": R["fills"]}
for m in G:
    rows, yard, counted = G[m]
    check[m] = {"yardstick_two_fills": yard, "rows": counted,
                "ahead": sum(c["side"] == "ahead" for c in counted), "behind": sum(c["side"] == "behind" for c in counted),
                "within": sum(c["fill_rule"] == "within" for c in counted), "beyond": sum(c["fill_rule"] == "beyond" for c in counted),
                "max_ahead": max(c["gap"] for c in counted)}
json.dump(check, open(D("steer-the-generator-check.json"), "w"), indent=2)
print(json.dumps({m: {k: check[m][k] for k in ("yardstick_two_fills", "ahead", "behind", "within", "beyond", "max_ahead")} for m in G}, indent=1))
