"""picture.py — findings.png: the cycle, the spectrum in four states, and the lock, for both crowds."""
import glob, json, sys, numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
sys.path.insert(0, "../plugin/reference"); import sketch
from fit import shape, stage4_cycle
plt.style.use("../../../Shop/Matplotlib/palace.mplstyle")
HH, S4 = "#e8b84a", "#4a8fff"
d = {(j["kind"], j["n"], j["value"]): j for j in map(lambda f: json.load(open(f)), glob.glob("sweep/*.json"))}
fit = json.load(open("fit.json"))["fit"]
fig, ax = plt.subplots(1, 3, figsize=(16, 5.2), gridspec_kw=dict(width_ratios=[1, 1.5, 1]))

hh = np.load("/tmp/hhcyc.npy"); s4 = stage4_cycle(**fit)
x = np.linspace(0, 1000 / 110, 400, endpoint=False)
ax[0].plot(x, shape(hh), color=HH, lw=2.2, label="Hodgkin-Huxley (squid, 6.3 °C)")
ax[0].plot(x, shape(s4), color=S4, lw=1.4, ls="--", label="Stage 4, its knobs fitted")
ax[0].set_title("one cycle at A2, 110 Hz"); ax[0].set_xlabel("ms"); ax[0].set_ylabel("voltage, scaled to the same height")
ax[0].legend(loc="upper right", fontsize=9)

edges = 50 * 2 ** (np.arange(0, 25.5) / 3); fc = np.sqrt(edges[:-1] * edges[1:])
states = [("one neuron", ("hh", 1, 0.0), ("s4", 1, 0.0), 1.0), ("scattered", ("hh", 32, 0.0), ("s4", 32, 0.0), 0.35),
          ("locked", ("hh", 32, 50.0), ("s4", 32, 0.9), 0.75)]
for name, a, b, alpha in states:
    m = np.array(d[a]["bands"]) > -130
    ax[1].semilogx(fc[m], np.array(d[a]["bands"])[m], color=HH, alpha=alpha, lw=2, marker="o", ms=3)
    ax[1].semilogx(fc, d[b]["bands"], color=S4, alpha=alpha, lw=2, ls="--", marker="o", ms=3)
    ax[1].text(fc[-1] * 1.08, d[b]["bands"][-1] + {"one neuron": -6, "scattered": 6}.get(name, 0), name, color="#8a8aa0", fontsize=8, va="center")
ax[1].axvspan(2000, 16000, color="#ff6b5a", alpha=0.07)
ax[1].text(2200, -10, "where they part:\nStage 4's corners ring on,\nHodgkin-Huxley's smooth\nspike falls away", color="#ff6b5a", fontsize=9, va="top")
ax[1].set_ylim(-160, 5); ax[1].set_xlim(80, 30000)
ax[1].set_title("the spectrum, third-octave bands  (gold Hodgkin-Huxley, blue dashed Stage 4)")
ax[1].set_xlabel("Hz"); ax[1].set_ylabel("dB of the total")

hk = sorted(v for k, n, v in d if k == "hh" and n == 32); sk = sorted(v for k, n, v in d if k == "s4" and n == 32)
hR = [d[("hh", 32, v)]["R"] for v in hk]; sR = [d[("s4", 32, v)]["R"] for v in sk]
def half(xs, Rs):
    for i in range(1, len(xs)):
        if Rs[i - 1] < 0.5 <= Rs[i]: return xs[i - 1] + (xs[i] - xs[i - 1]) * (0.5 - Rs[i - 1]) / (Rs[i] - Rs[i - 1])
hx = [v for v in hk if v > 0]; hr = [d[("hh", 32, v)]["R"] for v in hx]
sx = [sketch.ratio(v) for v in sk if v > 0]; sr = [d[("s4", 32, v)]["R"] for v in sk if v > 0]
h0, s0 = half(hx, hr), half(sx, sr)
ax[2].semilogx(np.array(hx) / h0, hr, color=HH, lw=2.2, marker="o", label="Hodgkin-Huxley, kick in µA/cm²")
ax[2].semilogx(np.array(sx) / s0, sr, color=S4, lw=1.6, ls="--", marker="o", label="Stage 4, the plugin's coupling")
ax[2].axhline(0.5, color="#4a4a5e", lw=0.8); ax[2].set_ylim(0, 1.03)
ax[2].set_title("the lock: synchrony against coupling"); ax[2].set_xlabel("coupling ÷ where each crowd half-locks")
ax[2].set_ylabel("agreement R (0 scattered, 1 one voice)"); ax[2].legend(loc="lower right", fontsize=9)
fig.suptitle("Where Hodgkin-Huxley detail matters: 32 neurons, rate spread 10 %, coupled through the share on its upstroke", fontsize=12)
fig.tight_layout(); fig.savefig("findings.png", dpi=110)
json.dump(dict(hh_half_lock_K=h0, s4_half_lock_ratio=s0), open("halflock.json", "w"), indent=1)
print(h0, s0)
