#!/usr/bin/env python3
"""render.py — Scene 5 of the radio-play lesson, rendered as one take.

Reads scene.json (the scene's lines, in order) and demos/*.wav (made by demos.py through
the plugin's own engine). Each spoken line is read by Kokoro in its character's fixed voice
(NARRATOR af_bella, BODY am_adam, ENGINEER am_michael), seeded so a rerun matches. Each
voice gets one gain, measured with ffmpeg's ebur128 over all its lines together, so it
reads at -22 LUFS, unless that would put its loudest peak over -2 dBFS, and then it is
held at -2; the demos keep the level demos.py gave them, matched to each other.
The SFX cue is a placeholder made here: four seconds of low noise, filtered darker as
it fades, a breath leaving a vessel heard through tissue (the cue sheet's SFX11).

Writes scene-5-release.wav (44.1 kHz stereo, stays on this Mac), scene-5-release.m4a and
render.json (each cue's start time, the measured loudness and true peak).

    ~/.venvs/kokoro/bin/python render.py
"""
import json
import re
import subprocess
import tempfile
import wave
from pathlib import Path

import numpy as np
import soundfile as sf
import torch
from kokoro import KPipeline

HERE = Path(__file__).resolve().parent
SR = 44100
VOICE_LUFS = -22.0
VOICE_PEAK_DB = -2.0      # a voice whose peaks would pass this at -22 LUFS is held lower
scene = json.loads((HERE / "scene.json").read_text())


def resample(x, sr_in):
    with tempfile.TemporaryDirectory() as d:
        a, b = Path(d) / "a.wav", Path(d) / "b.wav"
        sf.write(a, x, sr_in)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(a), "-ar", str(SR), "-ac", "1", str(b)], check=True)
        y, _ = sf.read(b)
    return y


def lufs(x):
    with tempfile.TemporaryDirectory() as d:
        a = Path(d) / "a.wav"
        sf.write(a, x, SR)
        r = subprocess.run(["ffmpeg", "-nostats", "-i", str(a), "-af", "ebur128=peak=true", "-f", "null", "-"],
                           capture_output=True, text=True).stderr
    summ = r[r.rfind("Summary"):]
    return float(re.search(r"I:\s+(-?[\d.]+) LUFS", summ).group(1)), float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", summ).group(1))


def sfx_long_exhale():
    n = int(4.0 * SR)
    t = np.arange(n) / SR
    noise = np.random.default_rng(5).normal(0, 1, n)
    cut = 900 * np.exp(-t / 1.6) + 120                # the one-pole lowpass closes as the breath runs out
    a = np.exp(-2 * np.pi * cut / SR)
    y = np.zeros(n); z = 0.0
    for i in range(n):
        z = (1 - a[i]) * noise[i] + a[i] * z
        y[i] = z
    env = np.minimum(t / 0.6, 1) * np.exp(-np.maximum(t - 0.6, 0) / 1.2)
    y *= env
    return 0.12 * y / np.abs(y).max()


torch.manual_seed(15)
pipe = KPipeline(lang_code="a", repo_id="hexgrad/Kokoro-82M")
lines = []
for who, text in scene["cues"]:
    if who in scene["voices"]:
        audio = np.concatenate([np.asarray(a) for _, _, a in pipe(text, voice=scene["voices"][who], speed=1.0)])
        lines.append((who, text, resample(audio, 24000)))
    elif who == "DEMO":
        y, sr = sf.read(HERE / "demos" / f"{text}.wav")
        assert sr == SR
        lines.append((who, text, y[:, 0]))
    else:
        lines.append((who, text, sfx_long_exhale()))

gains, voice_report = {}, {}
for v in scene["voices"]:
    joined = np.concatenate([x for w, _, x in lines if w == v])
    by_loudness = 10 ** ((VOICE_LUFS - lufs(joined)[0]) / 20)
    by_peak = 10 ** (VOICE_PEAK_DB / 20) / np.abs(joined).max()
    gains[v] = min(by_loudness, by_peak)
    voice_report[v] = dict(lufs=round(lufs(joined * gains[v])[0], 1), held_by="peak" if by_peak < by_loudness else "loudness")

parts, cues, pos = [np.zeros(int(0.5 * SR))], [], 0.5
prev = None
for who, text, x in lines:
    pause = 0.6 if who in ("DEMO", "SFX") or prev in ("DEMO", "SFX") else 0.35
    if prev is not None:
        parts.append(np.zeros(int(pause * SR))); pos += pause
    y = x * gains.get(who, 1.0)
    cues.append(dict(at_s=round(pos, 2), who=who, what=text if who in ("DEMO", "SFX") else text[:60]))
    parts.append(y); pos += len(y) / SR
    prev = who
parts.append(np.zeros(int(0.8 * SR)))
mix = np.concatenate(parts)
wav = HERE / "scene-5-release.wav"
sf.write(wav, np.stack([mix, mix], 1), SR, subtype="PCM_16")
I, tp = lufs(mix)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(wav), "-c:a", "aac", "-b:a", "192k", str(HERE / "scene-5-release.m4a")], check=True)
rep = dict(duration_s=round(len(mix) / SR, 2), integrated_lufs=I, true_peak_dbtp=tp,
           voice_lufs_target=VOICE_LUFS, voices=scene["voices"], voice_levels=voice_report, cues=cues)
(HERE / "render.json").write_text(json.dumps(rep, indent=2, ensure_ascii=False) + "\n")
print(json.dumps({k: rep[k] for k in ("duration_s", "integrated_lufs", "true_peak_dbtp")}))
