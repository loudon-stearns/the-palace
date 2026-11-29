"""Renders the plugin's first takes through reference/sketch.py (the code the plugin is
checked against sample for sample), measures each with one click, and writes findings.json
as each take lands. Run with /usr/local/bin/python3."""
import json, sys, wave
from pathlib import Path
import numpy as np
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[1] / "plugin" / "reference"))
import sketch, paths
SR = 44100
DEF = {"spread": 300., "bend": .7, "lenses": 3, "drift": 3., "interval": 0., "tail": 3., "mix": 50.}
TAKES = {
  "default":  ("the plugin as it opens", {}),
  "highs":    ("bend +1 · highs last, 1.5 s", {"spread": 1500., "bend": 1., "mix": 60}),
  "scatter":  ("bend 0 · no sort, a scattered cloud", {"spread": 1500., "bend": 0., "mix": 60}),
  "lows":     ("bend −1 · lows last, 1.5 s", {"spread": 1500., "bend": -1., "mix": 60}),
  "far":      ("pushed far · 6 s spread, 20 s tail, 256 lenses", {"spread": 6000., "bend": .8, "lenses": 4, "tail": 20., "mix": 70}),
  "fifth":    ("a fifth at the door, 8 s tail", {"interval": 7., "tail": 8., "drift": 12., "spread": 800., "mix": 60}),
  "tiny":     ("very small · 4 ms spread, 0.05 ct drift", {"spread": 4., "drift": .05, "tail": .3, "mix": 50}),
}
def vals(over, n):
    d = dict(DEF, **over); return {k: np.full(n, float(x)) for k, x in d.items()}
def write(p, a):
    a = np.clip(a, -1, 1); x = (a.T * 32767).astype(np.int16)
    with wave.open(str(p), "wb") as f:
        f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes(x.tobytes())
def bands_arrival(o):
    """Click response: energy-weighted arrival time of lows (<300 Hz) and highs (>3 kHz)."""
    m = o.mean(axis=0); hop = 512; win = 2048
    fr = [np.abs(np.fft.rfft(m[i:i+win] * np.hanning(win))) ** 2 for i in range(0, len(m) - win, hop)]
    S = np.array(fr); f = np.fft.rfftfreq(win, 1 / SR); t = (np.arange(len(S)) * hop + win / 2) / SR
    def c(mask):
        e = S[:, mask].sum(axis=1); return float((e * t).sum() / e.sum())
    return c((f > 60) & (f < 300)), c(f > 3000)
F = {"takes": {}}
out = HERE / "findings.json"
dry = paths._phrase(); secs = {"far": 14.0, "fifth": 11.0}
write(HERE / "takes" / "dry.wav", np.vstack([dry, dry]) * 0.8)
for key, (name, over) in TAKES.items():
    n = int(secs.get(key, 8.0) * SR); t = np.arange(n) / SR
    o = sketch.render(vals(over, n), SR, paths.phrase(t, SR))["out"]
    # struck with a click, wet only
    nc = int(min(secs.get(key, 8.0), 9.0) * SR); click = np.zeros((2, nc)); click[:, 100] = 1.0
    oc = sketch.render(vals(dict(over, mix=100.), nc), SR, click)["out"]
    lo, hi = bands_arrival(oc)
    rms = np.sqrt(np.mean(o ** 2)); o = o * (0.12 / rms)
    pk = np.max(np.abs(o)); o = o * min(1.0, 0.95 / pk)
    write(HERE / "takes" / f"{key}.wav", o)
    env = 20 * np.log10(np.maximum(1e-9, np.sqrt(np.convolve(o.mean(0) ** 2, np.ones(4410) / 4410, "same"))))
    hang = float(np.max(np.nonzero(env > env.max() - 40)[0]) / SR - len(dry) / SR)
    F["takes"][key] = dict(name=name, settings=dict(DEF, **over), click_lows_s=round(lo, 3),
                           click_highs_s=round(hi, 3), highs_minus_lows_s=round(hi - lo, 3),
                           hangs_past_words_s_40dB=round(hang, 2))
    out.write_text(json.dumps(F, indent=1)); print(key, F["takes"][key], flush=True)
