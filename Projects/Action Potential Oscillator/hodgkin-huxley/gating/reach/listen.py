"""listen.py — one lone neuron at A2, 48 kHz, every knob at its default but these: a short spike
(0.25 ms) at Gating 0 then 1, then a long spike (2 ms) at Gating 0 then 1. Two seconds each with
a quarter second between. The engine's own level evening keeps them matched. Writes
gating-reach.wav; afconvert makes the m4a beside it."""
import os, subprocess, wave, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); SR = 48000; parts = []
for spike in (0.25, 2.0):
    for g in (0, 1):
        out = f"/tmp/apo_listen_{spike}_{g}.f32"
        subprocess.run([os.path.join(HERE, "render"), "45", str(spike), "0", str(g), str(SR), "2.5", out], capture_output=True, check=True)
        y = np.fromfile(out, np.float32)[int(0.5 * SR):].astype(float)
        f = np.minimum(1, np.minimum(np.arange(len(y)), len(y) - 1 - np.arange(len(y))) / (0.01 * SR))
        parts += [y * f * 2.5, np.zeros(SR // 4)]
x = np.concatenate(parts); x = x / np.max(np.abs(x)) * 0.5
w = wave.open(os.path.join(HERE, "gating-reach.wav"), "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((x * 32767).astype("<i2").tobytes()); w.close()
subprocess.run(["afconvert", "-f", "m4af", "-d", "aac", "-b", "160000", os.path.join(HERE, "gating-reach.wav"), os.path.join(HERE, "gating-reach.m4a")], check=True)
