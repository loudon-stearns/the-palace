"""Sixteen footsteps for the walker, from Stable Audio Open (small-sfx), one seed each.
The recipe is the Shop's own: Shop/Stable Audio Open/proofs/2026-11-15-twenty-steps/walk.py, whose walk of twenty
generated steps Loudon picked over one step repeated (2026-11-25). Same prompt, same seeds 2001-2024, same cut.
Here the cut steps are saved one file each (48 kHz mono, peak at 1.0) so the film can place each on its own frame;
that proof saved only its finished walk. The steps are mood, not measurement: they say "walking", and nothing about
the links. Run: <main>/_tools/stable-audio-3/.venv/bin/python steps.py      -> steps/step-01.wav ... + steps.json"""
import json, time
from pathlib import Path
import numpy as np, torch, torchaudio, soundfile as sf
from stable_audio_3 import StableAudioModel
OUT = Path(__file__).parent; SR = 44_100; OUT_SR = 48_000
PROMPT = "a single footstep on a stone floor, close, then silence"
SEEDS = range(2001, 2025); KEEP = 16
def env(x, w=0.005):
    n = int(w * SR); m = len(x) // n; return np.sqrt((x[:m * n].reshape(m, n) ** 2).mean(1)), n
def cut(x, longest=0.6):
    e, n = env(x); p = int(e.argmax()); a = p
    while a > 0 and p - a < 10 and e[a - 1] > e[p] * 0.05: a -= 1
    b = p
    while b < len(e) - 1 and (b - a) * n < longest * SR and e[b:b + 10].max() > e[p] * 0.01: b += 1
    before = e[max(0, a - 60):a]; iso = 20 * np.log10(e[p] / (np.median(before) + 1e-6)) if len(before) else 0.0
    c = x[max(0, a * n - 88):b * n].copy(); fi, fo = 88, min(len(c) // 4, int(0.012 * SR))
    c[:fi] *= np.linspace(0, 1, fi); c[-fo:] *= np.linspace(1, 0, fo)
    return c / (np.abs(c).max() + 1e-9), float(iso)
t = time.time(); m = StableAudioModel.from_pretrained("small-sfx"); load = round(time.time() - t, 1)
takes = []
for s in SEEDS:
    t = time.time(); a = m.generate(prompt=PROMPT, duration=3, seed=s); g = round(time.time() - t, 2)
    x = (a[0] if a.dim() == 3 else a).detach().cpu().float().numpy().mean(0); c, iso = cut(x)
    takes.append({"seed": s, "clip": c, "cut_sec": round(len(c) / SR, 3), "isolation_db": round(iso, 1), "gen_sec": g})
ok = [k for k in takes if 0.08 <= k["cut_sec"] <= 0.6]
kept = sorted(ok, key=lambda k: -k["isolation_db"])[:KEEP]; kept.sort(key=lambda k: k["seed"])
(OUT / "steps").mkdir(exist_ok=True)
files = []
for i, k in enumerate(kept, 1):
    y = torchaudio.functional.resample(torch.from_numpy(k["clip"].astype(np.float32)), SR, OUT_SR).numpy()
    y = y / (np.abs(y).max() + 1e-9) * 0.98
    # where the step's sound starts inside its file: first sample above a tenth of the peak
    onset = int(np.argmax(np.abs(y) > 0.1))
    name = f"steps/step-{i:02d}.wav"; sf.write(OUT / name, y, OUT_SR, subtype="PCM_16")
    files.append({"file": name, "seed": k["seed"], "sec": round(len(y) / OUT_SR, 3), "isolation_db": k["isolation_db"], "onset_ms_in_file": round(onset / OUT_SR * 1000, 1)})
rec = {"made": time.strftime("%Y-%m-%d"), "prompt": PROMPT, "model": "small-sfx", "settings": "steps 8, cfg 1.0, pingpong (defaults)", "load_sec": load,
       "gen_sec_each": [k["gen_sec"] for k in takes], "takes": len(takes), "usable": len(ok), "kept": files,
       "kept_by": "cut between 0.08 and 0.6 s, then the sixteen whose onset stands furthest above the 0.3 s before it", "heard_by": "nobody"}
(OUT / "steps.json").write_text(json.dumps(rec, indent=1) + "\n")
print(json.dumps({"load": load, "gen": rec["gen_sec_each"], "usable": len(ok), "kept": [(f["seed"], f["sec"], f["isolation_db"], f["onset_ms_in_file"]) for f in files]}))
