"""Prove the real install: the helper launchd started from ~/Library/LaunchAgents
answers at the real socket, has a singer registered for good, and sings a phrase.

Unlike test_package.py this touches the real install on purpose: it registers
the SoulX example singer under the id `singer.soulx-example` so the plugin finds
one voice when Live opens. Run with the soulx python.
"""
import json, os, subprocess, sys, time
from pathlib import Path
import numpy as np, librosa, soundfile as sf

HOME = Path.home()
PREFIX = HOME / "Library/Application Support/Semantic Delay/helper"
SOCK = Path(f"/tmp/semantic-delay-{os.getuid()}/daemon.sock")
SOULX = HOME / "Documents/soulx/SoulX-Singer"
LABEL = "com.LoudonLive.SemanticDelay.helper"
OUT = Path(__file__).resolve().parent / "proofs/real-install-2026-11-29"
SR = 24000
sys.path.insert(0, str(PREFIX))
from client import DaemonClient  # the installed copy

report = {"when": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "checks": []}
def check(name, ok, detail):
    report["checks"].append({"check": name, "ok": bool(ok), "detail": detail}); print(("PASS" if ok else "FAIL"), name, "-", detail)

p = subprocess.run(["launchctl", "print", f"gui/{os.getuid()}/{LABEL}"], capture_output=True, text=True)
pid = next((l.split("=")[1].strip() for l in p.stdout.splitlines() if l.strip().startswith("pid =")), None)
check("launchd holds the helper under the real label", p.returncode == 0 and pid, f"pid {pid}")
check("the plist is in ~/Library/LaunchAgents", (HOME / f"Library/LaunchAgents/{LABEL}.plist").exists(), str(HOME / f"Library/LaunchAgents/{LABEL}.plist"))

t0 = time.monotonic(); h = None
while time.monotonic() - t0 < 120:
    try:
        with DaemonClient(SOCK) as c: h = c.hello()["result"] if "result" in c.hello() else c.hello()
    except Exception: h = None
    if h and h.get("model", {}).get("loaded"): break
    time.sleep(2)
check("the model is loaded at the real socket", h and h["model"]["loaded"], f"device {h['model']['device'] if h else '?'}, build {h.get('build') if h else '?'}")

prompt, _ = librosa.load(str(SOULX / "example/audio/zh_prompt.mp3"), sr=SR)
full, _ = librosa.load(str(SOULX / "example/audio/music.mp3"), sr=SR)
phrase = full[int(10.0 * SR): int(14.0 * SR)].astype(np.float32)
with DaemonClient(SOCK) as c:
    reg = c.prompts_register("singer.soulx-example", "SoulX example singer (zh_prompt)", prompt.astype(np.float32).tobytes(), SR)
    ids = [q["id"] for q in c.prompts_list().get("prompts", [])]
    r = c.convert("singer.soulx-example", phrase.tobytes(), SR, n_steps=16, output_sample_rate=SR)
check("a singer is registered for good", "singer.soulx-example" in ids, ", ".join(ids))
sung = np.frombuffer(r.audio_out, dtype=np.float32)
sf.write(OUT / "phrase-in.wav", phrase, SR, subtype="PCM_16")
sf.write(OUT / "phrase-sung-by-installed-helper.wav", sung, SR, subtype="PCM_16")
n = min(len(sung), len(phrase)); corr = float(np.corrcoef(sung[:n], phrase[:n])[0, 1])
report["convert"] = {"seconds_in": round(len(phrase)/SR, 2), "seconds_out": round(len(sung)/SR, 2), "rtf": round(r.rtf, 2),
                     "wall_clock_ms": r.wall_clock_ms, "waveform_corr_with_input": round(corr, 3), "peak": round(float(np.abs(sung).max()), 3)}
check("a phrase is sung through the installed helper", abs(len(sung)-len(phrase)) < SR//10 and abs(corr) < 0.5 and np.abs(sung).max() > 0.01,
      f"{report['convert']['seconds_out']} s out, RTF {r.rtf:.2f}, corr {corr:.3f}")
report["hello"] = h; report["pid"] = pid
(OUT / "report.json").write_text(json.dumps(report, indent=2))
print("all pass" if all(c["ok"] for c in report["checks"]) else "SOMETHING FAILED")
