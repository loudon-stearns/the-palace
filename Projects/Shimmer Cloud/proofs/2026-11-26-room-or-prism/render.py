"""Room or Prism? — the Daily Page's rough for Shimmer Cloud, 2026-11-26.

Tests the forward vector's claim: "a reverb that is also a prism". Three treatments
of the steward's struck chord, heard blind, each marked on two axes: is it a space,
and does it split the sound into colours?

  room     — a plain Schroeder reverb (four combs, two all-passes): a space, no prism.
  shimmer  — the page's own text: the H3000 move, a room whose tail is shifted up an
             octave on every trip round the loop.
  prism    — the steward's lens cloud with its own tail (cycle 3's c_tail take,
             16 passes through fresh clouds of 600 lenses), as rendered on 2026-11-09.

Every take: the same dry chord in the centre, wet at -3 dB to the dry, levelled on
the strike (first 2.6 s) so loudness does not vote. Run with /usr/local/bin/python3.
"""
import json, random, sys
from pathlib import Path
import numpy as np
import soundfile as sf
import scipy.signal as sps

MAIN = Path(__file__).resolve().parent.parent  # the bundle's proofs
sys.path.insert(0, str(MAIN / "2026-10-22-interval"))
sys.path.insert(0, str(MAIN / "2026-11-09-swell"))
from render_interval import shift  # noqa: E402  (stretch-then-resample, keeps duration)
from render_swell import struck_chord, env_db  # noqa: E402

HERE = Path(__file__).parent
SR = 24000
STRIKE = int(2.6 * SR)


def comb(x, d, g):
    y = np.zeros(len(x))
    # y[n] = x[n] + g*y[n-d], done as an IIR filter
    a = np.zeros(d + 1); a[0] = 1; a[d] = -g
    return sps.lfilter([1.0], a, x)


def allpass(x, d, g):
    b = np.zeros(d + 1); b[0] = -g; b[d] = 1
    a = np.zeros(d + 1); a[0] = 1; a[d] = -g
    return sps.lfilter(b, a, x)


def schroeder(x, rt60=3.5, spread=0):
    """Schroeder 1962: four parallel combs, two series all-passes. spread shifts the
    comb lengths a little so left and right decorrelate."""
    x = np.concatenate([x, np.zeros(int((rt60 + 0.5) * SR))])
    out = np.zeros(len(x))
    for ms in (29.7, 37.1, 41.1, 43.7):
        d = int(ms / 1000 * SR) + spread
        g = 10 ** (-3 * d / SR / rt60)
        out += comb(x, d, g)
    for ms, g in ((5.0, 0.7), (1.7, 0.7)):
        out = allpass(out, int(ms / 1000 * SR) + spread // 3, g)
    return out / 4


def room(x, rt60=3.5):
    return np.stack([schroeder(x, rt60, 0), schroeder(x, rt60, 23)], axis=1)


def shimmer(x, passes=4, g=0.55, rt60=3.0):
    """The H3000 move: a room, then its tail an octave up through the room again, and again."""
    wet = room(x, rt60)
    feed = wet.mean(axis=1)
    for k in range(1, passes):
        feed = shift(feed, 12.0)
        r = room(feed, rt60) * g ** k
        L = max(len(wet), len(r))
        w = np.zeros((L, 2)); w[:len(wet)] += wet; w[:len(r)] += r
        wet = w
        feed = r.mean(axis=1)
    return wet


def mix(dry, wet, wet_db=-3.0):
    L = max(len(wet), len(dry))
    out = np.zeros((L, 2))
    out[:len(dry)] += dry[:, None] * np.sqrt(0.5)
    w = wet * (np.sqrt(np.mean(dry ** 2)) / (np.sqrt(np.mean(wet ** 2)) + 1e-12)) * 10 ** (wet_db / 20)
    out[:len(w)] += w
    return out


def level(out, rms=0.12, peak=0.9, at=0):
    nz = np.nonzero(np.abs(out).max(axis=1) > 1e-4)[0]
    out = out[: nz[-1] + 1]
    out = out * rms / np.sqrt(np.mean(out[at:at + STRIKE] ** 2))
    pk = np.max(np.abs(out))
    return out * (peak / pk) if pk > peak else out


def main():
    (HERE / "takes").mkdir(exist_ok=True)
    chord = struck_chord(SR)
    takes = {
        "dry": level(np.repeat(chord[:, None], 2, 1) * np.sqrt(0.5)),
        "room": level(mix(chord, room(chord, rt60=11.0))),  # long, so its tail hangs as long as the prism's
        "shimmer": level(mix(chord, shimmer(chord, g=0.7, rt60=5.0))),
    }
    # The steward's take, as rendered: dry at 2.0 s (the lead window), wet already at -3 dB.
    c_tail, sr = sf.read(str(MAIN / "2026-11-09-swell/takes/c_tail.wav")); assert sr == SR
    takes["prism"] = level(c_tail[int(2.0 * SR):])
    c_both, _ = sf.read(str(MAIN / "2026-11-09-swell/takes/c_both.wav"))
    takes["whole"] = level(c_both, at=int(2.0 * SR))  # the swell kept: strike at 2.0 s
    report = {}
    for k, y in takes.items():
        sf.write(str(HERE / "takes" / f"{k}.wav"), y, SR, subtype="PCM_16")
        e, hop = env_db(y, SR)
        on = int(2.0 / hop) if k == "whole" else 0
        hang = (np.nonzero(e > -30)[0][-1] + 1) * hop - (2.0 if k == "whole" else 0) - 2.6
        # spectral centroid of the wet part only (after the dry chord has mostly gone, 2.6 s on)
        m = y.mean(axis=1)[(int(2.0 * SR) if k == "whole" else 0) + STRIKE:]
        f, P = sps.welch(m, SR, nperseg=4096) if len(m) > 4096 else (np.array([1.0]), np.array([1.0]))
        cen = float((f * P).sum() / P.sum())
        report[k] = {"seconds": round(len(y) / SR, 2), "hangs_past_strike_end_s_-30dB": round(float(max(0, hang)), 2),
                     "tail_centroid_hz": round(cen)}
        print(k, report[k])
    rng = random.Random(20261126)
    order = ["room", "shimmer", "prism"]; rng.shuffle(order)
    report["blind_order"] = dict(zip("ABC", order))
    (HERE / "findings.json").write_text(json.dumps(report, indent=2))
    print(report["blind_order"])


if __name__ == "__main__":
    main()
