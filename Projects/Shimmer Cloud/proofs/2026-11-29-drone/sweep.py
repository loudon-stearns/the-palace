"""sweep.py — where shimmer turns to drone. Renders the phrase three times, 2.5 s apart,
through reference/sketch.py (which the plugin matches sample for sample) over a grid of
Spread x Tail at 256 lenses, and measures how much the wet level still moves while the
phrases play: the level's swing, 10th to 90th percentile of its 50 ms level, from 2.5 s
to 8 s, floored 50 dB under the take's own peak so the dry's silences don't read as -180 dB. A cloud that follows the phrasing swings; a drone holds still. Writes one json
per cell as it lands (cells/), so a killed run keeps what it measured.
Run: /usr/local/bin/python3 sweep.py [grid|takes]"""
import json, sys, wave
from multiprocessing import Pool
from pathlib import Path
import numpy as np
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[1] / "plugin" / "reference"))
import sketch, paths
SR = 44100
SECS = 12.0
SPREADS = [30., 100., 300., 600., 1000., 1500., 2000., 3000., 5000., 8000.]
TAILS = [0.5, 2., 8., 30., 60.]
BASE = {"spread": 300., "bend": .7, "lenses": 4, "drift": 3., "interval": 0., "tail": 3., "mix": 100.}

def phrases():
    a = paths._phrase(); n = int(SECS * SR); x = np.zeros(n)
    for k in range(3):
        s = int(k * 2.5 * SR); x[s:s + len(a)] += a
    return np.vstack([x, x])

def level(m, hop=0.05):
    h = int(hop * SR); n = len(m) // h
    e = np.sqrt(np.mean(m[:n * h].reshape(n, h) ** 2, axis=1))
    return 20 * np.log10(np.maximum(e, 1e-9))

def swing(o, a=2.5, b=8.0):
    L = level(o.mean(0)); L = np.maximum(L, L.max() - 50.0)[int(a / .05):int(b / .05)]
    return float(np.percentile(L, 90) - np.percentile(L, 10))

def write(p, a):
    a = np.clip(a, -1, 1); x = (a.T * 32767).astype(np.int16)
    with wave.open(str(p), "wb") as f:
        f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes(x.tobytes())

def cell(args):
    sp, tl, save = args
    p = HERE / "cells" / f"{sp:g}_{tl:g}.json"
    if p.exists() and not save:
        return json.loads(p.read_text())
    n = int(SECS * SR)
    v = {k: np.full(n, float(x)) for k, x in dict(BASE, spread=sp, tail=tl).items()}
    o = sketch.render(v, SR, phrases())["out"]
    L = level(o.mean(0))
    r = dict(spread_ms=sp, tail_s=tl, swing_db=round(swing(o), 1),
             level_db=[round(float(x), 1) for x in np.maximum(L, L.max() - 50.0)])
    p.write_text(json.dumps(r))
    if save:
        o = o * (0.12 / np.sqrt(np.mean(o ** 2))); o *= min(1.0, 0.95 / np.max(np.abs(o)))
        write(HERE / "takes" / f"{save}.wav", o)
    print({k: r[k] for k in ("spread_ms", "tail_s", "swing_db")}, flush=True)
    return r

TAKES = {  # name: (spread, tail)
    "a-cloud": (300., 2.), "b-edge": (1000., 8.), "c-over": (3000., 30.), "d-drone": (8000., 60.)}

if __name__ == "__main__":
    (HERE / "cells").mkdir(exist_ok=True)
    dry = phrases(); write(HERE / "takes" / "dry.wav", dry * 0.8)
    dsw = swing(dry); print("dry swing", round(dsw, 1))
    jobs = [(sp, tl, None) for sp in SPREADS for tl in TAILS]
    if sys.argv[1:] == ["takes"]:
        jobs = [(sp, tl, k) for k, (sp, tl) in TAKES.items()]
    with Pool(8) as pool:
        R = pool.map(cell, jobs)
    if sys.argv[1:] != ["takes"]:
        (HERE / "grid.json").write_text(json.dumps(dict(dry_swing_db=round(dsw, 1), base=BASE,
                                                        cells=R), indent=1))
