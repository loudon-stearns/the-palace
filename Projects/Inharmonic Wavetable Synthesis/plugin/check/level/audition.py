"""audition.py — the same held chord, the organ wall scanned slowly through its last
ten frames, played through the sketch twice: partial levels blended in a straight
line (the old law), then by power (the new). The C++ engine matches the sketch to
5e-8 of peak, so this is what the plugin plays. Writes level-old.wav, level-new.wav,
level-ab.wav (old then new), level-trace.json and level-trace.png.

Level here means power, not loudness as the ear weighs it."""
import json, sys, wave
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "reference"))
import sketch  # noqa: E402

SR, SECS = 44100, 10.0
T = int(SR * SECS); t = np.arange(T) / SR
A0, A1 = 0.80, 1.00                      # organ frames 37.6 .. 47, where the frames disagree most
v = dict(material=0, filing=0, bend=1.0, clock=0, speed=1.0, bpos=0.0, wall=0,
         apos=A0 + (A1 - A0) * t / SECS, decay=60.0, release=0.4, level=-12.0)
v = {k: (x if isinstance(x, np.ndarray) else np.full(T, float(x))) for k, x in v.items()}
notes = [(0, True, 45, 100), (0, True, 52, 90), (0, True, 61, 80),
         (int(9.6 * SR), False, 45, 0), (int(9.6 * SR), False, 52, 0), (int(9.6 * SR), False, 61, 0)]
notes.sort(key=lambda e: e[0])

new_law = sketch.pow_rows
def render(law):
    sketch.pow_rows = law
    y = sketch.render(v, SR, None, notes)
    return y["out"][0]
old = render(sketch.lerp_rows)
new = render(new_law)
sketch.pow_rows = new_law

def write(name, y, g):
    with wave.open(str(HERE / name), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(y * g, -1, 1) * 32767).astype(np.int16).tobytes())
g = 0.89 / max(np.abs(old).max(), np.abs(new).max())   # one gain for both, so the levels compare
write("level-old.wav", old, g); write("level-new.wav", new, g)
write("level-ab.wav", np.concatenate([old, np.zeros(int(0.8 * SR)), new]), g)

W = int(0.05 * SR); w0 = int(0.5 * SR); w1 = int(9.5 * SR)   # skip the attack and release
def trace(y):
    n = (w1 - w0) // W
    return [10 * np.log10(np.mean(y[w0 + i * W: w0 + (i + 1) * W] ** 2) + 1e-20) for i in range(n)]
to, tn = trace(old), trace(new)
ts = [0.5 + (i + 0.5) * 0.05 for i in range(len(to))]
frames = [(A0 + (A1 - A0) * s / SECS) * (sketch.NO - 1) for s in ts]
res = dict(secs=ts, organ_frame=frames, old_db=to, new_db=tn,
           old_ripple_db=float(max(to) - min(to)), new_ripple_db=float(max(tn) - min(tn)),
           mean_gain_db=float(np.mean(tn) - np.mean(to)), max_gain_db=float(max(np.subtract(tn, to))))
(HERE / "level-trace.json").write_text(json.dumps(res, indent=1))
print({k: round(x, 3) for k, x in res.items() if not isinstance(x, list)})

import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(10, 3.6), facecolor="#0a0a0f"); ax.set_facecolor("#12121a")
ax.plot(ts, to, color="#8a8aa0", lw=1.3, label="straight-line levels (before)")
ax.plot(ts, tn, color="#e8b84a", lw=1.6, label="power blend (now)")
for f in range(38, 48):
    s = (f / (sketch.NO - 1) - A0) / (A1 - A0) * SECS
    if 0.5 <= s <= 9.5: ax.axvline(s, color="#4a4a5e", lw=.6, ls=":")
ax.set_xlabel("seconds (dotted: the organ wall's frames)", color="#c8c8d8")
ax.set_ylabel("power, dB (50 ms)", color="#c8c8d8"); ax.tick_params(colors="#8a8aa0")
for s in ax.spines.values(): s.set_color("#4a4a5e")
ax.legend(facecolor="#12121a", edgecolor="#4a4a5e", labelcolor="#e8e8f0", loc="lower left")
ax.set_title("Piano A2 chord on the organ wall, A position 0.80 to 1.00 over 10 s", color="#e8e8f0", fontsize=11)
fig.tight_layout(); fig.savefig(HERE / "level-trace.png", dpi=130, facecolor=fig.get_facecolor())
