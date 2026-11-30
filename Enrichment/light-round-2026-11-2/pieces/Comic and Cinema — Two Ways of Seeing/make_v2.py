"""Comic and Cinema — Two Ways of Seeing: one light piece, "the clock, not motion" (v2, the remake after challenge).

v1 is make.py and its outputs (time-not-motion.*), kept as they were.

BLUELINE's six animatic boards drawn twice: as a comic strip (equal panels, equal gutters, no clock),
and as cut 1 of 2026-10-29 (the song's 127 BPM grid, the cut Loudon picked), where each board's width
is its hold in seconds on a film strip. Every time is computed here from the beats in the project's own
make_cuts.py (copied into project/), by that script's own rule, and checked against the project's
timing table (also copied). Nothing random: seed 0 is written down only because the job shape asks.

    python3 make.py            # writes timing.json, time-not-motion.svg, then the PNG via rasterize.mjs
"""
import base64, io, json, os, re, subprocess, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.join(HERE, "project")
PAPER, INK, INK2, INK3, RULE, RED, FILL = "#f0eee5", "#1a1916", "#3a3a35", "#6a6862", "#b8b09a", "#c8261a", "#dcd9ca"
SEED = 0
MUTE = float(os.environ.get("MUTE", 0.30))                                     # share of paper laid over every board

# ---------------------------------------------------------------- the clock, from the project's script
src = open(os.path.join(PROJ, "make_cuts.py")).read()
FPS = int(re.search(r"^FPS = (\d+)", src, re.M).group(1))
BPM = int(re.search(r"^SPB = 60 / (\d+)", src, re.M).group(1))
B0 = int(re.search(r"^T0 = (\d+) \* SPB", src, re.M).group(1))
cut1 = re.search(r'render\("cut-1", \[(.*?)\], b\((\d+)\)\)', src, re.S)
pairs = re.findall(r'\(b\((\d+)\), (None|"(\d\d)")\)', cut1.group(1))
CUT1 = [(int(b), (bid or None)) for b, _, bid in pairs]
END1 = int(cut1.group(2))
SPB = 60 / BPM
frames = lambda beat: round((beat - B0) * SPB * FPS)          # make_cuts.py: frames(t - T0), t = beat*SPB

holds = []
edges = [b for b, _ in CUT1] + [END1]
for (b, bid), nb in zip(CUT1, edges[1:]):
    f0, f1 = frames(b), frames(nb)
    holds.append({"board": bid, "beat": b, "beats": nb - b, "frame_in": f0, "frames": f1 - f0,
                  "start_s": round(f0 / FPS, 3), "hold_s": round((f1 - f0) / FPS, 3),
                  "exact_start_s": round((b - B0) * SPB, 3)})
LENGTH = frames(END1) / FPS

# cut 2, for the record only (not drawn): 8 beats at 120 BPM = 4.0 s a board, laid from beat 96
c2 = re.search(r"start = b\((\d+)\)", src); C2_START = int(c2.group(1))
C2_HOLD = float(re.search(r"\(start \+ ([\d.]+) \* i", src).group(1))
fr_s = lambda t: round((t - B0 * SPB) * FPS)                # frames from the in-point, for a time in song seconds
cut2 = [{"board": f"0{i+1}", "hold_s": (fr_s(C2_START * SPB + C2_HOLD * (i + 1)) - fr_s(C2_START * SPB + C2_HOLD * i)) / FPS}
        for i in range(6)]

# the project's timing table, read back as a check
tab = open(os.path.join(PROJ, "BLUELINE — proof — 2026-10-29 timing.md")).read().split("## Cut 2")[0]
table = {m.group(1): float(m.group(3)) for m in re.finditer(r"^\| (black|0\d|end) \| (\d+)[^|]*\| ([\d.]+) \|", tab, re.M)}
check = []
for h in holds:
    key = h["board"] or "black"
    check.append({"row": key, "table_s": table[key], "exact_s": h["exact_start_s"], "frame_rounded_s": h["start_s"],
                  "table_matches": "exact beat time" if abs(table[key] - h["exact_start_s"]) < 0.0015 else
                                   ("frame-rounded" if abs(table[key] - h["start_s"]) < 0.0015 else "neither")})
check.append({"row": "end", "table_s": table["end"], "exact_s": round((END1 - B0) * SPB, 3), "frame_rounded_s": round(LENGTH, 3),
              "table_matches": "exact beat time" if abs(table["end"] - (END1 - B0) * SPB) < 0.0015 else
                               ("frame-rounded" if abs(table["end"] - LENGTH) < 0.0015 else "neither")})
drop_beat = 132
assert any(h["beat"] == drop_beat and h["board"] == "05" for h in holds), "board 05 should land on the drop"
DROP_S = frames(drop_beat) / FPS

# second route: the project's current instrument, tempo-map/cut.py (copied, @ 5426e608), on a one-tempo map
sys.path.insert(0, os.path.join(PROJ, "tempo-map"))
from tempo_map import TempoMap, BEFORE_SONG
from cut import plan
_tm = TempoMap([(BEFORE_SONG, BPM)])
_boards = [{"SHOT_ID": bid, "BAR": str(b // 4 + 1), "BEAT": "1"} for b, bid in CUT1 if bid]
_rows, _end = plan(_tm, FPS, _boards, (B0 // 4 + 1, 1.0), (END1 // 4 + 1, 1.0))
CUTPY_FRAMES = [r[5] for r in _rows] + [_end[5]]
MINE_FRAMES = [frames(b) for b, _ in CUT1] + [frames(END1)]
assert CUTPY_FRAMES == MINE_FRAMES, (CUTPY_FRAMES, MINE_FRAMES)

# small facts the notes lean on, derived here
max_gap = max(abs(c["exact_s"] - c["frame_rounded_s"]) for c in check)
hold_into_drop = [h for h in holds if h["beat"] < drop_beat <= h["beat"] + h["beats"]][-1]
c2_05_start = fr_s(C2_START * SPB + C2_HOLD * 4) / FPS          # cut 2: board 05 is the fifth board
cut2_05_early_s = round(DROP_S - c2_05_start, 3)

# ---------------------------------------------------------------- the picture (1000 logical px, drawn at 2x)
W, M = 1000, 40
SW = W - 2 * M                                   # strip width, both tiers
PX = SW / LENGTH                                 # px per second in the cut tier
words = []                                       # every word set in the picture, counted below


def T(x, y, s, size, weight=400, fill=INK, anchor="start", spacing=0, count=True):
    if count: words.extend(re.findall(r"[A-Za-z0-9'.]+", re.sub(r"<[^>]+>", " ", s)))
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="IBM Plex Mono" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}" letter-spacing="{spacing}">{s}</text>')


def crop(bid, w, h, scale=2):
    """Centre-crop a board to w:h and return a JPEG data URI at scale x."""
    im = Image.open(os.path.join(PROJ, "boards", f"{bid}.png")).convert("L").convert("RGB")
    tw, th = round(w * scale), round(h * scale)
    r = max(tw / im.width, th / im.height)
    im = im.resize((max(tw, round(im.width * r)), max(th, round(im.height * r))), Image.LANCZOS)
    l, t = (im.width - tw) // 2, (im.height - th) // 2
    kept = (tw / im.width, th / im.height)                          # share of the board's width and height kept
    KEPT.setdefault(bid, []).append({"slot_px": [round(w, 1), h], "width": round(kept[0], 3), "height": round(kept[1], 3)})
    im = im.crop((l, t, l + tw, t + th))
    im = Image.blend(im, Image.new("RGB", im.size, PAPER), MUTE)   # same mute on both tiers, so the words lead
    buf = io.BytesIO(); im.save(buf, "JPEG", quality=86)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


KEPT = {}
svg = []
# the claim, first and largest
svg.append(T(M, 56, f'What crossed into the cut was the <tspan fill="{RED}">clock</tspan>, not motion.', 29, 600))

# tier 1: the page
y1 = 100
svg.append(T(M, y1, "AS STORYBOARDS", 12, 600, INK2, spacing=2.2))
svg.append(T(M + 158, y1, "each lasts as long as you look", 13, 400, INK3))
G, PH = 16, 172
PW = (SW - 5 * G) / 6
for i, bid in enumerate(["01", "02", "03", "04", "05", "06"]):
    x = M + i * (PW + G)
    svg.append(f'<image href="{crop(bid, PW, PH)}" x="{x:.1f}" y="{y1 + 14}" width="{PW:.1f}" height="{PH}" preserveAspectRatio="none"/>')
    svg.append(f'<rect x="{x:.1f}" y="{y1 + 14}" width="{PW:.1f}" height="{PH}" fill="none" stroke="{INK}" stroke-width="2.5"/>')

# tier 2: the cut, on a film strip whose width is time
y2 = y1 + 14 + PH + 52
svg.append(T(M, y2, "IN THE ANIMATIC CUT \u00b7 1 OF 2, THE ONE PICKED", 12, 600, INK2, spacing=2.2))
svg.append(T(M, y2 + 18, "each held for beats of the song; no board moves", 13, 400, INK3))
sy, SPR, IH = y2 + 30, 15, 132                    # strip top, sprocket band, image band
SH = 2 * SPR + IH
svg.append(f'<rect x="{M}" y="{sy}" width="{SW}" height="{SH}" fill="{INK}"/>')
hx, hw = 7.0, 6.0                                 # sprocket holes, evenly along the strip (not per board)
n = int(SW // (hx + hw))
for k in range(n):
    x = M + 4 + k * (hx + hw)
    for yy in (sy + 4.5, sy + SH - SPR + 4.5):
        svg.append(f'<rect x="{x:.1f}" y="{yy:.1f}" width="{hx}" height="6" rx="1" fill="{PAPER}"/>')
for h in holds:
    x, w = M + h["start_s"] * PX, h["hold_s"] * PX
    h["x_px"], h["w_px"] = round(x, 2), round(w, 2)
    if h["board"]:
        svg.append(f'<image href="{crop(h["board"], w, IH)}" x="{x:.2f}" y="{sy + SPR}" width="{w:.2f}" height="{IH}" preserveAspectRatio="none"/>')
    else:
        svg.append(T(x + w / 2, sy + SPR + IH / 2 + 4, "black", 11, 400, INK3, "middle"))
    if h["beat"] != B0:   # a cut: a hairline, not a gutter
        svg.append(f'<line x1="{x:.2f}" y1="{sy + SPR}" x2="{x:.2f}" y2="{sy + SPR + IH}" stroke="{INK}" stroke-width="1.5"/>')
    svg.append(T(x + w / 2, sy + SH + 17, f'{h["beats"]} beats' if h["beat"] == B0 else str(h["beats"]), 12, 600, INK2, "middle"))

# the seconds ruler
ry = sy + SH + 30
svg.append(f'<line x1="{M}" y1="{ry}" x2="{M + SW}" y2="{ry}" stroke="{INK3}" stroke-width="1"/>')
for s in range(0, int(LENGTH) + 1):
    x = M + s * PX; tall = s % 10 == 0
    svg.append(f'<line x1="{x:.2f}" y1="{ry}" x2="{x:.2f}" y2="{ry + (8 if tall else 4)}" stroke="{INK3}" stroke-width="1"/>')
    if tall: svg.append(T(x, ry + 22, f"{s}", 11, 400, INK3, "middle"))
svg.append(f'<line x1="{M + SW:.2f}" y1="{ry}" x2="{M + SW:.2f}" y2="{ry + 8}" stroke="{INK3}" stroke-width="1"/>')
svg.append(T(M + SW, ry + 22, f"{LENGTH:.1f} s", 11, 400, INK3, "end"))
dx = M + DROP_S * PX
svg.append(f'<path d="M{dx:.2f} {sy - 2} l-5 -8 h10 z" fill="{INK}"/>')
svg.append(T(dx + 9, sy - 3, "drop", 11, 600, INK2))

H = ry + 38
doc = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
       f'<rect width="{W}" height="{H}" fill="{PAPER}"/>' + "".join(svg) + "</svg>")
open(os.path.join(HERE, "clock-not-motion.svg"), "w").write(doc)

out = {"source": {"make_cuts.py": "Projects/BLUELINE/proofs/2026-10-29-daily-page/make_cuts.py @ 4588d2d6",
                  "boards": "Projects/BLUELINE/proofs/animatic/boards/01-06.png @ 2dbd5172",
                  "rule": "frames = round((beat - B0) * 60/BPM * FPS), as make_cuts.py's frames(t - T0)"},
       "fps": FPS, "bpm": BPM, "audio_in_beat": B0, "end_beat": END1, "length_s": round(LENGTH, 3),
       "drop_beat": drop_beat, "drop_s": round(DROP_S, 3), "px_per_s": round(PX, 3),
       "cut1": holds, "cut_py_frames": CUTPY_FRAMES, "make_cuts_rule_frames": MINE_FRAMES,
       "tempo_map_cut_py": "Projects/BLUELINE/tempo-map/cut.py and tempo_map.py @ 5426e608, plan() on a one-tempo map",
       "max_exact_vs_frame_gap_s": round(max_gap, 3), "board_holding_into_drop": hold_into_drop["board"],
       "cut2_board05_early_s": cut2_05_early_s, "mute": MUTE, "kept_share": KEPT, "cut2_holds_s_for_comparison": cut2, "timing_table_check": check,
       "page_tier": {"panel_w_px": round(PW, 2), "panel_h_px": PH, "gutter_px": G},
       "words_in_picture": len(words), "words": words, "seed": SEED}
json.dump(out, open(os.path.join(HERE, "timing-v2.json"), "w"), indent=1)
print(f"cut 1: {len(holds)} holds, {LENGTH:.3f} s; words in picture: {len(words)}")
for h in holds: print(f'  {h["board"] or "black"}: beat {h["beat"]}, {h["beats"]} beats, {h["hold_s"]} s, {h["w_px"]} px')

r = subprocess.run(["node", os.path.join(HERE, "rasterize.mjs"), os.path.join(HERE, "clock-not-motion.svg"),
                    os.path.join(HERE, "clock-not-motion.png"), str(W), str(H), "2"], capture_output=True, text=True)
print(r.stdout.strip(), r.stderr.strip()); sys.exit(r.returncode)
