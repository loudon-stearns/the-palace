import numpy as np, itertools, json
from loop import run, measure
# ear-only: the plan is to stay on the old note; only hearing moves it.
# For each ear delay, the fastest PID that arrives with overshoot <= 5% of the jump.
grid = list(itertools.product([0, .1, .2, .4, .8, 1.6], [.5, 1, 2, 3, 4, 6, 8, 12, 16, 24, 32], [0, .005, .01, .02, .04]))
res = {}
for tau in [0.0, 0.05, 0.1, 0.15, 0.2]:
    best = None
    for kp, ki, kd in grid:
        m = measure(run(kp=kp, ki=ki, kd=kd, tau=tau, dur=5.0))
        if m["unstable"] or m["overshoot"] > 35 or not np.isfinite(m["arrive"]): continue
        if best is None or m["arrive"] < best[1]["arrive"]: best = ((kp, ki, kd), m)
    res[tau] = best; print(tau, best, flush=True)
json.dump({str(k): v for k, v in res.items()}, open("tune.json", "w"), indent=1)
