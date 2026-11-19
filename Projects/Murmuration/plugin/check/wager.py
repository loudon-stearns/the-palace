"""wager.py — the wager, played: one score through the plugin's engine twice, once with the flock
playing and once with Hand on (the cloud dialed by hand, sketch.py § HAND). Same notes, same
strikes, same hawk, same Disorder moves; only what feeds the grains differs.

   0–12 s  silent: the flock settles into order (the cloud needs no settling). Trimmed to 1 s.
  12–36 s  one note, A2, struck six times, every 4 s at the same velocity: the same gesture, six times
  36–44 s  D3 held while the hawk hunts across the field
  44–49 s  Disorder rises through the knee, 0.25 -> 0.9
  49–55 s  and falls back, 0.9 -> 0.25, then the release

Writes wager-flock.wav and wager-hand.wav (stay on this Mac), wager.png and wager.json: for every
strike, how deep order dips, how long it takes to come back, and how many voices are alarmed, and
how much those answers vary across six identical strikes.
  ~/.venvs/palace-vital/bin/python3 wager.py /tmp/murm-render
"""
import json, subprocess, sys, wave
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
EXE = sys.argv[1] if len(sys.argv) > 1 else "/tmp/murm-render"
SR, SECS, TRIM = 44100, 58.0, 11.0
IDS = ["disorder", "cohere", "align", "separate", "birds", "hawk_x", "hawk_y", "hunt", "strike", "startle",
       "grains", "pad", "spread", "doppler", "shimmer", "glide", "attack", "release", "level", "hand"]
DEF = dict(disorder=0.25, cohere=1.0, align=1.0, separate=1.5, birds=3, hawk_x=0.5, hawk_y=0.5, hunt=0.0, strike=0.8,
           startle=1, grains=1.0, pad=0.25, spread=12.0, doppler=0.5, shimmer=0.55, glide=0.05, attack=0.05, release=2.0, level=-3.0, hand=0)
STRIKES = [12.0, 16.0, 20.0, 24.0, 28.0, 32.0]

n = int(SR * SECS); t = np.arange(n) / SR
smooth = lambda x: x * x * (3 - 2 * x)
def score(hand):
    v = {k: np.full(n, float(x)) for k, x in DEF.items()}
    v["hand"][:] = hand
    v["disorder"] = 0.25 + 0.65 * smooth(np.clip((t - 44) / 5, 0, 1)) - 0.65 * smooth(np.clip((t - 49) / 6, 0, 1))
    v["hunt"] = smooth(np.clip((t - 36.5) / 0.6, 0, 1)) * (1 - smooth(np.clip((t - 43) / 0.8, 0, 1)))
    v["hawk_x"] = np.clip((t - 36.5) / 7.0, 0, 1) * 0.8 + 0.1; v["hawk_y"] = 0.5 + 0.2 * np.sin(2 * np.pi * (t - 36.5) / 7.0)
    return v
notes = [(s, 3.4, 45, 110) for s in STRIKES] + [(36.0, 19.0, 50, 90)]
ev = []
for st, ln, nn, vel in notes:
    ev.append((int(round(st * SR)), 1.0, nn, vel)); ev.append((int(round((st + ln) * SR)), 0.0, nn, 0))
ev.sort(key=lambda e: (e[0], e[1]))
np.array(ev, "<f8").tofile("/tmp/wg-n.f64")

takes = {}
for name, hand in (("flock", 0), ("hand", 1)):
    v = score(hand)
    np.stack([v[k] for k in IDS]).astype("<f8").tofile("/tmp/wg-p.f64")
    subprocess.run([EXE, str(n), str(SR), "/tmp/wg-p.f64", "/tmp/wg-n.f64", "/tmp/wg-o.f32", "/tmp/wg-f.f32"], check=True)
    out = np.fromfile("/tmp/wg-o.f32", "<f4").reshape(-1, 2).astype(float)
    fr = np.fromfile("/tmp/wg-f.f32", "<f4").reshape(-1, 176)
    takes[name] = dict(out=out, fr=fr, dis=v["disorder"], hunt=v["hunt"])

# level-match the two takes (same RMS over the played part), then one shared peak scale
cut = int(TRIM * SR)
rms = {k: float(np.sqrt((d["out"][cut:] ** 2).mean())) for k, d in takes.items()}
for k, d in takes.items(): d["out"] *= rms["flock"] / rms[k]
peak = max(float(np.abs(d["out"][cut:]).max()) for d in takes.values())
for k, d in takes.items():
    o = d["out"][cut:] / peak * 0.89
    with wave.open(str(HERE / f"wager-{k}.wav"), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(o, -1, 1) * 32767).astype("<i2").tobytes())

def answers(fr):
    ft = np.arange(len(fr)) / 60.0; phi = fr[:, 0]
    alarm = np.array([(np.floor(fr[:, 72 + i] / 256) % 256) / 255 for i in range(64)]).T
    rows = []
    for s in STRIKES:
        pre = float(phi[(ft >= s - 0.3) & (ft < s)].mean())
        win = (ft >= s) & (ft < s + 3.9)
        low_i = int(np.argmin(np.where(win, phi, 9)))
        low = float(phi[low_i])
        back = ft[(ft > ft[low_i]) & (ft < s + 3.9) & (phi >= low + 0.9 * (pre - low))]
        rec = float(back[0] - s) if len(back) else float("nan")
        rows.append(dict(at=s, before=round(pre, 3), lowest=round(low, 3), dip=round(pre - low, 3),
                         back_in_s=round(rec, 2), alarmed=int((alarm[win] > 0.2).sum(1).max())))
    def sec(a, b): return round(float(phi[(ft >= a) & (ft < b)].mean()), 3)
    knee_up = ft[(ft >= 44) & (ft < 49) & (phi < 0.5)]
    knee_dn = ft[(ft >= 49) & (ft < 55) & (phi > 0.5)]
    hawk = alarm[(ft >= 36.5) & (ft < 44)]
    return dict(strikes=rows,
                spread_of_answers=dict(dip_sd=round(float(np.std([r["dip"] for r in rows])), 3),
                                       back_sd_s=round(float(np.nanstd([r["back_in_s"] for r in rows])), 2),
                                       alarmed_range=[min(r["alarmed"] for r in rows), max(r["alarmed"] for r in rows)]),
                hawk=dict(mean_phi=sec(36.5, 44), max_alarmed=int((hawk > 0.2).sum(1).max())),
                knee=dict(melts_below_half_at_s=round(float(knee_up[0]), 2) if len(knee_up) else None,
                          orders_above_half_at_s=round(float(knee_dn[0]), 2) if len(knee_dn) else None),
                phi_after_return=sec(55, 58))
res = {k: answers(d["fr"]) for k, d in takes.items()}
res["level_match_gain_hand"] = round(rms["flock"] / rms["hand"], 3)
json.dump(res, open(HERE / "wager.json", "w"), indent=1)
print(json.dumps(res, indent=1))

import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig, ax = plt.subplots(4, 1, figsize=(12, 9), sharex=True, gridspec_kw=dict(height_ratios=[1.3, 0.8, 1.4, 1.4]))
fig.patch.set_facecolor("#0b0d12")
for a in ax: a.set_facecolor("#0b0d12"); a.tick_params(colors="#c8ffe1"); [s.set_color("#2a3a30") for s in a.spines.values()]
col = dict(flock="#7cffb2", hand="#e8a0ff")
for k, d in takes.items():
    ft = np.arange(len(d["fr"])) / 60.0
    ax[0].plot(ft - TRIM, d["fr"][:, 0], color=col[k], lw=1.1, label=f"order φ · {k}")
    al = np.array([(np.floor(d["fr"][:, 72 + i] / 256) % 256) / 255 for i in range(64)]).T
    ax[1].plot(ft - TRIM, (al > 0.2).sum(1), color=col[k], lw=0.9)
dis = takes["flock"]["dis"]
ax[0].plot(t[::441] - TRIM, dis[::441], color="#ffb347", lw=0.8, ls="--", label="Disorder")
ax[0].plot(t[::441] - TRIM, takes["flock"]["hunt"][::441], color="#e86284", lw=0.8, ls=":", label="Hunt")
ax[0].legend(loc="lower left", facecolor="#0b0d12", labelcolor="#c8ffe1", fontsize=8, ncol=4); ax[0].set_ylim(0, 1.02)
ax[1].set_ylabel("voices alarmed", color="#c8ffe1")
for s in STRIKES:
    for a in ax[:2]: a.axvline(s - TRIM, color="#ffb347", lw=0.6, alpha=0.5)
for a, k in ((ax[2], "flock"), (ax[3], "hand")):
    a.specgram(takes[k]["out"][:, 0][int(TRIM * SR):] + takes[k]["out"][:, 1][int(TRIM * SR):], NFFT=2048, Fs=SR, noverlap=1536, cmap="magma", vmin=-110)
    a.set_ylim(50, 4000); a.set_yscale("log"); a.set_ylabel(f"{k} · Hz", color=col[k])
ax[0].set_xlim(0, SECS - TRIM)
ax[3].set_xlabel("s  ·  six identical strikes, the hawk, Disorder up through the knee and back", color="#c8ffe1")
fig.suptitle("Murmuration · the wager, played — the flock against the cloud dialed by hand, same hands", color="#c8ffe1")
fig.tight_layout(); fig.savefig(HERE / "wager.png", dpi=110, facecolor=fig.get_facecolor())
