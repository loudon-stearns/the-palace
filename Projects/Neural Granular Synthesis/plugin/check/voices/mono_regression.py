"""mono_regression.py — with one voice, the polyphonic engine must be the old mono one.
Runs the four mono paths through the old harness (saved before cycle 19, 12 parameters)
and the new one (13, voices = 1), engine and plugin modes, and compares every sample.
  python3 check/voices/mono_regression.py <old harness>"""
import importlib.util, json, subprocess, sys, tempfile
from pathlib import Path
import numpy as np
root = Path(__file__).resolve().parents[2]
mach = root.parents[1] / "VST Template" / "machinery" / "tools" / "verify.py"
spec = importlib.util.spec_from_file_location("verify", mach); V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
spec = importlib.util.spec_from_file_location("paths", root / "reference" / "paths.py"); P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)
old, new = Path(sys.argv[1]), V.find_harness(root)
tn = json.loads(subprocess.run([str(new), "params"], check=True, capture_output=True, text=True).stdout)
to = json.loads(subprocess.run([str(old), "params"], check=True, capture_output=True, text=True).stdout)
work = Path(tempfile.mkdtemp())
rows_out = []
for path in P.PATHS[:4]:
    steps = int(round(path["secs"] * P.SR)); t = np.arange(steps) / P.SR
    notes = V.note_events(path, P.SR)
    po = dict(path, values={k: x for k, x in path["values"].items() if k != "voices"})
    for mode in ("engine", "plugin"):
        a = V.run_harness(old, mode, V.param_rows(to, po, t), P.SR, None, notes, to, work)
        b = V.run_harness(new, mode, V.param_rows(tn, path, t), P.SR, None, notes, tn, work)
        d = float(np.abs(a["out"] - b["out"]).max())
        ds = float(np.abs(a["probes"]["sync"] - b["probes"]["sync"]).max())
        rows_out.append(dict(path=path["name"], mode=mode, max_out_diff=d, max_sync_diff=ds, identical=d == 0.0 and ds == 0.0))
        print(f"{path['name']:<20} {mode:<7} out diff {d:.3g}  sync diff {ds:.3g}  {'IDENTICAL' if d == 0 and ds == 0 else 'DIFFERS'}")
(Path(__file__).parent / "mono-regression.json").write_text(json.dumps(rows_out, indent=1))
