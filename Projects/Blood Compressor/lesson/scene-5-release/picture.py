#!/usr/bin/env python3
"""picture.py — how the vessel lets go: one bar of the squeeze (the plugin's own gain, in
dB) for each release the scene plays, drawn over the beat positions, with where the wall
sat just before each hit. Writes letting-go.png.
    ~/.venvs/palace-vital/bin/python picture.py (it has matplotlib)"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
rep = json.loads((HERE / "demos.json").read_text())["demos"]
sq = np.load(HERE / "squeeze.npz")
sr = float(sq["sr"])
ROWS = [("r40", "release 40 ms: back open before every hit, the chord heaves", "#C8254C"),
        ("r300", "release 300 ms: halfway open, the beat breathes", "#E9E2D8"),
        ("r1500", "release 1.5 s: never lets go", "#7E8AA2"),
        ("sigh", "600 ms, curve up: a sigh, fast then lingering", "#E0A458"),
        ("hold", "600 ms, curve down: the deeper, the longer it holds", "#8FB996")]
BG, INK, DIM = "#0B0B10", "#E9E2D8", "#6E6670"
fig, axes = plt.subplots(len(ROWS), 1, figsize=(12, 8.6), facecolor=BG, sharex=True)
for ax, (k, name, col) in zip(axes, ROWS):
    y = sq[k]
    t = np.arange(len(y)) / sr
    ax.set_facecolor(BG)
    for b in range(4):
        ax.axvline(b * 0.6, color=DIM, lw=0.6, ls=":")
    ax.fill_between(t, y, 0, color=col, alpha=0.25, lw=0)
    ax.plot(t, y, color=col, lw=1.6)
    ax.set_ylim(-21, 1.5); ax.set_yticks([0, -10, -20]); ax.tick_params(colors=DIM, labelsize=9)
    for s in ax.spines.values(): s.set_visible(False)
    ax.text(0.005, 0.80, name, transform=ax.transAxes, color=INK, fontsize=12)
    ax.text(0.995, 0.80, f"{-rep[k]['before_each_hit_db']:.0f} dB still held before each hit",
            transform=ax.transAxes, color=col, fontsize=12, ha="right")
axes[-1].set_xlabel("seconds · one bar at 100 bpm, beats dotted · the vessel's squeeze in dB (0 = wide open)", color=DIM)
fig.suptitle("Scene 5 · how the vessel lets go between hits", color=INK, fontsize=15, x=0.01, ha="left")
fig.tight_layout()
fig.savefig(HERE / "letting-go.png", dpi=110, facecolor=BG)
