"""probes.py — the face's input, for testing its breath line off-screen. Runs the phrase
through the built plugin harness (as VST Template's ui.py --feed does, with this input) and
writes the probes at 60 frames a second: probes-<gap>.json. Gaps are the time between the
phrases' starts; 0 means one phrase, then silence. Run: /usr/local/bin/python3 probes.py"""
import json, subprocess, sys, tempfile
from pathlib import Path
import numpy as np
HERE = Path(__file__).parent
PLUG = HERE.parents[1] / "plugin"
sys.path.insert(0, str(PLUG / "reference"))
import paths
SR, FPS = 44100, 60

def harness():
    f = [p for p in (PLUG / "build").glob("*Harness_artefacts/**/*Harness") if p.is_file()]
    return str(max(f, key=lambda p: p.stat().st_mtime))

def run(gap, n_phr=5, secs=None):
    ph = paths._phrase(); secs = secs or (n_phr * gap + 4 if gap else 8)
    steps = int(secs * SR); x = np.zeros(steps)
    for k in range(n_phr if gap else 1):
        s = int(k * gap * SR); x[s:s + len(ph)] += ph[:max(0, min(len(ph), steps - s))]
    table = json.loads(subprocess.run([harness(), "params"], check=True, capture_output=True, text=True).stdout)
    vals = [p["default"] for p in table["params"]]
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        np.repeat(np.array(vals, dtype=np.float64)[:, None], steps, axis=1).tofile(t / "p.f64")
        np.repeat(x[None, :], table["inputs"], axis=0).astype(np.float32).tofile(t / "in.f32")
        subprocess.run([harness(), "plugin", str(steps), str(SR), str(t / "p.f64"), str(t / "o.bin"), str(t / "in.f32")],
                       check=True, capture_output=True)
        raw = (t / "o.bin").read_bytes()
    no, npr = table["outputs"], len(table["probes"])
    pr = np.frombuffer(raw[4 * no * steps:], dtype=np.float64).reshape(npr, steps)
    hop = SR // FPS
    fr = [[float(f"{v:.5g}") for v in pr[:, (k + 1) * hop - 1]] for k in range(steps // hop)]
    (HERE / f"probes-{gap:g}.json").write_text(json.dumps(dict(gap_s=gap, rate=FPS, names=table["probes"], frames=fr)))
    print(gap, len(fr), "frames")

if __name__ == "__main__":
    for g in (0, 2.5, 3.5):
        run(g)
    run(5.0, n_phr=4)   # the harness gave back no probes for a 29 s render; 24 s is fine
