"""Render the front door's families as one listening tour, through the page's own voice.

Flat line, then each family at a middle setting, then the bell beside the family
that gets closest to it (membrane, m = 2, full depth). 24 partials at 220 Hz, 1/n
levels, upper partials dying faster: the same strike the page plays.

    python3 render_tour.py   ->  family-tour.wav
"""
import math, wave, numpy as np
import build_front_door as b

SR, F0, NP = 48000, 220.0, b.NP
AMPS = [1 / (i + 1) for i in range(NP)]


def strike(cents, mask=None, dur=2.8):
    t = np.arange(int(SR * (dur + 0.2))) / SR
    out = np.zeros_like(t)
    w = [0 if (mask and mask[i] is None) else AMPS[i] for i in range(NP)]
    s = sum(w) or 1
    for i, c in enumerate(cents):
        f = (i + 1) * F0 * 2 ** (c / 1200)
        if f > SR * 0.45 or w[i] <= 0:
            continue
        tau = dur / (1 + 0.07 * i) / 3
        env = np.minimum(t / 0.006, 1) * np.exp(-np.maximum(t - 0.006, 0) / tau)
        out += 0.6 * w[i] / s * env * np.sin(2 * math.pi * f * t)
    return out


gap = np.zeros(int(SR * 0.5))
bell = b.TARGETS[3]['cents']
steps = [
    ('flat line', [0.0] * NP, None),
    ('stiff string, B = 0.003', b.fam('string', 0.003), None),
    ('log stretch, a = 0.03', b.fam('log', 0.03), None),
    ('drum membrane m = 0, full', b.fam('membrane', 0, 1.0, '0'), None),
    ('free bar, depth 0.4', b.fam('bar', 0, 0.4), None),
    ('the bell, filed by rank', [c or 0 for c in bell], bell),
    ('membrane m = 2, the closest family', b.fam('membrane', 0, 1.0, '2'), bell),
]
parts = []
for name, c, m in steps:
    parts += [strike(c, m), gap]
    print(f'{len(parts)//2}. {name}')
y = np.concatenate(parts)
y = 0.8 * y / np.max(np.abs(y))
with wave.open('family-tour.wav', 'wb') as f:
    f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR)
    f.writeframes((y * 32767).astype('<i2').tobytes())
print(f'family-tour.wav  {len(y)/SR:.1f} s')
