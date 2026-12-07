"""measure.py — how much power a straight-line blend of partial levels loses
between two adjacent frames, on every table Bent Line plays. Run before and
after the change: `python3 measure.py [--law linear|power]`.

Level here means power (the sum of squared partial amplitudes), not loudness
as the ear weighs it. The partials sit at different frequencies, so their
powers add; the straight line between the two frames' powers is the target.
"""
import json, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "reference"))
import sketch as S  # noqa: E402

LAW = sys.argv[sys.argv.index("--law") + 1] if "--law" in sys.argv else "linear"
TS = np.linspace(0, 1, 101)
INNER = slice(5, 96)   # worst case read over t in 0.05..0.95: a fade to silence
                       # makes the ratio blow up at the very end, which is not a blend error


def blend(a, b, t):
    if LAW == "power":
        return np.sqrt((1 - t) * a * a + t * b * b)
    return a * (1 - t) + b * t


def pair_loss(a, b):
    pa, pb = (a * a).sum(), (b * b).sum()
    if pa + pb < 1e-12:
        return 0.0, 0.0
    db = [10 * np.log10(max((blend(a, b, t) ** 2).sum(), 1e-30) / ((1 - t) * pa + t * pb)) for t in TS]
    return db[50], min(db[INNER])


rows = {}
def table(name, frames):
    mids, worst = [], []
    for f in range(len(frames) - 1):
        m, w = pair_loss(frames[f], frames[f + 1])
        mids.append(m); worst.append(w)
    rows[name] = dict(median_mid_db=float(np.median(mids)), worst_db=float(min(worst)),
                      worst_pair=int(np.argmin(worst)))

table("organ wall (48 frames)", S.ORGAN)
for m, name in enumerate(S.MATERIALS):
    for fil, fn in enumerate(["rank", "nearest"]):
        table(f"{name} own, {fn}", S.OWN[m, fil])
        table(f"organ x {name} mask, {fn}", S.ORGAN * S.MASK[m, fil])

out = dict(law=LAW, rows=rows,
           worst=min(r["worst_db"] for r in rows.values()))
(HERE / f"loss-{LAW}.json").write_text(json.dumps(out, indent=1))
for k, r in rows.items():
    print(f"{k:42s} mid {r['median_mid_db']:+7.3f} dB   worst {r['worst_db']:+7.3f} dB (frames {r['worst_pair']}-{r['worst_pair']+1})")
print("worst anywhere:", round(out["worst"], 3), "dB")
