"""plot.py — the chord-pull plate (cycle 20): where each chord locks with the pull off, at
half and full (lock-points.json), and the audition's agreement over time (audition.json).
    /usr/local/bin/python3 check/chord-pull/plot.py   (writes proofs/chord-pull.png)"""
import json
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
here = Path(__file__).parent
BG, INK, DIM, TEAL = "#0b0b0d", "#e7e7ea", "#8a8a93", "#33e0c8"
plt.rcParams.update({"figure.facecolor": BG, "axes.facecolor": "#06060a", "axes.edgecolor": "#2a2a32",
                     "text.color": INK, "axes.labelcolor": DIM, "xtick.color": DIM, "ytick.color": DIM,
                     "font.family": "monospace", "font.size": 9})
lp = json.load(open(here / "lock-points.json")); au = json.load(open(here / "audition.json"))
fig, ax = plt.subplots(1, 2, figsize=(15, 5.2), gridspec_kw=dict(width_ratios=[1.15, 1]))
a = ax[0]; cols = {"0.0": "#6366f1", "0.5": "#d99a4e", "1.0": "#33e0c8"}
names = [r["chord"] + (f"  {r['ratio']}" if r["ratio"] else "") for r in lp]
for j, c in enumerate(["0.0", "0.5", "1.0"]):
    a.barh([i + (j - 1) * 0.27 for i in range(len(lp))], [r[f"lock@{c}"] or 1.5 for r in lp], height=0.26,
           color=cols[c], label=f"chord pull {c}")
a.set_yticks(range(len(lp))); a.set_yticklabels(names); a.invert_yaxis()
a.axvline(1.11, color=DIM, ls="--", lw=1); a.text(1.12, len(lp) - 0.6, "the line\n1/(1 − life)", color=DIM, fontsize=8)
a.set_xlim(0.3, 1.4); a.set_xlabel("Tightness where the chord locks (lower = locks sooner)")
a.set_title("Where each chord locks · crowds of 128 · life 10 %", loc="left", fontsize=10)
a.legend(loc="upper right", frameon=False)
b = ax[1]
for tag, col in (("on", TEAL), ("off", "#6366f1")):
    tr = au[tag]["trace"]
    b.plot([x["t"] for x in tr], [sum(x["sync"]) / 4 for x in tr], color=col, lw=2, marker="o", ms=3,
           label=f"chord pull {'rises 0→1 over 4 s' if tag == 'on' else 'off'}")
for x0, lab in ((0, "A2 E3 A3 E4\nopen fifths"), (6, "B♭2 E3 A3 B3\ntritones, seconds"), (12, "A2 A3 E4 A4\nharmonic series")):
    b.axvspan(x0, x0 + 6, color="#ffffff", alpha=0.03 if x0 == 6 else 0.0); b.text(x0 + 0.2, 0.96, lab, va="top", fontsize=8, color=DIM)
b.set_ylim(0, 1); b.set_xlim(0, 18); b.set_xlabel("seconds"); b.set_ylabel("mean agreement of the four crowds")
b.set_title("The audition · Tightness 0.9, under the lock line", loc="left", fontsize=10)
b.legend(loc="lower right", frameon=False)
fig.tight_layout(); fig.savefig(here.parents[1] / "proofs" / "chord-pull.png", dpi=110)
