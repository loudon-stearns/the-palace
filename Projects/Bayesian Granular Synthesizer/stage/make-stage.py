#!/usr/bin/env python3
"""make-stage.py — Belief Cloud's stage piece, from one score, three ways.

  python3 stage/make-stage.py      (from the bundle folder or anywhere)

  1. The Live Set. score.json minus its notes is a ride for the Shop's Live Set writer
     (Shop/Shopkeeper/probes/2026-10-20-ableton-session/live-set.mjs, "plugin" job), which
     writes the device, the knob lanes and one clip per section. The writer puts one held
     middle C in every clip; this script then writes the score's chords into those clips
     (by clip id, inside the gzipped XML) and runs the writer's own check.
       → stage/A Chord Is a Hypothesis.als
  2. The take. The same score through the C++ engine (Algorithm.h, via check/engine_check),
     the knob rides drawn exactly as Live draws them (straight lines between breakpoints,
     in the parameter's normalised space, so a Log knob sweeps evenly).
       → stage/a-chord-is-a-hypothesis.wav, stage/stage-levels.json
  3. The helix replay. The engine's 53 probes and the ridden knobs at 30 frames a second,
     for stage/stage.html, which plays the take with the belief helix beside it.
       → stage/frames.json

The Set starts the device one beat into play (silent on open), so the take starts there too.
"""
import gzip
import importlib.util
import json
import re
import subprocess
from pathlib import Path

import numpy as np

STAGE = Path(__file__).resolve().parent
BUNDLE = STAGE.parent
PLUGIN = BUNDLE / "plugin"
PALACE = BUNDLE.parents[1]
WRITER = PALACE / "Shop" / "Shopkeeper" / "probes" / "2026-10-20-ableton-session" / "live-set.mjs"
MACH = BUNDLE.parent / "VST Template" / "machinery"
spec = importlib.util.spec_from_file_location("verify", MACH / "tools" / "verify.py")
verify = importlib.util.module_from_spec(spec); spec.loader.exec_module(verify)

SR = 44100
FPS = 30
score = json.loads((STAGE / "score.json").read_text())
SET = STAGE / (score["title"] + ".als")
BEAT = 60.0 / score["tempo"]
BPB = 4
total_beats = sum(s["bars"] * BPB for s in score["sections"])


# ── 1. the Live Set ──────────────────────────────────────────────────────────
recipe = {k: v for k, v in score.items() if k not in ("_about", "title")}
recipe["_about"] = "Written by stage/make-stage.py from score.json; edit the score, not this."
recipe["sections"] = [{k: v for k, v in s.items() if k != "notes"} for s in score["sections"]]
ride = STAGE / "stage.live-set.json"
ride.write_text(json.dumps(recipe, indent=1))
w = subprocess.run(["node", str(WRITER), "plugin", str(PLUGIN), "--recipe", str(ride), "--out", str(SET), "--force"],
                   capture_output=True, text=True, cwd=PALACE)
print(w.stdout.strip() or w.stderr.strip())
if w.returncode: raise SystemExit("the writer refused")

xml = gzip.decompress(SET.read_bytes()).decode("utf-8")
fmt = lambda x: repr(float(x)).rstrip("0").rstrip(".") if float(x) != int(x) else str(int(x))
for i, s in enumerate(score["sections"]):
    m = re.search(r'<MidiClip Id="%d" Time="[^"]*">.*?</MidiClip>' % i, xml, re.S)
    clip = m.group(0)
    by_pitch, nid = {}, 1
    for beat, length, pitch, vel in sorted(s["notes"]):
        by_pitch.setdefault(pitch, []).append(
            '<MidiNoteEvent Time="%s" Duration="%s" Velocity="%d" OffVelocity="64" NoteId="%d" />' % (fmt(beat), fmt(length), vel, nid))
        nid += 1
    kt = "\n".join('<KeyTrack Id="%d">\n<Notes>\n%s\n</Notes>\n<MidiKey Value="%d" />\n</KeyTrack>' % (k, "\n".join(ev), p)
                   for k, (p, ev) in enumerate(sorted(by_pitch.items())))
    new = re.sub(r"<KeyTracks>.*?</KeyTracks>|<KeyTracks />", lambda _: "<KeyTracks>\n%s\n</KeyTracks>" % kt if kt else "<KeyTracks />", clip, count=1, flags=re.S)
    new = re.sub(r"<NoteIdGenerator>.*?</NoteIdGenerator>", "<NoteIdGenerator>\n<NextId Value=\"%d\" />\n</NoteIdGenerator>" % nid, new, count=1, flags=re.S)
    xml = xml.replace(clip, new, 1)
SET.write_bytes(gzip.compress(xml.encode("utf-8")))
c = subprocess.run(["node", str(WRITER), "check", str(SET)], capture_output=True, text=True, cwd=PALACE)
print(c.stdout.strip() or c.stderr.strip())


# ── 2. the take ──────────────────────────────────────────────────────────────
exe = PLUGIN / "check" / "engine_check"
table = json.loads(subprocess.run([str(exe), "params"], check=True, capture_output=True, text=True).stdout)
P = {p["id"]: p for p in table["params"]}


def norm(p, v):
    if p["taper"].lower() == "log":
        return (np.log(v) - np.log(p["min"])) / (np.log(p["max"]) - np.log(p["min"]))
    return (v - p["min"]) / (p["max"] - p["min"])


def denorm(p, x):
    if p["taper"].lower() == "log":
        return np.exp(np.log(p["min"]) + x * (np.log(p["max"]) - np.log(p["min"])))
    return p["min"] + x * (p["max"] - p["min"])


def ride_points(key):
    """The writer's ridePoints, in beats and plugin units."""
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
    xs = np.array([b for b, _ in pts], float)
    xs += np.arange(len(xs)) * 1e-9            # a jump is two points at one beat
    ys = norm(p, np.array([v for _, v in pts], float))
    return denorm(p, np.interp(beats, xs, ys))


start_beat = 1.0                               # the device wakes one beat into play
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
work = PLUGIN / "out"; work.mkdir(exist_ok=True)
r = verify.run_harness(exe, "engine", verify.param_rows(table, path, t), SR, None, verify.note_events(path, SR), table, work)
out = r["out"]
pk = float(np.abs(out).max())
verify.write_wav(STAGE / "a-chord-is-a-hypothesis.wav", out, SR)

rep, t0 = [], 0
for s in score["sections"]:
    a = max(0.0, (t0 - start_beat) * BEAT); b = (t0 + s["bars"] * BPB - start_beat) * BEAT
    sl = slice(int(a * SR), int(b * SR)); x = out[:, sl]
    rep.append(dict(section=s["name"], from_s=round(a + start_beat * BEAT, 1), to_s=round(b + start_beat * BEAT, 1),
                    rms_db=round(float(20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-12)), 1),
                    peak_db=round(float(20 * np.log10(np.abs(x).max() + 1e-12)), 1),
                    mean_grain_cycles=round(float(r["probes"]["mean_cycles"][sl].mean()), 1),
                    doubt_share=round(float(r["probes"]["prior_share"][sl].mean()), 2)))
    t0 += s["bars"] * BPB
(STAGE / "stage-levels.json").write_text(json.dumps(dict(peak_db=round(20 * np.log10(pk), 2), secs=round(secs, 2), sections=rep), indent=1))
for row in rep: print(row)
print("peak", round(20 * np.log10(pk), 2), "dB · ", round(secs, 1), "s")


# ── 3. the helix replay ──────────────────────────────────────────────────────
names = ["voices", "mean_cycles", "prior_share", "grain_note", "grain_cycles"] + \
        [f"n{i}_{k}" for i in range(16) for k in ("note", "weight", "conviction")]
idx = (np.arange(int(secs * FPS)) * SR / FPS).astype(int)
fr = dict(fps=FPS, offset_s=round(start_beat * BEAT, 4), probes=names, params=list(values),
          sections=[[x["from_s"], x["section"]] for x in rep],
          p=[[round(float(r["probes"][n][i]), 4) for n in names] for i in idx],
          v={k: ([round(float(v[i]), 4) for i in idx] if isinstance(v, np.ndarray) else v) for k, v in values.items()})
(STAGE / "frames.json").write_text(json.dumps(fr, separators=(",", ":")))
print("frames", len(idx))
