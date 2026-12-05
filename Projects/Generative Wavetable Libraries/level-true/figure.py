#!/usr/bin/env python3
"""figure.py — the level along Position, shipped against level held, for the
two tables that moved most and one family chain Loudon heard."""
from pathlib import Path
import numpy as np, soundfile as sf
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt

LT = Path(__file__).resolve().parent; B = LT.parent
PAIRS = [("AI cycles · family chain", "ai-cycles/tables/ai_cycles_family_chain.wav", "ai_cycles"),
         ("FM synth · family chain", "akwf-scale-up-fmsynth/tables/akwf_fmsynth_family_chain.wav", "akwf_fmsynth"),
         ("organ · centroid order", "akwf-scale-up-eorgan/tables/akwf_eorgan_centroid.wav", "akwf_eorgan")]
fig, axs = plt.subplots(len(PAIRS), 1, figsize=(10, 7.5), sharex=False)
for ax, (title, rel, s) in zip(axs, PAIRS):
    a = sf.read(B / rel)[0].reshape(-1, 2048)
    b = sf.read(LT / "tables" / s / "tables" / Path(rel).name)[0].reshape(-1, 2048)
    la, lb = (10 * np.log10(np.mean(x ** 2, 1)) for x in (a, b))
    off = np.median(lb - la); x = np.arange(len(a))
    ax.plot(x, la + off, color="#c0504d", lw=1.2, label="shipped: the blur thins each frame by what its neighbours disagree on")
    ax.plot(x, lb, color="#2e7d32", lw=1.6, label="level held: each frame at the weighted mean of the powers it blends")
    ax.set_title(title, loc="left", fontsize=10); ax.set_ylabel("frame level, dB"); ax.grid(alpha=.25)
axs[0].legend(fontsize=8, loc="lower left"); axs[-1].set_xlabel("frame (Position)")
fig.suptitle("Level along Position (power, not loudness as the ear weighs it)", fontsize=11)
fig.tight_layout(); fig.savefig(LT / "level_ride.png", dpi=110)
