"""
run_echo_test.py — the plugin's code, live against the helper, in real time.

Builds tests/echo_through_helper.cpp (the plugin's own Algorithm.h and
HelperLink.h, no JUCE), starts the helper on a private socket, registers the
reference singer, and plays the two-phrase input through the plugin's audio
thread at the speed of a sound card. Every echo the plugin plays is logged:
when it was due, when it started, how late. Then the output is measured and
pictured.

  ~/miniconda3/envs/soulx/bin/python run_echo_test.py --backend stub    # seconds, no model
  ~/miniconda3/envs/soulx/bin/python run_echo_test.py --backend soulx   # the real model, ~2 min
  ... --sync 4 --tempo 100 --delay 14   # one bar at 100 bpm: 14 s rounds up to 6 bars, from each phrase's start

Synced, the test also checks the grid: every echo must start a whole number of
the note value after its phrase's first sample, to the sample, every phrase the
same number, and no echo may start before the one before it has finished. It writes the output with a click on
every beat (accent on the one), so the lock can be heard.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

os.environ.setdefault("PYTORCH_ENABLE_MPS_FALLBACK", "1")

import numpy as np
import soundfile as sf

HERE = Path(__file__).resolve().parent
PLUGIN = HERE.parent
BUNDLE = PLUGIN.parent
STANDALONE = BUNDLE / "standalone"
sys.path.insert(0, str(STANDALONE))
sys.path.insert(0, str(BUNDLE / "daemon"))

from client import DaemonClient  # noqa: E402
from audio_io import f32_to_bytes  # noqa: E402
from stage15_real_daemon import start_helper, wait_hello  # noqa: E402

SR = 44100
INPUT = STANDALONE / "demo/stage15-real-daemon/input-two-phrases-44k.wav"
SINGER = Path.home() / "Documents/soulx/SoulX-Singer/example/audio/zh_prompt.mp3"
PROMPT_ID = "spirit.huehuecoyotl.v1"
MACHINERY_SRC = BUNDLE.parent / "VST Template/machinery/src"


def build(binary: Path) -> None:
    subprocess.run(["clang++", "-std=c++20", "-O2", f"-I{PLUGIN / 'src'}", f"-I{MACHINERY_SRC}",
                    str(HERE / "echo_through_helper.cpp"), "-o", str(binary)], check=True)


SYNC_BEATS = [0.0, 0.75, 1.0, 2.0, 4.0, 8.0]   # Algorithm.h's kSyncBeats, in 4/4
SYNC_NAMES = ["free", "1/8 dotted", "1/4", "1/2 bar", "1 bar", "2 bars"]


def click_track(n: int, tempo: float) -> np.ndarray:
    """A quiet click on every beat, the one accented, the way a DAW's metronome ticks."""
    x = np.zeros(n, dtype=np.float32)
    beat = 60.0 / tempo * SR
    t = np.arange(int(0.02 * SR)) / SR
    for k in range(int(n / beat) + 1):
        i = int(round(k * beat))
        f, g = (1760.0, 0.25) if k % 4 == 0 else (880.0, 0.12)
        tick = g * np.sin(2 * np.pi * f * t) * np.exp(-t / 0.004)
        x[i:i + len(tick)] += tick[: max(0, n - i)]
    return x


def grid_check(rep: dict, sync: int, tempo: float, delay: float) -> dict:
    unit = SYNC_BEATS[sync] * 60.0 / tempo * SR
    rows = []
    for e in rep["echoes"]:
        units = (e["start_sample"] - e["onset_sample"]) / unit
        rows.append(dict(phrase=e["phrase"], repeat=e["repeat"], units=round(units, 4),
                         off_grid_samples=round(abs(units - round(units)) * unit, 2),
                         late_s=e["late_s"]))
    on_grid = all(r["off_grid_samples"] <= 1.0 for r in rows)
    first = {r["units"] for r in rows if r["repeat"] == 1}
    one_distance = len(first) == 1
    spans = sorted((e["start_s"], e["start_s"] + e["len_s"]) for e in rep["echoes"])
    no_collisions = all(b[0] >= a[1] - 1e-3 for a, b in zip(spans, spans[1:]))
    return dict(unit=SYNC_NAMES[sync], unit_s=round(unit / SR, 4), tempo=tempo, rows=rows,
                on_grid=on_grid, one_distance=one_distance, no_collisions=no_collisions)


def picture(dry: np.ndarray, out: np.ndarray, rep: dict, path: Path, tempo: float = 0.0) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    t_out = np.arange(len(out)) / SR
    fig, ax = plt.subplots(2, 1, figsize=(12, 5), sharex=True)
    ax[0].plot(np.arange(len(dry)) / SR, dry, lw=0.4, color="#555")
    ax[0].set_title("what went in (two sung phrases)", loc="left", fontsize=10)
    ax[1].plot(t_out, out, lw=0.4, color="#1f6f8b")
    if tempo > 0:
        bar = 4 * 60.0 / tempo
        for a_ in ax:
            for k in range(int(t_out[-1] / bar) + 1):
                a_.axvline(k * bar, color="#d9a400", lw=0.5, alpha=0.6)
    for e in rep["echoes"]:
        ax[1].axvline(e["due_s"], color="#999", ls="--", lw=0.8)
        c = "#c0392b" if e["late_s"] > 0.01 else "#27ae60"
        ax[1].axvspan(e["start_s"], e["start_s"] + e["len_s"], color=c, alpha=0.12)
        ax[1].text(e["start_s"], 0.9 * np.abs(out).max(), f"p{e['phrase']} r{e['repeat']}"
                   + (f"\n+{e['late_s']:.1f} s late" if e["late_s"] > 0.01 else "\non time"), fontsize=7, va="top")
    ax[1].set_title("what the plugin played (dry + echoes; dashed = when each echo was due)", loc="left", fontsize=10)
    ax[1].set_xlabel("seconds")
    fig.tight_layout()
    fig.savefig(path, dpi=130)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--backend", choices=("stub", "soulx"), default="stub")
    ap.add_argument("--delay", type=float, default=12.0)
    ap.add_argument("--repeats", type=int, default=2)
    ap.add_argument("--hold", type=float, default=1.0)
    ap.add_argument("--letgo", type=float, default=0.5)
    ap.add_argument("--steps", type=int, default=16)
    ap.add_argument("--sync", type=int, default=0, help="Sync's index: 0 free, 1 1/8 dotted, 2 1/4, 3 1/2 bar, 4 1 bar, 5 2 bars")
    ap.add_argument("--tempo", type=float, default=120.0)
    a = ap.parse_args()

    out_dir = PLUGIN / "proofs" / (f"echo-through-helper-{a.backend}" + (f"-sync-{a.sync}-{a.tempo:g}bpm" if a.sync else ""))
    out_dir.mkdir(parents=True, exist_ok=True)
    work = Path(tempfile.mkdtemp(prefix="sd-plugin-"))
    binary = work / "echo_through_helper"
    build(binary)

    dry, sr = sf.read(str(INPUT), dtype="float32")
    assert sr == SR
    dry.astype("<f4").tofile(work / "in.f32")

    log = out_dir / "helper.log"
    log.write_text("")
    sock = work / "daemon.sock"
    cmd = [sys.executable, str(BUNDLE / "daemon/semantic_delay_daemon.py"), "--backend", a.backend,
           "--sock", str(sock), "--pidfile", str(work / "daemon.pid"), "--prompts-dir", str(work / "prompts")]
    proc = subprocess.Popen(cmd, stdout=open(log, "a"), stderr=subprocess.STDOUT)
    try:
        t0 = time.monotonic()
        h = wait_hello(sock, want_loaded=(a.backend == "soulx"))
        ready = time.monotonic() - t0
        import librosa
        singer, _ = librosa.load(str(SINGER), sr=SR)
        with DaemonClient(sock) as c:
            c.prompts_register(PROMPT_ID, "Huehuecoyotl (SoulX example singer)",
                               f32_to_bytes(singer.astype(np.float32)), SR)

        env = dict(os.environ, SEMANTIC_DELAY_SOCK=str(sock))
        t1 = time.monotonic()
        r = subprocess.run([str(binary), str(work / "in.f32"), str(SR), str(work / "out.f32"),
                            str(a.delay), str(a.repeats), str(a.hold), str(a.letgo), str(a.steps), "0"]
                           + ([str(a.sync), str(a.tempo)] if a.sync else []),
                           env=env, capture_output=True, text=True, check=True)
        wall = time.monotonic() - t1
        rep = json.loads(r.stdout)
        with DaemonClient(sock) as c:
            c.shutdown()
        proc.wait(timeout=30)
    finally:
        if proc.poll() is None:
            proc.kill()

    out = np.fromfile(work / "out.f32", dtype="<f4").reshape(-1, 2)
    peak = float(np.abs(out).max())
    mono = out[:, 0] / max(peak, 1.0)
    sf.write(out_dir / "plugin-output.wav", out / max(peak, 1.0), SR, subtype="PCM_16")
    picture(dry, mono, rep, out_dir / "timeline.png", a.tempo if a.sync else 0.0)
    if a.sync:
        rep["grid"] = grid_check(rep, a.sync, a.tempo, a.delay)
        click = click_track(len(out), a.tempo)
        both = out / max(peak, 1.0) + click[:, None]
        sf.write(out_dir / "plugin-output-with-click.wav", both / max(1.0, float(np.abs(both).max())), SR, subtype="PCM_16")

    rep.update(backend=a.backend, device=h["model"].get("device"), helper_ready_s=round(ready, 1),
               run_wall_s=round(wall, 1), delay_s=a.delay, repeats=a.repeats, hold=a.hold,
               letgo=a.letgo, steps=a.steps, sync=SYNC_NAMES[a.sync], tempo=a.tempo if a.sync else None, output_peak=round(peak, 3),
               finite=bool(np.isfinite(out).all()))
    (out_dir / "report.json").write_text(json.dumps(rep, indent=2))
    print(json.dumps(rep, indent=2))


if __name__ == "__main__":
    main()
