#!/usr/local/bin/python3
"""figure.py — level.jsonl as one picture: the dish's loudness against its size, every seed, and the law."""
import json
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os
plt.style.use(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../Shop/Matplotlib/palace.mplstyle"))
R = [json.loads(l) for l in open("level.jsonl")]
t = np.array([r["threads"] for r in R]); y = np.array([r["dish_db"] for r in R])
c1, c0 = np.polyfit(np.log10(t), y, 1)
fig, ax = plt.subplots(figsize=(8, 4.6), dpi=150)
fr = np.array([r["stage"] == "frosted" for r in R])
ax.scatter(t[~fr], y[~fr], s=18, label="12 colonies, grown")
ax.scatter(t[fr], y[fr], s=22, marker="x", label="the same, frosted")
xs = np.geomspace(3, 170, 50)
ax.plot(xs, c0 + c1 * np.log10(xs), lw=1.2, label=f"fit: {c1:.1f} dB per tenfold threads")
ax.plot(xs, c0 + c1 * np.log10(xs) + 20 * 0.30 * np.log10(xs / 170), lw=1.2, ls="--", label="the fit, with the gain (threads/170)^0.30")
ax.set_xscale("log"); ax.set_xticks([3, 10, 25, 60, 110, 170]); ax.set_xticklabels(["3", "10", "25", "60", "110", "170"])
ax.set_xlabel("threads in the dish"); ax.set_ylabel("dish alone, RMS dB (same phrase, carry 3 s)")
ax.set_title("A newborn dish is loud because it is small", loc="left")
ax.grid(alpha=0.3); ax.legend(frameon=False, fontsize=8)
fig.tight_layout(); fig.savefig("level.png")
print(f"slope {c1:.2f} dB/decade, intercept {c0:.2f}")
