"""measure.py — does the Gating knob close the Hodgkin-Huxley gap? The Stage-4 crowd dressed
as the squid (../fit.json) at four states, Gating 0, 0.5 and 1, measured as ../point.py
measures: third-octave bands re the total, the centroid, the crowd's agreement. Compared
band by band with the saved squid crowds in ../sweep. Writes gating.json, and each crowd's
mean voltage to /tmp/apo_gating/ for audition.py."""
import json, os, sys, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, os.path.join(HERE, "..", "..", "plugin", "reference"))
import sketch
from crowd import order_parameter, SR

STATES = [("one neuron", 1, 0.0, "hh-1-0"), ("scattered", 32, 0.0, "hh-32-0"),
          ("pulling in", 32, 0.6, "hh-32-30"), ("locked", 32, 0.9, "hh-32-50")]
edges = 50 * 2 ** (np.arange(0, 25.5) / 3)
centres = np.sqrt(edges[:-1] * edges[1:])

def stage4(secs, couple, n, gating):
    knobs = json.load(open(os.path.join(HERE, "..", "fit.json")))["fit"]
    steps = int(secs * SR)
    v = dict(size={1: 0, 32: 3}[n], spread=0.1, leakspread=0.0, thrspread=0.0, anchor=1.0, couple=couple,
             glide=0.001, attack=0.001, release=1.0, velocity=0.0, even=0.0, level=0.0, gating=gating, **knobs)
    pv = {k: [float(x)] * steps for k, x in v.items()}
    cr = sketch.Crowd(SR); cr.reset({k: x[0] for k, x in pv.items()})
    cr.note_on(45, 1.0); cr.f0s = cr.f0
    y = np.zeros(steps); on = np.zeros((steps, n), bool)
    for s in range(steps):
        prev = list(cr.ph)
        cr.step(pv, s)
        y[s] = sum(cr.W) / n
        for i in range(n):
            on[s, i] = prev[i] == 0 and cr.ph[i] == 1
    return y, on

def shape(y):
    seg = y[int(1.5 * SR):]; seg = seg - seg.mean()
    spec = np.abs(np.fft.rfft(seg * np.hanning(len(seg)))) ** 2
    fr = np.fft.rfftfreq(len(seg), 1 / SR)
    bands = [float(10 * np.log10(spec[(fr >= a) & (fr < b)].sum() / spec.sum() + 1e-20)) for a, b in zip(edges[:-1], edges[1:])]
    return bands, float((fr * spec).sum() / spec.sum())

os.makedirs("/tmp/apo_gating", exist_ok=True)
rows = []
for name, n, couple, hhname in STATES:
    hh = json.load(open(os.path.join(HERE, "..", "sweep", hhname + ".json")))
    hb = np.array(hh["bands"])
    for g in (0.0, 0.5, 1.0):
        y, on = stage4(3.0, couple, n, g)
        np.save(f"/tmp/apo_gating/{n}-{couple:g}-{g:g}.npy", y.astype(np.float32))
        R, rate = order_parameter(on, int(1.5 * SR))
        bands, cent = shape(y); b = np.array(bands)
        lo, hi = (centres > 100) & (centres < 1600), centres > 2000
        rows.append(dict(state=name, gating=g, R=round(R, 3), rate=round(rate, 2), centroid=round(cent),
                         centroid_hh=round(hh["centroid"]),
                         worst_gap_below_1600_db=round(float(np.max(np.abs(b[lo] - hb[lo]))), 1),
                         mean_gap_above_2k_db=round(float(np.mean(b[hi] - hb[hi])), 1),
                         at_5k=round(float(np.interp(5000, centres, b))), at_5k_hh=round(float(np.interp(5000, centres, hb))),
                         bands=[round(x, 1) for x in bands], bands_hh=[round(x, 1) for x in hb]))
        r = rows[-1]; print(name, g, r["R"], r["centroid"], r["centroid_hh"], r["worst_gap_below_1600_db"], r["mean_gap_above_2k_db"], r["at_5k"], r["at_5k_hh"])
json.dump(dict(note="A2, rate spread 10 %, Stage-4 knobs fitted to the squid (../fit.json); gaps are Stage-4 minus Hodgkin-Huxley, dB re each one's total",
               centres_hz=[round(float(c)) for c in centres], rows=rows), open(os.path.join(HERE, "gating.json"), "w"), indent=1)
