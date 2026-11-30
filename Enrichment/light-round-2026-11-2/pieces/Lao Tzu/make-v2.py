"""Lao Tzu, light round 2026-11-2: one character, three times (v2, the remake after the challenge).

The opening clause of the received Tao Te Ching, 道可道非常道, drawn large with the three 道 marked;
above it the verb senses of 道 in Carus's own words (1898); under each 道 the word three translations
and the page's wording chose, with the sense each middle word takes (sources-v2.json; every line
checked by eye in the scans kept in evidence/). v1 is make.py and its lao-tzu.* outputs, kept.

The six characters are drawn as outlines taken from Songti TC Regular (macOS) with fontTools, so the
picture does not depend on a CJK font being present where it is shown. The script checks that every
character is in the font's cmap and has contours, that the three 道 outlines are identical and differ
from the other three, and, in the PNG, that the three 道 crops match each other and differ from 可.

Run from this folder:  python3 make-v2.py   (fontTools + Pillow; PNG by headless Chrome at 2x)
No randomness; the seed in jobs.json is 0 and unused.
"""
import json, pathlib, subprocess, sys, hashlib
from fontTools.ttLib import TTCollection
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
from PIL import Image, ImageChops

HERE = pathlib.Path(__file__).resolve().parent
SRC = json.loads((HERE / "sources-v2.json").read_text())
PAPER, INK, INK2, INK3, RULE, RED, FILL = "#f0eee5", "#1a1916", "#3a3a35", "#6a6862", "#b8b09a", "#c8261a", "#dcd9ca"
FONT = "font-family=\"'JetBrains Mono','IBM Plex Mono',ui-monospace,Menlo,monospace\""
SONGTI, FACE = "/System/Library/Fonts/Supplemental/Songti.ttc", "Songti TC Regular"

LINE = SRC["chinese"]["text"]
assert LINE == "道可道非常道", LINE
DAO = [i for i, ch in enumerate(LINE) if ch == "道"]
assert DAO == [0, 2, 5]

# ---- glyph outlines -------------------------------------------------------------------------
font = next(f for f in TTCollection(SONGTI).fonts if f["name"].getDebugName(4) == FACE)
cmap, gs = font.getBestCmap(), font.getGlyphSet()
UPM = font["head"].unitsPerEm
check = {"font": f"{FACE} ({SONGTI})", "glyphs": {}}


def outline(ch):
    cp = ord(ch)
    if cp not in cmap:
        sys.exit(f"{ch} U+{cp:04X} is not in {FACE}")
    name = cmap[cp]
    pen, bp = SVGPathPen(gs), BoundsPen(gs)
    gs[name].draw(pen); gs[name].draw(bp)
    d = pen.getCommands()
    if not d or bp.bounds is None:
        sys.exit(f"{ch} has no contours in {FACE}")
    check["glyphs"][ch] = {"glyph": name, "bounds": bp.bounds, "path_sha": hashlib.sha1(d.encode()).hexdigest()[:12]}
    return d, bp.bounds


def glyph(ch, cx, cy, size, fill):
    """the character centred on (cx, cy), its em box `size` px tall"""
    d, (x0, y0, x1, y1) = outline(ch)
    s = size / UPM
    tx, ty = cx - s * (x0 + x1) / 2, cy + s * (y0 + y1) / 2
    return f'<path transform="translate({tx:.2f},{ty:.2f}) scale({s:.5f},{-s:.5f})" d="{d}" fill="{fill}"/>'


for ch in set(LINE):
    outline(ch)
shas = [check["glyphs"][ch]["path_sha"] for ch in LINE]
check["dao_outlines_identical"] = len({shas[i] for i in DAO}) == 1
check["others_differ_from_dao"] = all(shas[i] != shas[0] for i in range(6) if i not in DAO)
check["six_distinct_outlines_for_four_characters"] = len(set(shas)) == 4

# ---- layout -----------------------------------------------------------------------------------
W = 1000
X0, CW = 345, 104                      # first character column centre, column pitch
COLX = [X0 + i * CW for i in range(6)]
CY, CSIZE = 172, 78                    # character row
LEFT = 262                             # right edge of the credit column
words_in_picture = []


def t(x, y, s, size=16, fill=INK2, anchor="middle", weight=400, style="normal", count=True):
    if count:
        words_in_picture.extend(s.split())
    return (f'<text x="{x:.1f}" y="{y:.1f}" {FONT} font-size="{size}" font-weight="{weight}" font-style="{style}" '
            f'fill="{fill}" text-anchor="{anchor}">{s}</text>')


body = []
body.append(t(W / 2, 44, "ONE CHARACTER, THREE TIMES", size=24, fill=INK, weight=700))
# the senses, in Carus's words, with the character drawn inline
sense_line = '"to walk, or to tread; to speak or to declare; to argue or to reason"'
lead = "as a verb:"
x_start = 92
body.append(glyph("道", x_start + 9, 75, 20, INK2))
body.append(t(x_start + 26, 81, lead, size=15, fill=INK2, anchor="start"))
body.append(t(x_start + 26 + 11 * 9.0 + 4, 81, sense_line, size=15, fill=INK2, anchor="start"))
body.append(t(x_start + 26 + 11 * 9.0 + 4 + len(sense_line) * 9.0, 104, "Carus, 1898", size=13, fill=INK3, anchor="end"))

CY2 = CY + 22
for i, ch in enumerate(LINE):
    body.append(glyph(ch, COLX[i], CY2, CSIZE, RED if i in DAO else INK3))
    body.append(t(COLX[i], CY2 + 62, SRC["glosses"]["pinyin"][ch], size=15, fill=RED if i in DAO else INK3, count=False))

# the bracket joining the three: one line, a tick up to each 道
by = CY2 + 84
body.append(f'<path d="M{COLX[0]},{by} L{COLX[5]},{by}" stroke="{RED}" stroke-width="1.6" fill="none"/>')
for i in DAO:
    body.append(f'<path d="M{COLX[i]},{by} L{COLX[i]},{by - 8}" stroke="{RED}" stroke-width="1.6"/>')
body.append(f'<rect x="{(COLX[2] + COLX[5]) / 2 - 92}" y="{by - 9}" width="184" height="18" fill="{PAPER}"/>')
body.append(t((COLX[2] + COLX[5]) / 2, by + 5, "the same character", size=14, fill=RED))

# the four readings; under each middle word, the sense it takes (or that it is coined)
rows = SRC["readings"]
y = by + 62
for r in rows:
    body.append(t(LEFT, y, r["who"], size=15, fill=INK2, anchor="end"))
    for i, w in zip(DAO, r["words"]):
        body.append(t(COLX[i], y, w, size=18, fill=INK, weight=600))
    if r["sense"] == "coined":      # Chalmers coined the verb, and glossed it himself: show both
        body.append(t(COLX[2], y + 19, "coined, glossed", size=12, fill=INK3, style="italic"))
        body.append(t(COLX[2], y + 34, '"' + r["own_gloss"].strip("()") + '"', size=12, fill=INK3, style="italic"))
        y += 12
    else:
        body.append(t(COLX[2], y + 19, r["sense"], size=12, fill=INK3, style="italic"))
    y += 58
band_bottom = y - 26
H = int(band_bottom + 26)
check["frame_height"] = H
check["senses_in_carus"] = [r["sense"] for r in rows if r["sense"] != "coined" and r["sense"] not in sense_line] == []
bands = [f'<rect x="{COLX[i] - CW / 2 + 6:.1f}" y="{CY2 - 52}" width="{CW - 12}" height="{band_bottom - (CY2 - 52)}" fill="{FILL}" rx="4"/>' for i in DAO]
body = bands + body

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
       f'<rect width="{W}" height="{H}" fill="{PAPER}"/>' + "".join(body) + "</svg>")
(HERE / "lao-tzu-v2.svg").write_text(svg)

html = HERE / "_raster.html"
html.write_text(f'<!doctype html><meta charset="utf-8"><style>html,body{{margin:0;background:{PAPER}}}</style>{svg}')
chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=2",
                f"--window-size={W},{H}", f"--screenshot={HERE / 'lao-tzu-v2.png'}", html.as_uri()],
               check=True, capture_output=True)
html.unlink()

# ---- checks on the PNG itself: the three 道 render alike, and unlike 可 (a missing-glyph box would make them all alike)
png = Image.open(HERE / "lao-tzu-v2.png").convert("L")
check["png_size"] = png.size


def crop(i):
    s = 2
    return png.crop((int((COLX[i] - 44) * s), int((CY2 - 44) * s), int((COLX[i] + 44) * s), int((CY2 + 44) * s)))


def diff(a, b):
    h = ImageChops.difference(a, b).histogram()
    return sum(v * k for k, v in enumerate(h)) / (a.width * a.height)


def ink(im):          # share of pixels darker than mid-grey: a drawn character has some, an empty box little
    h = im.histogram()
    return sum(h[:160]) / (im.width * im.height)


# the 道 cells sit on the fill band and the others on paper, so compare shapes by ink, not by raw pixels
masks = [crop(i).point(lambda v: 0 if v < 160 else 255) for i in range(6)]
check["png_dao_mean_diff"] = [round(diff(masks[0], masks[i]), 3) for i in DAO]
check["png_other_vs_dao_mean_diff"] = {LINE[i]: round(diff(masks[0], masks[i]), 2) for i in range(6) if i not in DAO}
check["png_ink_share"] = {f"{i}:{LINE[i]}": round(ink(crop(i)), 3) for i in range(6)}
check["words_in_picture"] = len(words_in_picture)
check["words"] = " ".join(words_in_picture)
(HERE / "lao-tzu-v2-check.json").write_text(json.dumps(check, indent=1, ensure_ascii=False))

ok = (check["dao_outlines_identical"] and check["others_differ_from_dao"] and check["six_distinct_outlines_for_four_characters"]
      and max(check["png_dao_mean_diff"]) < 5.0 and min(check["png_other_vs_dao_mean_diff"].values()) > 10
      and min(check["png_ink_share"].values()) > 0.05 and check["senses_in_carus"])
print(json.dumps({k: check[k] for k in ("dao_outlines_identical", "png_dao_mean_diff", "png_other_vs_dao_mean_diff",
                                        "png_ink_share", "words_in_picture")}, ensure_ascii=False))
if not ok:
    sys.exit("a glyph check failed; see lao-tzu-v2-check.json")
