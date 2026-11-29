"""sketch.py — Neural Granular: a crowd of neurons whose agreement is the timbre.

The same model as the workshop's crowd_engine.js (cycles 8–16), one sample at a
time so src/Algorithm.h can follow it operation for operation.

  the crowd    N phase neurons (32, 64, 128 or 256). Each runs at the note's
               rate times (1 + spread · offset), plus the Kuramoto pull of the
               crowd's mean field. Every wrap past 2π is a spike, and every
               spike is a prescribed 1.6 ms action potential (rise, fall,
               undershoot), placed at its sub-sample time.
  tightness    T = K / (4σ/π): coupling per unit of disorder. A crowd with no
               pacemakers locks at T = 1; with a share p of pacemakers, at 1/(1−p).
  life         p, the pacemaker share: they fire at their own rate, ignore the
               pull, and still count in the field. Pacemakers are chosen in a
               fixed order, so the set at 20 % contains the set at 10 %.
  spread       σ, how far apart the natural rates are.
  lumpiness    L: each neuron's place in the spread is the even (golden-ratio)
               place nudged by L·(draw − ½), wrapped back into the spread. The
               overall spread never changes, only how evenly it is covered:
               L = 0 locks like a switch, L = 1 arrives softly (cycle 15).
               Starting phases are nudged the same way, once, at reset.
  voices       1 to 4 crowds, one per held note (cycle 19). Every crowd shares
               the knobs, the rates and the spike, and keeps its own phases, pitch,
               glide, amplifier and level. With one voice the instrument is mono,
               last note priority, exactly as before. With more, a new note takes
               a silent crowd (the one silent longest), else the one released
               longest ago, else steals the oldest held note; a crowd woken from
               silence lands on its note; a stolen or released one glides
               from its last pitch. Every crowd runs between notes,
               silent, so a note lands on a crowd already in motion. The voices
               are summed before the final tanh.
  chord pull   C (cycle 20): crowds a simple ratio apart pull on each other.
               For two sounding crowds whose pitches sit within 30 cents of a/b
               (a, b from 1 to 6, the simplest ratio found first), every follower
               of crowd i feels crowd j's mean field at that ratio: + C·(4σ/π)·ω₀ · w · r_j · env_j · sin(b·ψ_j − a·θ) / a,
               with w = 1/√(a·b). So a fifth (3:2) pulls harder than a major
               third (5:4), a tritone not at all, and a consonant chord locks
               earlier than a dissonant one. C = 0 is the instrument as it was.
               The ratios are re-read every 64 samples, from the glided pitches;
               the partners' fields are the ones they had before this sample.
  even level   an automatic gain (300 ms) that holds loudness as the crowd
               locks; off, the lock is also a swell.

Probes: sync (the whole crowd's agreement, 0..1), core (the followers' agreement),
f0 (the glided pitch), env (the amplifier), fire (spikes per neuron per period,
smoothed), then two 24-bin histograms of where the followers (f00..f23) and the
pacemakers (p00..p23) sit around the crowd's mean phase, as shares of the crowd,
refreshed every 32 samples, all for the focus voice (the newest note still held, or
the last one played). Then voices (how many are sounding) and focus, and for each of
the four voices v0..v3: its agreement (vNs), pitch (vNf), amplifier (vNe) and a
12-bin histogram of the whole crowd around its own mean phase (vNb00..vNb11).
The CRT draws from the histograms.
"""
import math

import numpy as np

NMAX = 256
SIZES = (32, 64, 128, 256)
RING = 4096                       # spike accumulator, a power of two
A1 = 0.8191725133961645           # golden-ratio steps: rates, pacemaker order, phases
A2 = 0.6710436067037893
A3 = 0.5497004779019703
BINS = 24
METER = 32
VOICES = 4
VB = 12
LN001 = -4.605170185988091
TWO_PI = 2.0 * math.pi
TOL = 0.025                       # 30 cents, in octaves
RATIOS = sorted((a * b, a, b) for a in range(1, 7) for b in range(1, 7) if math.gcd(a, b) == 1)


def constants():
    rng = np.random.default_rng(20261107)
    return dict(u_rate=rng.random(NMAX), u_phase=rng.random(NMAX))


_C = constants()
U_RATE = _C["u_rate"].tolist()
U_PHASE = _C["u_phase"].tolist()


def fract(x):
    return x - math.floor(x)


def spike_shape(width, sr):
    n = max(8, int(math.floor(0.0016 * width * sr + 0.5)))
    n = min(n, RING // 2 - 2)
    s = [0.0] * (n + 2)
    mean = 0.0
    for k in range(n):
        t = k / sr / width
        a = (t - 0.00035) / 0.00012
        b = (t - 0.0006) / 0.0002
        c = (t - 0.0011) / 0.00028
        s[k] = 0.6 * math.exp(-(a * a)) + 0.5 * math.exp(-(b * b)) - 0.28 * math.exp(-(c * c))
        mean += s[k]
    mean /= n
    for k in range(n):
        s[k] -= mean
    return s, n


class Voice:
    """one crowd: its phases, its pitch and its amplifier."""

    def __init__(self, n, lump):
        self.place(n, lump)
        self.acc = [0.0] * RING
        self.pos = 0
        self.f0 = 110.0
        self.f0s = 110.0
        self.note, self.vel, self.stamp = -1, 0.0, 0
        self.env_stage, self.env = 0, 0.0
        self.lvl = 1e-4
        self.gain = 1.0
        self.dcx = self.dcy = 0.0
        self.fire = 0.0
        self.r = 0.0
        self.hist = [0.0] * VB

    def place(self, n, lump):
        self.th = [TWO_PI * fract(0.5 + i * A3 + lump * (U_PHASE[i] - 0.5)) for i in range(n)]
        self.c = [math.cos(t) for t in self.th]
        self.s = [math.sin(t) for t in self.th]
        sx = sy = 0.0
        for i in range(n):
            sx += self.c[i]
            sy += self.s[i]
        self.sx, self.sy = sx, sy


class Crowd:
    def __init__(self, sr):
        self.sr = sr
        self.agc_a = 1.0 - math.exp(-1.0 / (0.3 * sr))
        self.gain_a = 1.0 - math.exp(-1.0 / (0.045 * sr))
        self.fire_a = 1.0 - math.exp(-1.0 / (0.02 * sr))

    def build(self, size_idx, lump):
        n = SIZES[size_idx]
        self.size_idx, self.n = size_idx, n
        self.lump = lump
        self.jit = [2.0 * fract(0.5 + i * A1 + lump * (U_RATE[i] - 0.5)) - 1.0 for i in range(n)]
        pu = [fract(0.5 + i * A2) for i in range(n)]
        self.pace_rank = [sum(1 for j in range(n) if pu[j] < pu[i]) for i in range(n)]
        for vo in self.vo:
            vo.place(n, lump)
        self.clock = 0

    def reset(self, v0):
        self.width = v0["width"]
        self.spike, self.spike_n = spike_shape(self.width, self.sr)
        n = SIZES[int(v0["size"])]
        self.vo = [Voice(n, v0["lump"]) for _ in range(VOICES)]
        self.build(int(v0["size"]), v0["lump"])
        self.count = int(v0["voices"]) + 1
        self.held = []
        self.focus = 0
        self.stamp = 0
        self.mcount = 0
        self.r_core = 0.0
        self.pairs = [[(0, 0, 0.0)] * VOICES for _ in range(VOICES)]
        self.hist_f = [0.0] * BINS
        self.hist_p = [0.0] * BINS

    def set_count(self, count):
        if count == self.count:
            return
        self.count = count
        self.held = []
        for k in range(VOICES):
            vo = self.vo[k]
            if (k >= count or count == 1) and vo.env_stage in (1, 3):
                vo.env_stage = 2
        if self.focus >= count:
            self.focus = 0

    def pick(self):
        best, key = 0, None
        for k in range(self.count):
            vo = self.vo[k]
            cls = 0 if vo.env_stage == 0 else 1 if vo.env_stage == 2 else 2
            kk = (cls, vo.stamp)
            if key is None or kk < key:
                best, key = k, kk
        return best

    def note_on(self, note, vel):
        f0 = 440.0 * math.pow(2.0, (note - 69.0) / 12.0)
        self.stamp += 1
        if self.count == 1:
            if note in self.held:
                self.held.remove(note)
            self.held.append(note)
            if len(self.held) > 16:
                self.held.pop(0)
            k = 0
        else:
            k = -1
            for j in range(VOICES):
                if self.vo[j].note == note and self.vo[j].env_stage != 0:
                    k = j
                    break
            if k < 0 or k >= self.count:
                if k >= 0:
                    self.vo[k].note = -1
                k = self.pick()
        vo = self.vo[k]
        if self.count > 1 and vo.env_stage == 0:
            vo.f0s = f0                   # a crowd woken from silence lands on its note
        vo.note, vo.vel, vo.f0, vo.stamp = note, vel, f0, self.stamp
        vo.env_stage = 1
        self.focus = k

    def note_off(self, note):
        if self.count == 1:
            vo = self.vo[0]
            if note in self.held:
                self.held.remove(note)
            if note == vo.note:
                if self.held:
                    vo.note = self.held[-1]
                    vo.f0 = 440.0 * math.pow(2.0, (vo.note - 69.0) / 12.0)
                elif vo.env_stage != 0:
                    vo.env_stage = 2
            return
        for k in range(VOICES):
            vo = self.vo[k]
            if vo.note == note and vo.env_stage in (1, 3):
                vo.env_stage = 2
                if k == self.focus:
                    best, st = -1, -1
                    for j in range(self.count):
                        if self.vo[j].env_stage in (1, 3) and self.vo[j].stamp > st:
                            best, st = j, self.vo[j].stamp
                    if best >= 0:
                        self.focus = best

    def read_ratios(self):
        # for every pair of crowds, the simplest a/b within 30 cents of f_j / f_i, and its weight
        for k in range(VOICES):
            for j in range(VOICES):
                found = (0, 0, 0.0)
                if j != k:
                    lr = math.log2(self.vo[j].f0s / self.vo[k].f0s)
                    for h, a, b in RATIOS:
                        if abs(lr - math.log2(a / b)) < TOL:
                            found = (a, b, 1.0 / math.sqrt(h))
                            break
                self.pairs[k][j] = found

    def meter(self, listen_m):
        n, rank = self.n, self.pace_rank
        w = 1.0 / n
        for k in range(VOICES):
            vo = self.vo[k]
            psi = math.atan2(vo.sy, vo.sx)
            h = [0.0] * VB
            for i in range(n):
                rel = vo.th[i] - psi
                rel -= TWO_PI * math.floor(rel / TWO_PI)
                b = int(rel * (VB / TWO_PI))
                if b > VB - 1:
                    b = VB - 1
                h[b] += w
            vo.hist = h
        vo = self.vo[self.focus]
        th, c, s = vo.th, vo.c, vo.s
        cx = cy = 0.0
        nf = 0
        for i in range(n):
            if rank[i] >= listen_m:
                cx += c[i]
                cy += s[i]
                nf += 1
        self.r_core = math.sqrt(cx * cx + cy * cy) / nf if nf > 0 else 0.0
        psi = math.atan2(vo.sy, vo.sx)
        hf, hp = [0.0] * BINS, [0.0] * BINS
        for i in range(n):
            rel = th[i] - psi
            rel -= TWO_PI * math.floor(rel / TWO_PI)
            b = int(rel * (BINS / TWO_PI))
            if b > BINS - 1:
                b = BINS - 1
            if rank[i] >= listen_m:
                hf[b] += w
            else:
                hp[b] += w
        self.hist_f, self.hist_p = hf, hp

    def step(self, v, i_):
        sr = self.sr
        # the shape of the crowd: size restarts it, lumpiness re-places the rates, width re-draws the spike
        self.set_count(int(v["voices"][i_]) + 1)
        if int(v["size"][i_]) != self.size_idx:
            self.build(int(v["size"][i_]), v["lump"][i_])
        lump = v["lump"][i_]
        if lump != self.lump:
            self.lump = lump
            jit = self.jit
            for i in range(self.n):
                jit[i] = 2.0 * fract(0.5 + i * A1 + lump * (U_RATE[i] - 0.5)) - 1.0
        if v["width"][i_] != self.width:
            self.width = v["width"][i_]
            self.spike, self.spike_n = spike_shape(self.width, sr)

        n = self.n
        sig = v["spread"][i_]
        kk = v["tight"][i_] * 4.0 * sig / math.pi
        listen_m = int(math.floor(v["life"][i_] * n + 0.5))
        dt = 1.0 / sr
        jit, rank = self.jit, self.pace_rank
        sp, ln = self.spike, self.spike_n
        resync = (self.clock & 63) == 0
        glide_a = 1.0 - math.exp(-1.0 / (v["glide"][i_] * sr + 1.0))
        rel_k = math.exp(LN001 / (v["release"][i_] * sr))
        even = v["even"][i_] > 0.5
        level = math.pow(10.0, v["level"][i_] / 20.0)
        velo = v["velocity"][i_]
        chord = v["chord"][i_]
        if resync:
            self.read_ratios()
        if chord > 0.0:
            snap = [(vo.sx / n, vo.sy / n, vo.env) for vo in self.vo]
        mix = 0.0
        for k in range(VOICES):
            vo = self.vo[k]
            if k >= self.count and vo.env_stage == 0:
                continue
            # the chord: each sounding partner a simple ratio away, as (a, b·ψ's sine, its cosine)
            drive = []
            if chord > 0.0:
                for j in range(VOICES):
                    a, b, w = self.pairs[k][j]
                    px, py, pe = snap[j]
                    if w > 0.0 and pe > 0.0:
                        rj = math.sqrt(px * px + py * py)
                        psi = math.atan2(py, px)
                        amp = w * rj * pe / a
                        drive.append((a, amp * math.sin(b * psi), amp * math.cos(b * psi)))
            # the amplifier: a straight attack, an exponential release
            if vo.env_stage == 1:
                vo.env += 1.0 / (v["attack"][i_] * sr)
                if vo.env >= 1.0:
                    vo.env, vo.env_stage = 1.0, 3
            elif vo.env_stage == 2:
                vo.env *= rel_k
                if vo.env < 1e-5:
                    vo.env, vo.env_stage = 0.0, 0

            vo.f0s += (vo.f0 - vo.f0s) * glide_a
            w0 = TWO_PI * vo.f0s
            kabs = kk * w0
            kc = chord * 4.0 * sig / math.pi * w0
            zx, zy = vo.sx / n, vo.sy / n
            th, c, s = vo.th, vo.c, vo.s
            acc, pos = vo.acc, vo.pos
            sx = sy = 0.0
            fired = 0
            for i in range(n):
                pull = kabs * (zy * c[i] - zx * s[i]) if rank[i] >= listen_m else 0.0
                if drive and rank[i] >= listen_m:
                    ci, si = c[i], s[i]
                    cr = 0.0
                    for a, sb, cb in drive:
                        ca, sa = ci, si
                        for _ in range(a - 1):
                            ca, sa = ca * ci - sa * si, ca * si + sa * ci
                        cr += sb * ca - cb * sa
                    pull = pull + kc * cr
                d = (w0 * (1.0 + sig * jit[i]) + pull) * dt
                t = th[i] + d
                if t >= TWO_PI:
                    t -= TWO_PI
                    frac = t / d if d > 0.0 else 0.0
                    for j in range(ln):
                        x = j - frac + 1.0
                        x0 = int(math.floor(x))
                        f = x - x0
                        if x0 >= 0 and x0 + 1 < ln + 2:
                            q = (pos + j) & (RING - 1)
                            acc[q] += sp[x0] * (1.0 - f) + sp[x0 + 1] * f
                    fired += 1
                th[i] = t
                if resync:
                    c[i] = math.cos(t)
                    s[i] = math.sin(t)
                else:
                    d2 = d * d
                    cd = 1.0 - d2 * 0.5
                    sd = d - d2 * d / 6.0
                    ci = c[i]
                    c[i] = ci * cd - s[i] * sd
                    s[i] = ci * sd + s[i] * cd
                sx += c[i]
                sy += s[i]
            vo.sx, vo.sy = sx, sy
            vo.r = math.sqrt(sx * sx + sy * sy) / n

            y = acc[pos]
            acc[pos] = 0.0
            vo.pos = (pos + 1) & (RING - 1)
            y /= math.sqrt(n)
            dc = y - vo.dcx + 0.995 * vo.dcy
            vo.dcx, vo.dcy = y, dc
            y = dc
            vo.lvl += (y * y - vo.lvl) * self.agc_a
            g = min(40.0, 0.16 / math.sqrt(vo.lvl + 1e-9)) if even else 0.35
            vo.gain += (g - vo.gain) * self.gain_a
            amp = level * (1.0 - velo * (1.0 - vo.vel)) * vo.env
            mix += y * vo.gain * amp
            vo.fire += (fired * sr / (n * vo.f0s) - vo.fire) * self.fire_a
        out = math.tanh(mix)

        self.clock += 1
        self.mcount += 1
        if self.mcount >= METER:
            self.mcount = 0
            self.meter(listen_m)
        return out


def probe_names():
    names = ["sync", "core", "f0", "env", "fire"] + [f"f{b:02d}" for b in range(BINS)] + [f"p{b:02d}" for b in range(BINS)]
    names += ["voices", "focus"]
    for k in range(VOICES):
        names += [f"v{k}s", f"v{k}f", f"v{k}e"] + [f"v{k}b{b:02d}" for b in range(VB)]
    return names


def render(v, sr, inputs=None, notes=()):
    steps = len(v["level"])
    out = np.zeros((1, steps))
    names = probe_names()
    pr = np.zeros((len(names), steps))
    cr = Crowd(sr)
    cr.reset({k: a[0] for k, a in v.items()})
    pv = {k: a.tolist() for k, a in v.items()}
    events, k = list(notes), 0
    base = 5 + 2 * BINS + 2
    for i in range(steps):
        while k < len(events) and events[k][0] <= i:
            _, on, note, vel = events[k]
            k += 1
            if on:
                cr.note_on(note, vel / 127.0)
            else:
                cr.note_off(note)
        out[0, i] = cr.step(pv, i)
        fo = cr.vo[cr.focus]
        pr[0, i], pr[1, i], pr[2, i], pr[3, i], pr[4, i] = fo.r, cr.r_core, fo.f0s, fo.env, fo.fire
        pr[5:5 + BINS, i] = cr.hist_f
        pr[5 + BINS:5 + 2 * BINS, i] = cr.hist_p
        pr[5 + 2 * BINS, i] = sum(1 for vo in cr.vo if vo.env_stage != 0)
        pr[5 + 2 * BINS + 1, i] = cr.focus
        for q in range(VOICES):
            vo, o = cr.vo[q], base + q * (3 + VB)
            pr[o, i], pr[o + 1, i], pr[o + 2, i] = vo.r, vo.f0s, vo.env
            pr[o + 3:o + 3 + VB, i] = vo.hist
    return dict(out=out, probes={nm: pr[j] for j, nm in enumerate(names)})
