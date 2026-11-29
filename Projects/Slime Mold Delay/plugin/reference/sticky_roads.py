"""sticky_roads.py — why the roads hardly move once carved, and what would loosen them.

longbank.py (2026-11-29) found that after the mesh is carved, about eleven seconds in, the
dish almost never changes its roads again, whatever Feed, Clock or Budget say: one road
gained or lost in thirty seconds of music that changes. This probe runs only the dish (the
sketch's own band filters, Appetite and flow law; no delay network, since nothing the dish
decides depends on the network's sound), so a law constant can be changed and the same
forty seconds replayed in a few seconds.

First suspect was PULSE_FLOOR (every flake on a road pushes a quarter of its slow
envelope), then the ears (quiet flakes listen too). Neither: removing the floor barely
moves anything, and removing the ears freezes the roads harder. The lever is QEPS, the
flow under which a tube counts as idle and starts to starve. At the plugin's 0.015 a road
almost never falls under it; at 0.04 roads come and go with the music. Replayed against
the plugin's own renders, this probe's plugin's-law scores match longbank.py's to 0.02.

    python3 sticky_roads.py   -> prints one line per law, writes ../bank/sticky-roads.json
"""
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
import sketch                                    # noqa: E402
import longbank as L                             # noqa: E402

SR = 44100
V = dict(feed=1.0, flow=0.9, clock=1.0, budget=2.4, dish=0, cover=0, regen=1.0, dry=0.3, wet=1.0, appetite=0.6)


def band_energy(x):
    """The sketch's TPT state-variable bandpasses and 23 ms energy follower, per band."""
    E = []
    for fc in sketch.BAND_HZ:
        g = np.tan(np.pi * fc / SR); k = 1.0 / sketch.BAND_Q
        a1 = 1.0 / (1.0 + g * (g + k)); a2 = g * a1; a3 = g * a2
        ic1 = ic2 = 0.0
        out = np.empty(len(x))
        for i, xi in enumerate(x.tolist()):
            v3 = xi - ic2
            v1 = a1 * ic1 + a2 * v3
            v2 = ic2 + a2 * ic1 + a3 * v3
            ic1 = 2.0 * v1 - ic1; ic2 = 2.0 * v2 - ic2
            out[i] = k * v1
        ae = 1.0 - np.exp(-1.0 / (0.023 * SR))
        e, env = 0.0, np.empty(len(x))
        for i, s in enumerate((out * out).tolist()):
            e += ae * (s - e); env[i] = e
        E.append(env)
    return np.array(E)


def run(E, v):
    p = sketch.Plugin(SR)
    p.reset(v)
    food = [(p.dish.nx[n], p.dish.ny[n], p.dish.band[n]) for n in range(sketch.NMAX)
            if p.dish.alive[n] and p.dish.kind[n] == sketch.FOOD]
    nodes = [n for n in range(sketch.NMAX) if p.dish.alive[n] and p.dish.kind[n] == sketch.FOOD]
    road, share = [], []
    every = int(SR * L.STEP / (SR / sketch.TICK_HZ))
    acc, tick = 0.0, 0
    for i in range(E.shape[1]):
        acc += sketch.TICK_HZ / SR
        if acc < 1.0:
            continue
        acc -= 1.0
        p.now = i
        p.e = list(E[:, i])
        p.on_tick(v)
        tick += 1
        if tick % every == 0:
            d = p.dish
            touched = set()
            for t in range(d.thigh):
                if d.ts[t] == sketch.LIVE:
                    touched.add(d.ta[t]); touched.add(d.tb[t])
            road.append([n in touched for n in nodes])
            env = [d.env[n] for n in nodes]
            share.append([e / (sum(env) + 1e-12) for e in env])
    t = np.arange(1, len(road) + 1) * L.STEP
    road, share = np.array(road), np.array(share)
    k = t >= 11
    return dict(flips_after_11s=int(np.abs(np.diff(road[k].astype(int), axis=0)).sum()),
                score=L.follow_score(share, road)[0],
                time_on_road=[round(float(r), 2) for r in road[k].mean(0)],
                bands=[int(sketch.BAND_HZ[b]) for _, _, b in food])


LAWS = [  # (name, PULSE_FLOOR, EAR, QEPS); the first is the plugin's law
    ("plugin's law", 0.25, 0.02, 0.015),
    ("no floor", 0.0, 0.02, 0.015),
    ("no ears", 0.25, 10.0, 0.015),
    ("prune at 0.04", 0.25, 0.02, 0.04),
]


def main():
    out = {}
    for src in L.SOURCES:
        E = band_energy(L.load(src, int(SR * L.SECS)))
        for name, floor, ear, qeps in LAWS:
            for a in (0.6, 0.0):
                sketch.PULSE_FLOOR, sketch.EAR, sketch.QEPS = floor, ear, qeps
                r = run(E, dict(V, appetite=a))
                key = f"{src} · {name} · appetite {a:g}"
                out[key] = r
                print(key, json.dumps(r))
    sketch.PULSE_FLOOR, sketch.EAR, sketch.QEPS = LAWS[0][1:]
    (HERE.parent / "bank/sticky-roads.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
