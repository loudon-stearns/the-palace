"""voice_trace.py — what each crowd did on the chord and steal paths: its pitch, its
amplifier and its agreement every 0.1 s, read from the engine's own probes.
  python3 check/voices/voice_trace.py   (writes voices.json beside it)"""
import importlib.util, json, subprocess, tempfile
from pathlib import Path
import numpy as np
root = Path(__file__).resolve().parents[2]
mach = root.parents[1] / "VST Template" / "machinery" / "tools" / "verify.py"
spec = importlib.util.spec_from_file_location("verify", mach); V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
spec = importlib.util.spec_from_file_location("paths", root / "reference" / "paths.py"); P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)
h = V.find_harness(root)
tb = json.loads(subprocess.run([str(h), "params"], check=True, capture_output=True, text=True).stdout)
work = Path(tempfile.mkdtemp()); res = {}
def name(f):
    if f <= 0: return "-"
    m = int(round(69 + 12 * np.log2(f / 440))); return ["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"][m % 12] + str(m // 12 - 1)
for path in [p for p in P.PATHS if p["name"] in ("chord", "steal")]:
    steps = int(round(path["secs"] * P.SR)); t = np.arange(steps) / P.SR
    r = V.run_harness(h, "engine", V.param_rows(tb, path, t), P.SR, None, V.note_events(path, P.SR), tb, work)
    pr = r["probes"]; rows = []
    print(f"\n{path['name']}   t   focus  voices | v0 note env sync | v1 ... ")
    for i in range(0, steps, int(0.1 * P.SR)):
        cells = [f"{name(pr[f'v{k}f'][i]) if pr[f'v{k}e'][i] > 1e-4 else '·':>3} {pr[f'v{k}e'][i]:.2f} {pr[f'v{k}s'][i]:.2f}" for k in range(4)]
        rows.append(dict(t=round(i / P.SR, 2), focus=int(pr["focus"][i]), voices=int(pr["voices"][i]),
                         v=[dict(f0=round(pr[f"v{k}f"][i], 2), env=round(pr[f"v{k}e"][i], 3), sync=round(pr[f"v{k}s"][i], 3)) for k in range(4)]))
        print(f"{i / P.SR:4.1f}  {int(pr['focus'][i])}  {int(pr['voices'][i])} | " + " | ".join(cells))
    res[path["name"]] = rows
(Path(__file__).parent / "voices.json").write_text(json.dumps(res, indent=1))
