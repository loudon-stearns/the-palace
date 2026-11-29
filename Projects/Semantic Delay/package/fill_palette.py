"""Fill the installed helper's palette: register the other SoulX example voices
beside `singer.soulx-example`, so the plugin's Voice knob has real choices, and
sing one phrase through every singer so the voices can be compared by ear.

Touches the real install on purpose (like prove_real_install.py). Run with the
soulx python. Idempotent: registering an id again replaces it.
"""
import json, os, sys, time
from pathlib import Path
import numpy as np, librosa, soundfile as sf

HOME = Path.home()
PREFIX = HOME / "Library/Application Support/Semantic Delay/helper"
SOCK = Path(f"/tmp/semantic-delay-{os.getuid()}/daemon.sock")
AUDIO = HOME / "Documents/soulx/SoulX-Singer/example/audio"
OUT = Path(__file__).resolve().parent / "proofs/palette-2026-11-29"
SR = 24000
sys.path.insert(0, str(PREFIX))
from client import DaemonClient  # the installed copy

# id, label, file, (start, end) seconds of the file to use as the reference
PALETTE = [
    ("singer.soulx-english", "SoulX English singer (en_prompt)", "en_prompt.mp3", None),
    ("singer.soulx-demo",    "SoulX SVC demo singer (svc_prompt_demo)", "svc_prompt_demo.mp3", None),
    ("singer.soulx-target",  "SoulX SVC demo target voice (svc_target_demo, 20-30 s)", "svc_target_demo.mp3", (20.0, 30.0)),
]

OUT.mkdir(parents=True, exist_ok=True)
report = {"when": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "registered": [], "sung": []}
full, _ = librosa.load(str(AUDIO / "music.mp3"), sr=SR)
phrase = full[int(10.0 * SR): int(14.0 * SR)].astype(np.float32)   # the same phrase prove_real_install.py sang
sf.write(OUT / "phrase-in.wav", phrase, SR, subtype="PCM_16")

with DaemonClient(SOCK) as c:
    for pid, label, fn, span in PALETTE:
        y, _ = librosa.load(str(AUDIO / fn), sr=SR)
        if span: y = y[int(span[0]*SR): int(span[1]*SR)]
        r = c.prompts_register(pid, label, y.astype(np.float32).tobytes(), SR)
        report["registered"].append({"id": pid, "label": label, "seconds": round(len(y)/SR, 1), "reply": r.get("result", r)})
        print("registered", pid, round(len(y)/SR, 1), "s")
    ids = [(q["id"], q.get("label")) for q in c.prompts_list().get("prompts", [])]
    report["palette"] = ids
    print("palette:", [i for i, _ in ids])
    for sid, _ in ids:
        r = c.convert(sid, phrase.tobytes(), SR, n_steps=16, output_sample_rate=SR)
        sung = np.frombuffer(r.audio_out, dtype=np.float32)
        sf.write(OUT / f"phrase-sung-by-{sid}.wav", sung, SR, subtype="PCM_16")
        report["sung"].append({"id": sid, "rtf": round(r.rtf, 2), "wall_clock_ms": r.wall_clock_ms, "shift_st": r.applied_pitch_shift, "peak": round(float(np.abs(sung).max()), 3)})
        print("sung by", sid, "rtf", round(r.rtf, 2), "shift", r.applied_pitch_shift)
(OUT / "report.json").write_text(json.dumps(report, indent=2))
print("done")
