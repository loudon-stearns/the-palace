#!/usr/bin/env python3
"""
controller — the glide as a closed loop, rendered beside the passive spring.

The Plan's next move: model the glide as a PID with perceptual delay and test whether
delay alone gives a singer's overshoot. Nine glides up a fifth (C3 -> G3), all on the
same muscle (the page's critical spring, wm = 40 rad/s, so the spring alone lands in
about Seashore's 0.15 s). See loop.py for the law.

Run: ../../../.venvs/kokoro/bin/python3 render.py   (numpy, scipy, matplotlib)
Writes audio/*.wav, controller.png, delay-sweep.png, studies.json.
"""
import json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.io import wavfile
from loop import run, measure, CR, WM

HERE = Path(__file__).parent
(HERE / "audio").mkdir(exist_ok=True)
SR, PRE, DUR, C0, F_TARGET = 44100, 0.30, 2.6, -700.0, 196.00

S = [
 dict(id="spring", name="The spring alone", setup="no ear · aims true",
      kw=dict(plan=0.0),
      hear="The reference: the muscle glides to the note and stops. About 0.12 s to arrive.",
      reads="A practised slide the body already knows."),
 dict(id="ear-instant", name="Found by ear, heard instantly", setup="bare ear · delay 0 · Kp 0.4, Ki 8",
      kw=dict(kp=.4, ki=8, tau=0.0),
      hear="No plan at all: the ear hears it is low and pushes until it isn't. With no delay, that lands clean.",
      reads="An impossible singer whose ear has no lag."),
 dict(id="ear-100", name="Found by ear, heard 100 ms late", setup="bare ear · delay 100 ms · same gains",
      kw=dict(kp=.4, ki=8, tau=0.10),
      hear="The same ear, a tenth of a second late. It keeps pushing on stale news and flies far past the note before it comes back.",
      reads="Delay alone does make overshoot, but four notes' worth, not a singer's."),
 dict(id="ear-150", name="Found by ear, heard 150 ms late", setup="bare ear · delay 150 ms · same gains",
      kw=dict(kp=.4, ki=8, tau=0.15),
      hear="Half again as late, and the loop barely holds: a wide wobble that takes seconds to die.",
      reads="Why a fast glide can't be heard into place."),
 dict(id="ear-careful", name="Found by ear, carefully", setup="bare ear · delay 120 ms · Kp 0.1, Ki 2",
      kw=dict(kp=.1, ki=2, tau=0.12),
      hear="Turn the ear down until the late news can't fool it: clean again, but it takes over a second. Seashore's singers glide in 0.15.",
      reads="The cost of steering by ear alone: slow."),
 dict(id="aim-flat", name="Aims flat, ear lifts it", setup="plan 120 c flat · knowing ear · delay 120 ms · Kp 0.2, Ki 4",
      kw=dict(plan=-120., kp=.2, ki=4, tau=0.12, expect=True),
      hear="The glide runs like the spring but stops short. A beat later the ear catches it and lifts it into the note: a scoop.",
      reads="Seashore's gliding attack, which rises into the note 97 times in 100."),
 dict(id="aim-flat-eager", name="Aims flat, eager ear overreaches", setup="plan 120 c flat · knowing ear · delay 120 ms · Kp 0.3, Ki 6",
      kw=dict(plan=-120., kp=.3, ki=6, tau=0.12, expect=True),
      hear="The same short aim with a keener ear: the late correction lifts it past the note, a little sharp, before it settles.",
      reads="Overshoot made by the delay, after the glide: the singer's correction overreaching."),
 dict(id="aim-sharp", name="Aims sharp, ear brings it down", setup="plan 120 c sharp · knowing ear · delay 120 ms · Kp 0.2, Ki 4",
      kw=dict(plan=120., kp=.2, ki=4, tau=0.12, expect=True),
      hear="It glides straight past the note and sits there sharp until the ear hears it, then sinks onto the note.",
      reads="The page's overshoot, landing from above. Here it is in the aim, and the delay only decides how long it lasts."),
 dict(id="hunting", name="Too eager: the ear hunts", setup="plan 120 c flat · knowing ear · delay 120 ms · Kp 0.5, Ki 10",
      kw=dict(plan=-120., kp=.5, ki=10, tau=0.12, expect=True),
      hear="Too much trust in late news: the pitch swings around the note about twice a second, slowly settling.",
      reads="A delayed ear wobbles near 2 Hz, too slow to be a vibrato (5 to 7 Hz)."),
]

def to_audio(p):
    tc = np.arange(len(p)) / CR
    ta = np.arange(int((DUR - PRE) * SR)) / SR
    c = np.interp(ta, tc, p)
    return np.concatenate([np.full(int(PRE * SR), C0), c])

def synth(cents):
    f = F_TARGET * 2 ** (cents / 1200)
    ph = 2 * np.pi * np.cumsum(f) / SR
    y = sum((0.6 ** (k - 1)) * np.sin(k * ph) / k for k in range(1, 7))
    t = np.arange(len(y)) / SR
    y = y * np.minimum(1, t / 0.02) * np.minimum(1, (DUR - t) / 0.25)
    return (0.5 * y / np.max(np.abs(y)) * 32767).astype(np.int16)

def hunt_hz(p):
    q = p[int(.6 * CR):]; zc = np.nonzero(np.diff(np.sign(q)))[0]
    return (len(zc) - 1) / 2 / ((zc[-1] - zc[0]) / CR) if len(zc) > 3 else None

def main():
    out = []
    fig, axes = plt.subplots(len(S), 1, figsize=(9, 1.75 * len(S)), sharex=True)
    for s, ax in zip(S, axes):
        p = run(c0=C0, dur=DUR - PRE, **s["kw"])
        m = measure(p, C0)
        c = to_audio(p)
        wavfile.write(HERE / "audio" / f"{s['id']}.wav", SR, synth(c))
        t = np.arange(len(c)) / SR
        ax.plot(t, c, color="#2b6cb0", lw=1.6); ax.axhline(0, color="#888", lw=.6, ls="--")
        tau = s["kw"].get("tau")
        if tau: ax.axvspan(PRE, PRE + tau, color="#c05621", alpha=.12)
        ax.set_ylim(-760, 620); ax.set_ylabel("cents")
        ax.set_title(f"{s['name']} — {s['setup']}", fontsize=9.5, loc="left")
        t200 = np.arange(int(DUR * 200)) / 200   # exactly 200 Hz: the page plays and steers on this grid
        h = hunt_hz(p) if s["id"] == "hunting" else None
        out.append({k: s[k] for k in ("id", "name", "setup", "hear", "reads")} | {
            "overshoot_cents": round(m["overshoot"], 1),
            "arrive_s": None if not np.isfinite(m["arrive"]) else round(m["arrive"], 3),
            "hunt_hz": None if h is None else round(h, 2),
            "tau_s": tau or 0.0,
            "cents_200hz": [round(float(x), 2) for x in np.interp(t200, t, c)]})
        print(f"{s['id']:15s} overshoot {m['overshoot']:7.1f} c  arrive {m['arrive']:.3f} s  {'hunt %.2f Hz' % h if h else ''}")
    axes[-1].set_xlabel("seconds (shaded: the ear's delay, when it hears nothing new yet)")
    fig.suptitle("The glide as a loop — C3 → G3, one muscle (ωₘ = 40 rad/s), blue: pitch in cents from G3", fontsize=11)
    fig.tight_layout(); fig.savefig(HERE / "controller.png", dpi=110); plt.close(fig)

    # the sweep: the fast bare ear, the careful bare ear, and the knowing ear, against delay
    taus = np.arange(0, 0.201, 0.01)
    rows = []
    for tau in taus:
        a = measure(run(kp=.4, ki=8, tau=tau, dur=5), C0)
        b = measure(run(kp=.1, ki=2, tau=tau, dur=5), C0)
        k = measure(run(plan=-120., kp=.2, ki=4, tau=tau, dur=5, expect=True), C0)
        rows.append([round(tau * 1000), a["overshoot"], a["arrive"], b["overshoot"], b["arrive"], k["overshoot"], k["arrive"]])
    R = np.array(rows, dtype=float)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 3.6))
    a1.plot(R[:, 0], R[:, 1], label="bare ear, fast (Kp .4, Ki 8)", color="#c53030")
    a1.plot(R[:, 0], R[:, 3], label="bare ear, careful (Kp .1, Ki 2)", color="#2b6cb0")
    a1.plot(R[:, 0], R[:, 5], label="aims 120 c flat, knowing ear", color="#276749")
    a1.axhline(35, color="#888", lw=.6, ls=":"); a1.set_ylim(0, 1000)
    a1.set_xlabel("ear delay (ms)"); a1.set_ylabel("overshoot (cents)"); a1.legend(fontsize=8)
    for col, colr in [(2, "#c53030"), (4, "#2b6cb0"), (6, "#276749")]:
        y = np.where(np.isfinite(R[:, col]), R[:, col], np.nan); a2.plot(R[:, 0], y, color=colr)
    a2.axhline(0.15, color="#888", lw=.6, ls=":"); a2.text(2, 0.17, "Seashore's mean portamento, 0.15 s", fontsize=8, color="#555")
    a2.set_ylim(0, 3); a2.set_xlabel("ear delay (ms)"); a2.set_ylabel("time to land within 5% (s)")
    fig.suptitle("What the ear's delay costs — a fifth up, same muscle", fontsize=11)
    fig.tight_layout(); fig.savefig(HERE / "delay-sweep.png", dpi=110); plt.close(fig)

    sweep = [{"tau_ms": int(r[0]), "fast_over": round(r[1], 1), "fast_arrive": None if not np.isfinite(r[2]) else round(r[2], 3),
              "careful_over": round(r[3], 1), "careful_arrive": round(r[4], 3),
              "knowing_over": round(r[5], 1), "knowing_arrive": round(r[6], 3)} for r in R]
    for r in sweep[::2]: print(r)
    meta = {"sr_curve": 200, "pre_s": PRE, "dur_s": DUR, "c0_cents": C0, "f_target_hz": F_TARGET,
            "wm_rad_s": WM, "studies": out, "sweep": sweep}
    (HERE / "studies.json").write_text(json.dumps(meta))

if __name__ == "__main__":
    main()
