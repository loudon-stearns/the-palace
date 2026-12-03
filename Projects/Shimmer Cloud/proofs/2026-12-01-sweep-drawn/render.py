"""The sweep, drawn — data for a rough, 2026-12-01.

Renders Shimmer Cloud through the plugin's own reference sketch (plugin/reference/sketch.py,
which the plugin matches sample for sample) on two sources, the phrase and the steward's struck
chord, at four settings: highs last, no sort, lows last, pushed far. For each take it keeps
  - the heard mix, as audio, and
  - the light per band: the wet alone (mix 100) and the dry, each split into the plugin's own
    16 log bands, 80 Hz - 11 kHz, as energy at 60 frames a second.
The page draws the light; the audio is what was measured. Run with /usr/local/bin/python3.
"""
import base64, json, subprocess, sys, wave
from pathlib import Path
import numpy as np

HERE = Path(__file__).parent
BUNDLE = Path(__file__).resolve().parent.parent.parent  # Projects/Shimmer Cloud
sys.path.insert(0, str(BUNDLE / "plugin" / "reference"))
import sketch, paths  # noqa: E402

SR = 44100
FPS = 60
NB = 16
F_LO, F_HI = 80.0, 11000.0
DEF = {"spread": 300., "bend": .7, "lenses": 3, "drift": 3., "interval": 0., "tail": 3., "mix": 50.}
SETTINGS = {  # the plugin listening page's own settings, so what is drawn is what he heard
    "highs":   ("bend +1 · highs last", {"spread": 1500., "bend": 1., "mix": 60}),
    "scatter": ("bend 0 · no sort", {"spread": 1500., "bend": 0., "mix": 60}),
    "lows":    ("bend −1 · lows last", {"spread": 1500., "bend": -1., "mix": 60}),
    "far":     ("pushed far · 6 s spread", {"spread": 6000., "bend": .8, "lenses": 4, "tail": 20., "mix": 70}),
}
SECS = {"far": 14.0}


def struck_chord(dur=2.6, notes=(48, 55, 64, 71), seed=3):
    """The steward's struck chord (proofs/2026-11-09-swell/render_swell.py), at 44.1 kHz."""
    rng = np.random.default_rng(seed)
    t = np.arange(int(dur * SR)) / SR
    y = np.zeros_like(t)
    for m in notes:
        f0 = 440 * 2 ** ((m - 69) / 12)
        for k in range(1, 14):
            f = f0 * k * np.sqrt(1 + 0.0004 * k * k)
            if f > 10000:
                break
            y += (1 / k ** 1.1) * np.exp(-t * (1.2 + 0.5 * k)) * np.sin(2 * np.pi * f * t + rng.uniform(0, 6.28))
    y *= np.minimum(1, t / 0.002) * np.minimum(1, (dur - t) / 0.05)
    return y / np.max(np.abs(y)) * 0.6


def vals(over, n):
    d = dict(DEF, **over)
    return {k: np.full(n, float(x)) for k, x in d.items()}


def bands(x):
    """Energy per band per frame, the plugin's 16 log bands."""
    m = x.mean(axis=0) if x.ndim > 1 else x
    hop = SR // FPS; win = 4096
    m = np.concatenate([np.zeros(win // 2), m, np.zeros(win)])
    f = np.fft.rfftfreq(win, 1 / SR)
    edges = F_LO * (F_HI / F_LO) ** (np.arange(NB + 1) / NB)
    idx = [(f >= edges[b]) & (f < edges[b + 1]) for b in range(NB)]
    w = np.hanning(win)
    out = []
    for i in range(0, len(m) - win, hop):
        S = np.abs(np.fft.rfft(m[i:i + win] * w)) ** 2
        out.append([S[k].sum() for k in idx])
    return np.array(out)  # frames x NB


def to_bytes(E, ref):
    """dB against the take's own loudest band-frame, 60 dB of range, as one byte."""
    db = 10 * np.log10(np.maximum(E, 1e-20) / ref)
    q = np.clip((db + 60) / 60 * 255, 0, 255).astype(np.uint8)
    return base64.b64encode(q.tobytes()).decode()


def mp3(o):
    p = HERE / "tmp.wav"
    a = np.clip(o, -1, 1); x = (a.T * 32767).astype(np.int16)
    with wave.open(str(p), "wb") as f:
        f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes(x.tobytes())
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-b:a", "128k", "-f", "mp3", "-"],
                       capture_output=True, check=True).stdout
    p.unlink()
    return base64.b64encode(b).decode()


def main():
    sources = {"phrase": paths._phrase(), "chord": struck_chord()}
    data = {"fps": FPS, "bands": NB, "takes": {}}
    for sname, dry in sources.items():
        for key, (name, over) in SETTINGS.items():
            n = int(SECS.get(key, 8.0) * SR)
            src = np.zeros(n); src[:len(dry)] = dry[:n]
            src2 = np.vstack([src, src])
            heard = sketch.render(vals(over, n), SR, src2)["out"]
            wet = sketch.render(vals(dict(over, mix=100.), n), SR, src2)["out"]
            Ew, Ed = bands(wet), bands(src)
            ref = max(Ew.max(), Ed.max())
            heard = heard * (0.12 / np.sqrt(np.mean(heard ** 2)))
            heard = heard * min(1.0, 0.95 / np.max(np.abs(heard)))
            data["takes"][f"{sname}-{key}"] = {"name": name, "source": sname, "settings": dict(DEF, **over),
                                               "frames": len(Ew), "wet": to_bytes(Ew, ref), "dry": to_bytes(Ed, ref),
                                               "audio": mp3(heard)}
            print(sname, key, len(Ew), "frames", flush=True)
    (HERE / "sweep-data.json").write_text(json.dumps(data))


if __name__ == "__main__":
    main()
