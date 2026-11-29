"""plot.py — the picture: one squid cycle beside Stage 4 at Gating 0 and 1 (left), and the
third-octave spectra of one neuron and of the locked crowd (right). Run measure.py first."""
import json, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
SR = 44100
d = json.load(open("gating.json")); c = np.array(d["centres_hz"])
fig, ax = plt.subplots(1, 3, figsize=(15, 4.6))
hh = np.load("../sweep/hh-1-0.npy").astype(float); g0 = np.load("/tmp/apo_gating/1-0-0.npy").astype(float); g1 = np.load("/tmp/apo_gating/1-0-1.npy").astype(float)
def cycle(y):
    s = y[SR:SR + 900]; i = int(np.argmax(np.diff(s[:450]))); return s[i - 40:i + 240]
for y, lab, col in ((hh, "Hodgkin-Huxley", "#2a6fdb"), (g0, "Stage 4, Gating 0", "#e0662b"), (g1, "Stage 4, Gating 1", "#2ba36b")):
    z = cycle(y); z = (z - z.min()) / (z.max() - z.min()); ax[0].plot(np.arange(len(z)) / SR * 1e3, z, label=lab, color=col, lw=1.4)
ax[0].set_xlabel("ms"); ax[0].set_title("one spike, scaled to its height"); ax[0].legend(fontsize=8)
for k, (state, title) in enumerate((("one neuron", "one neuron"), ("locked", "locked crowd of 32"))):
    rows = [r for r in d["rows"] if r["state"] == state]
    a = ax[1 + k]; a.semilogx(c, rows[0]["bands_hh"], color="#2a6fdb", lw=2, label="Hodgkin-Huxley")
    for r, col in zip(rows, ("#e0662b", "#9a9a2b", "#2ba36b")):
        a.semilogx(c, r["bands"], color=col, lw=1.3, label=f"Stage 4, Gating {r['gating']:g}")
    a.axvspan(2000, 16000, color="#eee"); a.set_ylim(-130, 0); a.set_xlabel("Hz"); a.set_ylabel("dB re total"); a.set_title(title); a.legend(fontsize=8)
fig.suptitle("Gating eases the spike's corners: Stage 4 dressed as the squid, A2, 10 % rate spread", fontsize=12)
fig.tight_layout(); fig.savefig("gating.png", dpi=110); print("gating.png")
