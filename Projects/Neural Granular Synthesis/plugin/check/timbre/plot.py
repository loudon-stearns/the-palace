"""plot.py — the timbre map as four panels, one per knob swept against Tightness (cycle 21).
Each panel: tone share (solid) and brightness (dashed) against Tightness, one colour per value.
  /usr/local/bin/python3 check/timbre/plot.py   (writes proofs/timbre-map.png)"""
import json
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
here = Path(__file__).parent; root = here.parents[1]
d = json.loads((here / "timbre-map.json").read_text())
NAMES = dict(life="Life", spread="Spread", lump="Lumpiness", width="Spike width")
BG, INK, DIM = "#0b0b0d", "#e7e7ea", "#8a8a93"
plt.rcParams.update({"figure.facecolor": BG, "axes.facecolor": "#06060a", "axes.edgecolor": "#2a2a32",
                     "text.color": INK, "axes.labelcolor": DIM, "xtick.color": DIM, "ytick.color": DIM,
                     "font.family": "monospace", "font.size": 9})
fig, axes = plt.subplots(2, 4, figsize=(15, 7), sharex=True)
cmap = plt.get_cmap("cool")
for j, knob in enumerate(NAMES):
    vals = sorted({r["value"] for r in d if r["knob"] == knob})
    for i, v in enumerate(vals):
        rows = sorted((r for r in d if r["knob"] == knob and r["value"] == v), key=lambda r: r["tight"])
        x = [r["tight"] for r in rows]; c = cmap(i / max(1, len(vals) - 1) * 0.85)
        axes[0, j].plot(x, [r["harmonic"] for r in rows], "-o", ms=3, color=c, label=f"{v:g}")
        axes[0, j].axvline(1.0, color="#2a2a32", lw=0.8); axes[1, j].axvline(1.0, color="#2a2a32", lw=0.8)
        axes[1, j].plot(x, [r["centroid"] for r in rows], "--o", ms=3, color=c)
    axes[0, j].set_title(f"{NAMES[knob]} against Tightness")
    axes[0, j].legend(title=NAMES[knob], fontsize=8, frameon=False, labelcolor=INK)
    axes[0, j].set_ylim(0.3, 1.02); axes[1, j].set_ylim(100, 1700)
    axes[1, j].set_xlabel("Tightness")
axes[0, 0].set_ylabel("tone share\n(energy on the harmonics)")
axes[1, 0].set_ylabel("brightness\n(spectral centroid, Hz)")
fig.suptitle("Neural Granular 0.3.0 · one crowd of 128 holding A2 · real engine · "
             "Tightness turns hiss into tone; Spike width sets how bright, and leaves agreement alone", fontsize=12)
fig.tight_layout(); fig.savefig(root / "proofs" / "timbre-map.png", dpi=110)
