"""make-edge.py — the output stage, to hear and to see.
   /usr/local/bin/python3 build/edge/make-edge.py   (the Shop's Matplotlib 3.10.9 lives there)        (after check-edge.mjs has built edge-cli and ltc-cli and written out/edge.json)
out/edge — square left, 25 µs right.wav             48 kHz, 30 fps, six seconds from 01:00:00:00: the encoder's square in the left ear, the stage's edge in the right
out/edge — square left, 25 µs right (96 kHz).wav    the same at 96 kHz, where the 25 µs edge is really carried
out/the edge.png                                     one flip at 48 and 96 kHz as a converter plays it, and the rise every sample rate can carry
Made through the Shop's Matplotlib (palace.mplstyle, the Graphite skin)."""
import json, struct, subprocess, sys
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
plt.style.use(str(ROOT / "Shop/Matplotlib/palace.mplstyle"))
ECLI, LCLI = HERE / "edge-cli", HERE.parent / "ltc-cli"
OUT = HERE / "out"; OUT.mkdir(exist_ok=True)

def shaped(rate, sr, start, n, rise):
    r = subprocess.run([str(ECLI), rate, str(sr), str(start), str(n), str(rise)], capture_output=True, check=True)
    lines = r.stderr.decode().strip().split("\n")
    delay = int(lines[0].split()[1]); sigma = float(lines[0].split()[3])
    steps = [tuple(map(float, l.split())) for l in lines[1:]]
    return np.frombuffer(r.stdout, dtype=np.float32), delay, sigma, steps

def square(rate, sr, start, n):
    r = subprocess.run([str(LCLI), "encode", rate, str(sr), str(start), "0", str(n), "1"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype=np.float32)

def wav(path, l, r, sr):
    n = len(l); q = lambda v: (np.clip(v, -1, 1) * 32767).round().astype("<i2")
    data = np.empty(n * 2, dtype="<i2"); data[0::2] = q(l); data[1::2] = q(r)
    with open(path, "wb") as f:
        f.write(b"RIFF" + struct.pack("<I", 36 + n * 4) + b"WAVEfmt " + struct.pack("<IHHIIHH", 16, 1, 2, sr, sr * 4, 4, 16) + b"data" + struct.pack("<I", n * 4))
        f.write(data.tobytes())

for sr, name in [(48000, "edge — square left, 25 µs right.wav"), (96000, "edge — square left, 25 µs right (96 kHz).wav")]:
    n = sr * 6
    y, delay, _, _ = shaped("30", sr, 108000, n, 25)
    sq = square("30", sr, 108000, n)
    # line the two up: the stage is `delay` samples behind
    wav(OUT / name, np.concatenate([sq[: n - delay]]), y[delay:], sr)
    print("wrote", name)

# the converter: windowed sinc at 64x
def interp(y, t, W=48):
    k = np.arange(int(np.floor(t)) - W + 1, int(np.floor(t)) + W + 1)
    k = k[(k >= 0) & (k < len(y))]
    x = t - k
    s = np.sinc(x) * (0.42 + 0.5 * np.cos(np.pi * x / W) + 0.08 * np.cos(2 * np.pi * x / W))
    return float(np.dot(y[k], s))

rec = json.loads((OUT / "edge.json").read_text())
fig, axes = plt.subplots(1, 3, figsize=(13.5, 4.2), gridspec_kw=dict(width_ratios=[1, 1, 1.15]))
c = plt.rcParams["axes.prop_cycle"].by_key()["color"]
for ax, sr in zip(axes[:2], (48000, 96000)):
    n = sr // 10
    y, delay, sigma, steps = shaped("30", sr, 108000, n, 25)
    sq = square("30", sr, 108000, n)
    flips = [t for t, dv in steps if abs(dv) == 2]
    # a flip inside a run of 0s (a whole bit either side), well into the tape
    bit = sr / 2400
    t0 = next(flips[i] for i in range(1, len(flips) - 1) if flips[i] > sr / 30 and flips[i] - flips[i - 1] > bit * 0.99 and flips[i + 1] - flips[i] > bit * 0.99)
    span = 2.5 * (sr / 48000)  # samples either side
    tt = np.linspace(t0 - span, t0 + span, 400)
    us = (tt - t0) / sr * 1e6
    sgn = np.sign(sq[int(np.ceil(t0 + 0.5))] - sq[int(np.floor(t0 - 0.5))])
    ax.plot(us, [sgn * interp(sq, t) for t in tt], color=c[2], lw=1.2, label="the square, as a converter plays it")
    ax.plot(us, [sgn * interp(y, t + delay) for t in tt], color=c[0], lw=1.6, label="the stage's edge, as a converter plays it")
    ideal = sgn * (2 * 0.5 * (1 + np.vectorize(lambda x: float(np.math.erf(x)) if hasattr(np, "math") else 0)((tt - t0) / (sigma * np.sqrt(2)))) - 1) if False else None
    from math import erf
    ax.plot(us, [sgn * (erf((t - t0) / (sigma * np.sqrt(2)))) for t in tt], color=c[1], lw=1, ls=":", label="the 25 µs edge the standard asks for")
    ks = np.arange(int(np.floor(t0 - span)), int(np.ceil(t0 + span)) + 1)
    ax.plot((ks - t0) / sr * 1e6, sgn * sq[ks], "o", color=c[2], ms=3.5, mfc="none")
    ax.plot((ks - t0) / sr * 1e6, sgn * y[ks + delay], "o", color=c[0], ms=3.5)
    r = rec["rates"][str(sr)]
    ax.set_title(f"{sr // 1000} kHz · one flip · a sample is {1e6 / sr:.1f} µs")
    ax.text(0.03, 0.96, f"square rises in {r['square']['riseMicros']:.0f} µs, rings {r['square']['peakErr'] * 100:.0f} %\nstage rises in {r['asked25']['riseMicros']:.1f} µs, {r['asked25']['peakErr'] * 100:.1f} % off the ideal", transform=ax.transAxes, fontsize=8, color="#8a8aa0", va="top")
    ax.set_xlabel("µs from the bit boundary"); ax.set_ylim(-1.35, 1.35); ax.set_xlim(us[0], us[-1])
    ax.axvline(0, color="#4a4a5e", lw=0.6)
axes[0].legend(loc="lower right", fontsize=7.5, bbox_to_anchor=(1, 0.13))
ax = axes[2]
srs = sorted(int(k) for k in rec["rates"])
ax.axhspan(20, 30, color=c[1], alpha=0.12, lw=0)
ax.text(srs[0] * 0.97, 31, "the standard: 25 µs ± 5", fontsize=8, color=c[1])
ax.plot(srs, [rec["rates"][str(s)]["clean"]["askedMicros"] for s in srs], "-", color=c[3], lw=1.2, label="the softest edge the rate carries cleanly (−40 dB at Nyquist)")
ax.plot(srs, [rec["rates"][str(s)]["asked25"]["riseMicros"] for s in srs], "o-", color=c[0], label="asked for 25 µs: what the converter plays")
ax.plot(srs, [rec["rates"][str(s)]["square"]["riseMicros"] for s in srs], "s--", color=c[2], ms=4, label="the encoder's square: under a sample, and it rings")
ax.set_xscale("log"); ax.set_xticks([48000, 96000, 192000]); ax.set_xticklabels(["44.1 · 48k", "88.2 · 96k", "192k"]); ax.minorticks_off()
ax.set_ylim(0, 75); ax.set_ylabel("10–90 % rise, µs"); ax.set_xlabel("sample rate"); ax.set_title("the rise each sample rate can carry")
ax.legend(loc="upper right", fontsize=7.5, bbox_to_anchor=(1, 0.98))
fig.suptitle("The output stage: every edge at its exact moment, softened to the standard — 48 kHz is a sample short of it, 96 kHz carries it", fontsize=10.5, y=1.0)
fig.tight_layout()
fig.savefig(OUT / "the edge.png", dpi=160)
print("wrote the edge.png")
