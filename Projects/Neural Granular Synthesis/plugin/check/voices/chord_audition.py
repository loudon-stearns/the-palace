"""chord_audition.py — 14 s through the real plugin (harness, plugin mode): four crowds of
128 on an A minor seventh, entering 0.6 s apart while Tightness climbs from 0.4 to 1.8
(10 % pacemakers, so the lock line is 1.11), held, then released together.
  python3 check/voices/chord_audition.py   (writes proofs/chord-climb-plugin.wav and check/voices/chord-climb.json)"""
import importlib.util, json, subprocess, tempfile
from pathlib import Path
import numpy as np
root = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("verify", root.parents[1] / "VST Template" / "machinery" / "tools" / "verify.py")
V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
h = V.find_harness(root); SR = 44100
tb = json.loads(subprocess.run([str(h), "params"], check=True, capture_output=True, text=True).stdout)
path = dict(name="chord-climb", secs=14.0,
            values=dict(voices=3, size=2, life=0.1, tight=lambda t: np.clip(0.4 + 1.4 * (t - 1.0) / 9.0, 0.4, 1.8)),
            notes=[(0.0, 12.5, 45, 110), (0.6, 11.9, 52, 95), (1.2, 11.3, 55, 90), (1.8, 10.7, 60, 100)])
steps = int(path["secs"] * SR); t = np.arange(steps) / SR
r = V.run_harness(h, "plugin", V.param_rows(tb, path, t), SR, None, V.note_events(path, SR), tb, Path(tempfile.mkdtemp()))
V.write_wav(root / "proofs" / "chord-climb-plugin.wav", r["out"], SR)
x = r["out"][0]; rows = []
for s in np.arange(0.5, 14.0, 0.5):
    i = int(s * SR); w = x[max(0, i - SR // 4):i]
    rows.append(dict(t=float(s), tight=round(float(np.clip(0.4 + 1.4 * (s - 1.0) / 9.0, 0.4, 1.8)), 3),
                     sync=[round(float(r["probes"][f"v{k}s"][i - 1]), 3) for k in range(4)],
                     rms_db=round(float(20 * np.log10(np.sqrt((w ** 2).mean()) + 1e-9)), 1)))
    print(rows[-1])
(Path(__file__).parent / "chord-climb.json").write_text(json.dumps(rows, indent=1))
print("peak dBFS", round(float(20 * np.log10(np.abs(x).max())), 2))
