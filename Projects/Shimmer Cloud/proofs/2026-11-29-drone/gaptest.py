"""gaptest.py — is the drone edge a fixed spread, or set by how often the music plays?
The same phrase three times at 2.5 s and at 5 s apart, Tail 2 s, the swing measured over
the second and third phrases. Writes gap.json as each cell lands."""
import json, sys
from multiprocessing import Pool
import numpy as np
import sweep
SR = sweep.SR
GAPS = [1.25, 2.5, 5.0]
SP = [600., 1000., 1500., 2000., 3000., 5000.]
def run(a):
    gap, sp = a; secs = 3 * gap + 4.0; n = int(secs * SR)
    ph = sweep.paths._phrase(); x = np.zeros(n)
    for k in range(3):
        s = int(k * gap * SR); x[s:s + len(ph)] += ph
    v = {k: np.full(n, float(y)) for k, y in dict(sweep.BASE, spread=sp, tail=2.).items()}
    o = sweep.sketch.render(v, SR, np.vstack([x, x]))["out"]
    r = dict(gap_s=gap, spread_ms=sp, swing_db=round(sweep.swing(o, gap, 3 * gap), 1))
    print(r, flush=True); return r
if __name__ == "__main__":
    with Pool(9) as p: R = p.map(run, [(g, s) for g in GAPS for s in SP])
    open(sweep.HERE / "gap.json", "w").write(json.dumps(R, indent=1))
    for g in GAPS: print(g, [r["swing_db"] for r in R if r["gap_s"] == g])
