"""sketch.py — Torus Singer: the reference the plugin is checked against.

The Singer (Instruments/singer.html) on the Hopf torus engine
(Hopf/hopf-control-surface.html), ported to the template's per-sample shape.
A surface W(phi, psi) on the torus is read by two phases phi1, phi2 whose rates
split a fixed budget: w1 = base*(1-h), w2 = base*(1+h). A Kuramoto pull of
strength K holds them on a lock a:b (b*w2 = a*w1). The note you press is the
note you hear on any lock: each surface's coefficients name the lowest strong
partial k* a lock puts out, and base = note * (a+b) / (2*k*).

Differences from the browser engine, on purpose:
  - the surfaces are summed in float64 and stored as float32 after normalising
    (the browser summed in float32), so sketch and plugin build the same table;
  - the stir hand (#12) is left out: it needs two gradient tables per surface,
    and the plugin would carry 48 MB of them;
  - Math.round(dl) is written floor(dl + 0.5) on both sides.

Contract: render(v, sr, inputs, notes) and constants(), as in the template.
constants() carries the per-surface tables computed once from the surfaces
(the heard partial per lock, the heterodyne's row, the lock gaps), so the
plugin never runs a 2D DFT.
"""
import math
import numpy as np

N = 1024
TWO_PI = 2.0 * math.pi
SURFACES = ["Penrose Lattice", "Knot Shadow", "Membrane", "Chladni Ghost", "Theta Surface", "Kuramoto Bloom"]
# the locks the Singer offers; 0:1 is the pole, a plain 1D wavetable
LOCKS = [(0, 1), (1, 1), (3, 2), (2, 3), (2, 1), (1, 2), (3, 1), (4, 3), (5, 4), (5, 3)]
RATIOS = [(a, b) for a in range(1, 6) for b in range(1, 6) if math.gcd(a, b) == 1]
KMAX = 12


def _tables():
    i = np.arange(N, dtype=np.float64)
    C, S = {}, {}
    for k in range(-KMAX, KMAX + 1):
        ang = k * TWO_PI * i / N
        C[k], S[k] = np.cos(ang), np.sin(ang)
    return C, S


def _add_cos(W, C, S, m, n, amp):          # cos(m*phi + n*psi): W[y, x]
    W += amp * (C[m][None, :] * C[n][:, None] - S[m][None, :] * S[n][:, None])


def build_surface(idx):
    C, S = _tables()
    W = np.zeros((N, N))
    name = SURFACES[idx]
    if name == "Penrose Lattice":
        for k in range(5):
            th = TWO_PI * k / 5
            _add_cos(W, C, S, int(round(11 * math.cos(th))), int(round(11 * math.sin(th))), 1.0)
    elif name == "Knot Shadow":
        for m, n, a in [(2, -3, 1.0), (4, -6, 0.45), (6, -9, 0.25), (3, 2, 0.15)]:
            _add_cos(W, C, S, m, n, a)
    elif name == "Membrane":
        modes = [(1, 1, 1), (2, 1, .55), (1, 2, .55), (2, 2, .4), (3, 1, .3), (1, 3, .3), (3, 2, .22),
                 (2, 3, .22), (3, 3, .15), (4, 1, .12), (1, 4, .12), (4, 2, .09), (2, 4, .09)]
        for m, n, a in modes:
            W += a * S[m][None, :] * S[n][:, None]
    elif name == "Chladni Ghost":
        c = S[3][None, :] * S[5][:, None] + S[5][None, :] * S[3][:, None]
        W = np.where(c < 0, -1.0, 1.0) * np.sqrt(np.abs(c))
    elif name == "Theta Surface":
        for m in range(-6, 7):
            for n in range(-6, 7):
                if m == 0 and n == 0:
                    continue
                _add_cos(W, C, S, m, n, math.pow(0.55, m * m + n * n))
    elif name == "Kuramoto Bloom":
        modes = [(1, 1, 1), (2, 1, .55), (1, 2, .55), (3, 2, .4), (2, 3, .4), (3, 1, .28), (1, 3, .28), (4, 3, .2), (3, 4, .2)]
        ph = (TWO_PI * np.arange(N) / N)[None, :]
        ps = (TWO_PI * np.arange(N) / N)[:, None]
        lock = 1.6 * np.sin(ph - ps)
        v = np.zeros((N, N))
        for m, n, a in modes:
            v = v + a * np.cos(m * ph + n * ps + lock)
        W = v + 0.5 * np.cos(ph - ps)
    peak = np.max(np.abs(W))
    g = 0.98 / peak if peak > 0 else 1.0
    return (W * g).astype(np.float32)


def heard_partial(W, a, b):
    """The lowest harmonic of lock a:b carrying at least 30% of the loudest."""
    F = np.fft.fft2(W.astype(np.float64)) / (N * N)     # F[n, m]: n along psi, m along phi
    H = {}
    for m in range(-KMAX, KMAX + 1):
        for n in range(-KMAX, KMAX + 1):
            k = abs(m * b + n * a)
            if k:
                H[k] = H.get(k, 0.0) + abs(F[n % N, m % N]) ** 2
    mx = max(H.values())
    for k in sorted(H):
        if H[k] >= 0.3 * mx:
            return k
    return 1


def loudest_row(W):
    W = W.astype(np.float64)
    e = ((W - W.mean(axis=1, keepdims=True)) ** 2).sum(axis=1)
    return int(np.argmax(e)) / N


_cache = {}


def surface(idx):
    if idx not in _cache:
        _cache[idx] = build_surface(idx)
    return _cache[idx]


def constants():
    kstar, row = [], []
    for s in range(len(SURFACES)):
        W = surface(s)
        kstar += [heard_partial(W, a, b) for a, b in LOCKS]
        row.append(loudest_row(W))
    gap = []
    for a0, b0 in LOCKS:
        h = (a0 - b0) / (a0 + b0)
        g = 2.0
        for a in range(1, 6):
            for b in range(1, 6):
                d = abs((a - b) / (a + b) - h)
                if 1e-9 < d < g:
                    g = d
        gap.append(g)
    return dict(KSTAR=np.array(kstar, float), HETROW=np.array(row), GAP=np.array(gap))


def bend(p, b):
    k = 4.0 * b
    u = 2.0 * p - 1.0
    return 0.5 * (math.tanh(k * u) / math.tanh(k) + 1.0)


def lerp2(T, p1, p2):
    xf = p1 * N
    yf = p2 * N
    x0 = math.floor(xf)
    y0 = math.floor(yf)
    fx = xf - x0
    fy = yf - y0
    x1 = 0 if x0 + 1 >= N else x0 + 1
    y1 = 0 if y0 + 1 >= N else y0 + 1
    a0 = T[y0 * N + x0]; a1 = T[y0 * N + x1]; b0 = T[y1 * N + x0]; b1 = T[y1 * N + x1]
    r0 = a0 + fx * (a1 - a0)
    r1 = b0 + fx * (b1 - b0)
    return r0 + fy * (r1 - r0)


PROBES = ["p1", "p2", "lock_a", "lock_b", "locked", "beat", "heard", "amp", "k", "h"]


def render(v, sr, inputs=None, notes=()):
    K_ = constants()
    KSTAR, HETROW, GAP = K_["KSTAR"], K_["HETROW"], K_["GAP"]
    steps = len(v["level"])
    out = np.zeros((1, steps))
    pr = {p: np.zeros(steps) for p in PROBES}
    tables = {}

    sm = 1.0 - math.exp(-1.0 / (0.015 * sr))
    r = 1.0 - TWO_PI * 10.0 / sr
    xd = math.exp(-1.0 / (0.006 * sr))
    CH = 32
    dtc = CH / sr

    # engine: targets t*, smoothed s*
    t_base, t_h, t_lon, t_K, t_gain, t_het = 220.0, -0.6, 0.0, 3.0, 0.35, 0.0
    t_bX = t_bY = t_shear = 0.0
    s_base, s_h, s_lon, s_K, s_gain, s_het = 220.0, -0.6, 0.0, 3.0, 0.0, 0.0
    s_bX = s_bY = s_shear = 0.0
    phi1 = phi2 = 0.0
    dcX = dcY = 0.0
    la, lb, pa, pb, xo = 1, 1, 1, 1, 0.0
    count = 0
    # singer
    stack = []
    st = 0.0
    pitch = math.log2(220.0); frm = pitch; to = pitch; gT0 = 0.0; gDur = 0.0
    noteT0 = 0.0; vibFrom = 0.0; amp = 0.0; gate = False; vel = 1.0; legatoStart = False
    kh = 1.0
    cc = 0
    ni = 0
    notes = list(notes)

    def vib_amt(vib, vdelay, t):
        u = (t - noteT0 - vdelay) / 0.45
        if u <= 0:
            return vibFrom
        if u >= 1:
            return vib
        return vibFrom + (vib - vibFrom) * u

    for i in range(steps):
        while ni < len(notes) and notes[ni][0] <= i:
            _, on, note, velo = notes[ni]
            ni += 1
            if on:
                legato = len(stack) > 0 and gate
                stack = [x for x in stack if x != note]
                stack.append(note)
                go_note, go_leg = note, legato
                vel = velo / 127.0
            else:
                top = stack[-1] if stack else -1
                stack = [x for x in stack if x != note]
                if not stack:
                    gate = False
                    continue
                if note != top:
                    continue
                go_note, go_leg = stack[-1], True
            # _go
            tgt = math.log2(440.0) + (go_note - 69) / 12.0
            if go_leg:
                big = abs(tgt - pitch) * 12.0 >= 5.0
                vibFrom = vib_amt(v["vib"][i], v["vib_delay"][i], st) * 0.35
                frm = pitch; to = tgt; gT0 = st; gDur = v["leap"][i] if big else v["glide"][i]
            else:
                frm = to = pitch = tgt; gDur = 0.0; vibFrom = 0.0
            noteT0 = st; legatoStart = go_leg; gate = True

        surf = int(v["surface"][i])
        if surf not in tables:
            tables[surf] = surface(surf).astype(np.float64).tolist()
        W = tables[surf]

        if cc == 0:   # the Singer's control step, once per 32 samples
            lk = int(v["lock"][i])
            a, b = LOCKS[lk]
            s = a + b
            if gDur > 0 and st < gT0 + gDur:
                pitch = frm + (to - frm) * (st - gT0) / gDur
            else:
                pitch = to
            since = st - noteT0
            cents = 0.0
            if not legatoStart and since < 0.08:
                cents += v["scoop"][i] * (1.0 - since / 0.08)
            cents += vib_amt(v["vib"][i], v["vib_delay"][i], st) * math.sin(TWO_PI * v["vib_rate"][i] * st)
            hz = 2.0 ** (pitch + cents / 1200.0)
            kh = KSTAR[surf * 10 + lk]
            base = hz * s / (2.0 * kh)
            h = (a - b) / s
            gp = GAP[lk]
            letgo = v["let_go"][i] > 0.5
            K = 0.0 if (letgo or a == 0) else min(v["grip"][i], 0.4 * gp * base)
            dlt = 0.0
            if a > 0:
                if letgo:
                    dlt = v["drift"][i]
                elif v["slip"][i] > 0:
                    dlt = math.sqrt(v["slip"][i] * v["slip"][i] + (s * K) * (s * K))
            h += min(dlt / (base * s), 0.45 * gp)
            target = vel * (1.0 + v["swell"][i] * min(1.0, since / 1.5)) if gate else 0.0
            tau = v["attack"][i] if gate else v["release"][i] / 4.0
            amp += (target - amp) * (1.0 - math.exp(-dtc / tau))
            t_base = base; t_h = h; t_K = K; t_lon = v["lon"][i]; t_het = v["het"][i]
            t_gain = v["level"][i] * amp
            t_bX = v["bend_x"][i]; t_bY = v["bend_y"][i]; t_shear = v["shear"][i]

        # the engine, one sample
        s_base += (t_base - s_base) * sm; s_h += (t_h - s_h) * sm; s_K += (t_K - s_K) * sm; s_gain += (t_gain - s_gain) * sm
        s_bX += (t_bX - s_bX) * sm; s_bY += (t_bY - s_bY) * sm; s_shear += (t_shear - s_shear) * sm; s_het += (t_het - s_het) * sm
        dl = t_lon - s_lon
        dl -= math.floor(dl + 0.5)
        s_lon += dl * sm
        s_lon -= math.floor(s_lon)
        if (count & 31) == 0:
            w1 = s_base * (1.0 - s_h); w2 = s_base * (1.0 + s_h)
            best = 1e9; na, nb = la, lb
            for ra, rb in RATIOS:
                ks = abs(rb * w2 - ra * w1) / (ra + rb)
                if ks < best:
                    best = ks; na, nb = ra, rb
            if na != la or nb != lb:
                pa, pb, xo = la, lb, 1.0
            la, lb = na, nb
        count += 1
        w1 = s_base * (1.0 - s_h); w2 = s_base * (1.0 + s_h)
        c = s_K * math.sin(TWO_PI * (lb * phi2 - la * phi1))
        phi1 += (w1 + c) / sr; phi2 += (w2 - c) / sr
        phi1 -= math.floor(phi1); phi2 -= math.floor(phi2)
        p1 = phi1; p2 = phi2 + s_lon; p2 -= math.floor(p2)
        if abs(s_bX) > 1e-6: p1 = bend(p1, s_bX)
        if abs(s_bY) > 1e-6: p2 = bend(p2, s_bY)
        if abs(s_shear) > 1e-6:
            p2 += s_shear * math.sin(TWO_PI * p1); p2 -= math.floor(p2)
        if p1 >= 1: p1 = 0.0
        if p2 >= 1: p2 = 0.0
        y = lerp2(W, p1, p2)
        if s_het > 1e-6:
            hr = HETROW[surf]
            u = lb * phi2 - la * phi1; u -= math.floor(u)
            if u >= 1: u = 0.0
            g = lerp2(W, u, hr)
            if xo > 1e-4:
                uo = pb * phi2 - pa * phi1; uo -= math.floor(uo)
                if uo >= 1: uo = 0.0
                g = g * (1.0 - xo) + lerp2(W, uo, hr) * xo
                xo *= xd
            y += s_het * g
        dcY = y - dcX + r * dcY; dcX = y
        out[0, i] = math.tanh(dcY * s_gain * 1.4) / 1.4

        # what the CRT reads
        delta = lb * w2 - la * w1
        kst = abs(delta) / (la + lb)
        locked = s_K >= kst
        pr["p1"][i] = p1; pr["p2"][i] = p2; pr["lock_a"][i] = la; pr["lock_b"][i] = lb
        pr["locked"][i] = 1.0 if locked else 0.0
        pr["beat"][i] = 0.0 if locked else math.sqrt(delta * delta - ((la + lb) * s_K) ** 2)
        pr["heard"][i] = 2.0 ** pitch; pr["amp"][i] = amp; pr["k"][i] = kh; pr["h"][i] = s_h

        cc += 1
        if cc == CH:
            cc = 0
            st += dtc
    return dict(out=out, probes=pr)
