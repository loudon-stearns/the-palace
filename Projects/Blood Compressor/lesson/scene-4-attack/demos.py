#!/usr/bin/env python3
"""demos.py — the five drum demos Scene 4 plays, through Blood Compressor's own C++ engine
(plugin/check/engine_check, which matches the installed plugin to 5e-8 of peak).

Each demo is the check's drum loop (100 bpm), rendered for four bars from a cold start;
the last two bars are kept, so the vessel has settled. Threshold -36 dB, ratio 10, release
300 ms, no makeup, body knobs at zero: the ear check's lesson settings.

  bypass     the beat as it arrives
  floor      attack at its floor: 5 ms of nerve conduction, then a 5 ms reflex
  a80        attack 80 ms
  a200       attack 200 ms
  foresight  the floor, but the squeeze the engine computed is moved 20 ms earlier:
             what a compressor with 20 ms of lookahead does, a body that hears the hit
             before it lands. The vessel's own gain is applied to the loop, shifted;
             nothing in the plugin changed. 20 ms because a scan said so: moved 10 ms
             earlier the beat still stood 20.2 dB over its average (the reflex takes
             time to reach depth), 15 ms 15.4, 20 ms 13.7, 30 ms 13.2, against 14.6 in
             bypass; 20 ms is where the fronts are caught.

All five are brought to the same RMS, set so the loudest peak of any of them sits at
-1.5 dBFS; the ear compares the shape of the beat, not its level. Writes demos/*.wav
and demos.json with each one's peak, RMS and peak-over-RMS.

    python3 demos.py
"""
import importlib.util
import json
import subprocess
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PLUGIN = HERE.parents[1] / "plugin"
MACH = HERE.parents[2] / "VST Template" / "machinery"


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


verify = load(MACH / "tools" / "verify.py", "verify")
paths = load(PLUGIN / "reference" / "paths.py", "paths")
exe = PLUGIN / "check" / "engine_check"
table = json.loads(subprocess.run([str(exe), "params"], check=True, capture_output=True, text=True).stdout)
sr = paths.SR
BAR = 4 * 60 / 100
t = np.arange(int(4 * BAR * sr)) / sr
keep = slice(int(2 * BAR * sr), len(t))
loop = paths.drums(t, sr).astype(np.float32).astype(np.float64)
work = HERE / "work"
work.mkdir(exist_ok=True)

LESSON = dict(bypass=0.0, threshold=-36.0, ratio=10.0, attack=0.08, release=0.3, makeup=0.0)


def run(**kw):
    v = dict(LESSON, **kw)
    rows = verify.param_rows(table, dict(name="scene4", values=v), t)
    return verify.run_harness(exe, "engine", rows, sr, loop, (), table, work)


raw = {}
r = run(bypass=1.0); raw["bypass"] = r["out"][0]
r = run(attack=0.005); raw["floor"] = r["out"][0]
sq = r["probes"]["squeeze"]
# the vessel's gain is the squeeze; check that it is the whole of what happens to the audio
mono = np.atleast_2d(loop)[0]
recon = mono * 10 ** (sq / 20)
err = np.abs(recon - r["out"][0]).max() / np.abs(r["out"][0]).max()
shift = int(round(0.020 * sr))
sq_early = np.concatenate([sq[shift:], np.full(shift, sq[-1])])
raw["foresight"] = mono * 10 ** (sq_early / 20)
raw["a80"] = run(attack=0.08)["out"][0]
raw["a200"] = run(attack=0.2)["out"][0]

order = ["bypass", "floor", "a80", "a200", "foresight"]
clips = {k: raw[k][keep] for k in order}
rms = {k: np.sqrt((c ** 2).mean()) for k, c in clips.items()}
crest = {k: 20 * np.log10(np.abs(c).max() / rms[k]) for k, c in clips.items()}
target_rms_db = -1.5 - max(crest.values())
out = HERE / "demos"
out.mkdir(exist_ok=True)
report = dict(squeeze_reconstructs_output_to=float(err), lookahead_ms=20.0, target_rms_dbfs=round(target_rms_db, 2), demos={})
for k in order:
    c = clips[k] * 10 ** (target_rms_db / 20) / rms[k]
    ramp = int(0.005 * sr)
    c[:ramp] *= np.linspace(0, 1, ramp); c[-ramp:] *= np.linspace(1, 0, ramp)
    verify.write_wav(out / f"{k}.wav", c[None, :], sr)
    report["demos"][k] = dict(
        peak_over_rms_db=round(crest[k], 1),
        peak_dbfs=round(20 * np.log10(np.abs(c).max()), 1),
        level_before_matching_dbfs_rms=round(20 * np.log10(rms[k]), 1),
        )
(HERE / "demos.json").write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps(report, indent=2))
