"""walk.py — 24 s through the real plugin (harness, plugin mode): the two axes the map found,
one at a time, on one crowd of 128 holding A2. Even level on, as you would play it.
  0–6 s    Tightness 0.4 → 1.6 at Spike width 1: hiss becomes a tone (agreement moves; brightness dips at the lock)
  6–12 s   locked, Spike width 3 → 0.5 (it leans out to 3 over the last 0.4 s before): dark to bright, agreement does not move at all
  12–18 s  still bright, Tightness 1.6 → 0.4: the tone falls back into bright hiss
  18–24 s  locked again at width 1, Spread 0.05 → 0.4: the tone roughens as drifters leave the lock
  python3 check/timbre/walk.py   (writes proofs/timbre-walk.wav and check/timbre/walk.json)"""
import importlib.util, json, shutil, subprocess, tempfile
from pathlib import Path
import numpy as np
root = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("verify", root.parents[1] / "VST Template" / "machinery" / "tools" / "verify.py")
V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
h = V.find_harness(root); SR = 44100
tb = json.loads(subprocess.run([str(h), "params"], check=True, capture_output=True, text=True).stdout)
SECS = 24.0
def ramp(tt, a, b, t0, t1): return a + (b - a) * np.clip((tt - t0) / (t1 - t0), 0, 1)
def tight(tt):
    return np.where(tt < 6, ramp(tt, 0.4, 1.6, 0.5, 5.5), np.where(tt < 12, 1.6, np.where(tt < 18, ramp(tt, 1.6, 0.4, 12.5, 17.5), 1.6)))
def width(tt):
    return np.where(tt < 6, ramp(tt, 1.0, 3.0, 5.6, 6.0), np.where(tt < 12, ramp(tt, 3.0, 0.5, 6.5, 11.5), np.where(tt < 18, 0.5, 1.0)))
def spread(tt):
    return np.where(tt < 18, 0.1, ramp(tt, 0.05, 0.4, 18.5, 23.5))
steps = int(SECS * SR); t = np.arange(steps) / SR
path = dict(name="walk", secs=SECS, notes=[(0.0, 23.4, 45, 100)],
            values=dict(voices=0, size=2, tight=tight, width=width, spread=spread, release=0.5))
rows_in, ev, work = V.param_rows(tb, path, t), V.note_events(path, SR), Path(tempfile.mkdtemp())
# the plugin's own audio only, the probes cut off. The harness writes every probe after the audio,
# ~1 GB for 24 s; on 2026-11-29 the disk had less free than that, so run_harness failed on the
# truncated file. Agreement for each stretch is read from the map (timbre-map.json) instead
pf, of, nf = work / "_p.f64", work / "_p.bin", work / "_n.f64"
rows_in.astype("<f8").tofile(pf)
np.asarray([[a, 1.0 if on else 0.0, n, v] for a, on, n, v in ev], dtype="<f8").tofile(nf)
subprocess.run([str(h), "plugin", str(steps), repr(float(SR)), str(pf), str(of), "--notes", str(nf)], check=True)
y = np.frombuffer(of.read_bytes()[:4 * steps], "<f4").astype(np.float64)
V.write_wav(root / "proofs" / "timbre-walk.wav", y[None, :], SR)
shutil.rmtree(work)
rows = []
for c in np.arange(0.5, 23.5, 0.5):
    i0, i1 = int((c - 0.25) * SR), int((c + 0.25) * SR); seg = y[i0:i1]
    X = np.abs(np.fft.rfft(seg * np.hanning(len(seg)))) ** 2; f = np.fft.rfftfreq(len(seg), 1 / SR)
    rows.append(dict(t=float(c), centroid=round(float((X * f).sum() / X.sum())),
                     tight=round(float(tight(c)), 2), width=round(float(width(c)), 2), spread=round(float(spread(c)), 2)))
(Path(__file__).parent / "walk.json").write_text(json.dumps(dict(peak_dbfs=round(float(20 * np.log10(np.abs(y).max())), 2), trace=rows), indent=1))
for x in rows[::2]: print(x)
