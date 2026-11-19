"""performance.py — "First flight", 48 s played on the plugin's own engine (src/Algorithm.h,
built as check/render.cpp). A written score, not a performance by hand:

   0– 9 s  a low D held over a melted flock: Disorder high, the grains a cloud of clicks
   9–19 s  Disorder eases down through the knee by 14 s; the flock orders and the cloud draws into a tone
  19–31 s  a phrase, each note a strike on the flock's centre; the pad fades in underneath
  31–39 s  the hawk hunts across the field and the flock parts around it
  39–48 s  Disorder rises again and the tone melts back into a cloud, then the release

Writes first-flight.wav (stays on this Mac), first-flight.png and first-flight.json.
  ~/.venvs/palace-vital/bin/python3 performance.py            (needs: clang++ -std=c++20 -O2 -I ../src -I <machinery/src> render.cpp -o /tmp/murm-render)
"""
import json, subprocess, sys, wave
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
EXE = sys.argv[1] if len(sys.argv) > 1 else "/tmp/murm-render"
SR, SECS = 44100, 48.0
IDS = ["disorder", "cohere", "align", "separate", "birds", "hawk_x", "hawk_y", "hunt", "strike", "startle",
       "grains", "pad", "spread", "doppler", "shimmer", "glide", "attack", "release", "level", "hand"]
DEF = dict(disorder=0.4, cohere=1.0, align=1.0, separate=1.5, birds=3, hawk_x=0.5, hawk_y=0.5, hunt=0.0, strike=0.6,
           startle=1, grains=1.0, pad=0.0, spread=12.0, doppler=0.5, shimmer=0.55, glide=0.08, attack=0.6, release=3.0, level=-3.0, hand=0)

n = int(SR * SECS); t = np.arange(n) / SR
v = {k: np.full(n, float(x)) for k, x in DEF.items()}
ramp = lambda a, b, t0, t1: np.clip((t - t0) / (t1 - t0), 0, 1) * (b - a) + a
smooth = lambda x: x * x * (3 - 2 * x)
dis = np.full(n, 0.95)
dis = np.where(t >= 9, 0.95 - 0.8 * smooth(np.clip((t - 9) / 5, 0, 1)), dis)
dis = np.where(t >= 39, 0.15 + 0.8 * smooth(np.clip((t - 39) / 7, 0, 1)), dis)
v["disorder"] = dis
v["pad"] = 0.55 * smooth(np.clip((t - 21) / 6, 0, 1)) * (1 - smooth(np.clip((t - 40) / 6, 0, 1)) * 0.5)
v["hunt"] = smooth(np.clip((t - 31) / 0.6, 0, 1)) * (1 - smooth(np.clip((t - 38) / 0.8, 0, 1)))
v["hawk_x"] = ramp(0.1, 0.9, 31, 38.5); v["hawk_y"] = 0.5 + 0.2 * np.sin(2 * np.pi * (t - 31) / 7.5)
v["strike"] = np.full(n, 0.5)
notes = [(0.0, 19.0, 38, 70)]                     # D2 held through the melt and the ordering
phrase = [(19.0, 50, 110), (21.0, 53, 90), (23.0, 57, 120), (25.0, 55, 100), (27.0, 62, 127), (29.0, 50, 100)]
for st, nn, vel in phrase: notes.append((st, 1.9, nn, vel))
notes.append((31.0, 16.0, 45, 90))                 # A2 under the hawk and the final melt
ev = []
for st, ln, nn, vel in notes:
    ev.append((int(round(st * SR)), 1.0, nn, vel)); ev.append((int(round((st + ln) * SR)), 0.0, nn, 0))
ev.sort(key=lambda e: (e[0], e[1]))

np.stack([v[k] for k in IDS]).astype("<f8").tofile("/tmp/ff-p.f64")
np.array(ev, "<f8").tofile("/tmp/ff-n.f64")
subprocess.run([EXE, str(n), str(SR), "/tmp/ff-p.f64", "/tmp/ff-n.f64", "/tmp/ff-o.f32", "/tmp/ff-f.f32"], check=True)
out = np.fromfile("/tmp/ff-o.f32", "<f4").reshape(-1, 2)
fr = np.fromfile("/tmp/ff-f.f32", "<f4").reshape(-1, 176)
peak = float(np.abs(out).max()); out = out / peak * 0.89
with wave.open(str(HERE / "first-flight.wav"), "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(out, -1, 1) * 32767).astype("<i2").tobytes())

ft = np.arange(len(fr)) / 60.0; phi = fr[:, 0]
sec = {name: float(phi[(ft >= a) & (ft < b)].mean()) for name, a, b in
       [("melted 4–9 s", 4, 9), ("ordered 16–19 s", 16, 19), ("phrase 19–31 s", 19, 31), ("hawk 32–38 s", 32, 38), ("melted again 44–48 s", 44, 48)]}
alarm = np.array([(np.floor(fr[:, 72 + i] / 256) % 256) / 255 for i in range(64)]).T
json.dump(dict(secs=SECS, normalised_from_peak=peak, mean_phi=sec, max_alarmed=int((alarm > 0.2).sum(1).max())),
          open(HERE / "first-flight.json", "w"), indent=1)
print(json.dumps(sec, indent=1), peak)

import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig, ax = plt.subplots(3, 1, figsize=(12, 7), sharex=True, gridspec_kw=dict(height_ratios=[1, 1, 2]))
fig.patch.set_facecolor("#0b0d12")
for a in ax: a.set_facecolor("#0b0d12"); a.tick_params(colors="#c8ffe1"); [s.set_color("#2a3a30") for s in a.spines.values()]
ax[0].plot(t[::441], dis[::441], color="#ffb347", label="Disorder"); ax[0].plot(ft, phi, color="#7cffb2", label="order φ")
ax[0].plot(t[::441], v["hunt"][::441], color="#e86284", label="Hunt"); ax[0].legend(loc="upper right", facecolor="#0b0d12", labelcolor="#c8ffe1", fontsize=8)
ax[1].plot(ft, (alarm > 0.2).sum(1), color="#ffffff", lw=0.8); ax[1].set_ylabel("birds alarmed", color="#c8ffe1")
for st, nn, vel in phrase: ax[1].axvline(st, color="#ffb347", lw=0.6, alpha=0.6)
mono = out.mean(1); ax[2].specgram(mono, NFFT=2048, Fs=SR, noverlap=1536, cmap="magma", vmin=-110)
ax[2].set_ylim(40, 4000); ax[2].set_yscale("log"); ax[2].set_ylabel("Hz", color="#c8ffe1"); ax[2].set_xlabel("s", color="#c8ffe1")
fig.suptitle("Murmuration · First flight — melt, order, strikes, the hawk, melt", color="#c8ffe1")
fig.tight_layout(); fig.savefig(HERE / "first-flight.png", dpi=110, facecolor=fig.get_facecolor())
