#!/usr/bin/env python3
"""Étude No. 1, "Two Knobs" — the Live device's first piece, played on its Python twin.

The Max device is unbuilt while Max work is paused, so this étude is played on
table_voice.py's voice: the same voice() and render() the device spec asks the
patch for, executed from that file's own source, reading only
partial-tables.json. Every note is the kind of event the device would get from
Live: a MIDI note (pitch, start, length) plus the device's knobs at that moment
(equation, shape, strike, angle of i, mallet). Each note gets the spec's fixed
gain, 1 / sum|a|. Only the mix happens outside the voice: pan, sum, one
normalising gain at the end.

Writes etude-two-knobs.wav, etude-two-knobs.png (spectrogram with the sections
marked) and etude-checks.txt beside this script.
"""
import os, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DEV = os.path.join(HERE, "..")
src = open(os.path.join(DEV, "table_voice.py")).read()
cut = src.index("# ---------------------------------------------------------------- 1")
g = {"__file__": os.path.join(DEV, "table_voice.py")}
exec(compile(src[:cut], "table_voice.py", "exec"), g)          # the voice, unchanged
voice, render, T, SR = g["voice"], g["render"], g["T"], g["SR"]
DEFAULTS = g["DEFAULTS"]
lines = []
P = lambda s: (print(s), lines.append(s))

# ---------------------------------------------------------------- the score
# (start s, f1 Hz, length s, equation, shape, strike, theta deg, mallet, pan -1..1, level)
score, sections = [], []
def sec(name, t): sections.append((t, name))

G3 = 196.0
melody = [1, 9/8, 5/4, 3/2, 5/3, 3/2, 9/8, 1]
walk = np.linspace(0.11, 0.5, len(melody))      # the strike walks to the string's middle

sec("I · string", 0.0)
for i, (r, x) in enumerate(zip(melody, walk)):
    score.append((0.0 + 0.85 * i, G3 * r, 2.6 if i < 7 else 4.5, "wave", "line", x, 0.03, 0.25, -0.35, 1.0))

sec("II · the same tune, Schrödinger's box", 10.0)
for i, (r, x) in enumerate(zip(melody, walk)):
    score.append((10.0 + 0.85 * i, G3 * r, 2.6 if i < 7 else 4.5, "schr", "line", x, 0.03, 0.25, 0.35, 0.9))

sec("III · square drum, square box", 20.0)
mallets = np.linspace(0.08, 0.5, 8)
for i in range(8):
    eq = "wave" if i % 2 == 0 else "schr"
    score.append((20.0 + 1.6 * i, 110.0, 2.4, eq, "square", [0.23, 0.31], 0.03, mallets[i], -0.5 if eq == "wave" else 0.5, 1.0))

sec("IV · round drum, the strike walks to the centre", 34.0)
radii = np.linspace(0.85, 0.0, 8)
for i, r in enumerate(radii):
    score.append((34.0 + 1.6 * i, 110.0, 2.4 if i < 7 else 5.0, "wave", "disk", [float(r), 0.3], 0.03, 0.25, 0.0, 1.0))

sec("V · round box chord, the angle of i turns", 50.0)
thetas = [0.004, 0.02, 0.1, 0.4, 1.2, 3.0]
for i, th in enumerate(thetas):
    for f, pan in ((82.5, -0.4), (110.0, 0.0), (146.67, 0.4)):
        score.append((50.0 + 2.4 * i, f, 2.3, "schr", "disk", [0.42, 0.3], th, 0.3, pan, 0.8))

sec("coda · string", 65.5)
score.append((65.5, 98.0, 9.0, "wave", "line", 0.23, 0.01, 0.4, 0.0, 1.1))

# ---------------------------------------------------------------- play it
end = max(s + L for s, _, L, *_ in score) + 0.5
N = int(end * SR)
mix = np.zeros((N, 2))
n_parts, note_peaks = [], []
for (t0, f1, L, eq, shape, S, th, mal, pan, lev) in score:
    g["F1"] = f1                                   # voice() drops partials above 18 kHz from its F1
    Pk = DEFAULTS[shape][1]
    parts = voice(shape, eq, S, Pk, mal, budget=96)
    gain = 1.0 / sum(abs(a) for _, a in parts)
    y = render(parts, f1, th, dur=L) * gain * lev
    k = int(0.08 * SR); y[-k:] *= np.linspace(1, 0, k)   # note-off: 80 ms release
    n_parts.append(len(parts)); note_peaks.append(np.max(np.abs(y)) / lev)
    i0 = int(t0 * SR)
    l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
    mix[i0:i0 + len(y), 0] += l * y; mix[i0:i0 + len(y), 1] += r * y

norm = 10 ** (-1 / 20) / np.max(np.abs(mix))
mix *= norm
out = os.path.join(HERE, "etude-two-knobs.wav")
with wave.open(out, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype("<i2").tobytes())

# ---------------------------------------------------------------- checks
P("Étude No. 1, \"Two Knobs\" — checks")
P(f"  {len(score)} notes, {end:.1f} s, {SR} Hz stereo; one normalising gain at the end: {20*np.log10(norm):+.1f} dB")
P(f"  partials per note: {min(n_parts)}–{max(n_parts)} (budget 96)")
P(f"  every note's own peak under the fixed gain 1/sum|a|: max {max(note_peaks):.3f} (must be <= 1: the spec's no-clip promise)")
ok = max(note_peaks) <= 1.0 + 1e-9
P(f"  no-clip promise holds on all {len(score)} notes: {'PASS' if ok else 'FAIL'}")

def ratios(shape, eq, S, mal=0.25, k=6, f1=110.0):
    g["F1"] = f1
    ps = voice(shape, eq, S, DEFAULTS[shape][1], mal, budget=96)
    loud = sorted(ps, key=lambda p: -abs(p[1]))[:k]
    return " · ".join(f"{r:.2f}" for r, _ in sorted(loud))
P("  what each section asks the ear to hear (loudest six partials, ratio to the note):")
P(f"    I   string, strike 0.11:     {ratios('line', 'wave', 0.11)}")
P(f"    I   string, strike 0.5:      {ratios('line', 'wave', 0.5)}   (the middle: even partials gone)")
P(f"    II  box, strike 0.11:        {ratios('line', 'schr', 0.11)}")
P(f"    III square drum:             {ratios('square', 'wave', [0.23, 0.31])}")
P(f"    III square box:              {ratios('square', 'schr', [0.23, 0.31])}   (whole numbers over 2: it repeats)")
P(f"    IV  round drum, r 0.85:      {ratios('disk', 'wave', [0.85, 0.3])}")
P(f"    IV  round drum, dead centre: {ratios('disk', 'wave', [0.0, 0.3])}   (only the m = 0 modes)")
P(f"    V   round box:               {ratios('disk', 'schr', [0.42, 0.3])}")
for th in thetas:
    f1 = 110.0; ring = np.log(1e4) / (2 * np.pi * f1 * np.sin(np.radians(th)))
    P(f"    V   angle of i {th:>5}°: fundamental 80 dB down after {ring:8.2f} s; the ninth partial (x81 in a box) after {ring/81:.3f} s")
open(os.path.join(HERE, "etude-checks.txt"), "w").write("\n".join(lines) + "\n")

# ---------------------------------------------------------------- picture
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import signal
mono = mix.mean(axis=1)
f, t, S_ = signal.spectrogram(mono, SR, nperseg=8192, noverlap=7168)
fig, ax = plt.subplots(figsize=(16, 5.2), dpi=110)
fig.patch.set_facecolor("#0f1115"); ax.set_facecolor("#0f1115")
ax.pcolormesh(t, f, 10 * np.log10(S_ + 1e-14), shading="auto", cmap="magma", vmin=-110, vmax=-30)
ax.set_yscale("log"); ax.set_ylim(60, 12000); ax.set_xlim(0, end)
for j, (t0, name) in enumerate(sections):
    ax.axvline(t0, color="#9fd3c7", lw=0.8, alpha=0.6)
    ax.text(t0 + 0.3, 9000 if j % 2 == 0 else 6000, name, color="#e6e6e6", fontsize=9, va="top")
ax.set_xlabel("seconds", color="#cfcfcf"); ax.set_ylabel("Hz", color="#cfcfcf")
ax.tick_params(colors="#cfcfcf")
ax.set_title("Étude No. 1, \"Two Knobs\" — the Live device's voice, played from its tables", color="#ffffff", loc="left")
fig.tight_layout(); fig.savefig(os.path.join(HERE, "etude-two-knobs.png"), facecolor=fig.get_facecolor())
print("wrote", out)
