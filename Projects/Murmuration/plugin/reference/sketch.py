"""sketch.py — Murmuration as a plugin: a flock walks a 2D wavetable, every bird is a grain.

The reference the plugin is checked against (VST Template's contract: render(v, sr, inputs,
notes) -> dict(out, probes)). It is the browser instrument (Murmuration.html and its headless
twin, engine/murmur_engine.js) turned into something you play from a keyboard:

  THE FLOCK, 60 times a second. Reynolds separation / alignment / cohesion on a 920 x 520
  torus, Vicsek heading noise eta = 0.25 * Disorder^2 (so the order -> disorder knee sits near
  mid-knob), and the startle: an alarm each bird catches from its 7 nearest flockmates.
  Two predators can be in the field at once:
    the hawk   — held where Hawk X / Hawk Y put it, as present as Hunt says (drag on the screen);
    the strike — every note drops one on the flock's centre, as hard as Strike x velocity,
                 and it fades in about a third of a second, as the page's click did.

  READING ONE, GRAINS. Every bird is a grain voice reading the waveform under its (u, v):
  a bilinear blend of sine, saw, square and an inharmonic bell. Its pitch is the note, bent
  by how far its heading is from the flock's mean heading (Pitch spread is the width of that
  circle), plus a little Doppler. Its grain length follows how steady its course has been:
  steady birds sing long tonal grains, tumbling birds click. So an ordered flock is a unison
  on the note, and a melted one is a cluster of clicks: the phase transition is heard.

  READING TWO, THE PAD. The flock smoothed into a density over an 8 x 5 grid of cells; each
  cell is a Shepard pair (an octave apart) reading the waveform under it, as loud as the flock
  is thick there, at the pitch of the birds' local heading. A breathing pad.

  READING THREE, GESTURE, is the hawk and the strike above. Grains and Pad are two levels,
  so choosing a reading is a mix.

  HAND, THE WAGER'S CONTROL. With Hand on, the voices are fed by a cloud dialed by hand
  instead of the flock: what a good granular patch would do with the same knobs. Disorder
  sets how far each voice's heading strays from a common one, through the flock's own measured
  curve of order against Disorder (HAND_PHI, 64 birds at the defaults, 2026-11-19), so a held
  setting sits where the flock would settle. Each voice jitters on its own smooth random walk;
  Alignment sets how smooth (0.3 s x (1 + Alignment)), Cohesion how far it strays from its home
  (60 / (0.5 + Cohesion) px), and the whole sheet travels on the common heading. The strike and
  the hawk get an authored response: the strike's own envelope widens every voice's heading
  spread at once (velocity to spread, the classic patch), and voices near the strike or the hawk
  are pushed away and swell, with the flock's rise and decay. Nothing passes from voice to voice
  and nothing re-forms; when the envelope ends, the cloud is where it was.
  Separation does nothing here. The flock keeps flying underneath, so the switch is an A/B.

Played mono, last note priority, with glide. The flock runs between notes, silent, so a note
lands on a flock already in motion.

Parity with Algorithm.h: scalar maths uses `math` (the same libm the C++ calls), sqrt where
the page used hypot, fmod where it used %, and one seeded mulberry32 stream for the flock and
one for the grains. The grain and pad voices are vectorised across voices, never across time;
their sum over voices is the only operation done in a different order, and nothing feeds back
from it. The flock is chaotic, so after a few seconds two correct implementations part, and
the paths gate the rest on the order parameter.
"""
import math

import numpy as np

W, H = 920.0, 520.0
NR2 = 56.0 * 56.0
MAXS, MAXF = 3.0, 0.05
SEE_R, KNN = 150.0, 7
A_PASS, A_FLOOR, A_RISE, A_DECAY, DASH = 0.88, 0.2, 0.12, 0.985, 0.3
L = 2048
LMASK = L - 1
SIZES = (16, 32, 48, 64)
NMAX = 64
FGX, FGY = 8, 5
FNC = FGX * FGY
FSIG2 = 2.0 * 80.0 * 80.0
FSMOOTH = 0.85
TWO_PI = 2.0 * math.pi
SEED_FLOCK, SEED_GRAIN, SEED_HAND = 7, 1007, 107
# the flock's settled order phi, mean speed and speed spread at Disorder 0, 0.1, ... 1
# (64 birds, every other knob at its default, 30 s after 10 s of settling; 2026-11-19)
HAND_PHI = (0.965, 0.961, 0.949, 0.903, 0.840, 0.483, 0.358, 0.212, 0.145, 0.131, 0.131)
HAND_SP = (2.208, 2.170, 2.178, 2.025, 1.884, 1.602, 1.370, 1.140, 0.921, 0.767, 0.647)
HAND_SD = (0.453, 0.465, 0.473, 0.489, 0.487, 0.523, 0.495, 0.462, 0.402, 0.351, 0.302)
M32 = 0xFFFFFFFF


class Mulberry:
    def __init__(self, seed):
        self.a = seed & M32

    def __call__(self):
        self.a = (self.a + 0x6D2B79F5) & M32
        a = self.a
        t = ((a ^ (a >> 15)) * (1 | a)) & M32
        t = ((t + (((t ^ (t >> 7)) * (61 | t)) & M32)) & M32) ^ t
        return ((t ^ (t >> 14)) & M32) / 4294967296.0


def tables():
    TL, TR, BL, BR, HN = ([0.0] * L for _ in range(5))
    for i in range(L):
        ph = i / L
        t = ph * TWO_PI
        TL[i] = math.sin(t)
        TR[i] = 1.0 - 2.0 * ph      # falling, so its fundamental is in phase with the other three (level/, 2026-12-01)
        BL[i] = 1.0 if ph < 0.5 else -1.0
        BR[i] = 0.6 * math.sin(t) + 0.4 * math.sin(2.76 * t) + 0.28 * math.sin(5.4 * t) + 0.18 * math.sin(8.93 * t)
        HN[i] = 0.5 - 0.5 * math.cos(t)
    mx = 0.0
    for i in range(L):
        mx = max(mx, abs(BR[i]))
    for i in range(L):
        BR[i] = BR[i] / mx
    return [np.array(x) for x in (TL, TR, BL, BR, HN)]


def gram(TL, TR, BL, BR):
    # the corners' Gram matrix: each corner's samples times each other corner's, averaged, summed in order
    C = (TL, TR, BL, BR)
    G = [[0.0] * 4 for _ in range(4)]
    for a in range(4):
        for b in range(4):
            acc = 0.0
            for i in range(L):
                acc += float(C[a][i]) * float(C[b][i])
            G[a][b] = acc / L
    return G


def tor(ax, ay, bx, by):
    dx, dy = bx - ax, by - ay
    if dx > W * 0.5:
        dx -= W
    elif dx < -W * 0.5:
        dx += W
    if dy > H * 0.5:
        dy -= H
    elif dy < -H * 0.5:
        dy += H
    return dx, dy


def set_mag(x, y, m):
    n = math.sqrt(x * x + y * y)
    return (x / n * m, y / n * m) if n > 0 else (0.0, 0.0)


def limit(x, y, mx):
    n = math.sqrt(x * x + y * y)
    return (x / n * mx, y / n * mx) if (n > mx and n > 0) else (x, y)


def wrap_pi(d):
    return d - TWO_PI * math.floor((d + math.pi) / TWO_PI)


class Murmuration:
    def __init__(self, sr, v0):
        self.sr = sr
        self.TL, self.TR, self.BL, self.BR, self.HN = tables()
        self.G = gram(self.TL, self.TR, self.BL, self.BR)
        self.period = int(round(sr / 60.0))
        self.kgain = 1.0 - math.exp(-1.0 / (0.008 * sr))   # per-voice level, 8 ms
        self.kpad = 1.0 - math.exp(-1.0 / (0.03 * sr))     # pad cell levels, 30 ms
        self.grng = Mulberry(SEED_GRAIN)
        self.ph = np.zeros(NMAX)
        self.gp = np.zeros(NMAX)
        for i in range(NMAX):
            self.ph[i] = self.grng()
            self.gp[i] = self.grng()
        self.g = np.zeros(NMAX)
        self.gt = np.zeros(NMAX)
        self.ratio = np.ones(NMAX)
        self.ghz = np.full(NMAX, 40.0)
        self.u = np.full(NMAX, 0.5)
        self.vv = np.full(NMAX, 0.5)
        self.pl = np.zeros(NMAX)
        self.pr = np.zeros(NMAX)
        # pad: two oscillators per cell, [cell, hi/lo]
        self.cu = np.array([((c % FGX) + 0.5) / FGX for c in range(FNC)])
        self.cv = np.array([((c // FGX) + 0.5) / FGY for c in range(FNC)])
        self.cpl = np.array([math.cos(self.cu[c] * math.pi * 0.5) for c in range(FNC)])
        self.cpr = np.array([math.sin(self.cu[c] * math.pi * 0.5) for c in range(FNC)])
        self.pph = np.zeros((2, FNC))
        self.pph[1, :] = 0.5
        self.pg = np.zeros((2, FNC))
        self.pt = np.zeros((2, FNC))
        self.prat = np.ones((2, FNC))
        self.pc = [-1.0] * FNC
        self.fD, self.fHx, self.fHy, self.fA = ([0.0] * FNC for _ in range(4))
        self.ffirst = True
        self.count = 0
        self.f0, self.f0s, self.vel, self.env, self.gate = 110.0, 110.0, 0.0, 0.0, False
        self.held = []
        self.pending = 0.0
        self.sT, self.sx, self.sy = 0.0, W * 0.5, H * 0.5
        self.phi, self.hd = 0.0, 0.0
        self.n = 0
        self.seed_flock(SIZES[int(v0["birds"])])

    def seed_flock(self, n):
        self.n = n
        self.rng = Mulberry(SEED_FLOCK)
        self.x, self.y, self.vx, self.vy, self.nb, self.al, self.mx, self.my = ([0.0] * n for _ in range(8))
        for i in range(n):
            self.x[i] = self.rng() * W
            self.y[i] = self.rng() * H
            a = self.rng() * TWO_PI
            sp = 0.5 * MAXS + self.rng() * 0.5 * MAXS
            self.vx[i] = math.cos(a) * sp
            self.vy[i] = math.sin(a) * sp
            m = math.sqrt(self.vx[i] * self.vx[i] + self.vy[i] * self.vy[i])
            self.mx[i] = self.vx[i] / m
            self.my[i] = self.vy[i] / m
        self.ffirst = True
        self.seed_hand(n)

    # ── the hand-dialed cloud ─────────────────────────────────────────────────
    def gauss(self):
        u = 0.0
        while u == 0.0:
            u = self.hrng()
        return math.sqrt(-2.0 * math.log(u)) * math.cos(TWO_PI * self.hrng())

    def seed_hand(self, n):
        self.hrng = Mulberry(SEED_HAND)
        self.hhx, self.hhy, self.hz = [0.0] * n, [0.0] * n, []
        for i in range(n):
            self.hhx[i] = self.hrng() * W
            self.hhy[i] = self.hrng() * H
            self.hz.append([self.gauss(), self.gauss(), self.gauss(), self.gauss()])
        self.hH = self.hrng() * TWO_PI
        self.hzH, self.hCx, self.hCy = 0.0, 0.0, 0.0
        self.hdx, self.hdy, self.ha = [0.0] * n, [0.0] * n, [0.0] * n
        self.hX, self.hY = list(self.hhx), list(self.hhy)
        self.hVX = [math.cos(self.hH)] * n
        self.hVY = [math.sin(self.hH)] * n
        self.hNb = [0] * n

    def hand_frame(self, v, preds, st):
        n = self.n
        d = v["disorder"]
        f = d * 10.0
        i0 = min(9, int(math.floor(f)))
        fr = f - i0
        phiT = HAND_PHI[i0] + fr * (HAND_PHI[i0 + 1] - HAND_PHI[i0])
        spm = HAND_SP[i0] + fr * (HAND_SP[i0 + 1] - HAND_SP[i0])
        spsd = HAND_SD[i0] + fr * (HAND_SD[i0 + 1] - HAND_SD[i0])
        sig = math.sqrt(-2.0 * math.log(phiT))
        a = math.exp(-1.0 / (0.3 * (1.0 + v["align"]) * 60.0))
        k = math.sqrt(1.0 - a * a)
        R = 60.0 / (0.5 + v["cohere"])
        aH = math.exp(-1.0 / 120.0)
        self.hzH = aH * self.hzH + math.sqrt(1.0 - aH * aH) * self.gauss()
        self.hH = self.hH + 0.02 * self.hzH
        self.hCx = math.fmod(self.hCx + math.cos(self.hH) * spm + W, W)
        self.hCy = math.fmod(self.hCy + math.sin(self.hH) * spm + H, H)
        for i in range(n):
            z = self.hz[i]
            for q in range(4):
                z[q] = a * z[q] + k * self.gauss()
            bx = math.fmod(self.hhx[i] + self.hCx + R * z[0] + 2.0 * W, W)
            by = math.fmod(self.hhy[i] + self.hCy + R * z[1] + 2.0 * H, H)
            tdx = tdy = see = 0.0
            for (px, py, pT) in preds:
                dx, dy = tor(px, py, bx, by)
                dd = math.sqrt(dx * dx + dy * dy) + 1e-6
                if dd < 200.0:
                    gg = pT * (1.0 - dd / 200.0)
                    tdx += 90.0 * gg * dx / dd; tdy += 90.0 * gg * dy / dd
                if dd < SEE_R:
                    see = max(see, min(1.0, 1.6 * pT * (1.0 - dd / SEE_R)))
            self.hdx[i] += 0.15 * (tdx - self.hdx[i])
            self.hdy[i] += 0.15 * (tdy - self.hdy[i])
            if st:
                a0 = self.ha[i]
                self.ha[i] = a0 + A_RISE * (see - a0) if see > a0 else a0 * A_DECAY
            else:
                self.ha[i] = 0.0
            al = self.ha[i]
            hd = self.hH + (sig + 2.0 * self.sT + 1.5 * al) * z[3]
            sp = min(MAXS, max(0.0, spm + spsd * z[2])) * (1.0 + 0.8 * al)
            self.hX[i] = math.fmod(bx + self.hdx[i] + 2.0 * W, W)
            self.hY[i] = math.fmod(by + self.hdy[i] + 2.0 * H, H)
            self.hVX[i] = math.cos(hd) * sp
            self.hVY[i] = math.sin(hd) * sp
        for i in range(n):
            c = 0
            for j in range(n):
                if i == j:
                    continue
                dx, dy = tor(self.hX[i], self.hY[i], self.hX[j], self.hY[j])
                d2 = dx * dx + dy * dy
                if d2 > 0 and d2 < NR2:
                    c += 1
            self.hNb[i] = c

    # ── MIDI ──────────────────────────────────────────────────────────────────
    def note_on(self, note, vel):
        self.held = [h for h in self.held if h != note]
        if len(self.held) == 16:
            self.held = self.held[1:]
        self.held.append(note)
        self.f0 = 440.0 * math.pow(2.0, (note - 69) / 12.0)
        if not self.gate:
            self.f0s = self.f0
        self.vel = vel
        self.gate = True
        self.pending = max(self.pending, vel)

    def note_off(self, note):
        self.held = [h for h in self.held if h != note]
        if self.held:
            self.f0 = 440.0 * math.pow(2.0, (self.held[-1] - 69) / 12.0)
        else:
            self.gate = False

    # ── the flock, once a frame ───────────────────────────────────────────────
    def frame(self, v):
        n = SIZES[int(v["birds"])]
        if n != self.n:
            self.seed_flock(n)
        st = v["startle"] > 0.5
        d = v["disorder"]
        eta = 0.25 * d * d
        wsep, wali, wcoh = v["separate"], v["align"], v["cohere"]
        hand = v["hand"] > 0.5
        # the strike lands on the centre of whichever is playing (circular mean on the torus)
        if self.pending > 0.0:
            CX, CY = (self.hX, self.hY) if hand else (self.x, self.y)
            cx = sx = cy = sy = 0.0
            for i in range(n):
                ax = CX[i] / W * TWO_PI
                ay = CY[i] / H * TWO_PI
                cx += math.cos(ax); sx += math.sin(ax); cy += math.cos(ay); sy += math.sin(ay)
            self.sx = math.fmod(math.atan2(sx, cx) / TWO_PI + 1.0, 1.0) * W
            self.sy = math.fmod(math.atan2(sy, cy) / TWO_PI + 1.0, 1.0) * H
            self.sT = max(self.sT, v["strike"] * self.pending)
            self.pending = 0.0
        preds = []
        if v["hunt"] > 0.0:
            preds.append((v["hawk_x"] * W, v["hawk_y"] * H, v["hunt"]))
        if self.sT > 0.0:
            preds.append((self.sx, self.sy, self.sT))

        X, Y, VX, VY, AL = self.x, self.y, self.vx, self.vy, self.al
        nvx, nvy, nbn, na = [0.0] * n, [0.0] * n, [0] * n, [0.0] * n
        for i in range(n):
            bx, by, bvx, bvy = X[i], Y[i], VX[i], VY[i]
            sepX = sepY = aliX = aliY = cohX = cohY = 0.0
            cnt = 0
            kd = [math.inf] * KNN
            ka = [0.0] * KNN
            kx = [0.0] * KNN
            ky = [0.0] * KNN
            for j in range(n):
                if i == j:
                    continue
                dx, dy = tor(bx, by, X[j], Y[j])
                d2 = dx * dx + dy * dy
                if d2 > 0 and d2 < NR2:
                    sepX -= dx / d2; sepY -= dy / d2
                    aliX += VX[j]; aliY += VY[j]
                    cohX += dx; cohY += dy
                    cnt += 1
                if st and d2 > 0 and d2 < kd[KNN - 1]:
                    q = KNN - 1
                    while q > 0 and kd[q - 1] > d2:
                        kd[q] = kd[q - 1]; ka[q] = ka[q - 1]; kx[q] = kx[q - 1]; ky[q] = ky[q - 1]
                        q -= 1
                    kd[q] = d2; ka[q] = AL[j]; kx[q] = dx; ky[q] = dy
            ga, kS, kA, kC, spMax = 0.0, 1.0, 1.0, 1.0, MAXS
            upX = upY = 0.0
            if st:
                mxA = 0.0
                a0 = AL[i]
                for q in range(KNN):
                    if kd[q] == math.inf:
                        break
                    if ka[q] > mxA:
                        mxA = ka[q]
                    if ka[q] > a0:
                        upX += (ka[q] - a0) * kx[q]; upY += (ka[q] - a0) * ky[q]
                see = 0.0
                for (px, py, pT) in preds:
                    dx, dy = tor(px, py, bx, by)
                    dd = math.sqrt(dx * dx + dy * dy)
                    if dd < SEE_R:
                        see = max(see, min(1.0, 1.6 * pT * (1.0 - dd / SEE_R)))
                tgt = max(see, A_PASS * mxA if mxA > A_FLOOR else 0.0)
                a = a0 + A_RISE * (tgt - a0) if tgt > a0 else a0 * A_DECAY
                na[i] = a
                ga = a
                kS = 1.0 + 1.5 * a; kA = 1.0 - 0.5 * a; kC = 1.0 - 0.7 * a; spMax = MAXS * (1.0 + 0.8 * a)
            fx = fy = 0.0
            if cnt > 0:
                dx, dy = set_mag(sepX, sepY, MAXS)
                sx_, sy_ = limit(dx - bvx, dy - bvy, MAXF)
                fx += kS * wsep * sx_; fy += kS * wsep * sy_
                dx, dy = set_mag(aliX / cnt, aliY / cnt, MAXS)
                sx_, sy_ = limit(dx - bvx, dy - bvy, MAXF)
                fx += kA * wali * sx_; fy += kA * wali * sy_
                dx, dy = set_mag(cohX / cnt, cohY / cnt, MAXS)
                sx_, sy_ = limit(dx - bvx, dy - bvy, MAXF)
                fx += kC * wcoh * sx_; fy += kC * wcoh * sy_
            if st and ga > 0.02 and (upX != 0.0 or upY != 0.0):
                dx, dy = set_mag(-upX, -upY, spMax)
                sx_, sy_ = limit(dx - bvx, dy - bvy, MAXF * 3.0)
                fx += 3.0 * ga * sx_; fy += 3.0 * ga * sy_
            for (px, py, pT) in preds:
                dx, dy = tor(px, py, bx, by)
                dd = math.sqrt(dx * dx + dy * dy) + 1e-6
                if dd < 200.0:
                    gg = pT * (1.0 - dd / 200.0)
                    sx_, sy_ = set_mag(dx, dy, MAXS)
                    fx += 4.0 * gg * sx_; fy += 4.0 * gg * sy_
            nx, ny = bvx + fx, bvy + fy
            if st and ga > 0.02:
                m = math.sqrt(nx * nx + ny * ny)
                if m == 0.0:
                    m = 1.0
                nx += nx / m * DASH * ga; ny += ny / m * DASH * ga
            if eta > 0.0:
                ang = (self.rng() * 2.0 - 1.0) * eta * math.pi
                c, s = math.cos(ang), math.sin(ang)
                nx, ny = nx * c - ny * s, nx * s + ny * c
            nx, ny = limit(nx, ny, spMax)
            nvx[i] = nx; nvy[i] = ny; nbn[i] = cnt
        for i in range(n):
            VX[i] = nvx[i]; VY[i] = nvy[i]; self.nb[i] = nbn[i]
            AL[i] = na[i] if st else 0.0
            X[i] = math.fmod(X[i] + VX[i] + W, W)
            Y[i] = math.fmod(Y[i] + VY[i] + H, H)
        self.hand_frame(v, preds, st)
        if self.sT > 0.0:
            self.sT = max(0.0, self.sT - 0.045)
        NB = self.nb
        if hand:
            X, Y, VX, VY, AL, NB = self.hX, self.hY, self.hVX, self.hVY, self.ha, self.hNb

        # order parameter and mean heading
        hx = hy = 0.0
        for i in range(n):
            m = math.sqrt(VX[i] * VX[i] + VY[i] * VY[i])
            if m > 0:
                hx += VX[i] / m; hy += VY[i] / m
        self.phi = math.sqrt(hx * hx + hy * hy) / n
        self.hd = math.atan2(hy, hx)

        # reading one: each bird -> a grain voice
        spread, dop = v["spread"], v["doppler"]
        for i in range(n):
            m = math.sqrt(VX[i] * VX[i] + VY[i] * VY[i])
            if m == 0.0:
                m = 1.0
            semis = spread * wrap_pi(math.atan2(VY[i], VX[i]) - self.hd) / TWO_PI
            rdx, rdy = X[i] - W * 0.5, Y[i] - H * 0.5
            rd = math.sqrt(rdx * rdx + rdy * rdy) + 1e-6
            vrad = (VX[i] * rdx + VY[i] * rdy) / rd
            self.ratio[i] = math.pow(2.0, semis / 12.0) * (1.0 - 0.024 * dop * vrad)
            self.mx[i] = 0.93 * self.mx[i] + 0.07 * VX[i] / m
            self.my[i] = 0.93 * self.my[i] + 0.07 * VY[i] / m
            pers = min(1.0, math.sqrt(self.mx[i] * self.mx[i] + self.my[i] * self.my[i]))
            q = math.pow(pers, 6.0)
            self.ghz[i] = 4.0 + (1.0 - q) * 100.0
            self.gt[i] = (0.55 + 0.45 * min(1.0, NB[i] / 6.0)) * (1.0 + 1.5 * AL[i])
            u = X[i] / W
            self.u[i] = u
            self.vv[i] = Y[i] / H
            self.pl[i] = math.cos(u * math.pi * 0.5)
            self.pr[i] = math.sin(u * math.pi * 0.5)

        # reading two: the flock's density over the grid
        a = 0.0 if self.ffirst else FSMOOTH
        s2 = 0.0
        for c in range(FNC):
            x0, y0 = self.cu[c] * W, self.cv[c] * H
            dd = hx_ = hy_ = al = 0.0
            for i in range(n):
                dx, dy = X[i] - x0, Y[i] - y0
                if dx > W * 0.5:
                    dx -= W
                elif dx < -W * 0.5:
                    dx += W
                if dy > H * 0.5:
                    dy -= H
                elif dy < -H * 0.5:
                    dy += H
                k = math.exp(-(dx * dx + dy * dy) / FSIG2)
                m = math.sqrt(VX[i] * VX[i] + VY[i] * VY[i])
                if m == 0.0:
                    m = 1.0
                dd += k; hx_ += k * VX[i] / m; hy_ += k * VY[i] / m; al += k * AL[i]
            self.fD[c] = a * self.fD[c] + (1.0 - a) * dd
            self.fHx[c] = a * self.fHx[c] + (1.0 - a) * hx_
            self.fHy[c] = a * self.fHy[c] + (1.0 - a) * hy_
            self.fA[c] = a * self.fA[c] + (1.0 - a) * al
            s2 += self.fD[c] * self.fD[c]
        self.ffirst = False
        s = math.sqrt(s2)
        if s == 0.0:
            s = 1.0
        for c in range(FNC):
            amp = self.fD[c] / s * (1.0 + 1.5 * self.fA[c] / (self.fD[c] + 1e-9))
            pc = wrap_pi(math.atan2(self.fHy[c], self.fHx[c]) - self.hd) / TWO_PI + 0.5
            if self.pc[c] >= 0.0 and abs(pc - self.pc[c]) > 0.5:
                # crossing the top of the pitch circle relabels the Shepard pair: swap them
                for arr in (self.pph, self.pg):
                    t0 = arr[0, c]; arr[0, c] = arr[1, c]; arr[1, c] = t0
            self.pc[c] = pc
            co, sn = math.cos(math.pi * pc * 0.5), math.sin(math.pi * pc * 0.5)
            self.pt[0, c] = amp * co * co
            self.pt[1, c] = amp * sn * sn
            self.prat[0, c] = math.pow(2.0, pc - 0.5)
            self.prat[1, c] = math.pow(2.0, pc - 1.5)

    # ── one sample ────────────────────────────────────────────────────────────
    def read(self, ph, u, v):
        idx = ph * L
        i0 = idx.astype(np.int64)
        fr = idx - i0
        i1 = (i0 + 1) & LMASK
        TL, TR, BL, BR = self.TL, self.TR, self.BL, self.BR
        stl = TL[i0] + fr * (TL[i1] - TL[i0])
        st_ = TR[i0] + fr * (TR[i1] - TR[i0])
        sbl = BL[i0] + fr * (BL[i1] - BL[i0])
        sbr = BR[i0] + fr * (BR[i1] - BR[i0])
        top = stl + u * (st_ - stl)
        bot = sbl + u * (sbr - sbl)
        return (top + v * (bot - top)) * self.level(u, v)

    def level(self, u, v):
        # the Gram gain: holds the blend's power on the straight line between the corners' powers,
        # g = sqrt(sum w_i P_i / w^T G w); power, not loudness as the ear weighs it
        G = self.G
        w0 = (1.0 - u) * (1.0 - v); w1 = u * (1.0 - v); w2 = (1.0 - u) * v; w3 = u * v
        num = w0 * G[0][0] + w1 * G[1][1] + w2 * G[2][2] + w3 * G[3][3]
        den = (w0 * (w0 * G[0][0] + w1 * G[0][1] + w2 * G[0][2] + w3 * G[0][3])
               + w1 * (w0 * G[1][0] + w1 * G[1][1] + w2 * G[1][2] + w3 * G[1][3])
               + w2 * (w0 * G[2][0] + w1 * G[2][1] + w2 * G[2][2] + w3 * G[2][3])
               + w3 * (w0 * G[3][0] + w1 * G[3][1] + w2 * G[3][2] + w3 * G[3][3]))
        return np.sqrt(num / den)

    def step(self, v):
        if self.count == 0:
            self.frame(v)
        self.count += 1
        if self.count >= self.period:
            self.count = 0
        sr = self.sr
        inv = 1.0 / sr
        # glide and the amplifier
        self.f0s += (self.f0 - self.f0s) * (1.0 - math.exp(-1.0 / (v["glide"] * sr)))
        tgt = (0.3 + 0.7 * self.vel) if self.gate else 0.0
        tc = v["attack"] if tgt > self.env else v["release"]
        self.env += (tgt - self.env) * (1.0 - math.exp(-1.0 / (tc * sr)))
        base = self.f0s
        n = self.n
        # grains
        ph, gp = self.ph[:n], self.gp[:n]
        self.g[:n] += (self.gt[:n] - self.g[:n]) * self.kgain
        e_idx = gp * L
        e0 = e_idx.astype(np.int64)
        efr = e_idx - e0
        HN = self.HN
        env = HN[e0] + efr * (HN[(e0 + 1) & LMASK] - HN[e0])
        smp = self.read(ph, self.u[:n], self.vv[:n]) * env * self.g[:n]
        gl = float(np.sum(smp * self.pl[:n]))
        gr = float(np.sum(smp * self.pr[:n]))
        ph += base * self.ratio[:n] * inv
        ph -= (ph >= 1.0)
        gp += self.ghz[:n] * inv
        sh = v["shimmer"]
        for i in np.nonzero(gp >= 1.0)[0]:
            gp[i] -= 1.0
            ph[i] = (1.0 - sh) * ph[i] + sh * self.grng()
        norm = 0.7 / math.sqrt(max(1, n))
        gl *= norm
        gr *= norm
        # pad
        self.pg += (self.pt - self.pg) * self.kpad
        pl = pr = 0.0
        for j in (0, 1):
            s = self.read(self.pph[j], self.cu, self.cv) * self.pg[j]
            pl += float(np.sum(s * self.cpl))
            pr += float(np.sum(s * self.cpr))
            self.pph[j] += base * self.prat[j] * inv
            self.pph[j] -= (self.pph[j] >= 1.0)
        pl *= 0.7
        pr *= 0.7
        out_g = self.env * math.pow(10.0, v["level"] / 20.0)
        L_ = (gl * v["grains"] + pl * v["pad"]) * out_g
        R_ = (gr * v["grains"] + pr * v["pad"]) * out_g
        return L_, R_


def render(v, sr, inputs=None, notes=()):
    steps = len(next(iter(v.values())))
    m = Murmuration(sr, {k: a[0] for k, a in v.items()})
    out = np.zeros((2, steps))
    phi = np.zeros(steps)
    envp = np.zeros(steps)
    ev = list(notes)
    e = 0
    keys = list(v.keys())
    for i in range(steps):
        while e < len(ev) and ev[e][0] <= i:
            _, on, note, vel = ev[e]
            if on:
                m.note_on(int(note), vel / 127.0)
            else:
                m.note_off(int(note))
            e += 1
        vi = {k: v[k][i] for k in keys}
        out[0, i], out[1, i] = m.step(vi)
        phi[i] = m.phi
        envp[i] = m.env
    return dict(out=out, probes={"phi": phi, "env": envp})
