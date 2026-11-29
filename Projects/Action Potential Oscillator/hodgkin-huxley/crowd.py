"""crowd.py — the two crowds side by side: 32 Hodgkin-Huxley neurons (hh.c) and 32 of the
plugin's Stage-4 neurons dressed as them (fit.json, through plugin/reference/sketch.py).
Same note, same rate spread, same pitch anchor, same pulse coupling through the share of
the crowd on its upstroke. Returns the crowd's mean voltage and every neuron's spike onsets."""
import json, os, subprocess, sys, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "plugin", "reference"))
import sketch

SR = 44100
N = 32
SPREAD = 0.1
T_C = 6.3

def hh(secs, K, n=N, f0=110.0, spread=SPREAD):
    raw = subprocess.run(["/tmp/apo_hh", str(secs), str(SR), str(n), str(T_C), str(f0), str(spread), str(K)],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.float32).reshape(-1, n + 1)
    return a[:, 0].astype(float), a[:, 1:] > 0.5

def stage4(secs, couple, n=N, f0=110.0, spread=SPREAD, knobs=None):
    knobs = knobs or json.load(open(os.path.join(HERE, "fit.json")))["fit"]
    size = {1: 0, 8: 1, 16: 2, 32: 3, 64: 4}[n]
    steps = int(secs * SR)
    v = dict(size=size, spread=spread, leakspread=0.0, thrspread=0.0, anchor=1.0, couple=couple,
             glide=0.001, attack=0.001, release=1.0, velocity=0.0, even=0.0, level=0.0, **knobs)
    pv = {k: [float(x)] * steps for k, x in v.items()}
    cr = sketch.Crowd(SR); cr.reset({k: x[0] for k, x in pv.items()})
    note = int(round(69 + 12 * np.log2(f0 / 440.0)))
    cr.note_on(note, 1.0); cr.f0s = cr.f0
    y = np.zeros(steps); on = np.zeros((steps, n), bool)
    for s in range(steps):
        prev = list(cr.ph)
        cr.step(pv, s)
        y[s] = sum(cr.V) / n
        for i in range(n):
            on[s, i] = prev[i] == 0 and cr.ph[i] == 1
    return y, on

def order_parameter(on, t0):
    """Kuramoto R from each neuron's own spike onsets, averaged over t >= t0; and the median rate."""
    n = on.shape[1]
    grid = np.arange(t0, on.shape[0], SR // 2000)
    z = np.zeros(len(grid), complex); rates = []
    for i in range(n):
        o = np.flatnonzero(on[:, i]); o = o[o >= t0 - SR // 4]
        if len(o) < 3: return 0.0, 0.0
        k = np.searchsorted(o, grid, side="right") - 1
        ok = (k >= 0) & (k < len(o) - 1)
        ph = np.zeros(len(grid)); ph[ok] = 2 * np.pi * (grid[ok] - o[k[ok]]) / (o[k[ok] + 1] - o[k[ok]])
        z += np.exp(1j * ph); rates.append(SR / np.median(np.diff(o[o >= t0])))
    return float(np.mean(np.abs(z / n))), float(np.median(rates))
