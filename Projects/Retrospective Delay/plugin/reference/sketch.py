"""sketch.py — Retrospective Delay, the numpy sketch the plugin is checked against.

The séance from the portal (stage-5-portal/portal.codebox), one sample at a time,
in the order Algorithm.h runs it. One measure of tape, always listening:

  * the write head counts its own samples round one 4/4 measure at the Tempo knob;
  * while you play, the tape listens and takes in what you play; in silence it
    holds, writing down what it already has, so the last measure keeps coming back
    (silence keeps). The switch is a 5 ms crossfade both ways (Loudon, 2026-10-15);
  * the read head trails by a quarter, a half or a whole measure; a new lag moves the
    idle of two heads and fades over to it in 30 ms, so a re-lag never clicks;
  * READ FIRST, then write: at a whole-measure lag the read slot is the write slot,
    and reading first hears one measure ago, not now;
  * Speed (2026-11-03): the read heads run at their own rate, so the past comes back
    slower and lower, faster and higher, or backwards. Each head keeps how far behind
    the planchette it sits, in measures; at Speed 1 that never moves. A moving head
    fades out over the last 5 ms before it crosses the planchette (where now meets a
    measure ago), and fades as it stalls near Speed 0. When Speed comes home to 1 the
    drifted head fades back onto the lag, so the ghost lands on the beat again;
  * Wear (2026-11-21), the dub tape loop: while the tape holds, each pass of the
    planchette re-records the measure through a little tape (a low-pass that closes
    as Wear rises, a soft saturation, a small loss), so a held ghost darkens and fades
    lap by lap and fresh playing writes it bright again. At Wear 0 nothing changes;
  * On cue (2026-11-21), the delay's first ear for phrases: the tape keeps a coarse map
    of itself, 32 cells to the measure, each as loud as the loudest sample written there
    this lap. The phrase begins at the cell just after the longest quiet stretch on the
    ring. With On cue set, a ghost summoned from zero waits: it stays shut until the read
    head enters that cell, then opens over 5 ms, so the past comes back on its first
    note, still on the beat, instead of halfway through a word. Off, nothing changes;
  * the heads read between samples, linearly;
  * Summon (the one knob) multiplies the ghost on its way OUT of the tape, so turning
    it down hides the past without erasing it.

What changed from the codebox: stereo (a tape per side, one ear on both), the knob's
20 ms slew is now the wrapper's smoothing, the threshold is in dB, and a Dry switch
for a send. Probes are what the CRT draws from.

Contract: see VST Template/template/reference/sketch.py.
"""
import math

import numpy as np

LAGS = (0.25, 0.5, 1.0)          # quarter, half, whole measure
MIN_BPM = 30.0
PSCALE = 4.0                     # presence gain: a held phrase reads ~0.8
HOME = 1e-3                      # within this of 1, Speed is home
WEAR_HZ = 16000.0                # the wearing tape's low-pass at the lightest wear
WEAR_LOW = 0.08                  # closes by this at full wear (1280 Hz)
WEAR_LOSS = 0.08                 # level a lap loses at full wear (0.72 dB)
CELLS = 32                       # the tape's map of itself: cells to the measure
ARM = 0.02                       # Summon below this re-arms the cue


def at(t, pos, M):
    i = min(int(pos), M - 1)
    f = pos - i
    a = t[i]
    return a if f == 0.0 else a + (t[i + 1 if i + 1 < M else 0] - a) * f


def read_pos(w, lag, M):
    r = w - lag * M
    r = r - math.floor(r / M) * M
    return r - M if r >= M else r


def wrap(d):
    return d - 1.0 if d > 1.0 else (d + 1.0 if d < 0.0 else d)


def turns(a, b):
    d = abs(a - b)
    return min(d, 1.0 - d)


def phrase_start(pk, quiet):
    """The cell just after the longest run of quiet cells round the ring; -1 when the
    ring is all quiet or never quiet. A tie goes to the run that ends first from cell 0."""
    best = run = 0
    at_ = -1
    for k in range(2 * CELLS):
        if pk[k % CELLS] < quiet:
            run += 1
            if run > best and run <= CELLS:
                best = run
                at_ = (k + 1) % CELLS
        else:
            run = 0
    return -1 if best == 0 or best >= CELLS else at_


def tape_len(sr):
    return int(math.floor(sr * 240.0 / MIN_BPM + 0.5)) + 1


def render(v, sr, inputs=None, notes=()):
    gain, lag, bpm = v["gain"], v["lag"], v["bpm"]
    thresh_db, dry = v["thresh"], v["dry"]
    speed = v.get("speed")
    if speed is None:
        speed = np.ones(len(gain))
    wear = v.get("wear")
    if wear is None:
        wear = np.zeros(len(gain))
    cue = v.get("cue")
    if cue is None:
        cue = np.zeros(len(gain))
    steps = len(gain)
    xl, xr = inputs[0], inputs[1]
    T = tape_len(sr)
    tl = np.zeros(T)
    tr = np.zeros(T)
    out = np.zeros((2, steps))
    names = ("knob", "presence", "holding", "head", "lag", "level", "ghost", "speed", "wear", "cue", "door")
    pr = {k: np.zeros(steps) for k in names}

    rel = math.exp(-1.0 / (sr * 0.1))       # 100 ms release: is anyone playing?
    prel = math.exp(-1.0 / sr)              # 1 s release: presence on the tape
    grel = math.exp(-1.0 / (sr * 0.05))     # 50 ms release: the ghost's own level
    xstep = 1000.0 / (30.0 * sr)            # the two read heads, 30 ms
    lstep = 1000.0 / (5.0 * sr)             # the input crossfade, 5 ms both ways
    ducks = 0.005 * sr                      # a moving head fades over its last 5 ms

    w = 0
    env = listen = penv = genv = 0.0
    lag_a = lag_b = LAGS[int(lag[0])]
    last = int(lag[0])
    fade = target = 0.0
    duck = 1.0
    wl = wr = 0.0
    cellpk = np.zeros(CELLS)
    cell = -1
    cpk = 0.0
    start = -1
    waiting = cue[0] > 0.5 and gain[0] < ARM
    door = 0.0 if waiting else 1.0
    rprev = -1

    for n in range(steps):
        M = min(int(math.floor(sr * 240.0 / bpm[n] + 0.5)), T)
        if w >= M:
            w = 0
        li = int(lag[n])
        sp = 1.0 if abs(speed[n] - 1.0) < HOME else float(speed[n])
        home = sp == 1.0
        if home and li == last and fade == target and turns(lag_a if target < 0.5 else lag_b, LAGS[li]) > 1e-9:
            last = -1
        if li != last:
            if target < 0.5:
                lag_b = LAGS[li]
                target = 1.0
            else:
                lag_a = LAGS[li]
                target = 0.0
            last = li
        d = target - fade
        fade = fade + (xstep if d > xstep else (-xstep if d < -xstep else d))

        pa = read_pos(w, lag_a, M)
        pb = read_pos(w, lag_b, M)
        a0 = at(tl, pa, M)
        gl = a0 + (at(tl, pb, M) - a0) * fade
        a0 = at(tr, pa, M)
        gr = a0 + (at(tr, pb, M) - a0) * fade

        if not home or duck < 1.0:
            near = turns(lag_a if fade < 0.5 else lag_b, 0.0) * M
            want = 1.0 if home else min(1.0, near / ducks, abs(sp) * 20.0)
            d = want - duck
            duck = duck + (lstep if d > lstep else (-lstep if d < -lstep else d))
            gl *= duck
            gr *= duck
        # On cue: a ghost summoned from zero waits for the read head to reach the phrase's start.
        rc = min(int((pa if fade < 0.5 else pb) * CELLS / M), CELLS - 1)
        g = gain[n]
        if cue[n] <= 0.5:
            waiting = False
        elif g < ARM:
            waiting = True
        elif waiting and (start < 0 or (rc == start and rprev != start)):
            waiting = False
        rprev = rc
        d = (0.0 if waiting else 1.0) - door
        door = door + (lstep if d > lstep else (-lstep if d < -lstep else d))
        if not home:
            dd = (1.0 - sp) / M
            lag_a = wrap(lag_a + dd)
            lag_b = wrap(lag_b + dd)

        sl = float(xl[n])
        sr_ = float(xr[n])
        ax = max(abs(sl), abs(sr_))
        env = ax if ax > env else env * rel
        want = 1.0 if env > math.pow(10.0, thresh_db[n] / 20.0) else 0.0
        d = want - listen
        listen = listen + (lstep if d > lstep else (-lstep if d < -lstep else d))
        wv = float(wear[n])
        wc = 1.0 - math.exp(-2.0 * math.pi * WEAR_HZ * math.pow(WEAR_LOW, wv) / sr)
        wk = 1.0 + 2.0 * wv
        wloss = 1.0 - WEAR_LOSS * wv
        old = tl[w]
        wl = wl + wc * (old - wl)
        old = old + wv * (wloss * math.tanh(wk * wl) / wk - old)
        tl[w] = old + listen * (sl - old)
        old = tr[w]
        wr = wr + wc * (old - wr)
        old = old + wv * (wloss * math.tanh(wk * wr) / wk - old)
        tr[w] = old + listen * (sr_ - old)

        # the map: each cell as loud as the loudest sample written there this lap
        c = min(w * CELLS // M, CELLS - 1)
        if c != cell:
            cell = c
            cpk = 0.0
            start = phrase_start(cellpk, math.pow(10.0, thresh_db[n] / 20.0))
        cpk = max(cpk, abs(tl[w]), abs(tr[w]))
        cellpk[c] = cpk

        out[0, n] = dry[n] * sl + g * door * gl
        out[1, n] = dry[n] * sr_ + g * door * gr

        ga = max(abs(gl), abs(gr))
        penv = ga if ga > penv else penv * prel
        genv = ga if ga > genv else genv * grel
        pr["knob"][n] = g
        pr["presence"][n] = min(max(penv * PSCALE, 0.0), 1.0)
        pr["holding"][n] = 1.0 - listen
        pr["head"][n] = w / M
        pr["lag"][n] = lag_a + (lag_b - lag_a) * fade
        pr["level"][n] = env
        pr["ghost"][n] = genv * g * door
        pr["speed"][n] = sp
        pr["wear"][n] = wv
        pr["cue"][n] = (start / CELLS if start >= 0 else -1.0) if cue[n] > 0.5 else -1.0
        pr["door"][n] = door
        w = w + 1
        if w >= M:
            w = 0
    return dict(out=out, probes=pr)
