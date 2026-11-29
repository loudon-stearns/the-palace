#!/usr/bin/env python3
"""threshold_picture.py — spectrogram of the Threshold demo (0–2 kHz), sections
labelled, with two of the hands drawn over it: stir in gold (0–1) and
edge in green (−1 at the bottom, the door in the middle, +1 at the top). numpy + Tools/tinyplot.py only.

    python3 threshold_picture.py threshold_demo.wav threshold_demo_rides.json threshold_demo_sections.json threshold_demo.png
"""
import json, os, struct, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'Tools'))
from tinyplot import text, line, polyline, write_png

src, tmp, secf, dst = sys.argv[1:5]
FMAX = 2000.0
b = open(src, 'rb').read(); i = b.find(b'data'); n = struct.unpack('<I', b[i + 4:i + 8])[0]
x = np.frombuffer(b[i + 8:i + 8 + n], dtype='<f4').astype(float); SR = 48000
H, NF = 256, 2048
frames = np.arange(0, len(x) - NF, H)
win = np.hanning(NF)
S = np.array([np.abs(np.fft.rfft(x[f:f + NF] * win)) for f in frames]).T
freqs = np.fft.rfftfreq(NF, 1 / SR)
S = S[freqs <= FMAX]
db = 20 * np.log10(S / S.max() + 1e-9); db = np.clip((db + 60) / 60, 0, 1)
PW, PH, L, T = 1200, 380, 60, 40
cols = np.linspace(0, db.shape[1] - 1, PW).astype(int)
rows = np.linspace(db.shape[0] - 1, 0, PH).astype(int)
v = db[np.ix_(rows, cols)]
img = np.zeros((PH + T + 40, PW + L + 80, 3), np.uint8); img[:] = (10, 10, 15)
img[T:T + PH, L:L + PW, 0] = (10 + 222 * v ** 1.5).astype(np.uint8)
img[T:T + PH, L:L + PW, 1] = (10 + 174 * v ** 1.8).astype(np.uint8)
img[T:T + PH, L:L + PW, 2] = (15 + 59 * v ** 3).astype(np.uint8)
t0 = NF / 2 / SR; span = (len(frames) * H) / SR
def px_of(t): return L + int(PW * (t - t0) / span)
def py_u(u): return T + PH - int((PH - 1) * u)
R = [r for r in json.load(open(tmp)) if t0 <= r[0] <= t0 + span]
polyline(img, [(px_of(t), py_u(st)) for t, st, e in R], (232, 184, 74), 2)
polyline(img, [(px_of(t), py_u((e + 1) / 2)) for t, st, e in R], (0, 255, 102), 2)
text(img, L + PW + 6, py_u(1) - 7, 'STIR 1', (232, 184, 74)); text(img, L + PW + 6, py_u(0.5) - 7, 'DOOR', (0, 200, 90))
text(img, L + PW + 6, py_u(0) - 14, 'LOCK', (0, 200, 90))
for t, lab in json.load(open(secf)):
    px = max(L, px_of(t))
    line(img, (px, T), (px, T + PH), (138, 138, 160))
    text(img, px + 4, T - 14, lab, (200, 200, 216))
for f in range(0, int(FMAX) + 1, 500):
    py = T + PH - int(PH * f / FMAX); text(img, 4, max(T, py - 7), str(f), (138, 138, 160))
for s in range(0, int(len(x) / SR) + 1, 10):
    text(img, px_of(s) - 4, T + PH + 8, f'{s}S', (138, 138, 160))
write_png(dst, img)
print('wrote', dst)
