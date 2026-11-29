"""audition.py — 18 s through the real plugin (harness, plugin mode), twice: Chord pull on,
then the same notes with it off. Four crowds of 128, 10 % pacemakers, Tightness held at
TIGHT, under the line where a lone crowd locks (1.11).
  0–6 s    open fifths, A2 E3 A3 E4; with the pull on it rises from 0 to 1 over the first 4 s
  6–12 s   a dissonant four, B-flat 2, E3, A3, B3: tritones and seconds, nothing simple
  12–18 s  the harmonic series itself, A2 A3 E4 A4 (1, 2, 3 and 4 times A2)
  python3 check/chord-pull/audition.py   (writes proofs/chord-pull-on.wav, proofs/chord-pull-off.wav
                                          and check/chord-pull/audition.json)"""
import importlib.util, json, subprocess, tempfile
from pathlib import Path
import numpy as np
root = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("verify", root.parents[1] / "VST Template" / "machinery" / "tools" / "verify.py")
V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
h = V.find_harness(root); SR = 44100
tb = json.loads(subprocess.run([str(h), "params"], check=True, capture_output=True, text=True).stdout)
TIGHT = 0.9
SECS = 18.0
SECTIONS = [(0.0, [45, 52, 57, 64]), (6.0, [46, 52, 57, 59]), (12.0, [45, 57, 64, 69])]
notes = []
for start, ns in SECTIONS:
    end = 17.0 if start == 12.0 else start + 5.9
    notes += [(start, end - start, n, 100) for n in ns]
steps = int(SECS * SR); t = np.arange(steps) / SR
report = {}
for tag, pull in (("on", lambda tt: np.clip(tt / 4.0, 0.0, 1.0)), ("off", 0.0)):
    path = dict(name=tag, secs=SECS, notes=notes,
                values=dict(voices=3, size=2, life=0.1, tight=TIGHT, chord=pull, release=0.8))
    r = V.run_harness(h, "plugin", V.param_rows(tb, path, t), SR, None, V.note_events(path, SR), tb, Path(tempfile.mkdtemp()))
    V.write_wav(root / "proofs" / f"chord-pull-{tag}.wav", r["out"], SR)
    rows = []
    for s in np.arange(0.5, 18.0, 0.5):
        i = int(s * SR)
        rows.append(dict(t=float(s), sync=[round(float(r["probes"][f"v{k}s"][i - 1]), 2) for k in range(4)]))
    report[tag] = dict(peak_dbfs=round(float(20 * np.log10(np.abs(r["out"][0]).max())), 2), trace=rows)
    print(tag, report[tag]["peak_dbfs"], [(x["t"], round(float(np.mean(x["sync"])), 2)) for x in rows[::2]], flush=True)
(Path(__file__).parent / "audition.json").write_text(json.dumps(report, indent=1))
