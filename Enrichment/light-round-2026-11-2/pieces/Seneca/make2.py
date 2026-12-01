"""Seneca — the reckoning of De Brevitate Vitae 3.2, drawn (remake, after challenge.md).

Run from this folder:  python3 -I make2.py
Reads sources-2.json and hermes-3.txt (the Latin, hand-transcribed from Hermes 1905, checked against archive.org's
OCR by check_transcription.py). Draws reckoning-2.svg, rasterises reckoning-2.png at 2x through headless Chrome, and
writes reckoning-2-check.json. No randomness (seed 0 is recorded only because the bench asks for one).

Seneca's Latin is set in Georgia Italic; the glosses, which are this piece's, in JetBrains Mono. The two faces are
the picture's way of saying whose words are whose.
"""
import json, pathlib, re, subprocess
from PIL import Image, ImageFont

HERE = pathlib.Path(__file__).parent
SRC = json.loads((HERE / "sources-2.json").read_text())
S3 = None
SECS = {l.split("|", 1)[0]: l.split("|", 1)[1] for l in (HERE / "hermes-3.txt").read_text().splitlines()
        if "|" in l and not l.startswith("#")}
S2 = SECS["2"]
S3 = SECS["3"]

PAPER, INK, INK2, INK3, RULE, RED, FILL = "#f0eee5", "#1a1916", "#3a3a35", "#6a6862", "#b8b09a", "#c8261a", "#dcd9ca"
MONO = str(pathlib.Path.home() / "Library/Fonts/JetBrainsMono-Regular.ttf")
MONOB = str(pathlib.Path.home() / "Library/Fonts/JetBrainsMono-Bold.ttf")
SERIFI = "/System/Library/Fonts/Supplemental/Georgia Italic.ttf"
FACE = {MONO: "JetBrains Mono", MONOB: "JetBrains Mono", SERIFI: "Georgia"}

check = {"latin_found_in_hermes_3_2": {}, "overflow": [], "words_in_picture": 0}
words_in_picture = []


def latin_ok(s):
    """Every Latin string drawn must occur, as printed, in Hermes's 3.2 (ignoring case and commas)."""
    norm = lambda x: re.sub(r"[,;:]", "", x.lower())
    ok = norm(s) in norm(S2)
    check["latin_found_in_hermes_3_2"][s] = ok
    assert ok, f"not in Hermes 3.2: {s}"
    return s


def width(s, f, size):
    return ImageFont.truetype(f, size).getlength(s)


body = []
W = 1000
RIGHT = W - 56


def t(x, y, s, f=MONO, size=16, fill=INK, anchor="start", italic=False, weight=None, count=True, letter=0):
    w = width(s, f, size) + letter * len(s)
    x0 = x - (w if anchor == "end" else w / 2 if anchor == "middle" else 0)
    if x0 < 24 or x0 + w > W - 24:
        check["overflow"].append(s)
    if count:
        words_in_picture.extend(s.split())
    style = ' font-style="italic"' if f == SERIFI else ""
    wt = ' font-weight="700"' if f == MONOB else ""
    ls = f' letter-spacing="{letter}"' if letter else ""
    s_esc = s.replace("&", "&amp;").replace("<", "&lt;")
    body.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{FACE[f]}" font-size="{size}" fill="{fill}" '
                f'text-anchor="{anchor}"{style}{wt}{ls}>{s_esc}</text>')


def line(x1, y1, x2, y2, stroke=INK, w=1.5):
    body.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{w}"/>')


# ---- head: what this is, in one line, with Seneca's own word for it
t(56, 46, "ON THE SHORTNESS OF LIFE 3.2", MONOB, 13, INK3, letter=1.2)

# ---- the list: his order, his two verbs, one line each
LX, GX, ROW = 56, 250, 34
y = 104
for g in SRC["groups"]:
    y0 = y
    for it in g["items"]:
        latin_ok(it["latin"])
        t(GX, y, it["gloss"], MONO, 19, INK)
        y += ROW
    y1 = y - ROW
    # a brace: one word of his governs every line beside it
    bx = GX - 26
    line(bx, y0 - 15, bx, y1 + 5, INK3, 1.5)
    line(bx, y0 - 15, bx + 8, y0 - 15, INK3, 1.5)
    line(bx, y1 + 5, bx + 8, y1 + 5, INK3, 1.5)
    mid = (y0 + y1) / 2
    gl = g["gloss"] + ("  …  " + g["verb"]["gloss"] if "verb" in g else "")
    t(LX, mid - 6, latin_ok(g["latin"]), SERIFI, 22, INK2)
    t(LX, mid + 18, g["gloss"], MONO, 15, INK3)
    if "verb" in g:
        # the verb that closes the seven: where it stands in the Latin, after cliens
        t(LX, mid + 52, latin_ok(g["verb"]["latin"]), SERIFI, 17, INK3)
        t(LX, mid + 72, g["verb"]["gloss"], MONO, 13, INK3)
    y += 22

check["rows"] = sum(len(g["items"]) for g in SRC["groups"])
check["items_per_verb"] = {g["latin"]: len(g["items"]) for g in SRC["groups"]}
# Seneca's own count of his anaphora, read from the Latin, must equal the rows drawn under each word
check["quantum_in_3_2"] = len(re.findall(r"\bquantum\b", S2))
check["adice_in_3_2"] = len(re.findall(r"\badice\b", S2))
assert check["quantum_in_3_2"] == check["items_per_verb"]["quantum"] == 7
assert check["adice_in_3_2"] == check["items_per_verb"]["adice"] == 2

# ---- the sum, under a rule: the claim's centre
y += 6
line(GX - 26, y, RIGHT, y, INK, 2)
y += 40
t(GX - 26, y, latin_ok(SRC["sum"]["latin"]), SERIFI, 22, INK2)
y += 38
t(GX - 26, y, SRC["sum"]["gloss"], MONOB, 22, RED)
y += 56

# ---- 3.3, visibly: the same "how much … has taken" comes back with a second list
norm = lambda x: re.sub(r"[,;:.]", "", x.lower())
for w in SRC["next"]["latin"]:
    assert norm(w) in norm(S3), f"not in Hermes 3.3: {w}"
check["latin_found_in_hermes_3_3"] = SRC["next"]["latin"]
for i, part in enumerate(SRC["next"]["lines"]):
    t(GX - 26, y, part, MONO, 15, INK2 if i else INK3)
    y += 24
y += 18
# ---- foot: the contested word
for part in SRC["foot"]:
    t(56, y, part, MONO, 12, INK3)
    y += 18
y -= 18
H = int(y + 30)

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
       f'<rect width="{W}" height="{H}" fill="{PAPER}"/>' + "".join(body) + "</svg>")
(HERE / "reckoning-2.svg").write_text(svg)

html = HERE / "_raster2.html"
fontcss = (f"@font-face{{font-family:'JetBrains Mono';src:url('{pathlib.Path(MONO).as_uri()}');font-weight:400}}"
           f"@font-face{{font-family:'JetBrains Mono';src:url('{pathlib.Path(MONOB).as_uri()}');font-weight:700}}")
html.write_text(f'<!doctype html><meta charset="utf-8"><style>{fontcss}html,body{{margin:0;background:{PAPER}}}</style>{svg}')
chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=2",
                "--allow-file-access-from-files", f"--window-size={W},{H}", f"--screenshot={HERE / 'reckoning-2.png'}",
                html.as_uri()], check=True, capture_output=True)
html.unlink()

png = Image.open(HERE / "reckoning-2.png")
check["png_size"] = png.size
check["frame"] = [W, H]
check["words_in_picture"] = len(words_in_picture)
check["words"] = " ".join(words_in_picture)
check["latin_words_in_picture"] = sum(len(k.split()) for k in check["latin_found_in_hermes_3_2"]
                                      if any(k == g.get("latin") for g in SRC["groups"]) or k in
                                      (SRC["sum"]["latin"], "abstulerit")) + 2  # rex and reus in the foot
check["english_words_in_picture"] = check["words_in_picture"] - check["latin_words_in_picture"]
(HERE / "reckoning-2-check.json").write_text(json.dumps(check, indent=1, ensure_ascii=False))
assert not check["overflow"], check["overflow"]
print(json.dumps({k: check[k] for k in ("rows", "items_per_verb", "quantum_in_3_2", "adice_in_3_2", "png_size",
                                        "words_in_picture", "latin_words_in_picture", "english_words_in_picture", "overflow")}, ensure_ascii=False))
