# Three sounds whose shapes are known before the oracle hears them, so its reading can be checked:
# a still sine drone, a wide noise sweep that brightens, and fast plucks that stop into silence.
# Usage: python3 make-test-sounds.py   (writes test-sounds/*.wav beside this file; audio stays out of git)
import numpy as np, wave, os
sr = 44100
here = os.path.join(os.path.dirname(os.path.abspath(__file__)), "test-sounds")
os.makedirs(here, exist_ok=True)
def save(name, x):
    x = np.clip(x, -1, 1)
    if x.ndim == 1: x = np.stack([x, x], 1)
    with wave.open(os.path.join(here, name), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x * 32000).astype("<i2").tobytes())
t = np.arange(int(sr * 8)) / sr
rng = np.random.default_rng(3)
save("still-sine.wav", 0.4 * np.sin(2 * np.pi * 110 * t) * np.minimum(1, t / 0.5))
def lp(x, cut):
    y = np.zeros_like(x); a = 0.0
    for i in range(len(x)): a += cut[i] * (x[i] - a); y[i] = a
    return y
cut = np.exp(np.linspace(np.log(0.01), np.log(0.9), len(t)))
save("noise-sweep-wide.wav", np.stack([lp(rng.standard_normal(len(t)), cut) * 0.3, lp(rng.standard_normal(len(t)), cut) * 0.3], 1))
x = np.zeros(len(t))
for k in range(20):
    s, n = int(k * 0.2 * sr), int(0.15 * sr); tt = np.arange(n) / sr
    x[s:s + n] += 0.5 * np.sign(np.sin(2 * np.pi * 220 * 2 ** (rng.integers(0, 12) / 12) * tt)) * np.exp(-tt * 25)
save("plucks-then-silence.wav", x)
print("wrote", sorted(os.listdir(here)))
