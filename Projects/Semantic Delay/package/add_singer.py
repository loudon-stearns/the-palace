"""Add your own voice to the Semantic Delay palette, in one command.

    ~/miniconda3/envs/soulx/bin/python add_singer.py my-voice.wav
    ~/miniconda3/envs/soulx/bin/python add_singer.py my-voice.wav --id singer.loudon --label "Loudon" --start 2 --end 14
    ~/miniconda3/envs/soulx/bin/python add_singer.py --record 12            # ten-odd seconds from the default mic, then the same

Any audio file works (wav, aiff, mp3, m4a); it is resampled to 24 kHz mono. The
reference should be 5-30 s of one dry voice, speaking or singing, no music under
it: the model copies the timbre it hears. The script trims leading and trailing
silence, refuses a recording that is too short, too quiet or clipped, registers
it with the running helper (which caches its pitch on disk, so it survives a
restart), lists the palette so you can see where the Voice knob will find it,
and sings the project's standard four-second phrase through it so you can hear
yourself at once. Everything it made lands in proofs/add-singer-<date>/<id>/.

Idempotent: the same --id again replaces the earlier recording.
"""
import argparse, json, os, subprocess, sys, time
from pathlib import Path
import numpy as np, librosa, soundfile as sf

HOME = Path.home()
PREFIX = HOME / "Library/Application Support/Semantic Delay/helper"
SOCK = Path(f"/tmp/semantic-delay-{os.getuid()}/daemon.sock")
PHRASE_SRC = HOME / "Documents/soulx/SoulX-Singer/example/audio/music.mp3"   # the phrase every proof sings
SR = 24000
MIN_S, MAX_S = 5.0, 30.0

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("audio", nargs="?", help="a recording of the voice (any format)")
ap.add_argument("--record", type=float, metavar="SECONDS", help="record from the default microphone with ffmpeg instead")
ap.add_argument("--device", default=":default", help="ffmpeg avfoundation audio device, e.g. ':3' (default: the system input)")
ap.add_argument("--id", default="singer.loudon", help="the singer id the plugin will list (default singer.loudon)")
ap.add_argument("--label", default=None, help="the name shown for it (default: the id's last part)")
ap.add_argument("--start", type=float, default=None, help="use the file from this second")
ap.add_argument("--end", type=float, default=None, help="...to this second")
ap.add_argument("--no-sing", action="store_true", help="register only; don't sing the test phrase")
ap.add_argument("--out", default=None, help="folder for the proof (default proofs/add-singer-<date>/<id>)")
a = ap.parse_args()

label = a.label or a.id.split(".")[-1].replace("-", " ").title()
out = Path(a.out) if a.out else Path(__file__).resolve().parent / f"proofs/add-singer-{time.strftime('%Y-%m-%d')}" / a.id
out.mkdir(parents=True, exist_ok=True)
report = {"when": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "id": a.id, "label": label, "checks": []}
def check(name, ok, detail=""):
    report["checks"].append({"check": name, "ok": bool(ok), "detail": detail}); print(("ok   " if ok else "FAIL ") + name, detail)
    return ok

# 1. get the recording
if a.record:
    src = out / "recorded.wav"
    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-f", "avfoundation", "-i", a.device,
           "-t", str(a.record), "-ac", "1", "-ar", str(SR), str(src)]
    print(f"recording {a.record:.0f} s from {a.device} — speak or sing now")
    r = subprocess.run(cmd, capture_output=True, text=True)
    if not check("recorded from the microphone", r.returncode == 0 and src.exists(), r.stderr.strip()[-200:]):
        print("if ffmpeg says the device is not found, list them: ffmpeg -f avfoundation -list_devices true -i ''"); sys.exit(1)
elif a.audio:
    src = Path(a.audio).expanduser()
    if not check("the file exists", src.exists(), str(src)): sys.exit(1)
else:
    ap.error("give a recording, or --record SECONDS")

y, _ = librosa.load(str(src), sr=SR, mono=True)
if a.start is not None or a.end is not None:
    y = y[int((a.start or 0) * SR): int(a.end * SR) if a.end else None]
raw_s = len(y) / SR
report["source"] = {"file": str(src), "seconds_used": round(raw_s, 2)}

# 2. check it is a usable reference
peak = float(np.abs(y).max()) if len(y) else 0.0
clipped = float(np.mean(np.abs(y) > 0.99)) if len(y) else 0.0
yt, idx = librosa.effects.trim(y, top_db=35)
sec = len(yt) / SR
rms_db = 20 * np.log10(np.sqrt(np.mean(yt ** 2)) + 1e-9) if len(yt) else -120
ok = check("not silent", peak > 0.01, f"peak {peak:.3f}")
ok &= check("not clipped", clipped < 0.001, f"{clipped*100:.2f}% of samples at full scale")
ok &= check(f"between {MIN_S:.0f} and {MAX_S:.0f} s once silence is trimmed", MIN_S <= sec <= MAX_S,
            f"{sec:.1f} s (trimmed {idx[0]/SR:.1f} s from the start, {(len(y)-idx[1])/SR:.1f} s from the end)")
ok &= check("loud enough to copy", rms_db > -40, f"rms {rms_db:.1f} dBFS")
report["reference"] = {"seconds": round(sec, 2), "peak": round(peak, 3), "rms_dbfs": round(float(rms_db), 1)}
if sec > MAX_S: yt = yt[: int(MAX_S * SR)]; print(f"  using the first {MAX_S:.0f} s")
if not ok:
    (out / "report.json").write_text(json.dumps(report, indent=2)); print("not registered — fix the recording and run again"); sys.exit(1)
yt = (yt / max(peak, 1e-6) * 0.7).astype(np.float32)   # the model hears one level whatever the mic gave
sf.write(out / "reference.wav", yt, SR, subtype="PCM_16")

# 3. register it with the running helper
sys.path.insert(0, str(PREFIX))
try:
    from client import DaemonClient
except ImportError:
    print(f"the helper is not installed at {PREFIX}; run install-helper.sh first"); sys.exit(1)
if not SOCK.exists():
    print(f"the helper is not running (no {SOCK}); install-helper.sh --status"); sys.exit(1)
with DaemonClient(SOCK) as c:
    t0 = time.time()
    r = c.prompts_register(a.id, label, yt.tobytes(), SR)
    check("registered with the helper", "error" not in r, f"{time.time()-t0:.1f} s, pitch cached")
    report["register_reply"] = r.get("result", r)
    palette = [(q["id"], q.get("label")) for q in c.prompts_list().get("prompts", [])]
    pos = [i for i, _ in palette].index(a.id) if a.id in [i for i, _ in palette] else -1
    check("listed in the palette", pos >= 0, f"Voice knob position {pos} of {len(palette)}: " + ", ".join(i for i, _ in palette))
    report["palette"] = palette; report["voice_knob_position"] = pos
    if not a.no_sing:
        full, _ = librosa.load(str(PHRASE_SRC), sr=SR)
        phrase = full[int(10.0 * SR): int(14.0 * SR)].astype(np.float32)
        sf.write(out / "phrase-in.wav", phrase, SR, subtype="PCM_16")
        r = c.convert(a.id, phrase.tobytes(), SR, n_steps=16, output_sample_rate=SR)
        sung = np.frombuffer(r.audio_out, dtype=np.float32)
        sf.write(out / f"phrase-sung-by-{a.id}.wav", sung, SR, subtype="PCM_16")
        check("sang the test phrase in the new voice", len(sung) > SR and np.isfinite(sung).all(),
              f"rtf {r.rtf:.2f}, pitch shift {r.applied_pitch_shift} st, peak {np.abs(sung).max():.3f}")
        report["sung"] = {"rtf": round(r.rtf, 2), "wall_clock_ms": r.wall_clock_ms, "shift_st": r.applied_pitch_shift}
(out / "report.json").write_text(json.dumps(report, indent=2))
print(f"\n{a.id} is in the palette. Hear it: {out / f'phrase-sung-by-{a.id}.wav'}" if not a.no_sing else f"\n{a.id} is in the palette.")
