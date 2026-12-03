#!/usr/bin/env python3
"""picture.py — the five demos one above the other: one bar of the beat each, at the
matched loudness the scene plays them, with how far the peaks stand above the average.
Writes five-beats.png.   ~/.venvs/palace-vital/bin/python picture.py (it has matplotlib)"""
import json
import wave
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
rep = json.loads((HERE / "demos.json").read_text())["demos"]
NAMES = dict(bypass="the beat as it arrives", floor="attack on the floor, 5 ms",
             a80="attack 80 ms", a200="attack 200 ms", foresight="the floor, seeing 20 ms ahead")
BG, INK, RED, DIM = "#0B0B10", "#E9E2D8", "#C8254C", "#6E6670"
fig, axes = plt.subplots(5, 1, figsize=(12, 8.2), facecolor=BG, sharex=True)
for ax, k in zip(axes, NAMES):
    with wave.open(str(HERE / "demos" / f"{k}.wav")) as w:
        sr = w.getframerate()
        x = np.frombuffer(w.readframes(w.getnframes()), "<i2").reshape(-1, 2)[:, 0] / 32767
    x = x[: int(2.4 * sr)]
    t = np.arange(len(x)) / sr
    ax.set_facecolor(BG)
    ax.fill_between(t, -np.abs(x), np.abs(x), color=RED if k == "floor" else INK, lw=0, alpha=0.9)
    rms = np.sqrt((x ** 2).mean())
    ax.axhline(rms, color=DIM, lw=0.8, ls="--"); ax.axhline(-rms, color=DIM, lw=0.8, ls="--")
    ax.set_ylim(-0.9, 0.9); ax.set_yticks([])
    for s in ax.spines.values(): s.set_visible(False)
    ax.text(0.005, 0.80, NAMES[k], transform=ax.transAxes, color=INK, fontsize=12, va="top")
    ax.text(0.995, 0.80, f"peaks {rep[k]['peak_over_rms_db']:.0f} dB over the average", transform=ax.transAxes,
            color=RED if k == "floor" else INK, fontsize=12, va="top", ha="right")
axes[-1].tick_params(colors=DIM); axes[-1].set_xlabel("seconds · one bar at 100 bpm · every row at the same average level (dashed)", color=DIM)
fig.suptitle("Scene 4 · the same beat five ways through Blood Compressor", color=INK, fontsize=15, x=0.01, ha="left")
fig.tight_layout()
fig.savefig(HERE / "five-beats.png", dpi=110, facecolor=BG)
