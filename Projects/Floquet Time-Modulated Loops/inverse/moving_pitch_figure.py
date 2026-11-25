"""Figure for moving_pitch.py: loudness by design, and the two ways to place the taps."""
import json, sys, numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
from moving_pitch import piano_struck, design, surface, source, held, run_moving, FS, RATIO
rep = json.load(open(HERE / "moving_pitch_report.json"))
fig, ax = plt.subplots(1, 2, figsize=(13, 4.6))
G3 = 196.0; f0 = held(G3, 3 * FS)
for inp, col, off in (("saw", "#2a6f97", -0.18), ("square", "#c8553d", 0.18)):
    modes = design(piano_struck(), inp); y = run_moving(surface(modes), source(f0, inp), f0)[-2 * FS:]
    P = np.abs(np.fft.rfft(y * np.hanning(len(y)), 8 * len(y))); f = np.fft.rfftfreq(8 * len(y), 1 / FS)
    lev = [P[np.abs(f - (m["h"] + m["n"] / RATIO) * G3) < G3 / RATIO * 0.45].max() for m in modes]
    lev = np.array(lev); amp = np.array([m["amp"] for m in modes]); on = amp > 0
    g = np.exp(np.mean(np.log(lev[on] / amp[on])))
    k = np.arange(1, 25)
    ax[0].plot(k + off, 20 * np.log10(np.maximum(lev / g, 1e-12) / amp.max()), "o", color=col, ms=5, label=f"measured, {inp} input")
dz = np.where(on, 20 * np.log10(np.maximum(amp, 1e-12) / amp.max()), np.nan)
ax[0].bar(np.arange(1, 25), dz, color="#ddd", width=0.7, label="designed")
for kk in np.where(~on)[0] + 1: ax[0].text(kk, -57, "silent", ha="center", fontsize=7, rotation=90, color="#888")
ax[0].set_ylim(-60, 3); ax[0].set_xlabel("piano partial"); ax[0].set_ylabel("dB under the loudest")
ax[0].set_title("Loudness by design: piano struck at 1/7 (7, 14, 21 silent), G3"); ax[0].legend(fontsize=8, loc="upper right")
mp = rep["moving_pitch"]; names = ["held G3", "vibrato ±30 cents, 5.5 Hz", "vibrato ±100 cents, 6 Hz", "glide C3 up an octave and back, 2 s"]
x = np.arange(len(names))
for t, col, dx in (("history", "#2a6f97", -0.2), ("now", "#c8553d", 0.2)):
    ax[1].bar(x + dx, [100 * mp[f"{n} · taps {t}"]["power_off_designed_lines"] for n in names], 0.38, color=col, label=f"taps placed by {t}")
ax[1].set_yscale("log"); ax[1].set_xticks(x); ax[1].set_xticklabels(["held", "vibrato\n±30c", "vibrato\n±100c", "octave\nglide"])
ax[1].set_ylabel("% of power off the design"); ax[1].set_title("A moving pitch: taps that remember the note's path hold")
ax[1].legend(fontsize=8)
plt.tight_layout(); plt.savefig(HERE / "moving_pitch_figure.png", dpi=130)
