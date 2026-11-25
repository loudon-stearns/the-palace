"""Figure for the Stage 4 second proof. Run after pitch_taps.py."""
import json, sys, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from pitch_taps import design, surface, run_periods, piano, saw, NOTES, FS
rep = json.load(open(HERE / "pitch_taps_report.json"))
fig, ax = plt.subplots(1, 2, figsize=(14, 4.6))
fx = {int(k): v for k, v in rep["fixed_hz_surface_both_ways"].items()}
c = sorted(fx); ax[0].semilogy(c, [100 * fx[k] for k in c], "o-", color="#c0392b", label="taps in samples (the first proof's G3 surface)")
pt = rep["one_surface_per_target"]["piano"]
cents = {n: 1200 * np.log2(f / 196.0) for n, f in NOTES.items()}
ax[0].semilogy([cents[n] for n in NOTES], [100 * pt[n]["power_off_designed_lines"] for n in NOTES], "s-", color="#2e86c1",
               label="taps in pitch periods (one surface)")
for n in NOTES: ax[0].annotate(n, (cents[n], 100 * pt[n]["power_off_designed_lines"]), textcoords="offset points", xytext=(0, 6), ha="center", fontsize=7)
ax[0].set(xlabel="cents from G3", ylabel="% of power off the designed partials", title="One solved piano surface, moved across the keyboard")
ax[0].legend(fontsize=8)
S = surface(design(piano()))
for nm, col in (("C2", "#8e44ad"), ("C5", "#16a085")):
    f0 = NOTES[nm]; y = run_periods(S, saw(f0, 3 * FS), f0)[-2 * FS:]
    P = np.abs(np.fft.rfft(y * np.hanning(len(y)), 8 * len(y))); f = np.fft.rfftfreq(8 * len(y), 1 / FS) / f0
    sel = (f > 0.5) & (f < 25)
    ax[1].plot(f[sel], 20 * np.log10(P[sel] / P.max() + 1e-12), color=col, lw=0.7, label=f"{nm} ({f0:g} Hz)")
for k in range(1, 25): ax[1].axvline(k * np.sqrt(1 + 4e-4 * k * k), color="k", lw=0.3, alpha=0.4)
ax[1].set(xlabel="frequency ÷ the note's pitch (thin lines: the piano target)", ylabel="dB", ylim=(-140, 5),
          title="The same surface at C2 and C5, three octaves apart")
ax[1].legend(fontsize=8)
plt.tight_layout(); plt.savefig(HERE / "pitch_taps_figure.png", dpi=110)
