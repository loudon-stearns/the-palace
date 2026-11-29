"""point.py kind value — one crowd at one coupling: R, rate, and the spectrum's shape, to sweep/<kind>-<value>.json"""
import json, os, sys, numpy as np
from crowd import hh, stage4, order_parameter, SR
kind, val = sys.argv[1], float(sys.argv[2]); n = int(sys.argv[3]) if len(sys.argv) > 3 else 32
y, on = (hh if kind == "hh" else stage4)(3.0, val, n=n)
R, f = order_parameter(on, int(1.5 * SR))
seg = y[int(1.5 * SR):]; seg = seg - seg.mean()
spec = np.abs(np.fft.rfft(seg * np.hanning(len(seg)))) ** 2
fr = np.fft.rfftfreq(len(seg), 1 / SR)
cent = float((fr * spec).sum() / spec.sum())
# the spectral envelope: power in third-octave bands from 50 Hz to 16 kHz, in dB re the total
edges = 50 * 2 ** (np.arange(0, 25.5) / 3)
bands = [float(10 * np.log10(spec[(fr >= a) & (fr < b)].sum() / spec.sum() + 1e-20)) for a, b in zip(edges[:-1], edges[1:])]
os.makedirs("sweep", exist_ok=True)
json.dump(dict(kind=kind, value=val, n=n, R=R, rate=f, centroid=cent, bands=bands), open(f"sweep/{kind}-{n}-{val:g}.json", "w"))
np.save(f"sweep/{kind}-{n}-{val:g}.npy", y.astype(np.float32))
print(kind, n, val, round(R, 3), round(f, 2), round(cent))
