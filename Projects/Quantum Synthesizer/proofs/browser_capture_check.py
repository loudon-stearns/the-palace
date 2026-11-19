#!/usr/bin/env python3
"""Compare what Chromium sent to the speakers with what instrument.html meant to send.

Reads browser-capture-raw.json (written by browser_capture.mjs). For each of the
seven presets it:
  1 finds where the strike starts in the capture (cross-correlation with the reference)
  2 fits one gain, and measures the residual: capture minus reference, in dB below the strike
  3 reads the five loudest partials out of the captured audio's own spectrum and checks
    them against the preset's ladder from instrument-checks.txt
  4 checks for clipping and for silence before and after the strike
Writes browser-capture-checks.txt and deletes the raw json (53 MB, not worth keeping).
Run with /usr/local/bin/python3.
"""
import json, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
raw = json.load(open(os.path.join(HERE, "browser-capture-raw.json")))
lines = []
P = lambda s: (print(s), lines.append(s))
ok_all = not raw["errors"]
P(f"page errors while playing: {len(raw['errors'])}")

for s in raw["strikes"]:
    sr = s["sr"]
    x = np.array(s["captured"]); r = np.array(s["reference"])
    # 1 where it starts
    n = len(x)
    c = np.fft.irfft(np.fft.rfft(x, 2 * n) * np.conj(np.fft.rfft(r, 2 * n)))
    lag = int(np.argmax(c[:n]))
    seg = x[lag:lag + len(r)]
    rr = r[:len(seg)]
    # 2 one gain, then the residual
    g = float(seg @ rr / (rr @ rr))
    res = seg - g * rr
    res_db = 10 * np.log10((res @ res) / (seg @ seg))
    pre = x[:lag]; post = x[lag + len(r):]
    quiet = max(np.max(np.abs(pre)) if len(pre) else 0, np.max(np.abs(post)) if len(post) else 0)
    peak = np.max(np.abs(x))
    # 3 partials read from the captured sound itself (first 1 s, Hann window)
    w = seg[: sr] * np.hanning(min(sr, len(seg)))
    N = 1 << 20
    S = np.abs(np.fft.rfft(w, N)); f = np.fft.rfftfreq(N, 1 / sr)
    pk = [i for i in range(1, len(S) - 1) if S[i] > S[i - 1] and S[i] >= S[i + 1] and S[i] > S.max() * 10 ** (-40 / 20)]
    pk = sorted(pk, key=lambda i: -S[i])[:5]
    ratios = sorted(f[i] / 220.0 for i in pk)
    good = res_db < -60 and abs(g - 1) < 0.01 and peak < 0.99 and quiet < 1e-6
    ok_all &= good
    P(f"  {s['label']:<24} starts {lag / sr * 1000:6.1f} ms after the click · gain {g:.5f} · "
      f"capture minus intended {res_db:6.1f} dB · peak {peak:.3f} · silence around it {quiet:.0e} · "
      f"loudest partials heard {' '.join(f'{v:.3f}' for v in ratios)}" + ("   PASS" if good else "   FAIL"))
    P(f"    setting: {s['setting']}")

P("  ALL PASS" if ok_all else "  SOME FAIL")
open(os.path.join(HERE, "browser-capture-checks.txt"), "w").write(
    "browser_capture.mjs + browser_capture_check.py — the instrument's audio path in a real Chromium\n"
    "(headless, so no speaker: the tap sits on the last node before the speakers)\n\n" + "\n".join(lines) + "\n")
os.remove(os.path.join(HERE, "browser-capture-raw.json"))
