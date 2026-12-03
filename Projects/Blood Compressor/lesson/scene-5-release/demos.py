#!/usr/bin/env python3
"""demos.py — the six demos Scene 5 plays, through Blood Compressor's own C++ engine
(plugin/check/engine_check, which matches the installed plugin to 5e-8 of peak).

Release is heard in what sits *between* the hits, so the loop is the check's drum beat
(100 bpm) with a quiet held chord under it (A minor with a seventh, four sines, -26 dBFS
peak), rendered for four bars from a cold start; the last two bars are kept. Threshold
-30 dB, ratio 10, attack 30 ms, no makeup, body knobs at zero.

  bypass   the loop as it arrives
  r40      release 40 ms: the muscle lets go between every hit, and the chord heaves
  r1500    release 1.5 s: the muscle never lets go, and the chord stays pressed down
  r300     release 300 ms: the plugin's default
  sigh     release 600 ms, curve +1: a deep squeeze lets go fast, the last few dB linger
  hold     release 600 ms, curve -1: a deep squeeze holds on, then lets go at the end

Each is brought to the same RMS, set so the loudest peak of any sits at -1.5 dBFS. For
each, the vessel's squeeze over the kept bars: how deep it went, how far it swung, and
where it sat 10 ms before each beat (how much it had let go by the next hit). Writes
demos/*.wav, demos.json and squeeze.npz (one bar of each squeeze, for picture.py).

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
BEAT = 60 / 100
BAR = 4 * BEAT
t = np.arange(int(4 * BAR * sr)) / sr
keep = slice(int(2 * BAR * sr), len(t))
chord = 0.05 * sum(np.sin(2 * np.pi * f * t + i) for i, f in enumerate([220.0, 261.63, 329.63, 392.0])) / 4
loop = (paths.drums(t, sr) + chord).astype(np.float32).astype(np.float64)
work = HERE / "work"
work.mkdir(exist_ok=True)

LESSON = dict(bypass=0.0, threshold=-30.0, ratio=10.0, attack=0.03, release=0.3, rel_curve=0.0, makeup=0.0)
SETTINGS = dict(bypass=dict(bypass=1.0), r40=dict(release=0.04), r1500=dict(release=1.5), r300=dict(release=0.3),
                sigh=dict(release=0.6, rel_curve=1.0), hold=dict(release=0.6, rel_curve=-1.0))

clips, squeeze, report = {}, {}, dict(settings=LESSON, demos={})
for k, kw in SETTINGS.items():
    v = dict(LESSON, **kw)
    r = verify.run_harness(exe, "engine", verify.param_rows(table, dict(values=v), t), sr, loop, (), table, work)
    clips[k] = r["out"][0][keep]
    sq = r["probes"]["squeeze"][keep]
    report["demos"][k] = dict(setting=kw)
    if k == "bypass":             # the engine still computes a squeeze in bypass; none of it reaches the audio
        continue
    squeeze[k] = sq[: int(BAR * sr)]
    pre = [sq[int((b * BEAT - 0.01) * sr)] for b in range(1, 8)]
    report["demos"][k].update(deepest_db=round(float(sq.min()), 1), swing_db=round(float(sq.max() - sq.min()), 1),
                              before_each_hit_db=round(float(np.mean(pre)), 1))

rms = {k: np.sqrt((c ** 2).mean()) for k, c in clips.items()}
target = -1.5 - max(20 * np.log10(np.abs(c).max() / rms[k]) for k, c in clips.items())
report["target_rms_dbfs"] = round(target, 2)
out = HERE / "demos"
out.mkdir(exist_ok=True)
ramp = int(0.005 * sr)
for k, c in clips.items():
    c = c * 10 ** (target / 20) / rms[k]
    c[:ramp] *= np.linspace(0, 1, ramp); c[-ramp:] *= np.linspace(1, 0, ramp)
    verify.write_wav(out / f"{k}.wav", c[None, :], sr)
    report["demos"][k]["peak_dbfs"] = round(20 * np.log10(np.abs(c).max()), 1)
np.savez_compressed(HERE / "squeeze.npz", sr=sr / 4, **{k: v[::4].astype(np.float32) for k, v in squeeze.items()})
(HERE / "demos.json").write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps(report["demos"], indent=1))
