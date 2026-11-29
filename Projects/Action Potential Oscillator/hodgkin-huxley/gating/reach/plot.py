"""plot.py — reach.png from crossover.json and scaled.json."""
import json, os, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
HERE = os.path.dirname(os.path.abspath(__file__))
X = json.load(open(os.path.join(HERE, "crossover.json"))); S = json.load(open(os.path.join(HERE, "scaled.json")))
fig, ax = plt.subplots(1, 2, figsize=(12, 4.4)); cols = {44100: "#d9822b", 48000: "#3a7bd5", 96000: "#8e44ad"}
for sr, c in cols.items():
    r = [x for x in X if x["sr"] == sr]; ax[0].semilogx([x["spike_ms"] for x in r], [x["cut_4k"] for x in r], "o-", c=c, label=f"{sr/1000:g} kHz")
    r = [x for x in S if x["sr"] == sr]
    ax[1].semilogx([x["spike_ms"] for x in r], [x["cut_above"] for x in r], "o-", c=c, label=f"{sr/1000:g} kHz, above")
    ax[1].semilogx([x["spike_ms"] for x in r], [x["cut_body"] for x in r], "s--", c=c, alpha=.6, label=f"{sr/1000:g} kHz, just below")
for a in ax: a.axhline(0, c="k", lw=.6); a.set_xlabel("spike length, ms"); a.grid(alpha=.3)
ax[0].set_ylabel("how much quieter Gating 1 is, dB"); ax[0].set_title("above a fixed 4 kHz: short spikes get brighter")
ax[1].set_title("above 4 kHz × (1 ms ÷ spike): the same tilt at every length"); ax[0].legend(); ax[1].legend(fontsize=7)
fig.suptitle("Gating on one neuron at A2 — the three sample rates lie on one curve, so it's the spike's length that counts, not its samples")
fig.tight_layout(); fig.savefig(os.path.join(HERE, "reach.png"), dpi=130)
