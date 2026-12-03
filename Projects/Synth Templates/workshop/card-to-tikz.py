#!/usr/bin/env python3
"""Synth Templates — card → TikZ signal-flow diagram (Technical Diagram Standard, Drafting Table paper palette).

usage: card-to-tikz.py cards/house-bass.yaml   → cards/house-bass.tex
render: pdflatex, then SVG via PyMuPDF and PNG via sips (see workshop/README.md; render.sh's dvisvgm step fails on this Mac)

The layout grammar is fixed so every card reads the same way, like a modular panel:
  every block has its INPUTS as labelled jacks on its LEFT edge and its output on the RIGHT edge;
  sources stack on the left (osc1, osc2, sub, noise) → mix → filter1 → filter2 → amp → fx → out, one audio row;
  the audio row starts one column in, so column 0 is free for modulators of the oscillators;
  modulators sit in a row beneath, each in the column BEFORE what it modulates (the standard), and their wires leave on the right,
  turn up at once in the gutter beside them, and reach the target's jack directly or by a bus below the audio row's settings text;
  no two wires share a line: each is laid in a free gutter lane against the wires already down (see "wires" in main);
  the performance inputs are ONE module, KEYBOARD, bottom left (Loudon, 2026-12-02: "a single keyboard module with an icon of a
  keyboard controller and it has outputs for pitch, velocity, gate and CC's"). It has no inputs; its outputs are named jacks on its
  right edge: pitch, gate, velocity always, then under a CC rule the controllers the card routes (mod wheel, aftertouch). The card
  grammar still writes key, vel, wheel, at as a route's `from`; kb_port() says which jack each leaves from.
Only the blocks a card uses are drawn (Loudon, 2026-11-01: a diagram holds only what the preset needs), and the grid
packs around them: the slot ORDER is fixed, the positions are computed per card.
Colour is provenance: essentials in ink, taste in amber (Drafting Table).
Every wire is orthogonal: horizontal and vertical runs only (Loudon, 2026-11-02: avoid angles unless necessary).
"""
import sys, yaml, pathlib, itertools

PALETTE = {"ink": "1a1916", "inktwo": "3a3a35", "inkthree": "6a6862", "rule": "b8b09a", "amber": "a8730a", "red": "c8261a", "paper": "f0eee5", "slab": "d8d4c6"}

COL = 4.4                      # column pitch
W, H = 3.0, 1.9                # block size (cm)
AUDIO_Y = 0.0
SRC_DY = 2.9                   # vertical pitch of the source stack
TEXT_H = 1.7                   # room reserved under a block for its settings text
SOURCES = ["osc1", "osc2", "sub", "noise"]
CHAIN   = ["mix", "filter1", "filter2", "amp", "fx"]
MODS    = ["lfo1", "fenv", "menv", "aenv", "lfo2"]
PERFS   = ["key", "vel", "wheel", "at"]
# full names on the sheet (Loudon, 2026-11-02): the student should read the whole word
LABEL = {"osc1": "OSCILLATOR 1", "osc2": "OSCILLATOR 2", "sub": "SUB OSCILLATOR", "noise": "NOISE OSCILLATOR", "mix": "MIXER", "filter1": "FILTER 1", "filter2": "FILTER 2", "amp": "AMPLIFIER", "fx": "EFFECTS",
         "lfo1": "LFO 1", "fenv": "FILTER ENVELOPE", "menv": "MODULATION ENVELOPE", "aenv": "AMPLITUDE ENVELOPE", "lfo2": "LFO 2", "key": "KEYBOARD", "vel": "VELOCITY", "wheel": "MOD WHEEL", "at": "AFTERTOUCH"}
def label_for(slot, blocks):
    """The modulation envelope is named for its role: PITCH ENVELOPE, INDEX ENVELOPE."""
    if slot == "menv" and blocks.get("menv", {}).get("role"): return f"{str(blocks['menv']['role']).upper()} ENVELOPE"
    return LABEL[slot]
PERF = set(PERFS)
ROLE_WORDS = {"accent"}        # a route's `amount` that names a role, not a size: printed on the wire as it is, where a size reads "amount moderate"
KB = "keyboard"                # the one module the performance inputs are drawn as
KB_MAIN = ["pitch", "gate", "velocity"]                       # always drawn, wired or not, so the module reads the same on every sheet
KB_CC = [("wheel", "mod wheel"), ("at", "aftertouch")]        # drawn only when the card routes them: the grammar's stand-ins for CCs
KB_STEP = 0.5                  # vertical pitch of the keyboard's output jacks: each jack's wire leaves at its own height
KB_GAP = 0.56                  # last main jack → first CC jack; the CC rule sits half way
KBP = {}                       # port id → offset below the block's top edge, filled per card by kb_ports()
def kb_ports(modulation):
    KBP.clear()
    for i, name in enumerate(KB_MAIN): KBP[name] = JACK_TOP + i * KB_STEP
    cc = [c for c, _ in KB_CC if any(m["from"] == c for m in modulation)]
    for j, c in enumerate(cc): KBP[c] = JACK_TOP + (len(KB_MAIN) - 1) * KB_STEP + KB_GAP + j * KB_STEP
    return max(H, max(KBP.values()) + 0.3)                    # the block's height
def kb_port(src, param):
    """Which keyboard jack a route leaves from. key → *.gate is the gate; every other key route (pitch, a filter's cutoff for
    keytracking, and the few that track something else) is the pitch."""
    if src == "vel": return "velocity"
    if src in ("wheel", "at"): return src
    return "gate" if param == "gate" else "pitch"
def kb_port_y(port): return Y(KB) + bh(KB)/2 - KBP[port]
POS = {}                       # slot → (x, y), computed per card by layout()
LAYOUT = {}                    # bus heights etc.

def layout(used, modulation, text_lines=None, extra_depth=0.0, audio=()):
    """Pack the grid around the used slots. Sources stack in column 1 centred on the audio row (column 0 is kept for modulators of the oscillators); the chain takes the
    next columns; modulators pack beneath, ordered by the column of their first target; performance inputs along the bottom."""
    POS.clear()
    # an oscillator that feeds another oscillator (fm, sync) and nothing else is a modulator: it goes to column 0, level with its target
    feeds_only = {}
    for e in audio:
        feeds_only.setdefault(e[0], set()).add(e[1])
    modosc = [s for s in SOURCES if s in used and feeds_only.get(s) and feeds_only[s] <= set(SOURCES)]
    srcs = [s for s in SOURCES if s in used and s not in modosc]
    text_lines = text_lines or {}
    src_dy = max(SRC_DY, H + 0.5 + 0.31 * max([text_lines.get(sname, 0) for sname in srcs] + [0]))
    # the audio row starts one column in: column 0 is kept for modulators of the oscillators (Loudon, 2026-11-02)
    for i, sname in enumerate(srcs):
        POS[sname] = (COL, AUDIO_Y + ((len(srcs) - 1) / 2 - i) * src_dy)
    for mo in modosc:
        tgt = next(iter(feeds_only[mo])); POS[mo] = (0.0, POS[tgt][1])
    col = 2 if srcs else 1
    for c in CHAIN:
        if c in used: POS[c] = (col * COL, AUDIO_Y); col += 1
    LAYOUT["out_x"] = col * COL
    nwires = len(modulation)
    low = min([y for (_, y) in POS.values()] + [AUDIO_Y]) - H / 2 - TEXT_H - extra_depth
    LAYOUT["bus"] = low - 0.4
    LAYOUT["lanes"] = 0.11 * nwires
    mod_y = LAYOUT["bus"] - LAYOUT["lanes"] - 0.6 - H / 2
    first_target = {}
    for m in modulation:
        tgt = m["to"].split(".")[0]
        first_target.setdefault(m["from"], POS.get(tgt, (0, 0))[0])
    mods = sorted([m for m in MODS if m in used], key=lambda m: (first_target.get(m, 0), MODS.index(m)))
    taken = set()
    for m in mods:
        want = round(first_target.get(m, COL) / COL) - 1          # the standard: a modulator sits in the column before what it modulates
        c = max(want, 0)
        while c in taken: c += 1                                    # a second modulator on the same target shifts right
        taken.add(c); POS[m] = (c * COL, mod_y)
    LAYOUT["bus2"] = (mod_y - H / 2 - TEXT_H - 0.4) if mods else (LAYOUT["bus"] - 0.6)
    BH[KB] = kb_ports(modulation)
    POS[KB] = (0.0, LAYOUT["bus2"] - LAYOUT["lanes"] - 0.6 - BH[KB] / 2)
    LAYOUT["top"] = max([y for (s, y) in POS.values()] + [AUDIO_Y]) + H / 2 + 1.2
    LAYOUT["bottom"] = POS[KB][1] - BH[KB] / 2 - 0.65
    LAYOUT["right"] = LAYOUT["out_x"] + W / 2 + 0.9

def X(slot): return POS[slot][0]
def Y(slot): return POS[slot][1]
def esc(s): return str(s).replace("&", r"\&").replace("%", r"\%").replace("#", r"\#").replace("_", r"\_").replace("–", "--").replace("—", "---")

# standard input jacks per block kind, top to bottom; the output jack name on the right
PORTS = {
    "oscillator": (["pitch", "shape", "sync"], "out"),
    "mixer":      (["in"], "out"),
    "filter":     (["in", "cutoff", "res", "drive"], "out"),
    "amplifier":  (["in", "level", "pan"], "out"),
    "fx":         (["in", "mix"], "out"),
    "envelope":   (["gate", "amount"], "env"),
    "lfo":        (["rate", "depth"], "out"),
}
DEFAULT_KIND = {"osc1": "oscillator", "osc2": "oscillator", "sub": "oscillator", "noise": "oscillator", "mix": "mixer", "filter1": "filter", "filter2": "filter",
                "amp": "amplifier", "fx": "fx", "fenv": "envelope", "aenv": "envelope", "menv": "envelope", "lfo1": "lfo", "lfo2": "lfo"}


INS = {}      # slot → list of input jack names, filled per card (mixer: one per source)
BH = {}       # slot → block height; H unless the slot needs more (the mixer: a jack row and a level row per input)
MIX_ROW = 0.3 # height of one mixer row (a jack row or a level row)
def bh(slot): return BH.get(slot, H)
def mixer_height(n): return max(H, JACK_TOP + 2 * MIX_ROW * n + 0.2)
JACK_TOP = 0.5   # first jack sits this far under the block's top edge; the out jack sits at the same height
LANE0, NLANES = 0.3, 8   # a gutter's riser lanes: the first sits LANE0 right of the block on its left, and eight fit before the jacks of the block on its right

def port_y(slot, name, kind=None):
    ins = INS.get(slot) or PORTS[kind][0]
    n = len(ins); i = ins.index(name) if name in ins else 0
    top = Y(slot) + bh(slot)/2 - JACK_TOP
    if slot == "mix": return top - i * 2 * MIX_ROW                      # rows: input 1, level 1, input 2, level 2 …
    step = (bh(slot) - 0.75) / max(n - 1, 1) if n > 1 else 0
    return top - i * step

def block_sub(b):
    parts = []
    if b.get("octave"): parts.append(f"{int(b['octave']):+d} oct")
    return " · ".join(parts)

# ---- glyphs: what is essential about the module, drawn from card fields (schema 0.2) ----------------------
TIME = {"instant": 0.02, "fast": 0.08, "short": 0.2, "medium short": 0.3, "medium": 0.4, "slow": 0.6, "long": 0.7, "very slow": 0.85, "very long": 0.9, "gated": 0.1}
LEVEL = {"zero": 0.0, "low": 0.3, "half": 0.5, "held": 0.72, "full": 1.0}

LEVELS = {"off": 0.0, "quarter": 0.25, "little": 0.25, "half": 0.5, "equal to osc1": 1.0, "equal": 1.0, "full": 1.0, "unity": 1.0, "under unity": 0.8, "headroom": 0.8}
def mixer_glyph(ins, level, x, y):
    gx0, gx1, gy0, gy1 = x + 0.05, x + W/2 - 0.12, y - 0.62, y + 0.12
    w = gx1 - gx0; out = []
    n = len(ins); step = (gy1 - gy0) / max(n, 1)
    for i, name in enumerate(ins):
        lv = LEVELS.get(level.get(name, "full"), 0.8)
        yy = gy1 - (i + 0.5) * step
        out.append(rf"\draw[inkthree, line width=0.3pt] ({gx0:.3f},{yy:.3f}) -- ({gx1:.3f},{yy:.3f});")
        out.append(rf"\draw[ink, line width=2.2pt] ({gx0:.3f},{yy:.3f}) -- ({gx0 + w*lv:.3f},{yy:.3f});")
    return "\n".join(out)

def glyph(slot, b, kind, x, y):
    """A small drawing in the block's upper right: GX0..GX1 wide, GY0..GY1 tall, in block-relative cm."""
    gx0, gx1, gy0, gy1 = x + 0.05, x + W/2 - 0.12, y - 0.62, y + 0.12   # right of the jack labels, under the title and the out jack
    w, h = gx1 - gx0, gy1 - gy0
    P = lambda u, v: f"({gx0 + u*w:.3f},{gy0 + v*h:.3f})"
    out = [rf"\begin{{scope}}"]
    cap = None
    if kind == "oscillator":
        wave = str(b.get("wave", "saw")); pw = float(b.get("pw", 0.5)); n = 2
        def cycle(k, dy=0.0, col="ink", lw="0.7pt"):
            u0, u1 = k/n, (k+1)/n
            if wave == "saw":   pts = [P(u0, 0.1+dy), P(u1, 0.9+dy), P(u1, 0.1+dy)]
            elif wave in ("square", "pulse"): pts = [P(u0, 0.9+dy), P(u0+(u1-u0)*pw, 0.9+dy), P(u0+(u1-u0)*pw, 0.1+dy), P(u1, 0.1+dy), P(u1, 0.9+dy)]
            elif wave == "triangle": pts = [P(u0, 0.1+dy), P((u0+u1)/2, 0.9+dy), P(u1, 0.1+dy)]
            elif wave == "sine": return rf"\draw[{col}, line width={lw}] plot[domain={u0:.3f}:{u1:.3f}, samples=24, variable=\u] ({{{gx0:.3f}+\u*{w:.3f}}},{{{gy0:.3f}+({h:.3f})*(0.5+{0.4}*sin(360*(\u*{n}))+{dy})}});"
            elif wave == "noise":
                import random; r = random.Random(7+k); return rf"\draw[{col}, line width={lw}] " + " -- ".join(P(u0+(u1-u0)*i/10, 0.5+0.4*(r.random()*2-1)) for i in range(11)) + ";"
            else: pts = [P(u0, 0.5), P(u1, 0.5)]
            return rf"\draw[{col}, line width={lw}] " + " -- ".join(pts) + ";"
        unison = int(b.get("unison", 1) or 1)
        if unison > 1:
            for dy in (0.08, -0.08): out.append(cycle(0, dy, "inkthree", "0.4pt")); out.append(cycle(1, dy, "inkthree", "0.4pt"))
        for k in range(n): out.append(cycle(k))
        if unison > 1: cap = f"×{unison}" + (f" {b['detune']}" if b.get("detune") else "")
        elif wave in ("square", "pulse") and abs(pw - 0.5) > 0.01: cap = f"pw {int(pw*100)}%"
    elif kind == "filter":
        ftype = str(b.get("type", "lowpass")); slope = int(b.get("slope", 24)); res = str(b.get("resonance", "none"))
        drop = {12: 0.55, 18: 0.7, 24: 0.85, 48: 0.95}.get(slope, 0.85)
        bump = {"none": 0, "clean": 0, "little": 0.15, "moderate": 0.3, "high": 0.45, "self-oscillating": 0.6}.get(res, 0.2)
        top = 0.65
        if ftype == "lowpass":   pts = [P(0, top), P(0.45, top), P(0.52, top + bump), P(0.56, top), P(0.56 + (1-drop)*0.35, 0.08), P(1, 0.08)] if bump else [P(0, top), P(0.5, top), P(0.5 + (1-drop)*0.4, 0.08), P(1, 0.08)]
        elif ftype == "highpass": pts = [P(0, 0.08), P(0.5 - (1-drop)*0.4, 0.08), P(0.5, top), P(1, top)] if not bump else [P(0, 0.08), P(0.44 - (1-drop)*0.35, 0.08), P(0.44, top), P(0.48, top + bump), P(0.55, top), P(1, top)]
        elif ftype == "bandpass": pts = [P(0, 0.08), P(0.35, 0.1), P(0.5, top + bump), P(0.65, 0.1), P(1, 0.08)]
        elif ftype == "notch":    pts = [P(0, top), P(0.4, top), P(0.5, 0.08), P(0.6, top), P(1, top)]
        elif ftype == "comb":     pts = [P(i/8, top if i % 2 == 0 else 0.1) for i in range(9)]
        else: pts = [P(0, top), P(1, top)]
        out.append(r"\draw[inkthree, line width=0.3pt] " + P(0, 0.02) + " -- " + P(1, 0.02) + ";")
        out.append(r"\draw[ink, line width=0.7pt] " + " -- ".join(pts) + ";")
        cap = f"{ftype} {slope} dB"
    elif kind == "envelope":
        sh = b.get("shape", {}); a = TIME.get(str(sh.get("a", "fast")), 0.1); d = TIME.get(str(sh.get("d", "medium")), 0.4)
        sl = LEVEL.get(str(sh.get("s", "held")), 0.7); r = TIME.get(str(sh.get("r", "short")), 0.2)
        hold = 0.25 if sl > 0 else 0.0
        tot = a + d + hold + r; sc = 0.98 / tot
        pts = [P(0.01, 0.08), P(0.01 + a*sc, 0.92), P(0.01 + (a+d)*sc, 0.08 + 0.84*sl), P(0.01 + (a+d+hold)*sc, 0.08 + 0.84*sl), P(0.01 + (a+d+hold+r)*sc, 0.08)]
        out.append(r"\draw[inkthree, line width=0.3pt] " + P(0, 0.08) + " -- " + P(1, 0.08) + ";")
        out.append(r"\draw[ink, line width=0.7pt] " + " -- ".join(pts) + ";")
        if sl > 0: out.append(rf"\draw[inkthree, line width=0.3pt, dotted] " + P(0.01 + (a+d+hold)*sc, 0.08) + " -- " + P(0.01 + (a+d+hold)*sc, 0.08 + 0.84*sl) + ";")
        cap = str(b.get("category", ""))
    elif kind == "lfo":
        wave = str(b.get("wave", "triangle")); n = 2
        if wave == "triangle": pts = [P(k/(2*n), 0.1 if k % 2 == 0 else 0.9) for k in range(2*n+1)]
        elif wave == "square": pts = sum([[P(k/n, 0.9), P((k+0.5)/n, 0.9), P((k+0.5)/n, 0.1), P((k+1)/n, 0.1)] for k in range(n)], [])
        elif wave == "saw": pts = sum([[P(k/n, 0.1), P((k+1)/n, 0.9), P((k+1)/n, 0.1)] for k in range(n)], [])
        elif wave in ("random", "s&h", "sample-hold"):
            import random; rr = random.Random(3); pts = sum([[P(k/6, v), P((k+1)/6, v)] for k, v in [(k, 0.1+0.8*rr.random()) for k in range(6)]], [])
        else: pts = None
        if wave == "sine": out.append(rf"\draw[ink, line width=0.7pt] plot[domain=0:1, samples=40, variable=\u] ({{{gx0:.3f}+\u*{w:.3f}}},{{{gy0:.3f}+({h:.3f})*(0.5+0.4*sin(360*\u*{n}))}});")
        elif pts: out.append(r"\draw[ink, line width=0.7pt] " + " -- ".join(pts) + ";")
        cap = " ".join(str(v) for v in [b.get("rate", ""), "sync" if b.get("sync") else ""] if v)
    elif kind == "fx":
        chain = [str(c) for c in b.get("chain", [])]
        n = max(len(chain), 1); cw = w / n
        for i, fxname in enumerate(chain):
            u0 = i / n; u1 = (i + 1) / n - (0.08 if n > 1 else 0)
            if fxname == "chorus":      # several sines out of phase with each other
                for k, (ph, col, lw) in enumerate([(0, "ink", "0.7pt"), (60, "inktwo", "0.5pt"), (120, "inkthree", "0.5pt")]):
                    out.append(rf"\draw[{col}, line width={lw}] plot[domain={u0:.3f}:{u1:.3f}, samples=30, variable=\u] ({{{gx0:.3f}+\u*{w:.3f}}},{{{gy0:.3f}+({h:.3f})*(0.5+0.38*sin(360*((\u-{u0:.3f})/{(u1-u0):.3f})*2+{ph}))}});")
            elif fxname == "reverb":    # a decaying tail of reflections
                import random; rr = random.Random(11)
                out.append(r"\draw[inkthree, line width=0.3pt] " + P(u0, 0.08) + " -- " + P(u1, 0.08) + ";")
                for j in range(9):
                    uu = u0 + (u1 - u0) * (0.05 + 0.9 * j / 8); hh = 0.85 * (0.92 ** (j * 2.2)) * (0.75 + 0.25 * rr.random())
                    out.append(r"\draw[ink, line width=0.6pt] " + P(uu, 0.08) + " -- " + P(uu, 0.08 + hh) + ";")
            elif fxname in ("delay", "echo"):
                out.append(r"\draw[inkthree, line width=0.3pt] " + P(u0, 0.08) + " -- " + P(u1, 0.08) + ";")
                for j in range(4):
                    uu = u0 + (u1 - u0) * (0.08 + 0.28 * j); out.append(r"\draw[ink, line width=0.9pt] " + P(uu, 0.08) + " -- " + P(uu, 0.08 + 0.84 * (0.6 ** j)) + ";")
            elif fxname in ("saturation", "drive", "distortion", "overdrive"):   # a sine that has been soft-clipped
                out.append(rf"\draw[inkthree, line width=0.3pt] plot[domain={u0:.3f}:{u1:.3f}, samples=30, variable=\u] ({{{gx0:.3f}+\u*{w:.3f}}},{{{gy0:.3f}+({h:.3f})*(0.5+0.42*sin(360*((\u-{u0:.3f})/{(u1-u0):.3f})))}});")
                out.append(rf"\draw[ink, line width=0.7pt] plot[domain={u0:.3f}:{u1:.3f}, samples=40, variable=\u] ({{{gx0:.3f}+\u*{w:.3f}}},{{{gy0:.3f}+({h:.3f})*(0.5+0.3*tanh(3*sin(360*((\u-{u0:.3f})/{(u1-u0):.3f}))))}});")
            elif fxname in ("phaser", "flanger"):
                out.append(rf"\draw[ink, line width=0.7pt] plot[domain={u0:.3f}:{u1:.3f}, samples=40, variable=\u] ({{{gx0:.3f}+\u*{w:.3f}}},{{{gy0:.3f}+({h:.3f})*(0.5+0.4*cos(360*((\u-{u0:.3f})/{(u1-u0):.3f})*3))}});")
            else:
                out.append(rf"\node[font=\tiny, text=inktwo] at ({gx0 + (u0+u1)/2*w:.3f},{gy0 + h/2:.3f}) {{{esc(fxname)}}};")
        if chain: cap = " → ".join(chain)
    elif kind == "amplifier":           # a vertical mixer fader, cap at the level word
        lv = LEVELS.get(str(b.get("level", "full")), 0.8)
        fx_ = gx0 + w * 0.5
        out.append(rf"\draw[ink, line width=1.2pt] ({fx_:.3f},{gy0 + 0.05:.3f}) -- ({fx_:.3f},{gy1 - 0.05:.3f});")
        for j in range(5):
            ty = gy0 + 0.05 + (h - 0.1) * j / 4
            out.append(rf"\draw[inkthree, line width=0.3pt] ({fx_ - 0.22:.3f},{ty:.3f}) -- ({fx_ - 0.1:.3f},{ty:.3f}) ({fx_ + 0.1:.3f},{ty:.3f}) -- ({fx_ + 0.22:.3f},{ty:.3f});")
        cy = gy0 + 0.05 + (h - 0.1) * lv
        out.append(rf"\fill[slab, draw=ink, line width=0.6pt] ({fx_ - 0.17:.3f},{cy - 0.12:.3f}) rectangle ({fx_ + 0.17:.3f},{cy + 0.12:.3f});")
        out.append(rf"\draw[ink, line width=0.5pt] ({fx_ - 0.17:.3f},{cy:.3f}) -- ({fx_ + 0.17:.3f},{cy:.3f});")
        if b.get("level"): cap = f"level {b['level']}"
    if cap: out.append(rf"\node[font=\tiny, text=inktwo, anchor=north west, inner sep=0pt] at ({gx0:.3f},{gy0 - 0.03:.3f}) {{{esc(cap)}}};")
    out.append(r"\end{scope}")
    return "\n".join(out)

def kb_icon(x, top):
    """A keyboard controller, small, in the module's upper left: a panel strip with two wheels and three knobs over seven white keys and five black."""
    x0, y1 = x - W/2 + 0.2, top - 0.55; w, h, strip = 1.26, 0.9, 0.2
    y0, ky1 = y1 - h, y1 - strip; kw = w / 7
    out = [rf"\fill[paper] ({x0:.3f},{y0:.3f}) rectangle ({x0 + w:.3f},{y1:.3f});"]
    for i in range(1, 7): out.append(rf"\draw[ink, line width=0.3pt] ({x0 + i*kw:.3f},{y0:.3f}) -- ({x0 + i*kw:.3f},{ky1:.3f});")
    for i in (1, 2, 4, 5, 6): out.append(rf"\fill[ink] ({x0 + i*kw - 0.05:.3f},{ky1 - 0.42:.3f}) rectangle ({x0 + i*kw + 0.05:.3f},{ky1:.3f});")
    out.append(rf"\draw[ink, line width=0.4pt] ({x0:.3f},{ky1:.3f}) -- ({x0 + w:.3f},{ky1:.3f});")
    for j in range(2): out.append(rf"\draw[ink, line width=0.4pt] ({x0 + 0.09 + j*0.1:.3f},{ky1 + 0.045:.3f}) rectangle ({x0 + 0.14 + j*0.1:.3f},{y1 - 0.045:.3f});")
    for j in range(3): out.append(rf"\draw[ink, line width=0.4pt] ({x0 + w - 0.13 - j*0.17:.3f},{ky1 + strip/2:.3f}) circle (0.045);")
    out.append(rf"\draw[ink, line width=0.7pt] ({x0:.3f},{y0:.3f}) rectangle ({x0 + w:.3f},{y1:.3f});")
    return "\n".join(out)

def main(path):
    card = yaml.safe_load(open(path))
    blocks = card["graph"]["blocks"]
    used = set(blocks)
    ess, taste = {}, {}
    for e in card.get("essentials", []): ess.setdefault(e["block"], []).append(f"{e['param']} {e['value']}")
    for t in card.get("taste", []): taste.setdefault(t["block"], []).append(f"{t['param']} {t['range']}")
    text_lines = {sl: (1 if block_sub(blocks.get(sl, {})) else 0) + len(ess.get(sl, [])) + len(taste.get(sl, [])) for sl in blocks}
    feeds0 = [e[0] for e in card["graph"]["audio"] if e[1] == "mix"]
    layout(used, card["graph"].get("modulation", []), text_lines, extra_depth=max(0.0, mixer_height(len(feeds0)) - H), audio=card["graph"]["audio"])
    kind = {s: blocks.get(s, {}).get("kind", DEFAULT_KIND.get(s)) for s in POS}
    INS.clear()
    for sl in POS:
        if sl == KB: continue
        INS[sl] = list(PORTS[kind[sl]][0])
    # a jack a route names that the block does not list by default is added (an oscillator's fm or level, say)
    for m in card["graph"].get("modulation", []):
        tgt, _, param = m["to"].partition(".")
        if tgt in INS and param and param not in INS[tgt]: INS[tgt].append(param)
    for e in card["graph"]["audio"]:
        if len(e) == 3 and e[1] in INS and e[2] not in INS[e[1]]: INS[e[1]].append(e[2])
    feeds = sorted([e[0] for e in card["graph"]["audio"] if e[1] == "mix"], key=lambda s: -Y(s))   # the mixer's inputs stand in the order the sources stand on the page (Loudon, 2026-12-03: "match the vertical order of the oscillators to the vertical order of mixer inputs")
    for sl in [sl for sl in BH if sl != KB]: del BH[sl]              # layout() set the keyboard's height
    if "mix" in POS and feeds:
        INS["mix"] = feeds
        BH["mix"] = mixer_height(len(feeds))
        POS["mix"] = (X("mix"), AUDIO_Y + H/2 - BH["mix"]/2)
    # level word per mixer input: the taste default or the essential value for that source's `level`, else full
    level = {}
    for t in card.get("taste", []):
        if t["param"] == "level": level[t["block"]] = str(t.get("default", t["range"]))
    for e in card.get("essentials", []):
        if e["param"] == "level": level[e["block"]] = str(e["value"])
    L = []; A = L.append
    A(r"\documentclass[border=8pt]{standalone}")
    A(r"\usepackage[T1]{fontenc}\usepackage{helvet}\renewcommand{\familydefault}{\sfdefault}")
    A(r"\usepackage{tikz}\usetikzlibrary{arrows.meta, positioning, calc, backgrounds}")
    for k, v in PALETTE.items(): A(rf"\definecolor{{{k}}}{{HTML}}{{{v}}}")
    A(rf"""\tikzset{{
  >={{Stealth[length=2.2mm]}},
  wire/.style={{line width=0.8pt, ink}},
  modwire/.style={{line width=0.6pt, dashed, ink}},
  tastewire/.style={{line width=0.6pt, dashed, amber}},
  gatewire/.style={{line width=0.6pt, dotted, ink}},
  block/.style={{rectangle, draw=ink, line width=0.9pt, fill=slab, minimum width={W}cm, minimum height={H}cm, inner sep=0pt}},
  perf/.style={{rectangle, draw=ink, line width=0.7pt, minimum width={W}cm, minimum height=0.7cm, inner sep=2pt, font=\footnotesize, text=ink}},
  title/.style={{font=\scriptsize\bfseries, text=ink, anchor=north, inner sep=2pt}},
  jack/.style={{circle, draw=ink, fill=paper, line width=0.5pt, minimum size=3.2pt, inner sep=0pt}},
  plabel/.style={{font=\tiny, text=inktwo, anchor=west, inner sep=1pt}},
  olabel/.style={{font=\tiny, text=inktwo, anchor=east, inner sep=1pt}},
  settings/.style={{font=\scriptsize, text=ink, align=left, anchor=north west, inner sep=1pt, text width={W-0.1}cm}},
}}""")
    A(r"\begin{document}\begin{tikzpicture}")
    def paper(): return rf"\begin{{scope}}[on background layer]\fill[paper] (-{W/2+1.0},{LAYOUT['bottom']}) rectangle ({LAYOUT['right']},{LAYOUT['top']});\end{{scope}}"
    paper_line = len(L); A(paper())
    for slot, (x, y) in POS.items():
        if slot == KB:
            top = y + bh(KB)/2
            A(rf"\node[block, minimum height={bh(KB)}cm] ({KB}) at ({x},{y}) {{}};")
            A(rf"\node[title] at ({KB}.north) {{KEYBOARD}};")
            A(kb_icon(x, top))
            names = dict([(n, n) for n in KB_MAIN] + KB_CC)
            for port, off in KBP.items():
                A(rf"\node[jack] ({KB}-{port}) at ({x + W/2},{top - off}) {{}};")
                A(rf"\node[olabel] at ({x + W/2 - 0.08},{top - off}) {{{names[port]}}};")
            if len(KBP) > len(KB_MAIN):                               # the controllers sit under a thin rule tagged CC
                ry = top - (JACK_TOP + (len(KB_MAIN) - 1) * KB_STEP + KB_GAP / 2)
                A(rf"\draw[inkthree, line width=0.3pt] ({x - W/2 + 0.52:.3f},{ry:.3f}) -- ({x + W/2 - 0.12:.3f},{ry:.3f});")
                A(rf"\node[font=\tiny, text=inkthree, anchor=west, inner sep=1pt] at ({x - W/2 + 0.17:.3f},{ry:.3f}) {{CC}};")
            continue
        label = label_for(slot, blocks)
        A(rf"\node[block, minimum height={bh(slot)}cm] ({slot}) at ({x},{y}) {{}};")
        A(rf"\node[title] at ({slot}.north) {{{label}}};")
        ins, outname = INS[slot], PORTS[kind[slot]][1]
        for name in ins:
            py = port_y(slot, name, kind[slot])
            lab = label_for(name, blocks).lower() if slot == "mix" else name
            A(rf"\node[jack] ({slot}-{name}) at ({x - W/2},{py}) {{}};")
            A(rf"\node[plabel] at ({x - W/2 + 0.08},{py}) {{{esc(lab)}}};")
            if slot == "mix":                                        # the level row right under its input
                ly = py - MIX_ROW; lv = LEVELS.get(level.get(name, "full"), 0.8); bx0, bx1 = x - W/2 + 0.3, x + W/2 - 0.85
                A(rf"\draw[inkthree, line width=0.3pt] ({bx0:.3f},{ly:.3f}) -- ({bx1:.3f},{ly:.3f});")
                A(rf"\draw[ink, line width=2.2pt] ({bx0:.3f},{ly:.3f}) -- ({bx0 + (bx1-bx0)*lv:.3f},{ly:.3f});")
                A(rf"\node[font=\tiny, text=inktwo, anchor=west, inner sep=1pt] at ({bx1 + 0.05:.3f},{ly:.3f}) {{{esc(level.get(name, 'full'))}}};")
        oy = y + bh(slot)/2 - JACK_TOP                               # out at the height of the first (audio) input
        A(rf"\node[jack] ({slot}-out) at ({x + W/2},{oy}) {{}};")
        A(rf"\node[olabel] at ({x + W/2 - 0.08},{oy}) {{{outname}}};")
        if slot != "mix": A(glyph(slot, blocks.get(slot, {}), kind[slot], x, y))
        if True:
            lines = []
            sub = block_sub(blocks.get(slot, {}))
            if sub: lines.append(r"\textbf{" + esc(sub) + "}")
            lines += [r"\textbf{" + esc(t) + "}" for t in ess.get(slot, [])] + [r"\textcolor{amber}{" + esc(t) + "}" for t in taste.get(slot, [])]
            if lines: A(rf"\node[settings] at ({x - W/2 + 0.05},{y - bh(slot)/2 - 0.12}) {{" + r" \\ ".join(lines) + "};")
    # out jack
    ox = LAYOUT["out_x"]
    oy = AUDIO_Y + H/2 - JACK_TOP
    A(rf"\node[perf, fill=paper] (out) at ({ox},{oy}) {{OUT}}; \node[jack] (out-in) at ({ox - W/2},{oy}) {{}};")
    # ---- wires -------------------------------------------------------------------------------------------------------------
    # Every wire is laid against the ones already down, so no two wires share a line (Loudon, 2026-12-03: an envelope's output
    # ran along the next envelope's gate and read as feeding it; "perhaps turning the outputs up quicker"). A vertical run sits in
    # one of a gutter's lanes. An output turns up in the lane nearest its own module; a wire that comes in off a bus, or up from
    # the keyboard, rises in the lane nearest its target; so in the gap between two modules the first one's output has turned
    # away before the second one's inputs arrive. Two runs may lie on one line only where they are one signal: wires out of the
    # same jack run as one trunk for as long as they turn the same corners, and part at a junction dot; or both arrive at the
    # same input jack. Crossings are at right angles, and of the lanes that are free a wire takes the one that crosses least
    # (Loudon, 2026-12-03, on the keyboard's wires: "a mess, very hard to follow what is going where").
    OFF = 0.11                                                       # spacing between parallel wires
    SEGS = []                                                        # runs laid: (route, (x0, y0, x1, y1), source jack, the wire's corners up to this run, target jack on its last run)
    CROSS = set()                                                    # the crossings on the sheet so far, as points
    MISSES = []
    def col_of(slot): return round(X(slot) / COL)
    def lane(g, i): return g * COL + W/2 + LANE0 + i * OFF           # gutter g lies right of column g; lane 0 is nearest that column
    def runs(pts, src, dst):
        pp = [p for i, p in enumerate(pts) if i == 0 or p != pts[i-1]]
        return [(pp[i] + pp[i+1], src, tuple(pp[:i+1]), dst if i == len(pp) - 2 else None) for i in range(len(pp) - 1)]
    def clash(rid, run, near=0.1, gap=0.15):
        """Would this run lie on, or run straight on from, a run of another wire that is not the same signal?"""
        (x0, y0, x1, y1), src, pre, dst = run; vert = abs(x0 - x1) < 1e-9
        for r, (a0, b0, a1, b1), s2, pre2, d2 in SEGS:
            if r == rid or (abs(a0 - a1) < 1e-9) != vert: continue
            if (s2 == src and pre2 == pre) or (dst is not None and d2 == dst): continue      # one trunk out of a jack; or one jack arrived at
            if vert and abs(x0 - a0) < near and min(max(y0, y1), max(b0, b1)) - max(min(y0, y1), min(b0, b1)) > -gap: return True
            if not vert and abs(y0 - b0) < near and min(max(x0, x1), max(a0, a1)) - max(min(x0, x1), min(a0, a1)) > -gap: return True
        return False
    def clear(rid, rr): return not any(clash(rid, run) for run in rr)
    def crossed(rid, rr, eps=0.02):
        """The crossings these runs would add to the sheet (a trunk two wires share crosses once)."""
        new = set()
        for (x0, y0, x1, y1), *_ in rr:
            vert = abs(x0 - x1) < 1e-9
            for r, (a0, b0, a1, b1), *_ in SEGS:
                if r == rid or (abs(a0 - a1) < 1e-9) == vert: continue
                if vert and min(a0, a1) + eps < x0 < max(a0, a1) - eps and min(y0, y1) + eps < b0 < max(y0, y1) - eps: new.add((round(x0, 3), round(b0, 3)))
                if not vert and min(x0, x1) + eps < a0 < max(x0, x1) - eps and min(b0, b1) + eps < y0 < max(b0, b1) - eps: new.add((round(a0, 3), round(y0, 3)))
        return new - CROSS
    def lay(rid, rr): CROSS.update(crossed(rid, rr)); SEGS.extend((rid,) + run for run in rr)
    def choose(r, cands, look=240):
        """Of the candidate paths for a modulation wire that clash with nothing, the one that leaves fewest labels without a wire of
        their own to sit beside, then adds fewest crossings; the earliest of those. Returns ((labels orphaned, crossings), path) or None."""
        rid = ("m", r["k"]); best = None; seen = 0; had = r.get("pts"); labels = any(r2["lab"] for r2 in routes)
        for c in cands:
            rr = runs(c, r["a"], r["b"])
            if not clear(rid, rr): continue
            n = len(crossed(rid, rr)); seen += 1
            if best is None or best[0][0] > 0 or n < best[0][1]:      # the labels are only counted where that could change the choice
                u = 0
                if labels:
                    n0 = len(SEGS); SEGS.extend((rid,) + run for run in rr); r["pts"] = c
                    u = orphans(); del SEGS[n0:]; r.pop("pts")
                if best is None or (u, n) < best[0]: best = ((u, n), c)
            if best[0] == (0, 0) or seen >= look: break
        if had: r["pts"] = had
        return best
    def drawn(pts, a_node, b_node):
        mid = [p for i, p in enumerate(pts[1:-1]) if p != pts[i]]
        return " -- ".join([f"({a_node})"] + [f"({x:.3f},{y:.3f})" for x, y in mid] + [f"({b_node})"])
    def blocked(x0, x1, yy, skip=()):
        """Does any block lie across the horizontal run from x0 to x1 at height yy?"""
        for sl, (bx, by) in POS.items():
            if sl in skip: continue
            hh = bh(sl) / 2
            if bx - W/2 < max(x0, x1) and bx + W/2 > min(x0, x1) and by - hh < yy < by + hh: return True
        return False
    # audio wires: out jack → in jack; stacked sources bend in the gutter. The straight ones go down first; then the stack's bends,
    # each in its own lane, the set of lanes chosen together so a source's output never runs on into another source's mixer input
    # and the bends do not cross (the mixer's inputs stand in the order of the stack).
    audio = []
    for n, e in enumerate(card["graph"]["audio"]):
        a, b = e[0], e[1]; jack = e[2] if len(e) == 3 else None
        tgt = "out-in" if b == "out" else (f"mix-{a}" if b == "mix" else f"{b}-{jack or 'in'}")
        ap = (X(a) + W/2, Y(a) + bh(a)/2 - JACK_TOP)
        tp = (ox - W/2, oy) if b == "out" else (X(b) - W/2, port_y(b, a if b == "mix" else (jack or "in"), kind[b]))
        if b == "out" or (not jack and b != "mix" and abs(Y(a) - Y(b)) < 1e-6): pts = [ap, tp]
        else: pts = None                                             # a bend, or an oscillator into another's jack (fm, sync): laid after, in a lane
        audio.append([("a", n), a, b, tgt, ap, tp, pts, jack])
        if pts: lay(("a", n), runs(pts, f"{a}-out", tgt))
    bends = [au for au in audio if au[6] is None and not au[7]]
    def bend(au, i): vx = lane(col_of(au[1]), i); return [au[4], (vx, au[4][1]), (vx, au[5][1]), au[5]]
    def fits(combo):
        """Lay the bends in these lanes and say how many crossings that made; None, and take them up again, if one of them clashes."""
        n0 = len(SEGS); c0 = set(CROSS)
        for au, i in zip(bends, combo):
            rr = runs(bend(au, i), f"{au[1]}-out", au[3])
            if not clear(au[0], rr): del SEGS[n0:]; CROSS.clear(); CROSS.update(c0); return None
            lay(au[0], rr)
        n = len(CROSS) - len(c0); del SEGS[n0:]; CROSS.clear(); CROSS.update(c0)
        return n
    best = None
    for combo in sorted(itertools.product(range(NLANES), repeat=len(bends)), key=lambda c: (sum(abs(i - 2) for i in c), c)):   # lane 2 is where the bend has always been
        n = fits(combo)
        if n is not None and (best is None or n < best[0]): best = (n, combo)
        if n == 0: break
    if best is None: best = (0, (2,) * len(bends)); MISSES.append("mixer bends")
    for au, i in zip(bends, best[1]): au[6] = bend(au, i); lay(au[0], runs(au[6], f"{au[1]}-out", au[3]))
    for au in audio:
        rid, a, b, tgt, ap, tp, pts, jack = au
        if pts is None:
            if a == b:                                               # feedback: out, over the top of the block, and in again
                over = Y(a) + bh(a)/2 + 0.25
                cands = [[ap, (lane(col_of(a), 0), ap[1]), (lane(col_of(a), 0), over), (lane(col_of(a) - 1, i), over), (lane(col_of(a) - 1, i), tp[1]), tp] for i in reversed(range(NLANES))]
            elif col_of(a) == col_of(b) - 1:                         # the modulating oscillator sits in the column before: its output turns down at once
                cands = [[ap, (lane(col_of(a), i), ap[1]), (lane(col_of(a), i), tp[1]), tp] for i in range(NLANES)]
            else: vx = X(b) - W/2 - 0.55; cands = [[ap, (vx, ap[1]), (vx, tp[1]), tp]]
            pts = next((c for c in cands if clear(rid, runs(c, f"{a}-out", tgt))), cands[0])
            lay(rid, runs(pts, f"{a}-out", tgt)); au[6] = pts
    for rid, a, b, tgt, ap, tp, pts, jack in audio: A(rf"\draw[wire,->] " + drawn(pts, f"{a}-out", tgt) + ";")
    # modulation wires. Out, across, up (or down), in: three turns at most when the target's gutter lies ahead and the way is clear;
    # otherwise round by a bus: the band under the audio row's settings text for a modulator, the band over the keyboard for its jacks.
    routes = []
    for k, m in enumerate(card["graph"].get("modulation", [])):
        src = m["from"]; tgt, _, param = m["to"].partition(".")
        kbp = kb_port(src, param) if src in PERF else None             # the keyboard jack this route leaves from
        if kbp: src = KB
        ess_route = m.get("essential", True)
        style, col = ("modwire", "ink") if ess_route else ("tastewire", "amber")
        if param not in INS[tgt]: param = INS[tgt][0]                  # a route lands on the jack it names (the block grew one if it had none)
        if param == "gate": style = "gatewire"
        # the label says what it measures, in the blocks' own wording: "amount moderate" (Loudon, 2026-12-03: "what does moderate
        # mean on the keyboard velocity cable?"). A role word (accent) stands as it is. A negative route reads "amount − moderate".
        word = str(m.get("amount", "")); lab = ""
        neg = str(m.get("polarity", "")).lower() in ("negative", "inverted", "-") or m.get("invert") is True
        if word: lab = ("$-$ " if neg else "") + esc(word) if word in ROLE_WORDS else "amount " + ("$-$ " if neg else "") + esc(word)
        sp = (X(src) + W/2, kb_port_y(kbp) if kbp else Y(src) + bh(src)/2 - JACK_TOP)   # leave at the out jack's own height: no diagonals
        tp = (X(tgt) - W/2, port_y(tgt, param, kind[tgt]))
        routes.append(dict(k=k, src=src, tgt=tgt, kbp=kbp, style=style, col=col, lab=lab, sp=sp, tp=tp, gt=col_of(tgt) - 1,
                           a=f"{KB}-{kbp}" if kbp else f"{src}-out", b=f"{tgt}-{param}"))
    nbus = max(len(routes), 1)
    LBOX = []                                                        # the boxes labels have taken
    def label_at(r, text):
        """(x, y, anchor, turn, its own?) for a wire's label. Beside a vertical stretch of the wire that is its own (no other wire out
        of the same jack runs on it), where no wire, label or block is: the last such run first, left of it and half way along if
        that is free. Then over a horizontal stretch of its own. Only failing those, beside a run it shares: and then the reader
        cannot tell whose label it is, which is what the last value says."""
        pts = r["pts"]; ln = 0.085 * len(text.replace("$-$", "-")) + 0.1
        def free(bx0, by0, bx1, by1):
            for _, (x0, y0, x1, y1), *_ in SEGS:
                if min(x0, x1) < bx1 and max(x0, x1) > bx0 and min(y0, y1) < by1 and max(y0, y1) > by0: return False
            for (cx0, cy0, cx1, cy1) in LBOX:
                if cx0 < bx1 and cx1 > bx0 and cy0 < by1 and cy1 > by0: return False
            for sl, (px, py) in POS.items():
                if px - W/2 - 0.06 < bx1 and px + W/2 + 0.06 > bx0 and py - bh(sl)/2 - 0.06 < by1 and py + bh(sl)/2 + 0.06 > by0: return False
            return True
        def along(lo, hi):
            out = []
            for t in (0.5, 0.3, 0.7, 0.15, 0.85, 0.0, 1.0):
                c = lo + t * (hi - lo)
                if hi - lo > ln + 0.1: c = min(max(c, lo + ln/2 + 0.05), hi - ln/2 - 0.05)
                if not any(abs(c - c2) < 0.05 for c2 in out): out.append(c)
            return out
        mates = [(p, q) for r2 in routes if r2 is not r and r2["a"] == r["a"] and "pts" in r2 for p, q in zip(r2["pts"], r2["pts"][1:]) if p != q]
        def own(p, q):
            """The stretches of this leg no mate lies on, longest first, as (fixed coordinate, lo, hi)."""
            ax = 0 if p[0] == q[0] else 1; fixed = p[ax]; spans = [(min(p[1-ax], q[1-ax]), max(p[1-ax], q[1-ax]))]
            for m, n in mates:
                if m[ax] == n[ax] and abs(m[ax] - fixed) < 1e-6:
                    lo2, hi2 = min(m[1-ax], n[1-ax]), max(m[1-ax], n[1-ax])
                    spans = [sp for lo, hi in spans for sp in ((lo, min(hi, lo2)), (max(lo, hi2), hi)) if sp[1] - sp[0] > 0.05]
            return sorted([(fixed, lo, hi) for lo, hi in spans], key=lambda sp: sp[1] - sp[2])
        def beside(v, lo, hi, mine):
            for yc in along(lo, hi):
                for side in (-1, 1):
                    box = (v - 0.31, yc - ln/2, v - 0.06, yc + ln/2) if side < 0 else (v + 0.06, yc - ln/2, v + 0.31, yc + ln/2)
                    if free(*box): LBOX.append(box); return v + side * 0.07, yc, "south" if side < 0 else "north", 90, mine
        def over(h, lo, hi, mine):
            for xc in along(lo, hi):
                for side in (1, -1):
                    box = (xc - ln/2, h + 0.06, xc + ln/2, h + 0.31) if side > 0 else (xc - ln/2, h - 0.31, xc + ln/2, h - 0.06)
                    if free(*box): LBOX.append(box); return xc, h + side * 0.07, "south" if side > 0 else "north", 0, mine
        legs = [(pts[i], pts[i+1]) for i in range(len(pts) - 1) if pts[i] != pts[i+1]]
        vert = [l for l in legs[::-1] if l[0][0] == l[1][0]]; horiz = sorted([l for l in legs if l[0][1] == l[1][1]], key=lambda l: -abs(l[0][0] - l[1][0]))
        vs = [sp for l in vert for sp in own(*l)]; hs = [sp for l in horiz for sp in own(*l) if sp[2] - sp[1] >= ln]
        vs = [sp for sp in vs if sp[2] - sp[1] >= ln] + [sp for sp in vs if sp[2] - sp[1] < ln]
        for sp in vs:
            if (at := beside(*sp, True)): return at
        for sp in hs:
            if (at := over(*sp, True)): return at
        for (v, ya), (_, yb) in vert:
            if (at := beside(v, min(ya, yb), max(ya, yb), False)): return at
        for (xa, h), (xb, _) in horiz:
            if (at := over(h, min(xa, xb), max(xa, xb), False)): return at
        MISSES.append(f"label {text}")
        (v, ya), (_, yb) = pts[-3], pts[-2]
        return v - 0.07, (ya + yb) / 2, "south", 90, False
    def orphans():
        """Were the sheet finished as it stands, how many labels would have no stretch of wire that is theirs alone to sit beside."""
        kept = LBOX[:]; del LBOX[:]; m0 = len(MISSES)
        n = sum(not label_at(r2, r2["lab"])[4] for r2 in routes if r2["lab"] and "pts" in r2)
        LBOX[:] = kept; del MISSES[m0:]
        return n
    def together(r, cands):
        """Put first the paths that turn the same corners as a wire already laid from the same jack: one trunk, not two wires side by side."""
        mates = [r2["pts"] for r2 in routes if r2["a"] == r["a"] and "pts" in r2]
        def shared(c): return max([next((i for i, (p, q) in enumerate(zip(c, m)) if p != q), min(len(c), len(m))) for m in mates] + [0])
        return sorted(cands, key=lambda c: -shared(c))
    def put(r, cands, best=None):
        best = best or choose(r, together(r, cands))
        if best is None: best = (None, cands[0]); MISSES.append(f"{r['a']} > {r['b']}")
        lay(("m", r["k"]), runs(best[1], r["a"], r["b"])); r["pts"] = best[1]
    # the modulators' wires go down first, the one bound highest first (it takes the lane nearest its module and its last run passes
    # over the others)
    for r in sorted([r for r in routes if not r["kbp"]], key=lambda r: (-r["tp"][1], r["k"])):
        (sx0, sy), (tx0, ty) = r["sp"], r["tp"]; gs, gt = col_of(r["src"]), r["gt"]     # the gutter the wire leaves into, and the one it arrives from
        direct = []
        if gt >= gs and not blocked(sx0, lane(gt, NLANES - 1), sy, skip=(r["src"], r["tgt"])):
            direct = [[(sx0, sy), (lane(gt, i), sy), (lane(gt, i), ty), (tx0, ty)] for i in range(NLANES)]
        trio = sorted((i1 + (NLANES - 1 - i2) + j, j, i1, i2) for i1 in range(NLANES) for i2 in range(NLANES) for j in range(nbus) if not (gs == gt and i1 == i2))
        bus = [[(sx0, sy), (lane(gs, i1), sy), (lane(gs, i1), LAYOUT["bus"] - j * OFF), (lane(gt, i2), LAYOUT["bus"] - j * OFF), (lane(gt, i2), ty), (tx0, ty)] for _, j, i1, i2 in trio]
        first = choose(r, together(r, direct)) if direct else None
        if first and first[0][0] == 0: put(r, direct, first)           # the short way, unless it leaves a label with no wire of its own
        else:
            round_ = choose(r, together(r, direct + bus))
            put(r, direct + bus, first if first and (round_ is None or round_[0][0] >= first[0][0]) else round_)
    # then the keyboard's. A wire to column 1 or beyond runs out along its jack's height and rises beside its target, the one bound
    # lowest first (the others pass behind it). A wire to column 0, which stands over the keyboard, has to come round: over the
    # keyboard by the band above it, or under it. Round the top the jacks nest in their own order, pitch innermost; round the
    # bottom the lowest jack is innermost. Every split is tried (the top s jacks over, the rest under) and the one that crosses
    # least is kept; all over, if nothing is gained by going under.
    kbr = [r for r in routes if r["kbp"]]; jacks = list(KBP)
    wrapj = [p for p in jacks if any(r["kbp"] == p and r["gt"] < 0 for r in kbr)]
    kb_bot = Y(KB) - bh(KB)/2
    def keyboard(s):
        for r in kbr: r.pop("pts", None)
        over, under = wrapj[:s], wrapj[s:][::-1]
        for r in sorted([r for r in kbr if r["gt"] < 0], key=lambda r: (r["kbp"] not in over, over.index(r["kbp"]) if r["kbp"] in over else under.index(r["kbp"]), -r["tp"][1])):
            (sx0, sy), (tx0, ty) = r["sp"], r["tp"]; up = r["kbp"] in over
            q = over.index(r["kbp"]) if up else under.index(r["kbp"])
            i1p, i2p = (jacks.index(r["kbp"]), 2 + q) if up else (q, NLANES - 1 - q)
            level = (lambda j: LAYOUT["bus2"] - (nbus - 1 - j) * OFF) if up else (lambda j: kb_bot - 0.22 - j * OFF)
            trio = sorted((abs(i1 - i1p) + abs(i2 - i2p) + abs(j - q), j, i1, i2) for i1 in range(NLANES) for i2 in range(2, NLANES) for j in range(nbus if up else 6))
            put(r, [[(sx0, sy), (lane(0, i1), sy), (lane(0, i1), level(j)), (lane(-1, i2), level(j)), (lane(-1, i2), ty), (tx0, ty)] for _, j, i1, i2 in trio])
        for r in sorted([r for r in kbr if r["gt"] >= 0], key=lambda r: (r["tp"][1], r["k"])):
            (sx0, sy), (tx0, ty) = r["sp"], r["tp"]
            put(r, [[(sx0, sy), (lane(r["gt"], i), sy), (lane(r["gt"], i), ty), (tx0, ty)] for i in reversed(range(NLANES))])
    n0, c0, m0 = len(SEGS), set(CROSS), len(MISSES); tries = []
    for s in range(len(wrapj), -1, -1):
        keyboard(s); tries.append((len(MISSES) - m0, orphans(), len(CROSS) - len(c0), -s))
        del SEGS[n0:]; CROSS.clear(); CROSS.update(c0); del MISSES[m0:]
    keyboard(-min(tries)[3])
    low = min([y for _, (x0, y0, x1, y1), *_ in SEGS for y in (y0, y1)] + [LAYOUT["bottom"] + 1])
    if low < LAYOUT["bottom"] + 0.2:                                 # wires went round under the keyboard: the paper comes down to hold them
        LAYOUT["bottom"] = low - 0.3; L[paper_line] = paper()
    # a junction dot wherever one signal parts three ways or more
    for jack in dict.fromkeys(r["a"] for r in routes):
        legs = [(r, p, q) for r in routes if r["a"] == jack for p, q in zip(r["pts"], r["pts"][1:]) if p != q]
        for pt in dict.fromkeys(p for r in routes if r["a"] == jack for p in r["pts"][1:-1]):
            ways = set(); cols = set()
            for r, p, q in legs:
                d = (q[0] > p[0]) - (q[0] < p[0]), (q[1] > p[1]) - (q[1] < p[1])
                inside = (p[0] == q[0] == pt[0] and min(p[1], q[1]) < pt[1] < max(p[1], q[1])) or (p[1] == q[1] == pt[1] and min(p[0], q[0]) < pt[0] < max(p[0], q[0]))
                if pt == p or inside: ways.add(d); cols.add(r["col"])
                if pt == q or inside: ways.add((-d[0], -d[1])); cols.add(r["col"])
            if len(ways) >= 3: r0 = routes[0]; r0.setdefault("dots", []).append(rf"\fill[{'ink' if 'ink' in cols else 'amber'}] ({pt[0]:.3f},{pt[1]:.3f}) circle (1.4pt);")
    for r in sorted(routes, key=lambda r: (r["style"] != "tastewire", r["k"])):      # taste first: where a trunk carries both, it reads in ink
        A(rf"\draw[{r['style']},->] " + drawn(r["pts"], r["a"], r["b"]) + ";")
    for d in (routes[0].get("dots", []) if routes else []): A(d)
    for r in sorted(routes, key=lambda r: r["k"]):
        if r["lab"]:
            lx, ly, anchor, rot, _ = label_at(r, r["lab"])
            A(rf"\node[font=\tiny, text={r['col']}, anchor={anchor}, inner sep=1pt, rotate={rot}] at ({lx:.3f},{ly:.3f}) {{{r['lab']}}};")
    if MISSES: print(f"NO CLEAR LANE {pathlib.Path(path).stem}: " + "; ".join(MISSES), file=sys.stderr)
    A(rf"\node[anchor=north west, font=\scriptsize, text=inktwo] at (-{W/2+0.8},{LAYOUT['top']-0.2}) {{\textbf{{{esc(card['name']).upper()}}} · tier {card['tier']} · {esc(card['mode'])} · {esc(card['family'])}}};")
    A(rf"\node[anchor=north east, font=\tiny, text=inkthree] at ({LAYOUT['right']-0.2},{LAYOUT['top']-0.2}) {{inputs left, outputs right · audio solid · CV dashed · gate dotted · essentials in ink · taste in amber}};")
    A(r"\end{tikzpicture}\end{document}")
    out = pathlib.Path(path).with_suffix(".tex"); out.write_text("\n".join(L) + "\n"); print("wrote", out)

if __name__ == "__main__":
    main(sys.argv[1])
