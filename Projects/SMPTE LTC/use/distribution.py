"""How a show's timecode is distributed: one playback computer, one distribution amp, three departments.
Drawn SVG (the Shop), in the Drafting Table inks. Run from anywhere: python3 distribution.py
Writes distribution.svg and distribution.png beside it (the PNG by headless Chrome).
The squiggle on the cable is the biphase of the real sync word, 0011 1111 1111 1101, drawn from the bits."""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER, INK, INK2, INK3, RULE, RED, FILL = "#f0eee5", "#1a1916", "#3a3a35", "#6a6862", "#b8b09a", "#c8261a", "#dcd9ca"
SANS = "'Inter', 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', ui-monospace, Menlo, monospace"
W, H = 1600, 1070
SYNC = "0011111111111101"

out = []
esc = lambda s: s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def text(x, y, s, size=15, fill=INK2, font=SANS, weight=400, anchor="start", ls=0):
    out.append(f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
               f'text-anchor="{anchor}" letter-spacing="{ls}">{esc(s)}</text>')


def box(x, y, w, h, fill=PAPER, stroke=INK, sw=1.5):
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')


def line(pts, stroke=INK, sw=2, dash=None):
    d = " ".join(f"{'M' if i == 0 else 'L'}{x:.1f},{y:.1f}" for i, (x, y) in enumerate(pts))
    da = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{sw}"{da}/>')


def biphase(x0, y, bitw, amp, bits=SYNC, stroke=RED):
    """Biphase mark: flip at every bit boundary, and once more mid-bit for a 1."""
    lvl, x, pts = 1, x0, [(x0, y - amp)]
    for b in bits:
        lvl = -lvl; pts += [(x, y - amp * -lvl), (x, y - amp * lvl)]
        if b == "1":
            xm = x + bitw / 2; lvl = -lvl; pts += [(xm, y - amp * -lvl), (xm, y - amp * lvl)]
        x += bitw
    pts.append((x, y - amp * lvl))
    line(pts, stroke=stroke, sw=1.6)
    return x


out.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
out.append(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')

# title
text(40, 58, "SMPTE LTC · HOW A SHOW'S CLOCK GETS TO EVERY DESK", 13, INK3, MONO, ls=2)
text(40, 96, "One clock, one cable, three departments", 32, INK, SANS, 600)
text(40, 126, "The playback computer writes the time as sound. A distribution amp copies it. Each department does something different with it.", 16, INK2)

# the playback computer
sx, sy, sw_, sh = 40, 330, 330, 330
box(sx, sy, sw_, sh, FILL)
text(sx + 18, sy + 34, "PLAYBACK COMPUTER", 14, INK, MONO, 600, ls=1.5)
text(sx + 18, sy + 62, "Ableton Live, running GoButton", 16, INK2)
text(sx + 18, sy + 104, "TIMECODE track", 14, RED, MONO, 600)
text(sx + 18, sy + 128, "a clip named 01:00:00:00 sends that time;", 14, INK2)
text(sx + 18, sy + 150, "a Pre-Roll clip before it counts up into it", 14, INK2)
text(sx + 18, sy + 186, "tracks and click", 14, INK, MONO, 600)
text(sx + 18, sy + 210, "the music the band plays to,", 14, INK2)
text(sx + 18, sy + 232, "from the same set", 14, INK2)
text(sx + 18, sy + 266, "audio interface", 13, INK3, MONO)
text(sx + 18, sy + 288, "LTC leaves on an output of its own,", 14, INK2)
text(sx + 18, sy + 308, "never through the music's outputs", 14, INK2)
box(sx + sw_ - 16, sy + 150, 16, 26, INK, INK)          # the LTC jack
box(sx + sw_ - 16, sy + 300, 16, 18, INK3, INK3)        # the tracks jack

# the cable to the DA, with the sync word drawn on it
dx, dy, dw, dh = 545, 370, 215, 210
cy = sy + 163
line([(sx + sw_, cy), (dx, cy)], INK, 2.5)
biphase(sx + sw_ + 16, cy - 22, 6.6, 9)
text(sx + sw_ + 16, cy + 26, "the sync word", 12, INK3, MONO)
text(sx + sw_ + 16, cy - 42, "LTC, one cable", 12, RED, MONO, 600)

# the distribution amp
box(dx, dy, dw, dh, PAPER, INK, 2)
text(dx + dw / 2, dy + 34, "LTC DISTRIBUTION", 14, INK, MONO, 600, "middle", 1.5)
text(dx + dw / 2, dy + 52, "AMP", 14, INK, MONO, 600, "middle", 1.5)
for i, s in enumerate(["one line in,", "an isolated copy out", "for each department,", "so a fault or a hum", "on one desk stays there"]):
    text(dx + dw / 2, dy + 88 + i * 22, s, 14, INK2, anchor="middle")

# the three departments
depts = [
    dict(name="LIGHTS", verb="FIRES MOMENTS",
         rx="the lighting console, with an LTC input on the desk or through a gateway",
         body=["Every cue is stored at a time in an event list. When the clock passes",
               "01:00:12:08, that cue goes. Between cues the console only waits:",
               "a missed frame costs nothing, a missed cue costs the look."],
         knob="trust (frames before it believes the clock) · freewheel (how long it runs on alone)",
         wrong=["too much freewheel fires the next cue into a stopped room;", "no late-frame offset puts every cue a frame late"]),
    dict(name="PROJECTION", verb="CHASES A TIMELINE",
         rx="the media server, reading LTC through an audio input or a timecode card",
         body=["The video sits on a timeline that is the show's clock. The server finds the",
               "time it reads and plays in step, a frame of picture to a frame of time,",
               "and keeps following: if it drifts, the picture slides off the music."],
         knob="frame rate (the clock's and the video's must match) · pre-roll (seeking a file takes time)",
         wrong=["a song started cold, with no pre-roll: the picture starts late,", "and its first frames are never shown"]),
    dict(name="SOUND", verb="IS WHERE THE CLOCK LIVES",
         rx="the same computer plays the tracks and click; most of sound never chases at all",
         body=["The band plays to the tracks the clock comes from, so sound's first job is to",
               "keep LTC out of the mix: never on the console's bus, never in an in-ear. It is a",
               "harsh buzz, and it bleeds. Some sound gear does chase: a multitrack recorder",
               "stamps every take with show time, and a cue system can fire effects from it."],
         knob="level (a few dB above what each reader needs, never clipped, no EQ, no compressor)",
         wrong=["an EQ on the LTC line: the hostile file's +12 dB EQ", "cost GoButton's reader 119 frames"]),
]
bx, bw = 840, 720
ys = [165, 450, 735]
hs = [265, 265, 290]
for d, by, bh in zip(depts, ys, hs):
    box(bx, by, bw, bh, PAPER, INK, 1.5)
    box(bx, by, 10, bh, RED, RED, 0)
    text(bx + 30, by + 34, d["name"], 15, INK, MONO, 600, ls=2)
    text(bx + bw - 22, by + 34, d["verb"], 15, RED, MONO, 600, "end", 1.5)
    text(bx + 30, by + 60, d["rx"], 14, INK3)
    for i, s in enumerate(d["body"]):
        text(bx + 30, by + 92 + i * 22, s, 15.5, INK)
    yk = by + 92 + len(d["body"]) * 22 + 14
    line([(bx + 30, yk - 16), (bx + bw - 22, yk - 16)], RULE, 1)
    text(bx + 30, yk + 4, "THE SETTING", 11, INK3, MONO, 600, ls=1.5)
    text(bx + 140, yk + 4, d["knob"], 13.5, INK2)
    text(bx + 30, yk + 30, "GOES WRONG", 11, RED, MONO, 600, ls=1.5)
    for j, w in enumerate(d["wrong"]):
        text(bx + 140, yk + 30 + j * 20, w, 13.5, INK2)

# DA outputs to each department
ox = dx + dw
for i, (by, bh) in enumerate(zip(ys, hs)):
    oy = dy + 60 + i * 45
    ty = by + bh / 2 if i != 2 else by + 110
    vx = ox + (58 if i == 1 else 40)                 # projection's riser stands apart from sound's
    line([(ox, oy), (vx, oy), (vx, ty), (bx, ty)], INK, 2.5)
    box(ox, oy - 6, 10, 12, INK, INK, 0)
    text(ox + 13, oy - 7, "LTC", 11, RED, MONO, 600)

# tracks and click: straight to sound, not through the DA
tyy = sy + 309
line([(sx + sw_, tyy), (440, tyy), (440, ys[2] + 215), (bx, ys[2] + 215)], INK3, 2, "7 5")
text(452, ys[2] + 240, "tracks and click: music, not timecode", 12, INK3, MONO)

# the lesson and the honest footer
text(40, 760, "THE SAME CABLE TO EVERY DESK.", 15, INK, MONO, 600, ls=1.5)
for i, s in enumerate(["What differs is what each desk", "does with the time: lights fire", "moments, projection chases a", "timeline, and sound keeps the", "clock's buzz out of the music."]):
    text(40, 790 + i * 24, s, 17, INK2)
text(40, 1050, "The kinds of desk are examples, not checked against any maker's manual. The numbers come from the hostile files and the chase room, "
               "Projects/SMPTE LTC/hostile and use (2026-11-17).", 12, INK3)
out.append("</svg>")

svg = os.path.join(HERE, "distribution.svg")
open(svg, "w").write("\n".join(out))
png = os.path.join(HERE, "distribution.png")
chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--window-size={W},{H}",
                f"--screenshot={png}", "file://" + svg], check=True, capture_output=True)
print("wrote", svg, "and", png)
