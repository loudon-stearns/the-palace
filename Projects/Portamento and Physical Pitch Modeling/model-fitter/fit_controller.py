#!/usr/bin/env python3
"""
fit_controller — the model fitter extended from the passive spring to the player.

The Plan's move after the controller: read real glides. Before a real glide can be read
with the controller, the fitter has to show it can read the controller's own glides. This
tool tracks the pitch of one glide, then fits two models to it:

  the spring      f'' + 2 zeta wn f' + wn^2 (f - f_target) = 0     (fit_portamento.py)
  the player      a muscle (a spring, wm) following a plan aimed `aim` cents off the note,
                  plus an ear that hears tau late and corrects with Kp, Ki (../controller/loop.py),
                  either a bare ear (compares with the note) or a knowing ear (compares with
                  what it meant to hear)

and reports which explains the glide, what the spring would call it, and what the player
fit recovers against the truth.

Run:  ../../../.venvs/kokoro/bin/python3 fit_controller.py --validate --plot controller_fit.png
      ../../../.venvs/kokoro/bin/python3 fit_controller.py some-glide.wav
"""
import argparse, json, sys, time
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "controller"))
from fit_portamento import read_wav_mono, track_pitch, fit_trajectory, classify  # noqa: E402
from render import S as STUDIES, PRE, C0, F_TARGET  # noqa: E402

CR = 1000.0   # fitting rate; loop.py renders at 2 kHz, 1 kHz is within a cent here


def player(t, c0, aim, kp, ki, tau, wm, expect, zm=1.0):
    """The closed loop of ../controller/loop.py in plain floats, sampled at times t (s, onset at 0).
    Fractional delay by linear interpolation so tau is a smooth parameter for the fit."""
    dur = float(t[-1]) + 0.01
    n = int(dur * CR) + 2; dt = 1.0 / CR
    # what the knowing ear meant to hear: the spring's glide to the true note
    pm = [c0] * n
    if expect:
        p, v = c0, 0.0
        for i in range(n - 1):
            v += (-2 * zm * wm * v - wm * wm * p) * dt; p += v * dt; pm[i + 1] = p
    d = tau * CR; di = int(d); fr = d - di
    plan = c0 if aim is None else aim
    P = [c0] * n; p, v, integ = c0, 0.0, 0.0
    for i in range(n - 1):
        j = i - di
        if j - 1 >= 0:
            h = P[j] * (1 - fr) + P[j - 1] * fr
            m = pm[j] * (1 - fr) + pm[j - 1] * fr
        else:
            h = m = c0
        e = (m - h) if expect else -h
        integ += e * dt
        u = plan + kp * e + ki * integ
        v += (-2 * zm * wm * v - wm * wm * (p - u)) * dt; p += v * dt; P[i + 1] = p
    return np.interp(t, np.arange(n) / CR, P)


def to_cents(f, f_target):
    return 1200 * np.log2(f / f_target)


def fit_player(t, c, c0):
    """Fit onset, aim, Kp, Ki, tau, wm for each ear; return the better ear's fit."""
    fits = []
    for expect in (True, False):
        # the bare ear's own glides start with no plan (aim = stay put); let it aim anywhere
        starts = [(a, tau) for a in ((-150., 0., 150.) if expect else (c0, c0 / 2, -100.))
                  for tau in (0.04, 0.10, 0.16)]
        best = None
        for a0, tau0 in starts:
            x0 = [0.0, a0, 0.2, 4.0, tau0, 40.0]
            lo = [-0.06, -1.2 * abs(c0), 0.0, 0.0, 0.0, 10.0]
            hi = [0.06, 1.2 * abs(c0), 1.5, 30.0, 0.3, 120.0]
            def resid(x):
                tt = t - x[0]
                pre = tt < 0
                y = player(np.maximum(tt, 0), c0, x[1], x[2], x[3], x[4], x[5], expect)
                y[pre] = c0
                return y - c
            try:
                sol = least_squares(resid, x0, bounds=(lo, hi), diff_step=1e-3, max_nfev=300)
            except Exception:
                continue
            r = float(np.sqrt(np.mean(sol.fun ** 2)))
            if best is None or r < best[0]:
                best = (r, sol.x)
        r, x = best
        fits.append(dict(ear="knowing" if expect else "bare", rms_cents=r, onset_s=float(x[0]),
                         aim=float(x[1]), kp=float(x[2]), ki=float(x[3]), tau=float(x[4]),
                         wm=float(x[5])))
    fits.sort(key=lambda f: f["rms_cents"])
    return fits[0], fits[1]


def read_glide(path, pre=None):
    sig, sr = read_wav_mono(path)
    t, f = track_pitch(sig, sr)
    keep = (t > 0.05) & (t < t[-1] - 0.3)       # drop the fade-in and fade-out frames
    t, f = t[keep], f[keep]
    f_target = float(np.median(f[-60:]))       # the last 0.3 s
    c = to_cents(f, f_target)
    c0 = float(np.median(c[: 30]))
    if pre is None:                              # a recording: onset where it leaves the start
        left = np.nonzero(np.abs(c - c0) > 0.02 * abs(c0))[0]
        pre = float(t[left[0]]) - 0.01 if len(left) else float(t[0])
    return t - pre, c, c0, f_target, (t, f)


def fit_file(path, pre=None):
    t, c, c0, f_target, (th, fh) = read_glide(path, pre)
    spring = fit_trajectory(th, fh)
    spring_c = to_cents(np.asarray(fh), f_target)
    # the spring's residual in cents, for a fair comparison with the player
    from fit_portamento import step_response, find_onset
    on = find_onset(th, fh, float(np.median(fh[:20])), float(np.median(fh[-20:])))
    tt = th[on:] - th[on]
    ys = step_response(tt, spring["f0"], spring["f_target"], max(spring["zeta"], 1e-3), spring["wn"])
    spring_rms = float(np.sqrt(np.mean((to_cents(ys, f_target) - spring_c[on:]) ** 2)))
    best, other = fit_player(t, c, c0)
    return dict(c0=c0, f_target=f_target, spring=dict(zeta=spring["zeta"], wn=spring["wn"],
                regime=classify(spring["zeta"]), rms_cents=spring_rms),
                player=best, other_ear=other,
                overshoot_cents=float(max(c.max(), 0.0)), track=(t, c))


def truth(s):
    kw = s["kw"]
    return dict(ear="knowing" if kw.get("expect") else "bare",
                aim=kw.get("plan", C0), kp=kw.get("kp", 0.0), ki=kw.get("ki", 0.0),
                tau=kw.get("tau", 0.0), wm=40.0)


def validate(plot=None):
    rows, tracks = [], []
    for s in STUDIES:
        t0 = time.time()
        r = fit_file(HERE.parent / "controller" / "audio" / f"{s['id']}.wav", pre=PRE)
        tr = truth(s); p = r["player"]
        row = dict(id=s["id"], truth=tr, fit=p, other_ear=r["other_ear"], spring=r["spring"],
                   overshoot_cents=r["overshoot_cents"], secs=round(time.time() - t0, 1))
        rows.append(row); tracks.append((s, r))
        print(f"{s['id']:15s} spring ζ={r['spring']['zeta']:.2f} {r['spring']['regime']:17s} "
              f"rms {r['spring']['rms_cents']:6.1f}c | player {p['ear']:7s} aim {p['aim']:7.0f} "
              f"(true {tr['aim']:5.0f}) τ {p['tau']*1000:4.0f}ms (true {tr['tau']*1000:3.0f}) "
              f"Kp {p['kp']:.2f} Ki {p['ki']:5.2f} wm {p['wm']:5.1f} rms {p['rms_cents']:5.1f}c  [{row['secs']}s]")
    (HERE / "controller_fit_results.json").write_text(json.dumps(rows, indent=1))
    if plot:
        make_plot(tracks, plot)
    return rows


def make_plot(tracks, path):
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, axs = plt.subplots(3, 3, figsize=(13, 9), sharex=True)
    for ax, (s, r) in zip(axs.flat, tracks):
        t, c = r["track"]; p = r["player"]; sp = r["spring"]
        m = t >= -0.1
        ax.plot(t[m], c[m], color="#2b6cb0", lw=2.2, label="tracked pitch")
        tt = np.clip(t[m] - p["onset_s"], 0, None)
        y = player(tt, r["c0"], p["aim"], p["kp"], p["ki"], p["tau"], p["wm"], p["ear"] == "knowing")
        y[(t[m] - p["onset_s"]) < 0] = r["c0"]
        ax.plot(t[m], y, color="#c05621", lw=1.2, ls="--", label=f"player fit ({p['rms_cents']:.1f} c)")
        ax.axhline(0, color="#999", lw=0.6)
        ax.set_title(f"{s['name']}\nspring reads: ζ {sp['zeta']:.2f}, {sp['regime'].replace('_', ' ')}"
                     f" (off by {sp['rms_cents']:.0f} c)", fontsize=8.5)
        ax.set_xlim(-0.1, 2.0); ax.set_ylim(-760, 600)
        ax.legend(fontsize=7, loc="lower right")
    for ax in axs[-1]: ax.set_xlabel("seconds from onset")
    for ax in axs[:, 0]: ax.set_ylabel("cents from the note")
    fig.suptitle("The fitter run on the controller's nine glides: the player fit (dashed) against the tracked pitch",
                 fontsize=11)
    fig.tight_layout(); fig.savefig(path, dpi=110); plt.close(fig)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("wav", nargs="?")
    ap.add_argument("--validate", action="store_true")
    ap.add_argument("--plot")
    a = ap.parse_args()
    if a.validate:
        validate(a.plot)
    elif a.wav:
        r = fit_file(a.wav); r.pop("track")
        print(json.dumps(r, indent=1))
    else:
        ap.print_help()
