"""paths.py — what the Shimmer Cloud plugin must pass. Every path is sample-exact:
the cloud feeds back, but at less than unity, so nothing amplifies rounding.
See the template's reference/paths.py for what each gate key means."""
import wave
from pathlib import Path
import numpy as np

SR = 44100
HERE = Path(__file__).resolve().parent


def _phrase():
    with wave.open(str(HERE.parents[1] / "dry.wav")) as f:
        sr, n, ch, sw = f.getframerate(), f.getnframes(), f.getnchannels(), f.getsampwidth()
        a = np.frombuffer(f.readframes(n), dtype={2: np.int16, 4: np.int32}[sw]).astype(np.float64)
    a = a.reshape(-1, ch).mean(axis=1) / (2.0 ** (8 * sw - 1))
    if sr != SR:
        t = np.arange(int(len(a) * SR / sr)) / SR
        a = np.interp(t, np.arange(len(a)) / sr, a)
    return 0.7 * a / np.max(np.abs(a))


def phrase(t, sr):
    a = _phrase()
    x = np.zeros(len(t))
    m = min(len(a), len(t))
    x[:m] = a[:m]
    return np.vstack([x, x])


def clicks(t, sr):
    """A click every 0.5 s and a short noise burst at 1.2 s: the click shows the prism's sort."""
    x = np.zeros(len(t))
    x[(np.arange(0, len(t), sr // 2))] = 0.9
    rng = np.random.default_rng(7)
    b = int(1.2 * sr)
    x[b:b + 2000] += 0.3 * rng.standard_normal(2000) * np.hanning(2000)
    return np.vstack([x, 0.5 * x])


PATHS = [
    dict(name="prism", secs=2.5, inputs=phrase, values={}, gate=dict(exact_until=None)),
    dict(name="bend-sweep", secs=2.5, inputs=clicks,
         values={"bend": lambda t: -1.0 + 0.8 * t, "spread": 600.0, "mix": 100.0},
         # The plugin smooths Bend over 80 ms, so a moving bend lands ~40 ms behind the
         # sketch's and the clicks' arrivals shift: 0.8 dB in a quarter second, measured.
         gate=dict(exact_until=None, plugin_rms_db=1.5)),
    dict(name="door", secs=2.5, inputs=phrase,
         values={"interval": 7.0, "tail": 8.0, "drift": 12.0, "spread": 450.0},
         gate=dict(exact_until=None)),
    dict(name="far", secs=3.0, inputs=clicks,
         values={"spread": 6000.0, "lenses": 4, "tail": 20.0, "mix": 100.0},
         gate=dict(exact_until=None)),
    dict(name="tiny", secs=2.0, inputs=phrase,
         values={"spread": 3.0, "drift": 0.01, "lenses": 0, "interval": -12.0},
         gate=dict(exact_until=None)),
]
