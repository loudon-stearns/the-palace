"""fit.py — dress the Stage-4 neuron as the Hodgkin-Huxley neuron, as well as its knobs allow.
One A2 cycle of each, scaled to the same height and lined up at the peak, compared point for
point; a random search then a local polish over the seven spike and membrane knobs."""
import json, math, numpy as np
SR = 44100
F0 = 110.0

def stage4_cycle(leak, spike, rise, peak, hyp, damp, refr, cycles=6):
    """The plugin's one neuron (sketch.py's per-neuron step, no crowd, no coupling)."""
    sr = SR
    spike_s = max(2.0, spike * 1e-3 * sr); rise_s = max(1.0, spike_s * rise); fall_s = max(1.0, spike_s - rise_s)
    refr_s = max(1.0, refr * 1e-3 * sr); lt = max(2.0, leak * 1e-3 * sr); a = 1 - 1 / lt
    period = sr / F0; thr = 1.0
    V, ph, t, vel, el, v0 = 0.0, 0, 0, 0.0, 0, 0.0
    out, fires = [], []
    for s in range(int(cycles * period) + 2):
        p = ph; nvel = 0.0
        if p == 0:
            m = max(1.0, period - (el - t) - 0.5); c = a ** m
            cv = V * a + (thr - v0 * c) / (lt * (1 - c))
            nV, nph = (thr, 1) if cv >= thr else (cv, 0)
        elif p == 1:
            nV = min(peak, V + (peak - thr) / rise_s); nph = 2 if t + 1 >= rise_s else 1
        elif p == 2:
            nV = max(hyp, V + (hyp - peak) / fall_s); nph = 3 if t + 1 >= fall_s else 2
        else:
            k = 1 / lt; acc = -k * V - damp * 2 * math.sqrt(k) * vel; rv = vel + acc; nV = V + rv
            nph = 0 if (t + 1 >= refr_s and V > hyp * 0.3) else 3
            if nph == 3: nvel = rv
        t = 0 if nph != p else t + 1; vel = nvel
        if p == 0 and nph == 1: fires.append(s); el = 0
        else: el += 1
        if p == 3 and nph == 0: v0 = nV
        V, ph = nV, nph; out.append(V)
    out = np.array(out); f = fires
    if len(f) < 4: return None
    return out[f[-3]:f[-2]]

def shape(c, n=400):
    c = np.interp(np.linspace(0, len(c), n, endpoint=False), np.arange(len(c)), c)
    c = (c - c.min()) / (c.max() - c.min() + 1e-12)
    return np.roll(c, n // 4 - int(np.argmax(c)))

KNOBS = dict(leak=(0.1, 50, "log"), spike=(0.1, 5, "log"), rise=(0.05, 0.95, "lin"), peak=(1.01, 3, "lin"),
             hyp=(-0.8, -0.01, "lin"), damp=(0.05, 2, "log"), refr=(0.1, 20, "log"))

def err(p, target):
    c = stage4_cycle(**p)
    if c is None or abs(len(c) - SR / F0) > 3: return 9.0
    return float(np.sqrt(np.mean((shape(c) - target) ** 2)))

def draw(rng):
    p = {}
    for k, (lo, hi, kind) in KNOBS.items():
        u = rng.random()
        p[k] = lo * (hi / lo) ** u if kind == "log" else lo + (hi - lo) * u
    return p

if __name__ == "__main__":
    hh = np.load("/tmp/hhcyc.npy"); target = shape(hh)
    rng = np.random.default_rng(7)
    best = None
    for _ in range(1500):
        p = draw(rng); e = err(p, target)
        if best is None or e < best[0]: best = (e, p)
    e, p = best
    step = 0.25
    for it in range(12):
        improved = False
        for k, (lo, hi, kind) in KNOBS.items():
            for d in (-1, 1):
                q = dict(p)
                q[k] = p[k] * (1 + step) ** d if kind == "log" else p[k] + d * step * (hi - lo) * 0.2
                q[k] = min(hi, max(lo, q[k]))
                eq = err(q, target)
                if eq < e: e, p, improved = eq, q, True
        if not improved: step *= 0.5
    default = dict(leak=5, spike=1, rise=0.3, peak=1.5, hyp=-0.2, damp=0.3, refr=1.5)
    res = dict(fit=p, fit_rms=e, default_rms=err(default, target))
    print(json.dumps(res, indent=1))
    json.dump(res, open("fit.json", "w"), indent=1)
    np.save("/tmp/s4cyc.npy", stage4_cycle(**p))
