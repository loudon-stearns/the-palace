#!/usr/bin/env python3
"""measure.py — the numbers a feel-word promises, read off a probe render.
   python3 measure.py <file.wav> <on_s> <off_s>   → one line of JSON"""
import sys, json, wave, numpy as np

def load(p):
    with open(p, "rb") as f: b = f.read()
    i = b.find(b"data"); n = int.from_bytes(b[i+4:i+8], "little")
    x = np.frombuffer(b[i+8:i+8+n], dtype="<f4").reshape(-1, 2)
    return x[:, 0].astype(np.float64)

SR = 48000
x = load(sys.argv[1]); on, off = float(sys.argv[2]), float(sys.argv[3])
hop = 48  # 1 ms
fr = len(x) // hop
env = np.sqrt(np.mean(x[: fr * hop].reshape(fr, hop) ** 2, axis=1) + 1e-20)
env = np.convolve(env, np.ones(5) / 5, mode="same")  # 5 ms smoothing; enough to see past one cycle at C3
db = 20 * np.log10(env + 1e-12)
i_on, i_off = int(on * 1000), int(off * 1000)
held = env[i_on:i_off]; pk_i = i_on + int(np.argmax(held)); pk = env[pk_i]
out = {"peak_db": round(float(db[pk_i]), 1)}
# attack: 10% → 90% of the held peak
a10 = i_on + int(np.argmax(held >= 0.1 * pk)); a90 = i_on + int(np.argmax(held >= 0.9 * pk))
out["attack_ms"] = max(0, a90 - a10)
# decay: peak → 20 dB below it, while the key is down
after = db[pk_i:i_off] - db[pk_i]; k = np.argmax(after <= -20)
out["decay_ms"] = int(k) if after[k] <= -20 else None
# sustain: level just before the key lifts, relative to the peak
out["sustain_db"] = round(float(db[i_off - 10] - db[pk_i]), 1)
# release: key up → 40 dB below the level at key up
rel = db[i_off:] - db[i_off - 1]; k = np.argmax(rel <= -40)
out["release_ms"] = int(k) if rel[k] <= -40 else None
# brightness: spectral centroid over the middle of the held note
s0, s1 = int((on + 0.3) * SR), int(min(off, on + 1.3) * SR)
if s1 - s0 < 4800: s0, s1 = int(on * SR), int(on * SR) + 4800
seg = x[s0:s1] * np.hanning(s1 - s0); sp = np.abs(np.fft.rfft(seg)); fq = np.fft.rfftfreq(s1 - s0, 1 / SR)
out["centroid_hz"] = round(float(np.sum(fq * sp) / (np.sum(sp) + 1e-20)), 1)
out["held_rms_db"] = round(float(20 * np.log10(np.sqrt(np.mean(x[s0:s1] ** 2)) + 1e-12)), 1)
# harmonics: each harmonic's level in dB (the driver compares two renders, so the saw's own slope cancels)
f0 = float(sys.argv[4]) if len(sys.argv) > 4 else 0
if f0:
    hs = []
    for n in range(1, int(10000 / f0)):
        band = (fq > n * f0 * 0.97) & (fq < n * f0 * 1.03)
        if band.any(): hs.append(round(float(20 * np.log10(sp[band].max() + 1e-20)), 2))
    out["harmonics_db"] = hs
# pitch: autocorrelation over 0.5 s of the held note (shortest lag within 10% of best)
s0 = int((on + 0.3) * SR); W = int(0.5 * SR); seg = x[s0:s0 + W]
if len(seg) == W and np.std(seg) > 1e-6:
    F = np.fft.rfft(seg - seg.mean(), 2 * W); ac = np.fft.irfft(F * np.conj(F))[:W]
    ac = ac / (ac[0] + 1e-20); neg = np.argmax(ac < 0)          # past the first dip below zero,
    hz = None
    if neg:
        mx = ac[neg:W // 2].max()                                   # the first peak within 10% of the best is the period
        for lag in range(neg + 1, W // 2 - 1):
            if ac[lag] >= 0.9 * mx and ac[lag] >= ac[lag - 1] and ac[lag] >= ac[lag + 1]:
                d = ac[lag - 1] - 2 * ac[lag] + ac[lag + 1]
                hz = SR / (lag + (0.5 * (ac[lag - 1] - ac[lag + 1]) / d if d else 0)); break
    out["pitch_hz"] = round(hz, 2) if hz else None
# rate: a slow wave's cycles per second, from its zero crossings (LFO straight to the output)
xs = x[int(on * SR):]; zc = np.where(np.diff(np.signbit(xs - xs.mean())))[0]
out["rate_hz"] = round(float((len(zc) - 1) / 2 / ((zc[-1] - zc[0]) / SR)), 4) if len(zc) > 2 else None
print(json.dumps(out))
