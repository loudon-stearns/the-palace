#!/usr/bin/env python3
"""ear-check.py — the plan's first move, made one click: Loudon hears Mycelial Reverb grow in Live.

One ride, written once below, becomes three things:

  knock-loop.wav                  one bar at 100 bpm: a knock on the one, two plucked notes on the
                                  two and its "and", then two empty beats for the room to answer in.
                                  Live's Sampler plays it once a bar.
  Mycelial Reverb ear check.als   a Live 12 Set: the loop in a Sampler, Mycelial Reverb after it,
                                  one clip per section named for what to listen for, every moving
                                  knob on an automation lane. The plugin's saved state holds a
                                  newborn dish grown from spore 41, so Live opens the same room the
                                  preview rendered, not a random one. Silent until play.
  ear-check-preview.wav           the same ride through the plugin's own processBlock (preview.cpp),
                                  to hear before Live opens; ear-check-counts.tsv says how big the
                                  colony was at every moment of it.

The Set comes from the Shopkeeper's writer, as Blood Compressor's ear check did, with that check's
drums-into-plugin.mjs lifting the Sampler in front of the plugin. Two things the writer does not
know are done here: Hold it still, a switch, is handed to it as linear 0-1 so it can be ridden, and
the writer's plain knob state is replaced with the plugin's own (the knobs and the colony together,
under a MycelialReverb root), which the plugin would otherwise refuse and spore at random.

    python3 ear-check.py
"""
import gzip
import json
import math
import re
import shutil
import subprocess
import wave
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PLUGIN = HERE.parent
PALACE = PLUGIN.parents[2]
WRITER = PALACE / "Shop/Shopkeeper/probes/2026-10-20-ableton-session/live-set.mjs"
LIFT = PALACE / "Projects/Blood Compressor/plugin/live/drums-into-plugin.mjs"
PREVIEW = HERE / "preview"
SET_OUT = HERE / "Mycelial Reverb ear check.als"
WAV_OUT = HERE / "ear-check-preview.wav"
COUNTS = HERE / "ear-check-counts.tsv"
LOOP = HERE / "knock-loop.wav"

SEED = 41
TEMPO = 100
BEAT = 60.0 / TEMPO
BAR = 4 * BEAT
SR = 48000
BLOCK = 256
PITCH = 60
LOOP_GAIN = 0.5

# ── the ride ────────────────────────────────────────────────────────────────────
# Values in the plugin's units. A number is held; a list is evenly spaced points with straight
# lines between (in the knob's own travel, so carry sweeps evenly on its log scale).
REST = dict(carry=3.0, wetness=0.25, dry=0.6, level=0.0, hold=0.0)
SECTIONS = [
    dict(REST, name="1 Newborn, held still: one junction and three threads, three short loops that ring like a comb, about 15 dB louder than the beat itself", bars=4, hold=1.0),
    dict(REST, name="2 Let it grow: every knock feeds the tips, threads fork and fuse, the room gets longer and smoother, and settles to the beat's own level", bars=16),
    dict(REST, name="3 Grown and held: the room your beat grew, frozen", bars=4, hold=1.0),
    dict(REST, name="4 Carry ridden 1 to 10 s and back: the same threads, living longer", bars=8, hold=1.0, carry=[1.0, 10.0, 1.0]),
    dict(REST, name="5 The room alone: the dry sound goes, only the dish answers", bars=4, hold=1.0, dry=0.0),
    dict(REST, name="6 Your turn: it grows again; grab any knob, click the dish to knock, Frost kills the dead ends, New spore starts over", bars=8),
]
SHOWN = ["carry", "wetness", "dry", "level", "hold"]
TAPER = dict(carry=("Log", 0.2, 12.0), wetness=("Linear", 0.0, 0.9), dry=("Linear", 0.0, 1.0),
             level=("Linear", -24.0, 12.0), hold=("Linear", 0.0, 1.0))


def norm(k, v):
    t, lo, hi = TAPER[k]
    return math.log(v / lo) / math.log(hi / lo) if t == "Log" else (v - lo) / (hi - lo)


def denorm(k, x):
    t, lo, hi = TAPER[k]
    return lo * (hi / lo) ** x if t == "Log" else lo + x * (hi - lo)


# ── the loop ────────────────────────────────────────────────────────────────────
def pluck(f, n, rng):
    p = int(round(SR / f))
    d = rng.uniform(-1, 1, p)
    out = np.zeros(n)
    prev = 0.0
    for i in range(n):
        v = d[i % p]
        d[i % p] = 0.996 * 0.5 * (v + prev)
        prev = v
        out[i] = v
    return out


def one_bar():
    n = int(round(BAR * SR))
    x = np.zeros(n)
    rng = np.random.default_rng(7)
    k = int(0.09 * SR)
    t = np.arange(k) / SR
    knock = 0.55 * np.sin(6.283 * 640 * t) * np.exp(-t * 70) + 0.3 * np.sin(6.283 * 1510 * t) * np.exp(-t * 110)
    knock[:96] += rng.uniform(-1, 1, 96) * 0.5 * (1 - np.arange(96) / 96)
    x[:k] += knock                                           # the page's own knock, on the one
    for beat, f in ((1.0, 146.8), (1.5, 220.0)):             # D and A, on the two and its "and"
        o = int(beat * BEAT * SR)
        m = int(0.5 * SR)
        x[o:o + m] += 0.4 * pluck(f, m, rng) * np.linspace(1, 0, m) ** 0.5
    return x * LOOP_GAIN


def write_wav(path, x, channels):
    y = np.clip(x, -1, 1)
    pcm = (y * 32767).astype("<i2")
    with wave.open(str(path), "wb") as w:
        w.setnchannels(channels)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


# ── the preview ─────────────────────────────────────────────────────────────────
def knob_rows(blocks):
    beats = (np.arange(blocks) * BLOCK) / SR / BEAT
    rows = np.zeros((blocks, 5), dtype=np.float32)
    for j, k in enumerate(SHOWN):
        col = np.full(blocks, REST[k])
        b0 = 0
        for i, s in enumerate(SECTIONS):
            span = s["bars"] * 4
            m = (beats >= b0) & (beats < b0 + span) if i < len(SECTIONS) - 1 else beats >= b0
            v = s[k]
            if isinstance(v, list):
                xs = np.linspace(0, span, len(v))
                col[m] = [denorm(k, y) for y in np.interp(beats[m] - b0, xs, [norm(k, q) for q in v])]
            else:
                col[m] = v
            b0 += span
        rows[:, j] = col
    return rows


def render():
    total_bars = sum(s["bars"] for s in SECTIONS)
    n = int(round((total_bars * BAR + 3.0) * SR))
    n -= n % BLOCK
    bar = one_bar()
    src = np.tile(bar, total_bars + 2)[:n]
    src[int(total_bars * BAR * SR):] = 0                    # the Sampler stops with the last clip
    work = HERE / "_work"
    work.mkdir(exist_ok=True)
    src.astype("<f4").tofile(work / "in.f32")
    knob_rows(n // BLOCK).tofile(work / "knobs.f32")
    subprocess.run([str(PREVIEW), "render", str(SEED), str(SR), str(BLOCK), str(work / "in.f32"),
                    str(work / "knobs.f32"), str(work / "out.f32"), str(COUNTS)], check=True)
    out = np.fromfile(work / "out.f32", dtype="<f4").reshape(-1, 2)
    shutil.rmtree(work)
    return out


def section_stats(out):
    counts = np.loadtxt(COUNTS, skiprows=1)
    stats, b0 = [], 0.0
    for s in SECTIONS:
        a, b = int(b0 * SR), int((b0 + s["bars"] * BAR) * SR)
        x = out[a:b]
        row = counts[min(len(counts) - 1, b // BLOCK - 1)]
        guard = counts[a // BLOCK:b // BLOCK, 5].min()
        stats.append(dict(start=b0, threads=int(row[1]), loops=int(row[2]), fruit=int(row[4]),
                          peak=20 * math.log10(np.abs(x).max()), rms=20 * math.log10(math.sqrt((x ** 2).mean())), guard=guard))
        b0 += s["bars"] * BAR
    return stats


# ── the Set ─────────────────────────────────────────────────────────────────────
def plugin_state(initial):
    colony = subprocess.run([str(PREVIEW), "colony", str(SEED)], check=True, capture_output=True, text=True).stdout
    esc = colony.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;").replace(">", "&gt;")
    params = "".join(f'<PARAM id="{k}" value="{initial[k]:g}"/>' for k in SHOWN)
    xml = f'<MycelialReverb version="1" colony="{esc}"><PARAMS>{params}</PARAMS></MycelialReverb>'
    body = xml.encode("utf-8")
    head = (0x21324356).to_bytes(4, "little") + len(body).to_bytes(4, "little")
    return (head + body + b"\0").hex().upper()


def make_set():
    write_wav(LOOP, one_bar(), 1)
    stage = HERE / "stage"
    if stage.exists():
        shutil.rmtree(stage)
    (stage / "src").mkdir(parents=True)
    shutil.copy(PLUGIN / "plugin.json", stage / "plugin.json")
    (stage / "build").symlink_to(PLUGIN / "build")
    # the writer reads "Taper::X" right after the default; this table names it tpl::Taper, and its switch is ridden as 0-1
    (stage / "src/Algorithm.h").write_text((PLUGIN / "src/Algorithm.h").read_text()
                                           .replace("tpl::Taper::", "Taper::").replace("Taper::Toggle", "Taper::Linear"))
    rfile = HERE / "ear-check.live-set.json"
    rfile.write_text(json.dumps(dict(
        _about="Mycelial Reverb's ear check, made by plugin/live/ear-check.py: a knock and two plucks a bar, six sections, each named for what to listen for. Values in the plugin's units.",
        tempo=TEMPO, configure=SHOWN, silentOnOpen=False, sections=SECTIONS), indent=2) + "\n")
    sfz = HERE / "knock-loop.sfz"
    sfz.write_text(f"<region> sample=knock-loop.wav key={PITCH} pitch_keycenter={PITCH} amp_veltrack=0 ampeg_release=0.005\n")
    plug_tmp, samp_tmp = HERE / "_plugin.als", HERE / "_sampler.als"
    for f in (plug_tmp, samp_tmp):
        f.unlink(missing_ok=True)
    subprocess.run(["node", str(WRITER), "plugin", str(stage), "--recipe", str(rfile), "--out", str(plug_tmp)], check=True)
    subprocess.run(["node", str(WRITER), "library", str(sfz), "--out", str(samp_tmp), "--tempo", str(TEMPO)], check=True)
    subprocess.run(["node", str(LIFT), str(plug_tmp), str(samp_tmp), "4", str(PITCH)], check=True)
    # the plugin's own state: its knobs and the newborn colony, so Live opens spore 41
    xml = gzip.decompress(plug_tmp.read_bytes()).decode("utf-8")
    states = re.findall(r"<ProcessorState>[\s\S]*?</ProcessorState>", xml)
    if len(states) != 1:
        raise SystemExit(f"expected one ProcessorState, found {len(states)}")
    initial = {k: SECTIONS[0][k] for k in SHOWN}
    hexs = plugin_state(initial)
    xml = xml.replace(states[0], "<ProcessorState>" + "\n".join(re.findall(".{1,80}", hexs)) + "</ProcessorState>")
    SET_OUT.write_bytes(gzip.compress(xml.encode("utf-8")))
    plug_tmp.unlink()
    samp_tmp.unlink()
    sfz.unlink()
    shutil.rmtree(stage)
    subprocess.run(["node", str(WRITER), "check", str(SET_OUT)], check=True)


if __name__ == "__main__":
    out = render()
    write_wav(WAV_OUT, out.reshape(-1), 2)
    print(f"preview -> {WAV_OUT.relative_to(PALACE)}  (spore {SEED}, {SR} Hz, {BLOCK}-sample blocks)")
    print("  start   threads loops fruit  peak dBFS  rms   guard dB  section")
    for s, st in zip(SECTIONS, section_stats(out)):
        print(f"  {st['start']:6.1f} s {st['threads']:6d} {st['loops']:5d} {st['fruit']:5d}  {st['peak']:7.1f} {st['rms']:7.1f} {st['guard']:7.1f}   {s['name'][:60]}")
    make_set()
