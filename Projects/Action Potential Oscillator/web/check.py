"""check.py — the web instrument's engine (engine.js) against the plugin's sketch.

Renders every path in plugin/reference/paths.py through reference/sketch.py and through
engine.js in Node, sample for sample, and reports the worst difference as a share of
the sketch's peak. The plugin's own gate is 1e-6; this one is the same.

  python3 check.py            writes check.json beside it
"""
import json, subprocess, sys, tempfile, time
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
PLUGIN = HERE.parent / "plugin"
sys.path.insert(0, str(PLUGIN.parent.parent / "VST Template/machinery/tools"))
import verify  # noqa: E402

sketch = verify.load_module(PLUGIN / "reference/sketch.py", "sketch")
paths = verify.load_module(PLUGIN / "reference/paths.py", "paths")
harness = verify.find_harness(PLUGIN)
table = json.loads(subprocess.run([str(harness), "params"], check=True, capture_output=True, text=True).stdout)
ids = [p["id"] for p in table["params"]]
engine_ids = json.loads(subprocess.run(["node", "-e", "console.log(JSON.stringify(require('./engine.js').PARAMS))"],
                                       cwd=HERE, check=True, capture_output=True, text=True).stdout)
assert ids == engine_ids, f"parameter order differs: {ids} vs {engine_ids}"

SR, TOL, results = paths.SR, 1e-6, []
with tempfile.TemporaryDirectory() as tmp:
    tmp = Path(tmp)
    for path in paths.PATHS:
        steps = int(round(path["secs"] * SR))
        t = np.arange(steps) / SR
        rows = verify.param_rows(table, path, t)
        notes = verify.note_events(path, SR)
        t0 = time.time()
        ref = sketch.render({i: rows[j] for j, i in enumerate(ids)}, SR, None, notes)
        ts = time.time() - t0
        rows.astype("<f8").tofile(tmp / "p.f64")
        np.asarray([[s, 1.0 if on else 0.0, n, v] for s, on, n, v in notes], dtype="<f8").tofile(tmp / "n.f64")
        t0 = time.time()
        subprocess.run(["node", str(HERE / "render.mjs"), str(steps), str(SR), str(tmp / "p.f64"), str(tmp / "o.f64"), str(tmp / "n.f64")], check=True)
        tj = time.time() - t0
        o = np.fromfile(tmp / "o.f64", "<f8")
        out, sync = o[:steps], o[steps:]
        a = ref["out"][0]
        peak = float(np.max(np.abs(a))) or 1.0
        err = float(np.max(np.abs(out - a))) / peak
        serr = float(np.max(np.abs(sync - ref["probes"]["sync"])))
        ok = err <= TOL
        results.append(dict(path=path["name"], seconds=path["secs"], worst_of_peak=err, sync_worst=serr,
                            ok=ok, node_render_s=round(tj, 2), sketch_render_s=round(ts, 1)))
        print(f"{path['name']:12s} engine.js = sketch to {err:.2g} of peak (tol {TOL:g}) · sync to {serr:.2g} · "
              f"node {tj:.2f} s for {path['secs']} s · {'PASS' if ok else 'FAIL'}")
(HERE / "check.json").write_text(json.dumps(dict(checked=time.strftime("%Y-%m-%d"), tolerance=TOL, paths=results), indent=2) + "\n")
sys.exit(0 if all(r["ok"] for r in results) else 1)
