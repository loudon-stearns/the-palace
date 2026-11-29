"""measure.py — which knob moves which part of the timbre? (cycle 21)
The plan's last move asks that the crowd's agreement be the thing you steer, and the page asks
whether coupling lines up with a dimension of timbre space. This holds A2 on one crowd of 128
through the real engine (harness, engine mode), Even level off so loudness is the crowd's own,
and sweeps Tightness against each of the other crowd knobs in turn: Life, Spread, Lumpiness and
Spike width. Each cell runs 4 s and is measured over its last 2 s:
  agree        mean of the crowd's agreement probe (0 scattered, 1 one voice)
  wander       its standard deviation (the surge)
  centroid     spectral centroid, Hz (brightness)
  harmonic     share of energy within 3 % of a harmonic of the crowd's pitch (tone vs hiss)
  flatness     spectral flatness, 0 a line spectrum, 1 white noise
  loud         RMS, dB
  python3 check/timbre/measure.py   (writes check/timbre/timbre-map.json)"""
import importlib.util, json, shutil, subprocess, tempfile
from pathlib import Path
import numpy as np
root = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("verify", root.parents[1] / "VST Template" / "machinery" / "tools" / "verify.py")
V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
h = V.find_harness(root); SR = 44100
tb = json.loads(subprocess.run([str(h), "params"], check=True, capture_output=True, text=True).stdout)
SECS, NOTE, F0 = 4.0, 45, 110.0
TIGHTS = [0.2, 0.4, 0.6, 0.8, 0.9, 1.0, 1.1, 1.2, 1.4, 1.7, 2.0, 2.5]
SWEEPS = {  # knob: values; the others held at the plugin's defaults
    "life": [0.0, 0.2, 0.4, 0.6],
    "spread": [0.05, 0.1, 0.2, 0.4],
    "lump": [0.0, 0.5, 1.0],
    "width": [0.5, 1.0, 2.0, 3.0],
}
steps = int(SECS * SR); t = np.arange(steps) / SR
work = Path(tempfile.mkdtemp())

def features(y, s, f0):
    seg = y[-2 * SR:]; sg = s[-2 * SR:]
    w = np.hanning(len(seg)); X = np.abs(np.fft.rfft(seg * w)) ** 2
    f = np.fft.rfftfreq(len(seg), 1 / SR)
    band = (f > 20) & (f < 16000); P, fb = X[band], f[band]
    cen = float((P * fb).sum() / P.sum())
    k = np.round(fb / f0); harm = (k >= 1) & (np.abs(fb - k * f0) < 0.03 * k * f0)
    flat = float(np.exp(np.mean(np.log(P + 1e-30))) / np.mean(P))
    return dict(agree=round(float(sg.mean()), 3), wander=round(float(sg.std()), 3),
                centroid=round(cen), harmonic=round(float(P[harm].sum() / P.sum()), 3),
                flatness=round(flat, 4), loud=round(float(10 * np.log10(np.mean(seg ** 2) + 1e-20)), 1))

out = []
for knob, vals in SWEEPS.items():
    for v in vals:
        for tt in TIGHTS:
            values = dict(voices=0, size=2, even=0.0, tight=tt); values[knob] = v
            path = dict(name="m", secs=SECS, values=values, notes=[(0.0, SECS, NOTE, 100)])
            r = V.run_harness(h, "engine", V.param_rows(tb, path, t), SR, None, V.note_events(path, SR), tb, work)
            f0 = float(np.median(r["probes"]["f0"][-2 * SR:])) or F0
            row = dict(knob=knob, value=v, tight=tt, f0=round(f0, 2), **features(r["out"][0], r["probes"]["v0s"], f0 if f0 > 20 else F0))
            out.append(row); print(row, flush=True)
shutil.rmtree(work)
(Path(__file__).parent / "timbre-map.json").write_text(json.dumps(out, indent=1))
