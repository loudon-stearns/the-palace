#!/usr/bin/env python3
"""render_plugin.py — the stage score through the real plugin, not the bare engine.

  /usr/local/bin/python3 stage/render_plugin.py [--block 512]   (the python with matplotlib)

make-stage.py renders A Chord Is a Hypothesis through Algorithm.h one sample at a time, the
knobs exact on every sample. Live doesn't play it that way: it moves the knobs once a buffer,
through the host-facing parameters, and the plugin smooths what it smooths. The template's
Harness has a mode for exactly that ("plugin": Processor::processBlock, every parameter set
once a block, the notes as MIDI on their sample). This script feeds it the same score at
Live's buffer size and holds the result against the engine take, section by section and in
every quarter second.
  → stage/a-chord-is-a-hypothesis-plugin-<block>.wav   (stays on this Mac, out of git)
  → stage/plugin-vs-engine-<block>.json, stage/plugin-vs-engine-<block>.png
"""
import argparse
import importlib.util
import json
import subprocess
from pathlib import Path

import numpy as np

STAGE = Path(__file__).resolve().parent
BUNDLE = STAGE.parent
PLUGIN = BUNDLE / "plugin"
MACH = BUNDLE.parent / "VST Template" / "machinery"
HARNESS = PLUGIN / "build" / "BeliefCloudHarness_artefacts" / "Release" / "BeliefCloudHarness"
spec = importlib.util.spec_from_file_location("verify", MACH / "tools" / "verify.py")
verify = importlib.util.module_from_spec(spec); spec.loader.exec_module(verify)

ap = argparse.ArgumentParser()
ap.add_argument("--block", type=int, default=512)
args = ap.parse_args()

SR = 44100
score = json.loads((STAGE / "score.json").read_text())
BEAT = 60.0 / score["tempo"]
BPB = 4
total_beats = sum(s["bars"] * BPB for s in score["sections"])
table = json.loads(subprocess.run([str(HARNESS), "params"], check=True, capture_output=True, text=True).stdout)
P = {p["id"]: p for p in table["params"]}


# The rides exactly as make-stage.py draws them (straight lines in each knob's normalised space).
def norm(p, v):
    if p["taper"].lower() == "log":
        return (np.log(v) - np.log(p["min"])) / (np.log(p["max"]) - np.log(p["min"]))
    return (v - p["min"]) / (p["max"] - p["min"])


def denorm(p, x):
    if p["taper"].lower() == "log":
        return np.exp(np.log(p["min"]) + x * (np.log(p["max"]) - np.log(p["min"])))
    return p["min"] + x * (p["max"] - p["min"])


def ride_points(key):
    pts, t, last = [], 0.0, None
    for s in score["sections"]:
        n = s["bars"] * BPB
        v = s.get(key)
        if isinstance(v, (int, float)):
            if last is not None and last != v: pts.append((t, last))
            pts.append((t, v)); last = v
        elif isinstance(v, list):
            if last is not None and last != v[0]: pts.append((t, last))
            pts += [(t + (0 if len(v) == 1 else n * i / (len(v) - 1)), x) for i, x in enumerate(v)]
            last = v[-1]
        t += n
    return pts


def curve(key, beats):
    p, pts = P[key], ride_points(key)
    xs = np.array([b for b, _ in pts], float) + np.arange(len(pts)) * 1e-9
    ys = norm(p, np.array([v for _, v in pts], float))
    return denorm(p, np.interp(beats, xs, ys))


start_beat = 1.0
beats = start_beat + np.arange(int((total_beats - start_beat) * BEAT * SR)) / SR / BEAT
values = {k: curve(k, beats) for k in score["configure"]}
values.update({k: float(v) for k, v in score["set"].items()})
notes, t0 = [], 0
for s in score["sections"]:
    for beat, length, pitch, vel in s["notes"]:
        notes.append(((t0 + beat - start_beat) * BEAT, length * BEAT, pitch, vel))
    t0 += s["bars"] * BPB
secs = len(beats) / SR
path = dict(name="stage", secs=secs, values={k: (lambda a: (lambda t: a))(v) for k, v in values.items()}, notes=notes)
t = np.arange(len(beats)) / SR
rows = verify.param_rows(table, path, t)
events = verify.note_events(path, SR)

work = PLUGIN / "out"
steps = rows.shape[1]
pf, nf, of = work / "_stage.f64", work / "_stage_notes.f64", work / "_stage_plugin.bin"
rows.astype("<f8").tofile(pf)
np.asarray([[s, 1.0 if on else 0.0, n, v] for s, on, n, v in events], dtype="<f8").tofile(nf)


def run(mode, extra=()):
    o = work / f"_stage_{mode}.bin"
    subprocess.run([str(HARNESS), mode, str(steps), repr(float(SR)), str(pf), str(o), "--notes", str(nf), *extra], check=True)
    raw = o.read_bytes()
    return np.frombuffer(raw[:4 * table["outputs"] * steps], "<f4").reshape(table["outputs"], steps).astype(np.float64)


plug = run("plugin", ["--block", str(args.block)])
eng = run("engine")
verify.write_wav(STAGE / f"a-chord-is-a-hypothesis-plugin-{args.block}.wav", plug, SR)

# Held against the engine: whole sections, and every quarter second.
W = SR // 4
rms = lambda x: np.sqrt((x ** 2).mean(axis=-1))
mono_p, mono_e = plug.mean(0), eng.mean(0)
qp, qe = verify.db(rms(verify.windows(mono_p, W))), verify.db(rms(verify.windows(mono_e, W)))
loud = qe > -60
dq = (qp - qe)[loud]
secs_rep, t0 = [], 0
for s in score["sections"]:
    a = max(0.0, (t0 - start_beat) * BEAT); b = (t0 + s["bars"] * BPB - start_beat) * BEAT
    sl = slice(int(a * SR), int(b * SR))
    lp, le = float(verify.db(rms(plug[:, sl].ravel()))), float(verify.db(rms(eng[:, sl].ravel())))
    secs_rep.append(dict(section=s["name"].split(":")[0], from_s=round(a + start_beat * BEAT, 1),
                         plugin_rms_db=round(lp, 2), engine_rms_db=round(le, 2), diff_db=round(lp - le, 2),
                         plugin_peak_db=round(float(verify.db(np.abs(plug[:, sl]).max())), 2)))
    t0 += s["bars"] * BPB
corr = float(np.corrcoef(mono_p, mono_e)[0, 1])
rep = dict(block=args.block, secs=round(secs, 2),
           plugin_peak_db=round(float(verify.db(np.abs(plug).max())), 2),
           engine_peak_db=round(float(verify.db(np.abs(eng).max())), 2),
           quarter_seconds=int(loud.sum()),
           quarter_second_diff_db=dict(median=round(float(np.median(dq)), 3), worst=round(float(np.abs(dq).max()), 3),
                                       within_0_5=round(float((np.abs(dq) <= 0.5).mean()), 3)),
           worst_quarter_at_s=round(float(np.flatnonzero(loud)[np.argmax(np.abs(dq))] * 0.25 + start_beat * BEAT), 2),
           waveform_correlation=round(corr, 4),
           sections=secs_rep)
(STAGE / f"plugin-vs-engine-{args.block}.json").write_text(json.dumps(rep, indent=1))
print(json.dumps(rep, indent=1))

# One picture: the two loudness curves and their difference.
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
tq = np.arange(len(qp)) * 0.25 + start_beat * BEAT
fig, (a1, a2) = plt.subplots(2, 1, figsize=(12, 5), sharex=True, gridspec_kw=dict(height_ratios=[3, 1.3]))
fig.patch.set_facecolor("#0d1210")
for ax in (a1, a2):
    ax.set_facecolor("#0d1210"); ax.tick_params(colors="#9fb8a8"); [sp.set_color("#2d3a33") for sp in ax.spines.values()]
a1.plot(tq, qe, color="#6fd3a0", lw=1.6, label="the engine, every knob exact on every sample")
a1.plot(tq, qp, color="#f0b85a", lw=1.0, ls="--", label=f"the real plugin, knobs once per {args.block}-sample buffer, MIDI in")
for x in secs_rep:
    a1.axvline(x["from_s"], color="#2d3a33", lw=0.8)
    a1.text(x["from_s"] + 0.4, -7, x["section"], color="#9fb8a8", fontsize=8, va="top")
a1.set_ylabel("dB, each quarter second", color="#9fb8a8"); a1.set_ylim(-48, -6)
a1.legend(loc="lower right", facecolor="#0d1210", edgecolor="#2d3a33", labelcolor="#cfe0d6", fontsize=8)
a1.set_title("A Chord Is a Hypothesis — the stage score through Belief Cloud itself", color="#cfe0d6", fontsize=11, loc="left")
a2.plot(tq[loud], dq, color="#f0b85a", lw=0.9)
a2.axhline(0, color="#2d3a33", lw=0.8)
a2.set_ylabel("plugin − engine, dB", color="#9fb8a8"); a2.set_xlabel("seconds into the Set", color="#9fb8a8")
lim = max(1.0, float(np.abs(dq).max()) * 1.2); a2.set_ylim(-lim, lim)
fig.tight_layout()
fig.savefig(STAGE / f"plugin-vs-engine-{args.block}.png", dpi=110, facecolor=fig.get_facecolor())
