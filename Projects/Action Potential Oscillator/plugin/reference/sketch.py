"""sketch.py — Action Potential: a crowd of Stage-4 neurons, every knob a mechanism.

The engine is neuropulse.dsp v0.4 (the Faust crowd, October 2026), rewritten one
sample at a time so src/Algorithm.h can follow it operation for operation.

  one neuron   the four-phase machine from neural_oscillator_dev_plan.md:
               0 charge     the membrane as a leaky capacitor, V ← V·a + drive.
                            The drive is recomputed every sample so the charge
                            reaches threshold in exactly what is left of the
                            period, from the voltage it really started at
                            (measured compensation, v0.4).
               1 rise       Na⁺ rushes in: V climbs to the spike's peak.
               2 fall       K⁺ rushes out: V drops to the undershoot.
               3 recovery   a damped spring back toward rest; underdamped, it
                            rings (the refractory growl). It may hand over to the
                            charge once the refractory time is up and V has come
                            back above 30 % of the undershoot.
  the crowd    1, 8, 16, 32 or 64 neurons, each with its own rate, leak and
               threshold, spread by a fixed hash (the Faust jitter). Crowd = 1 is
               the single neuron itself.
  coupling     every charging neuron gets K × (the share of the crowd in its
               rising phase one sample ago) added to its drive: pulse coupling
               through the mean field. The knob sets K as a multiple of where
               this crowd locks, predicted from the note, spike, leak, refractory
               time and spreads, so 0.5 is the edge of the lock everywhere on the
               keyboard (taper/README.md). Scaled by 44100 / sr so the total kick a
               spike gives is the same at any sample rate.
  gating       how gradually the channels open and close. At 0 the spike is
               Stage 4's straight lines, which meet at corners, and corners ring
               on above 2 kHz (the fizz the Hodgkin-Huxley comparison heard). At 1
               the rise eases out of the charge at the slope it arrived with and
               into the peak, and the fall eases out of the peak and into the
               undershoot, as first-order gates do in the squid. Only the sound
               is shaped: the phases, their timing and the coupling are the same
               at any setting (hodgkin-huxley/gating/README.md).
  pitch anchor a locked crowd plays its fastest member's pitch, so anchor 1
               shifts the spread down until that member sits on the note.
  the voice    mono, last note priority, glide; the crowd runs between notes,
               silent, so a note lands on a crowd already in motion.
  even level   an automatic gain (300 ms) that holds loudness as the crowd locks;
               off, the lock is also a swell.

Probes: sync (the crowd's agreement, 0..1, from each neuron's place in its own
period, refreshed every 32 samples), mf (the share spiking now), f0 (the glided
note), env, then for up to 32 shown neurons, ordered slowest to fastest, where
each sits in its own cycle: samples since it fired over its period (c00..c31).
A neuron's voltage moves too fast to draw at 60 frames a second; its place in
the cycle, measured against the crowd's, moves at the speed the crowd agrees,
which is what the CRT plays back in slow motion.
"""
import math

import numpy as np

NMAX = 64
SIZES = (1, 8, 16, 32, 64)
SHOW = 32
METER = 32
A1 = 0.8191725133961645           # golden-ratio step: where each neuron starts in its first period
LN001 = -4.605170185988091
TWO_PI = 2.0 * math.pi


RISE_EXP = 0.22                   # fitted: the lock moves with Na rise share less than rise_s predicts (taper/shape/)
LOCK_SCALE = 1.5                  # fitted: crowds half-lock at 1.5x the bare prediction (taper/README.md)
RATIO_MAX = 16.0 / 3.0            # the knob's top: 8x the bare prediction
K_MAX = 0.5                       # never kick harder than this, near the refractory ceiling


def ratio(x):
    """The Coupling knob (0..1) as a multiple of the half-lock: 0.5 is the edge of
    the lock; the middle half of the knob is the pulling-in, the top the deepening lock."""
    x1 = 1.0 / (1.0 + 1.0 / (RATIO_MAX * RATIO_MAX))
    xe = x if x <= 0.5 else 0.5 + (x - 0.5) * (2.0 * x1 - 1.0)
    return math.sqrt(xe / (1.0 - xe))


def fract(x):
    return x - math.floor(x)


def jitter(i):
    """The Faust crowd's reproducible offset in [-1, 1]."""
    return fract(math.sin(i * 12.9898 + 78.233) * 43758.5453) * 2.0 - 1.0


class Crowd:
    def __init__(self, sr):
        self.sr = sr
        self.ksr = 44100.0 / sr
        self.agc_a = 1.0 - math.exp(-1.0 / (0.3 * sr))
        self.gain_a = 1.0 - math.exp(-1.0 / (0.045 * sr))

    def build(self, size_idx):
        n = SIZES[size_idx]
        self.size_idx, self.n = size_idx, n
        self.jr = [jitter(i) for i in range(n)]
        self.jt = [jitter(i + 101) for i in range(n)]
        self.jh = [jitter(i + 211) for i in range(n)]
        top = self.jr[0]
        for i in range(1, n):
            if self.jr[i] > top:
                top = self.jr[i]
        self.top = top
        # shown neurons: ranked slowest to fastest, evenly picked when the crowd is larger than the screen
        rank = [sum(1 for j in range(n) if self.jr[j] < self.jr[i]) for i in range(n)]
        order = [0] * n
        for i in range(n):
            order[rank[i]] = i
        d = min(n, SHOW)
        self.shown = [order[(k * n) // d] for k in range(d)]
        self.V = [0.0] * n
        self.ph = [0] * n
        self.t = [0] * n
        self.vel = [0.0] * n
        self.el = [int(math.floor(fract(0.5 + i * A1) * self.sr / 110.0)) for i in range(n)]
        self.v0 = [0.0] * n
        self.cyc = [0.0] * n
        self.sin = [0.0] * n
        self.off = [0.0] * n
        self.dprev = [0.0] * n
        self.dlt = [0.0] * n
        self.W = [0.0] * n
        self.mf = 0.0

    def reset(self, v0):
        self.build(int(v0["size"]))
        self.f0 = 110.0
        self.f0s = 110.0
        self.held, self.current, self.vel_in = [], -1, 0.0
        self.env_stage, self.env = 0, 0.0
        self.lvl = 1e-4
        self.gain = 1.0
        self.dcx = self.dcy = 0.0
        self.mcount = 0
        self.sync = 0.0

    def note_on(self, note, vel):
        if note in self.held:
            self.held.remove(note)
        self.held.append(note)
        if len(self.held) > 16:
            self.held.pop(0)
        self.current, self.vel_in = note, vel
        self.f0 = 440.0 * math.pow(2.0, (note - 69.0) / 12.0)
        self.env_stage = 1

    def note_off(self, note):
        if note in self.held:
            self.held.remove(note)
        if note == self.current:
            if self.held:
                self.current = self.held[-1]
                self.f0 = 440.0 * math.pow(2.0, (self.current - 69.0) / 12.0)
            elif self.env_stage != 0:
                self.env_stage = 2

    def step(self, v, k):
        sr = self.sr
        if int(v["size"][k]) != self.size_idx:
            self.build(int(v["size"][k]))

        # the amplifier: a straight attack, an exponential release
        if self.env_stage == 1:
            self.env += 1.0 / (v["attack"][k] * sr)
            if self.env >= 1.0:
                self.env, self.env_stage = 1.0, 3
        elif self.env_stage == 2:
            self.env *= math.exp(LN001 / (v["release"][k] * sr))
            if self.env < 1e-5:
                self.env, self.env_stage = 0.0, 0

        self.f0s += (self.f0 - self.f0s) * (1.0 - math.exp(-1.0 / (v["glide"][k] * sr + 1.0)))

        n = self.n
        tau_ms, spike_ms, rise_fr = v["leak"][k], v["spike"][k], v["rise"][k]
        peak, hyp, damp, refr_ms = v["peak"][k], v["hyp"][k], v["damp"][k], v["refr"][k]
        hf, htau, hthr = v["spread"][k], v["leakspread"][k], v["thrspread"][k]
        fbase = self.f0s / (1.0 + v["anchor"][k] * hf * self.top)
        spike_s = max(2.0, spike_ms * 0.001 * sr)
        rise_s = max(1.0, spike_s * rise_fr)
        fall_s = max(1.0, spike_s - rise_s)
        refr_s = max(1.0, refr_ms * 0.001 * sr)
        # coupling, measured against where this crowd locks: a slow neuron falls behind
        # by (spread x period) samples of charge, a sample of charge at the top of the
        # ramp is worth the slope there, and a spike gives rise_s samples of kick
        lt0 = max(2.0, tau_ms * 0.001 * sr)
        per0 = sr / max(1.0, self.f0s)
        m0 = max(1.0, per0 - spike_s - refr_s)
        c0 = math.pow(1.0 - 1.0 / lt0, m0)
        slope0 = max(1.0 / (lt0 * (1.0 - c0)) - 1.0 / lt0, 0.012 / m0)
        spread_eff = math.sqrt(hf * hf + hthr * hthr + 0.09 * htau * htau)
        # a spike's kick grows slower than its rise share (taper/shape/)
        lock_k = spread_eff * per0 * slope0 * math.pow(rise_fr / 0.3, RISE_EXP) / (rise_s * self.ksr)
        K = min(K_MAX, LOCK_SCALE * ratio(v["couple"][k]) * lock_k)
        kick = K * self.ksr * self.mf
        span = peak - hyp
        gating = v["gating"][k]
        tick = self.mcount + 1 >= METER

        V, ph, t, vel, el, v0, cyc = self.V, self.ph, self.t, self.vel, self.el, self.v0, self.cyc
        sin_, off_, W, dprev, dlt = self.sin, self.off, self.W, self.dprev, self.dlt
        ease_s = max(2.0, min(rise_s, 0.5 * m0))
        jr, jt, jh = self.jr, self.jt, self.jh
        s = 0.0
        spk = 0
        cx = cy = 0.0
        for i in range(n):
            my_freq = max(1.0, fbase * (1.0 + hf * jr[i]))
            my_tau = max(0.1, tau_ms * (1.0 + htau * jt[i]))
            thr = max(0.1, 1.0 + hthr * jh[i])
            leak_tau = max(2.0, my_tau * 0.001 * sr)
            a = 1.0 - 1.0 / leak_tau
            period = sr / my_freq
            p, Vi, ti = ph[i], V[i], t[i]
            nvel = 0.0
            if p == 0:
                m = max(1.0, period - (el[i] - ti) - 0.5)
                c = math.pow(a, m)
                drive = (thr - v0[i] * c) / (leak_tau * (1.0 - c)) + kick
                cv = Vi * a + drive
                if cv >= thr:
                    nV, nph = thr, 1
                    # where between samples the charge crossed, and the slope it arrived with
                    # as a share of the straight rise's: the gated spike starts from both
                    dv = cv - Vi
                    off_[i] = min(1.0, max(0.0, (cv - thr) / dv)) if dv > 1e-12 else 0.0
                    sin_[i] = min(3.0, max(0.0, dv * rise_s / (peak - thr))) if peak - thr > 1e-9 else 1.0
                else:
                    nV, nph = cv, 0
            elif p == 1:
                nV = min(peak, Vi + (peak - thr) / rise_s)
                nph = 2 if ti + 1 >= rise_s else 1
            elif p == 2:
                nV = max(hyp, Vi + (hyp - peak) / fall_s)
                nph = 3 if ti + 1 >= fall_s else 2
            else:
                spring_k = 1.0 / leak_tau
                accel = -spring_k * Vi - damp * 2.0 * math.sqrt(spring_k) * vel[i]
                rv = vel[i] + accel
                nV = Vi + rv
                nph = 0 if (ti + 1 >= refr_s and Vi > hyp * 0.3) else 3
                if nph == 3:
                    nvel = rv
            t[i] = 0 if nph != p else ti + 1
            vel[i] = nvel
            el[i] = 0 if (p == 0 and nph == 1) else el[i] + 1
            if p == 3 and nph == 0:
                v0[i] = nV
            V[i] = nV
            ph[i] = nph
            w = nV
            if gating > 0.0 and p == 0 and nph == 0:
                # the charge sets off faster than the recovery was moving: ease into it,
                # starting at the recovery's slope, and be gone well before threshold
                if ti == 0:
                    dlt[i] = (nV - Vi) - dprev[i]
                kk = ti + 1.0
                if kk < ease_s:
                    u = 1.0 - kk / ease_s
                    w = nV - gating * dlt[i] * kk * u * u * u
            elif gating > 0.0 and nph != 0 and nph != 3:
                # the gated spike, drawn against time since the crossing, which fell
                # between samples: the rise eases out of the charge's slope and into the
                # peak, the fall out of the peak and into the undershoot, each a quintic
                # whose slope and curvature match at both ends, so no corner is left
                tau = el[i] + off_[i]
                if tau < rise_s:
                    q = tau / rise_s
                    q2 = q * q
                    q3 = q2 * q
                    ws = thr + (peak - thr) * (q3 * (10.0 - 15.0 * q + 6.0 * q2) + sin_[i] * (q - 6.0 * q3 + 8.0 * q3 * q - 3.0 * q3 * q2))
                elif tau < rise_s + fall_s:
                    q = (tau - rise_s) / fall_s
                    q2 = q * q
                    q3 = q2 * q
                    ws = peak - span * (q3 * (10.0 - 15.0 * q + 6.0 * q2))
                else:
                    ws = hyp
                w = nV + gating * (ws - nV)
            dprev[i] = nV - Vi
            W[i] = w
            x = (w - hyp) / span
            s += x * 2.0 - 1.0
            if nph == 1:
                spk += 1
            cyc[i] = el[i] / period
            if tick:
                ang = TWO_PI * cyc[i]
                cx += math.cos(ang)
                cy += math.sin(ang)
        self.mf = spk / n
        if tick:
            self.mcount = 0
            self.sync = math.sqrt(cx * cx + cy * cy) / n
        else:
            self.mcount += 1

        y = s / n
        dc = y - self.dcx + 0.995 * self.dcy
        self.dcx, self.dcy = y, dc
        y = dc
        self.lvl += (y * y - self.lvl) * self.agc_a
        g = min(40.0, 0.16 / math.sqrt(self.lvl + 1e-9)) if v["even"][k] > 0.5 else 0.5
        self.gain += (g - self.gain) * self.gain_a
        amp = math.pow(10.0, v["level"][k] / 20.0) * (1.0 - v["velocity"][k] * (1.0 - self.vel_in)) * self.env
        return math.tanh(y * self.gain * amp)


def render(v, sr, inputs=None, notes=()):
    steps = len(v["level"])
    out = np.zeros((1, steps))
    names = ["sync", "mf", "f0", "env"] + [f"c{b:02d}" for b in range(SHOW)]
    pr = np.zeros((len(names), steps))
    cr = Crowd(sr)
    cr.reset({key: a[0] for key, a in v.items()})
    pv = {key: a.tolist() for key, a in v.items()}
    events, e = list(notes), 0
    for i in range(steps):
        while e < len(events) and events[e][0] <= i:
            _, on, note, vel = events[e]
            e += 1
            if on:
                cr.note_on(note, vel / 127.0)
            else:
                cr.note_off(note)
        out[0, i] = cr.step(pv, i)
        pr[0, i], pr[1, i], pr[2, i], pr[3, i] = cr.sync, cr.mf, cr.f0s, cr.env
        for b, j in enumerate(cr.shown):
            pr[4 + b, i] = cr.cyc[j]
    return dict(out=out, probes={nm: pr[j] for j, nm in enumerate(names)})
