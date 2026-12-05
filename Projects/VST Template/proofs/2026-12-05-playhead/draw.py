"""draw.py — the playhead proof's picture and listening file, from Transport Click's
verify renders (plugins/TransportClick/out, made by ./plugin.sh verify).

For each test path: the host's playhead (the line: where the host says the song is,
against the time that passed), and each click the real plugin made (a tick, the bar's
first beat in red). Run from anywhere: uv run --with matplotlib --with numpy python draw.py
"""
import importlib.util
import wave
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager

HERE = Path(__file__).resolve().parent
PLUGIN = HERE.parents[1] / "plugins" / "TransportClick"
SR = 44100
INK, PAPER, RULE, ACCENT, SOFT = "#1a1916", "#f0eee5", "#b8b09a", "#c8261a", "#e6e3d7"
for f in font_manager.findSystemFonts():
    if "JetBrainsMono-Regular" in f:
        font_manager.fontManager.addfont(f)
        plt.rcParams["font.family"] = "JetBrains Mono"

spec = importlib.util.spec_from_file_location("paths", PLUGIN / "reference" / "paths.py")
paths = importlib.util.module_from_spec(spec); spec.loader.exec_module(paths)

TITLES = {
    "play": "plays from zero · 120 bpm",
    "stop-start": "stops at 1.1 s for 0.6 s, plays on · 100 bpm",
    "locate": "jumps to 10.25 s at 1.3 s · 120 bpm, accent off",
    "waltz": "host in 3/4 · the accent moves to every third beat",
    "back-on-a-beat": "plays from 2.2 s, jumps back exactly onto beat 2",
}


def read(name):
    w = wave.open(str(PLUGIN / "out" / f"{name}-plugin.wav"))
    return np.frombuffer(w.readframes(w.getnframes()), "<i2").reshape(-1, 2)[:, 0] / 32767


def onsets(x):
    loud = np.nonzero(np.abs(x) > 0.01)[0]
    out, last = [], -10 ** 9
    for i in loud:
        if i - last > 0.05 * SR:
            out.append(i)
        last = i
    return out


def pitch(x, i):
    seg = x[i + 1:i + 221]
    return np.sum(np.diff(np.sign(seg)) != 0) / 2 / (220 / SR)


fig, axes = plt.subplots(len(paths.PATHS), 1, figsize=(10, 2.0 * len(paths.PATHS)), facecolor=PAPER)
listen = []
for ax, p in zip(axes, paths.PATHS):
    x = read(p["name"])
    t = np.arange(len(x)) / SR
    head = p["playhead"](t)
    secs, playing = np.broadcast_to(head[0], t.shape), np.broadcast_to(head[1], t.shape)
    ax.set_facecolor(PAPER)
    stopped = playing < 0.5
    if stopped.any():
        ax.fill_between(t, 0, 1, where=stopped, transform=ax.get_xaxis_transform(), color=SOFT, lw=0)
        ax.text(t[stopped].mean(), 0.9, "stopped", transform=ax.get_xaxis_transform(), ha="center", va="top", color=INK, fontsize=8)
    jumps = np.nonzero(np.abs(np.diff(secs)) > 0.01)[0]
    s = secs.astype(float).copy(); s[jumps + 1] = np.nan
    ax.plot(t, s, color=INK, lw=1.4)
    for j in jumps:
        ax.annotate("", xy=(t[j + 1], secs[j + 1]), xytext=(t[j], secs[j]),
                    arrowprops=dict(arrowstyle="->", color=INK, lw=0.8, ls=(0, (2, 2))))
    lo, hi = np.nanmin(secs), np.nanmax(secs)
    for i in onsets(x):
        accent = pitch(x, i) > 1500
        ax.plot([t[i]], [secs[i]], marker="|" if not accent else "o", ms=14 if not accent else 6,
                mew=2, color=ACCENT if accent else INK, mfc=ACCENT)
    ax.set_xlim(0, 3.0)
    ax.set_ylabel("host s", color=INK, fontsize=8)
    ax.set_title(f"{p['name']} — {TITLES.get(p['name'], '')}", loc="left", color=INK, fontsize=10)
    ax.tick_params(colors=INK, labelsize=8)
    for sp in ax.spines.values():
        sp.set_color(RULE)
    ax.grid(color=RULE, lw=0.4, alpha=0.6)
    listen.append(x)
    listen.append(np.zeros(int(0.6 * SR)))
axes[-1].set_xlabel("time that passed (s) · line: where the host says the song is · tick: a click · red dot: the bar's first beat",
                    color=INK, fontsize=8)
fig.suptitle("Transport Click, the real plugin, following a stand-in host's playhead", x=0.01, ha="left", color=INK, fontsize=12)
fig.tight_layout()
fig.savefig(HERE / "transport-click-paths.png", dpi=130, facecolor=PAPER)

y = np.concatenate(listen)
with wave.open(str(HERE / "transport-click-five-paths.wav"), "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(y, -1, 1) * 32767).astype("<i2").tobytes())
print("wrote transport-click-paths.png and transport-click-five-paths.wav")
