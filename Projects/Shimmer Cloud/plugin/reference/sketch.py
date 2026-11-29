"""sketch.py — Shimmer Cloud, the prism as a plugin. The reference the C++ is checked against.

The cloud is a population of lenses. The input jumps once at the door (a pitch
shifter, 0 = no jump), is split into 16 bands from 80 Hz to 11 kHz, and each
band runs into its own delay line. Every lens reads one band at its own delay,
so each frequency leaves at its own time: that is the prism.

  spread   how far the prism smears, 1 ms to 8 s (log)
  bend     -1 lows arrive last · 0 no sort, a scattered cloud · +1 highs arrive last
  lenses   16 to 256 lenses (16 per band at the top)
  drift    each lens's delay breathes slowly, so it wanders this many cents (log, 0.01 to 100)
  interval one jump at the door, in semitones (-12 to +24)
  tail     how long the cloud hangs: each band feeds its lenses' mean back into itself (log, 0.05 to 60 s).
           What enters a band is scaled by sqrt(1 - g^2), so a longer tail is no louder overall and a
           very short spread with a long tail can't ring up into clipping.
  mix      dry to wet

The swell (the cloud arriving before the sound) needs lookahead, which the
template's machinery cannot report to the host yet, so it is not in this build.

Contract: render(v, sr, inputs, notes) -> dict(out=(2, steps), probes=...), and
constants() -> the lenses' random draw, written into src/Constants.h.
"""
import math
import numpy as np

NB = 16          # bands
NL = 256         # lenses at most
F_LO, F_HI = 80.0, 11000.0
Q = 2.2
DOOR_S = 0.05    # the door's pitch-shifter window
MAX_SPREAD_MS = 8000.0
MAX_DRIFT_S = 0.2


def constants():
    rng = np.random.default_rng(20261129)
    return dict(
        lens_u=rng.random(NL),                 # where an unsorted lens sits in the smear, 0..1
        lens_jit=rng.random(NL) - 0.5,         # where a lens sits inside its band
        lens_pan=rng.random(NL),               # 0 left .. 1 right
        lens_rate=0.05 + 0.35 * rng.random(NL),  # its breathing rate, Hz
        lens_phase=rng.random(NL),             # its breathing's starting phase
    )


def render(v, sr, inputs=None, notes=()):
    C = constants()
    steps = inputs.shape[1]
    nch = inputs.shape[0]
    band = np.arange(NL) % NB
    xpos = np.clip(band / (NB - 1) + C["lens_jit"] / (NB - 1), 0.0, 1.0)
    pl = np.cos(0.5 * math.pi * C["lens_pan"])
    pr = np.sin(0.5 * math.pi * C["lens_pan"])
    rate = C["lens_rate"]
    ph = C["lens_phase"].copy()
    ln2 = math.log(2.0)

    # band filters (TPT state-variable bandpass), fixed
    a1 = np.zeros(NB); a2 = np.zeros(NB); a3 = np.zeros(NB)
    k = 1.0 / Q
    for b in range(NB):
        fc = F_LO * (F_HI / F_LO) ** (b / (NB - 1))
        g = math.tan(math.pi * fc / sr)
        a1[b] = 1.0 / (1.0 + g * (g + k))
        a2[b] = g * a1[b]
        a3[b] = g * a2[b]
    ic1 = np.zeros(NB); ic2 = np.zeros(NB)
    bxc = np.arange(NB) / (NB - 1)

    W = DOOR_S * sr
    ND = int(W) + 4
    dbuf = np.zeros(ND); wd = 0; dp = 0.0
    N = int((MAX_SPREAD_MS / 1000.0 + MAX_DRIFT_S) * sr) + 8
    bbuf = np.zeros((NB, N)); w = 0
    fb = np.zeros(NB)

    out = np.zeros((2, steps))
    g_lo = np.zeros(steps); g_hi = np.zeros(steps)
    sp, be, ln, dr, iv, tl, mx = (v["spread"], v["bend"], v["lenses"], v["drift"],
                                  v["interval"], v["tail"], v["mix"])

    for i in range(steps):
        inl = inputs[0, i]
        inr = inputs[1, i] if nch > 1 else inl
        x = 0.5 * (inl + inr)

        # the door: one jump in pitch
        r = 2.0 ** (iv[i] / 12.0)
        dbuf[wd] = x
        y = 0.0
        for tap in range(2):
            p = dp + 0.5 * tap
            p -= math.floor(p)
            d = p * W
            pos = wd - d
            i0 = math.floor(pos)
            fr = pos - i0
            j0 = int(i0) % ND
            j1 = (j0 + 1) % ND
            s = dbuf[j0] + fr * (dbuf[j1] - dbuf[j0])
            wgt = math.sin(math.pi * p)
            y += wgt * wgt * s
        dp += (1.0 - r) / W
        dp -= math.floor(dp)
        wd = (wd + 1) % ND

        # the bands, each with its tail fed back in
        ab = abs(be[i])
        side = bxc if be[i] >= 0.0 else 1.0 - bxc
        meanpos = (1.0 - ab) * 0.5 + ab * side
        tau = (1.0 + sp[i] * meanpos) / 1000.0
        gfb = np.minimum(0.97, 10.0 ** (-3.0 * tau / tl[i]))
        v3 = y - ic2
        v1 = a1 * ic1 + a2 * v3
        v2 = ic2 + a2 * ic1 + a3 * v3
        ic1 = 2.0 * v1 - ic1
        ic2 = 2.0 * v2 - ic2
        bbuf[:, w] = np.sqrt(1.0 - gfb * gfb) * (k * v1) + gfb * fb

        # the lenses
        n = 16 << int(ln[i])
        lp = xpos[:n] if be[i] >= 0.0 else 1.0 - xpos[:n]
        posn = (1.0 - ab) * C["lens_u"][:n] + ab * lp
        depth = dr[i] * ln2 / 1200.0 / (2.0 * math.pi * rate[:n]) * sr
        dl = (1.0 + sp[i] * posn) / 1000.0 * sr + depth * (1.0 + np.sin(2.0 * math.pi * ph[:n]))
        rp = w - dl
        f0 = np.floor(rp)
        fr = rp - f0
        j0 = np.mod(f0.astype(np.int64), N)
        j1 = (j0 + 1) % N
        bb = band[:n]
        o = bbuf[bb, j0] + fr * (bbuf[bb, j1] - bbuf[bb, j0])
        ph[:n] += rate[:n] / sr
        ph[:n] -= np.floor(ph[:n])

        wl = float(np.sum(o * pl[:n]))
        wr = float(np.sum(o * pr[:n]))
        fb = np.bincount(bb, weights=o, minlength=NB) / (n // NB)
        norm = 4.0 / math.sqrt(n)
        m = mx[i] / 100.0
        out[0, i] = (1.0 - m) * inl + m * norm * wl
        out[1, i] = (1.0 - m) * inr + m * norm * wr
        w = (w + 1) % N
        g_lo[i] = gfb[0]; g_hi[i] = gfb[NB - 1]

    return dict(out=out, probes={"g_lo": g_lo, "g_hi": g_hi})
