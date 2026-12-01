"""Asserts every number the level fix claims. Run: python3 level/check.py  (from the bundle)
Level means power (mean square), not loudness as the ear weighs it."""
import sys, json, math, numpy as np
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "plugin" / "reference")]
import gram as g
import sketch
C_old = g.C
TL, TR, BL, BR, _ = sketch.tables(); C_new = np.stack([TL, TR, BL, BR])
def below(C, u, v):
    G = C @ C.T / g.L; P = np.diag(G); w = g.w(u, v); return 10 * math.log10((w @ G @ w) / (w @ P))
grid = np.linspace(0, 1, 41)
ok = True
def claim(name, cond, val):
    global ok; ok &= bool(cond); print(("PASS " if cond else "FAIL ") + name + f"  ({val})")
claim("before: sine→saw midpoint sits 9.3 dB under the line", abs(below(C_old, .5, 0) + 9.28) < 0.05, round(below(C_old, .5, 0), 2))
worst_old = min(below(C_old, u, v) for u in grid for v in grid)
claim("before: the worst point is about 11 dB under", abs(worst_old + 11.12) < 0.05, round(worst_old, 2))
worst_new = min(below(C_new, u, v) for u in grid for v in grid)
claim("saw turned over: worst under 1.1 dB before any gain", worst_new > -1.1, round(worst_new, 2))
# the sketch's own gain (the one the plugin matches sample for sample) puts every blend on the line
m = sketch.Murmuration.__new__(sketch.Murmuration); m.G = sketch.gram(TL, TR, BL, BR)
err = 0.0; peak = 0.0
for u in grid:
    for v in grid:
        x = (np.stack(g.w(u, v)) @ C_new) * m.level(u, v); w = g.w(u, v)
        err = max(err, abs(10 * math.log10(np.mean(x ** 2) / (w @ np.diag(m.G)))))
        peak = max(peak, float(np.abs(x).max()))
claim("after: every blend on the 41×41 grid within 0.01 dB of the line", err < 0.01, f"{err:.2e} dB")
claim("after: no blend peaks above 1.12", peak < 1.12, round(peak, 3))
W = json.load(open(HERE / "walk.json"))
claim("the walk, now: 9.6 dB under the line at worst", abs(W["now"]["worst_below_line_db"] + 9.62) < 0.05, W["now"]["worst_below_line_db"])
claim("the walk, fixed: within 0.05 dB of the line", abs(W["flip+gram"]["worst_below_line_db"]) < 0.05 and W["flip+gram"]["worst_above_line_db"] < 0.05, W["flip+gram"]["worst_below_line_db"])
F = json.load(open(HERE / "first-flight-ab.json"))
claim("First flight, melting again: swing narrows from 4.8 to 3.0 dB", F["melting again, 39–48 s"]["before_swing_db"] > 4.5 and F["melting again, 39–48 s"]["after_swing_db"] < 3.2, (F["melting again, 39–48 s"]["before_swing_db"], F["melting again, 39–48 s"]["after_swing_db"]))
claim("First flight: peak rises under 1 dB", F["peak_after_dbfs"] - F["peak_before_dbfs"] < 1.0, round(F["peak_after_dbfs"] - F["peak_before_dbfs"], 2))
print("ALL PASS" if ok else "SOME FAILED"); sys.exit(0 if ok else 1)
