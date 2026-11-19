"""
The sound under me — Lateral Access, as its window waking described it (Daily Page, 2026-11-18).

"A low pad through a slow, uneven chorus, the sound of glass-block light, with something faint and
unresolved underneath, like a train a long way off. It gets loud at the song, at 'speeding over hills
on motorcycles,' and it drops out entirely for the Proust quote."

Stable Audio Open makes the materials (a pad, a far train); the arc, the chorus, the drop-out and the
mix are done by hand, because an arc asked for in words has not held (Shop/Stable Audio Open.md).

The arc follows the page read aloud, compressed to about 96 s:
   0–30   opening, the attic, the filter        pad low, chorus slow
  30–48   the therapeutic dimension              the train comes in, far
  48–70   the new song                           swell; loudest at ~62 s ("motorcycles over hills")
  70–80   cross-domain resonance                 settle
  80–88   Proust                                 nothing at all
  88–96   Bachelard, Whitman, Rilke              the pad comes back, faint, and goes

Run:  "<main checkout>/_tools/stable-audio-3/.venv/bin/python" "<this file>"
"""
import json, subprocess, time
from pathlib import Path
import numpy as np, torch
from stable_audio_3 import StableAudioModel

OUT = Path(__file__).parent
SR = 44_100
TOTAL = 96.0
rec = {"made": "2026-11-18", "takes": []}

def gen(model, prompt, dur, seed):
    t = time.time()
    a = model.generate(prompt=prompt, duration=dur, seed=seed)
    a = a[0] if a.dim() == 3 else a
    x = a.detach().cpu().float().numpy()
    if x.shape[0] == 1: x = np.vstack([x, x])
    rec["takes"].append({"prompt": prompt, "dur": dur, "seed": seed, "gen_sec": round(time.time() - t, 2)})
    return x[:, : int(dur * SR)]

t = time.time(); music = StableAudioModel.from_pretrained("small-music"); rec["load_music"] = round(time.time() - t, 1)
pad = gen(music, "a low warm synth pad, slow, soft, diffuse, sustained, wide stereo, no drums, no melody", 60, 11)
t = time.time(); sfx = StableAudioModel.from_pretrained("small-sfx"); rec["load_sfx"] = round(time.time() - t, 1)
train = gen(sfx, "a train very far away at night, a distant horn and a low rumble across fields, faint", 12, 5)

n = int(TOTAL * SR); tt = np.arange(n) / SR

# The pad, made 96 s long: the 60 s take, then its own middle crossfaded back in.
def lengthen(x, n, xf=4.0):
    out = np.zeros((2, n)); pos = 0; seg = x; f = int(xf * SR); first = True
    while pos < n:
        s = seg.copy()
        if not first:
            ramp = np.linspace(0, 1, f); s[:, :f] *= ramp; out[:, pos - f: pos] *= 1 - ramp
            pos -= f
        end = min(n, pos + s.shape[1]); out[:, pos:end] += s[:, : end - pos]; pos = end; first = False
        seg = x[:, int(10 * SR): int(55 * SR)]
    return out
pad = lengthen(pad / (np.max(np.abs(pad)) + 1e-9), n)

# A slow, uneven chorus: three voices, each a delay swung by two LFOs at rates that never line up.
def chorus(x, voices=((0.071, 0.113, 0.011), (0.053, 0.167, 0.014), (0.089, 0.131, 0.017)), base=0.018):
    y = x.copy() * 0.6
    for ch in range(2):
        for k, (r1, r2, depth) in enumerate(voices):
            ph = 1.3 * k + 0.7 * ch
            d = base + depth * (0.6 * np.sin(2 * np.pi * r1 * tt + ph) + 0.4 * np.sin(2 * np.pi * r2 * tt + 2 * ph))
            idx = np.arange(n) - d * SR
            i0 = np.clip(np.floor(idx).astype(int), 0, n - 1); fr = idx - np.floor(idx); i1 = np.clip(i0 + 1, 0, n - 1)
            y[ch] += 0.45 * ((1 - fr) * x[ch, i0] + fr * x[ch, i1])
    return y / (np.max(np.abs(y)) + 1e-9)
pad = chorus(pad)

# The far train: darkened by a one-pole low-pass, placed twice, panned a little, and kept faint.
def lowpass(x, fc):
    a = np.exp(-2 * np.pi * fc / SR); y = np.zeros_like(x)
    for ch in range(2):
        acc = 0.0; xc = x[ch]; yc = y[ch]
        # vectorised enough for 12 s
        from scipy.signal import lfilter
        yc[:] = lfilter([1 - a], [1, -a], xc)
    return y
try:
    train = lowpass(train / (np.max(np.abs(train)) + 1e-9), 700)
except ImportError:
    train = train / (np.max(np.abs(train)) + 1e-9)
bed_train = np.zeros((2, n))
for start, pan, g in ((31.0, -0.35, 0.022), (52.0, 0.4, 0.016)):  # first try at 0.22/0.16 put the train 12 dB over the pad
    s = int(start * SR); e = min(n, s + train.shape[1]); L = e - s
    fade = np.minimum(1, np.minimum(np.arange(L) / (1.5 * SR), (L - np.arange(L)) / (2.5 * SR)))
    bed_train[0, s:e] += g * (1 - pan) / 2 * 2 * train[0, :L] * fade
    bed_train[1, s:e] += g * (1 + pan) / 2 * 2 * train[1, :L] * fade

# The arc, as a gain curve in dB at breakpoints, interpolated linearly in dB.
pts = [(0, -60), (4, -22), (30, -20), (48, -17), (62, -5), (68, -8), (72, -18), (79.4, -24), (80, -90),
       (88, -90), (89.5, -30), (93, -28), (96, -70)]
xs, ys = zip(*pts); env = 10 ** (np.interp(tt, xs, ys) / 20)
# the train obeys the Proust silence too
silence = 10 ** (np.interp(tt, [0, 79.4, 80, 88, 88.5, 96], [0, 0, -90, -90, 0, 0]) / 20)
mix = pad * env + bed_train * silence
mix = mix / (np.max(np.abs(mix)) + 1e-9) * 0.89

import soundfile as sf
wav = OUT / "sound-under-me.wav"
sf.write(str(wav), mix.T.astype(np.float32), SR)
m4a = OUT / "sound-under-me.m4a"
subprocess.run(["afconvert", "-f", "m4af", "-d", "aac", "-b", "192000", str(wav), str(m4a)], check=True)

# Checks a script can make: length, clipping, the silence where Proust is, the peak where the song is.
def rms_db(a, b):
    s = mix[:, int(a * SR): int(b * SR)]; return round(float(20 * np.log10(np.sqrt(np.mean(s ** 2)) + 1e-12)), 1)
rec["checks"] = {
    "duration_s": round(mix.shape[1] / SR, 2), "peak": round(float(np.max(np.abs(mix))), 3),
    "rms_db": {"opening 5-30": rms_db(5, 30), "train 31-45": rms_db(31, 45), "song peak 58-66": rms_db(58, 66),
               "settle 72-79": rms_db(72, 79), "proust 80.2-87.8": rms_db(80.2, 87.8), "return 89.5-93": rms_db(89.5, 93)},
    "train_alone_31_45_db": round(float(20 * np.log10(np.sqrt(np.mean((bed_train * silence)[:, int(31 * SR): int(45 * SR)] ** 2)) + 1e-12)), 1),
    "pad_alone_31_45_db": round(float(20 * np.log10(np.sqrt(np.mean((pad * env)[:, int(31 * SR): int(45 * SR)] ** 2)) + 1e-12)), 1),
    "lr_correlation":round(float(np.corrcoef(mix[0], mix[1])[0, 1]), 3),
}
(OUT / "sound-under-me.json").write_text(json.dumps(rec, indent=2) + "\n")
print(json.dumps(rec, indent=2))
