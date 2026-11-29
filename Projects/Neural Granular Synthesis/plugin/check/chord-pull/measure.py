"""measure.py — where does each chord lock, with the chord pull off and on? (cycle 20)
Crowds of 128, 10 % pacemakers (alone, a crowd locks at Tightness 1.11). Tightness climbs
from 0.3 to 1.5 over 12 s with every note held from the start. A chord's lock point is the
Tightness at which its crowds' mean agreement first passes 0.6 and stays there for 0.5 s.
Runs the real engine through the harness (engine mode).
  python3 check/chord-pull/measure.py   (writes check/chord-pull/lock-points.json)"""
import importlib.util, json, subprocess, tempfile
from pathlib import Path
import numpy as np
root = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("verify", root.parents[1] / "VST Template" / "machinery" / "tools" / "verify.py")
V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
h = V.find_harness(root); SR = 44100
tb = json.loads(subprocess.run([str(h), "params"], check=True, capture_output=True, text=True).stdout)
SECS, T0, T1 = 12.0, 0.3, 1.5
CHORDS = [  # name, notes over A2, its simplest ratio
    ("octave", [45, 57], "2:1"), ("fifth", [45, 52], "3:2"), ("fourth", [45, 50], "4:3"),
    ("major sixth", [45, 54], "5:3"), ("major third", [45, 49], "5:4"), ("minor third", [45, 48], "6:5"),
    ("tritone", [45, 51], "none"), ("minor second", [45, 46], "none"),
    ("A major", [45, 49, 52], ""), ("A minor", [45, 48, 52], ""), ("A diminished", [45, 48, 51], ""),
    ("A, E, A, E (open)", [45, 52, 57, 64], ""), ("cluster A, B-flat, B", [45, 46, 47], ""),
]
PULLS = [0.0, 0.5, 1.0]
work = Path(tempfile.mkdtemp())
steps = int(SECS * SR); t = np.arange(steps) / SR
tight = T0 + (T1 - T0) * t / SECS
out = []
for name, notes, ratio in CHORDS:
    row = dict(chord=name, notes=notes, ratio=ratio)
    for c in PULLS:
        path = dict(name="m", secs=SECS, values=dict(voices=3, size=2, life=0.1, tight=lambda tt: T0 + (T1 - T0) * tt / SECS, chord=c),
                    notes=[(0.0, SECS, n, 100) for n in notes])
        r = V.run_harness(h, "engine", V.param_rows(tb, path, t), SR, None, V.note_events(path, SR), tb, work)
        s = np.mean([r["probes"][f"v{k}s"] for k in range(len(notes))], axis=0)
        hold = int(0.5 * SR); lock = None
        above = s > 0.6
        # first sample from which the agreement stays above 0.6 for half a second
        run = np.convolve(above.astype(int), np.ones(hold, int), "valid")
        idx = np.nonzero(run == hold)[0]
        if len(idx): lock = round(float(tight[idx[0]]), 3)
        mid = s[(tight > 0.85) & (tight < 0.95)].mean()
        row[f"lock@{c}"] = lock
        row[f"agree@0.9,{c}"] = round(float(mid), 3)
    out.append(row); print(row, flush=True)
(Path(__file__).parent / "lock-points.json").write_text(json.dumps(out, indent=1))
