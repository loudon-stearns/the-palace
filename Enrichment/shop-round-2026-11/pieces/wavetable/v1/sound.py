"""
Sound from Code: the two tones of the film, and (route B) the whole soundtrack.

  python sound.py tones                 -> bell.wav, loop.wav, arrays.npz, numbers.json
  python sound.py mix <cues.json> <out> -> the soundtrack for the cue-sheet route (voice + tones, 48 kHz)

The bell is built by the page's own rule (Part IV): partial n sits at f1 * n**1.5.
f1 is chosen so one period is exactly 256 samples at 48 kHz (187.5 Hz): a power-of-two table, as Part II asks.
The loop is 256 consecutive samples of that bell, repeated. Nothing else is done to it.
Every number the film shows is written to numbers.json from these arrays; the film draws from arrays.npz.
Any Python with numpy and scipy runs this (the pipx Manim Python has both).
"""
import json, sys
from pathlib import Path
import numpy as np
from scipy.io import wavfile

HERE = Path(__file__).parent
SR = 48_000
N = 256                       # table length, samples
F1 = SR / N                   # 187.5 Hz
NPART = 6
POWER = 1.5                   # the page's exponent
AMP = np.array([1.00, 0.80, 0.65, 0.50, 0.40, 0.30])
TAU = np.array([1.40, 1.00, 0.75, 0.55, 0.40, 0.30])    # seconds; higher partials die sooner
BELL_SEC, LOOP_SEC = 3.0, 2.6
ATTACK = 0.003
BELL_PEAK, LOOP_PEAK = 0.70, 0.30                       # linear full-scale peaks of the two saved tones
SEARCH = (0.05, 0.25)         # where the slice may start, seconds after the strike
SEED = 1978                   # the year of Palm's question; fixes the partial phases


def partials():
    n = np.arange(1, NPART + 1)
    return n, F1 * n ** POWER


def bell_parts():
    """Each partial of the bell on its own, shape (NPART, samples), before any scaling."""
    rng = np.random.default_rng(SEED)
    phase = rng.uniform(0, 2 * np.pi, NPART)
    t = np.arange(int(BELL_SEC * SR)) / SR
    _, f = partials()
    parts = AMP[:, None] * np.exp(-t[None, :] / TAU[:, None]) * np.sin(2 * np.pi * f[:, None] * t[None, :] + phase[:, None])
    parts *= np.minimum(1.0, t / ATTACK)[None, :]
    return parts


def choose_slice(x):
    """The start sample whose 256-sample slice closes best on itself: smallest jump in value and in slope."""
    lo, hi = int(SEARCH[0] * SR), int(SEARCH[1] * SR)
    s = np.arange(lo, hi)
    jump = x[s + N] - x[s]
    slope = (x[s + N + 1] - x[s + N]) - (x[s + 1] - x[s])
    cost = jump ** 2 + (slope * 8) ** 2
    return int(s[np.argmin(cost)]), float(np.abs(jump[np.argmin(cost)]))


def tones():
    parts = bell_parts()
    raw = parts.sum(0)
    g_bell = BELL_PEAK / np.abs(raw).max()
    bell = raw * g_bell
    fade = int(0.05 * SR); bell[-fade:] *= np.linspace(1, 0, fade)

    t0, seam = choose_slice(raw)
    cycle_raw = raw[t0:t0 + N].copy()
    g_loop = LOOP_PEAK / np.abs(cycle_raw).max()
    reps = int(np.ceil(LOOP_SEC * SR / N))
    loop = np.tile(cycle_raw * g_loop, reps)
    fi, fo = int(0.015 * SR), int(0.25 * SR)
    loop[:fi] *= np.linspace(0, 1, fi); loop[-fo:] *= np.linspace(1, 0, fo)

    # the loop's spectrum: an FFT of the 256 samples. Bin k is exactly k * 187.5 Hz. Amplitude of each sinusoid.
    spec = np.abs(np.fft.rfft(cycle_raw)) * 2 / N
    per = np.abs(np.fft.rfft(parts[:, t0:t0 + N], axis=1)) * 2 / N         # each partial's own landing, (NPART, 129)
    n, f = partials()
    amp_at_slice = AMP * np.exp(-((t0 + N / 2) / SR) / TAU)                 # each partial's amplitude at the slice's middle
    nearest = np.rint(f / F1).astype(int)
    landed = per.argmax(1)
    share = (per[np.arange(NPART), nearest] ** 2) / (per[:, 1:] ** 2).sum(1)  # energy share on the nearest whole multiple

    # how much of the loop's energy sits on whole multiples: all of it, by construction of the FFT; shown by resynthesis
    k = np.arange(N // 2 + 1)
    X = np.fft.rfft(cycle_raw)
    resynth = np.fft.irfft(X, N)
    resid = float(np.abs(resynth - cycle_raw).max())

    wavfile.write(HERE / "bell.wav", SR, (bell * 32767).astype(np.int16))
    wavfile.write(HERE / "loop.wav", SR, (loop * 32767).astype(np.int16))
    np.savez(HERE / "arrays.npz", bell=bell.astype(np.float32), loop=loop.astype(np.float32),
             raw=raw.astype(np.float32), cycle=cycle_raw.astype(np.float32), spec=spec, per=per,
             partial_hz=f, amp_at_slice=amp_at_slice, t0=t0)
    num = {
        "sample_rate": SR, "table_samples": N, "f1_hz": F1, "slice_ms": round(1000 * N / SR, 3),
        "rule": "f_n = f1 * n**1.5 (the page, Part IV)", "seed": SEED,
        "partials": [{"n": int(a), "hz": round(float(b), 1), "ratio": round(float(b / F1), 3),
                      "amp_at_slice": round(float(c), 4), "nearest_multiple": int(d), "nearest_hz": float(d * F1),
                      "loudest_fft_bin": int(e), "moved_hz": round(float(d * F1 - b), 1),
                      "energy_share_on_nearest": round(float(s), 3)}
                     for a, b, c, d, e, s in zip(n, f, amp_at_slice, nearest, landed, share)],
        "slice_start_sample": t0, "slice_start_sec": round(t0 / SR, 5), "seam_jump_raw_units": seam,
        "seam_jump_over_cycle_peak": round(seam / float(np.abs(cycle_raw).max()), 5),
        "loop_fft_amp_first_16": [round(float(v), 4) for v in spec[1:17]],
        "loop_energy_above_16th_multiple": round(float((spec[17:] ** 2).sum() / (spec[1:] ** 2).sum()), 5),
        "loop_dc": round(float(spec[0] / 2), 5),
        "loop_resynth_from_whole_multiples_max_error": resid,
        "bell_sec": BELL_SEC, "loop_sec": round(len(loop) / SR, 4), "loop_repeats": reps,
        "bell_gain": float(g_bell), "loop_gain": float(g_loop), "bell_peak": BELL_PEAK, "loop_peak": LOOP_PEAK,
        "bell_rms_db": round(float(20 * np.log10(np.sqrt((bell ** 2).mean()))), 2),
        "loop_rms_db": round(float(20 * np.log10(np.sqrt((loop ** 2).mean()))), 2),
    }
    (HERE / "numbers.json").write_text(json.dumps(num, indent=2) + "\n")
    print(json.dumps(num, indent=1))


def mix(cues_path, out_path):
    """Route B: place each voice sentence and each tone at the time the scene logged for it. Float, 48 kHz, then int16."""
    from scipy.signal import resample_poly
    cues = json.loads(Path(cues_path).read_text())
    total = int(np.ceil(cues["total_sec"] * SR))
    out = np.zeros(total, dtype=np.float64)
    placed = []
    for ev in cues["events"]:
        sr, x = wavfile.read(HERE / ev["file"])
        x = x.astype(np.float64) / (32768.0 if x.dtype == np.int16 else 1.0)
        if sr != SR:
            assert SR % sr == 0, f"{ev['file']}: {sr} Hz does not divide {SR}"
            x = resample_poly(x, SR // sr, 1)
        x = x * 10 ** (ev.get("gain_db", 0.0) / 20)
        a = int(round(ev["t"] * SR)); b = min(total, a + len(x))
        out[a:b] += x[:b - a]
        placed.append({"file": ev["file"], "t": ev["t"], "start_sample": a, "sec": round(len(x) / SR, 3)})
    peak = float(np.abs(out).max())
    if peak > 0.99: out *= 0.99 / peak
    wavfile.write(out_path, SR, (out * 32767).astype(np.int16))
    print(json.dumps({"out": str(out_path), "sec": round(total / SR, 3), "peak": round(peak, 4), "placed": placed}, indent=1))


if __name__ == "__main__":
    if sys.argv[1] == "tones": tones()
    elif sys.argv[1] == "mix": mix(sys.argv[2], sys.argv[3])
    else: sys.exit("usage: sound.py tones | mix <cues.json> <out.wav>")
