"""
Sound from Code: every tone of the second film, the soundtrack, and the subtitles.

  python sound.py tones                 -> bell.wav, loop.wav, loop-under.wav, moved.wav, ab-bell.wav, ab-moved.wav, bent.wav, arrays.npz, numbers.json
  python sound.py mix <cues.json> <out> -> the soundtrack (voice + tones at the times the scene logged), 48 kHz
  python sound.py srt <cues.json> <out> -> whole-phrase subtitles from Kokoro's word times

Five sounds, each one change away from the one before it:
  bell   six partials by the page's rule, f1 * n**1.5, each with its own level and its own decay, after a short noise strike.
         f1 = 187.5 Hz, so one period is exactly 256 samples at 48 kHz.
  loop   256 consecutive samples of the bell, repeated. Two things change at once: it cannot decay, and its spectrum
         can only sit on whole multiples of 187.5 Hz (an FFT of the 256 samples; bin k is exactly k * 187.5 Hz).
  moved  the bell again: same strike, same six levels, same six decays, same phases. ONE change: each partial's frequency
         is moved to the whole multiple where the loop's FFT put most of its energy. (Two were already on a multiple.)
  ab-*   the first 1.7 s of bell and of moved, cut the same way, for the back-to-back comparison.
  bent   the loop again, read by a phase ramp that a second oscillator pushes (the page's method 2, FM on the phase ramp),
         at 2**1.5 = 2.83 times the loop's rate, under a strike-and-decay envelope. Its measured spectrum is off the multiples.
Every number the film shows is in numbers.json; the film draws from arrays.npz. numpy + scipy only.
"""
import json, re, sys
from pathlib import Path
import numpy as np
from scipy.io import wavfile

HERE = Path(__file__).parent
SR = 48_000
N = 256
F1 = SR / N                   # 187.5 Hz
NPART = 6
POWER = 1.5                   # the page's exponent
AMP = np.array([1.00, 0.80, 0.65, 0.50, 0.40, 0.30])
TAU = np.array([1.60, 1.10, 0.80, 0.60, 0.45, 0.33])    # seconds; higher partials die sooner
BELL_SEC = 6.0                # long enough to ring out: the slowest partial is 32.6 dB down at the end
ATTACK = 0.0005
STRIKE_TAU, STRIKE_LEVEL = 0.004, 0.35                  # a 4 ms noise burst at the strike, shared by bell and moved
BELL_PEAK, LOOP_PEAK, BENT_PEAK = 0.80, 0.34, 0.70
LOOP_ALONE, DUCK_DB = 2.2, -17.0                        # the loop alone, then held under the voice at this level
AB_SEC = 1.7
SEARCH = (0.05, 0.25)
SEED = 1978
FM_RATIO = 2 ** POWER         # modulator at 2.828 x the loop rate: 530.3 Hz, the bell's own second partial
FM_INDEX, FM_INDEX_TAU = 0.35, 1.2                       # radians of push on the fundamental, dying away
BENT_SEC, BENT_TAU = 3.6, 1.1
BENT_HARMONICS = 24           # the loop is band-limited to 24 harmonics before it is pushed, so the sidebands stay below Nyquist
MEASURE = (0.05, 1.05)        # the second of bent.wav that is measured


def strike_noise(n):
    rng = np.random.default_rng(SEED + 1)
    t = np.arange(n) / SR
    return STRIKE_LEVEL * rng.standard_normal(n) * np.exp(-t / STRIKE_TAU)


def struck(freqs):
    """Six decaying partials at `freqs` plus the strike. Everything but `freqs` is fixed. Returns (sum, parts)."""
    rng = np.random.default_rng(SEED)
    phase = rng.uniform(0, 2 * np.pi, NPART)
    t = np.arange(int(BELL_SEC * SR)) / SR
    parts = AMP[:, None] * np.exp(-t[None, :] / TAU[:, None]) * np.sin(2 * np.pi * freqs[:, None] * t[None, :] + phase[:, None])
    parts *= np.minimum(1.0, t / ATTACK)[None, :]
    return parts.sum(0) + strike_noise(len(t)), parts


def choose_slice(x):
    lo, hi = int(SEARCH[0] * SR), int(SEARCH[1] * SR)
    s = np.arange(lo, hi)
    jump = x[s + N] - x[s]
    slope = (x[s + N + 1] - x[s + N]) - (x[s + 1] - x[s])
    cost = jump ** 2 + (slope * 8) ** 2
    return int(s[np.argmin(cost)]), float(np.abs(jump[np.argmin(cost)]))


def peaks(x, floor_db=-40.0, fmax=3000.0):
    """Spectral peaks of one second of sound: Hann window, local maxima within floor_db of the tallest. [(hz, amp)]"""
    w = np.hanning(len(x)); X = np.abs(np.fft.rfft(x * w)) * 2 / w.sum()
    f = np.fft.rfftfreq(len(x), 1 / SR); out = []
    top = X[(f > 20) & (f < fmax)].max()
    for i in range(2, len(X) - 2):
        if 20 < f[i] < fmax and X[i] > X[i - 1] and X[i] >= X[i + 1] and X[i] > top * 10 ** (floor_db / 20):
            a, b, c = np.log(X[i - 1:i + 2]); d = 0.5 * (a - c) / (a - 2 * b + c)      # parabolic peak
            out.append((float(f[i] + d * (f[1] - f[0])), float(X[i])))
    return out


def save(name, x):
    wavfile.write(HERE / name, SR, (np.clip(x, -1, 1) * 32767).astype(np.int16))


def tones():
    n = np.arange(1, NPART + 1); f = F1 * n ** POWER
    raw, parts = struck(f)
    g = BELL_PEAK / np.abs(raw).max()                   # ONE gain, used for bell and for moved
    fade = int(0.05 * SR); tail = np.ones(len(raw)); tail[-fade:] = np.linspace(1, 0, fade)
    bell = raw * g * tail

    t0, seam = choose_slice(raw)
    cycle = raw[t0:t0 + N].copy()
    spec = np.abs(np.fft.rfft(cycle)) * 2 / N
    per = np.abs(np.fft.rfft(parts[:, t0:t0 + N], axis=1)) * 2 / N
    nearest = np.rint(f / F1).astype(int); landed = per.argmax(1)
    assert (nearest == landed).all(), "a partial's loudest FFT bin is not its nearest multiple"
    share = (per[np.arange(NPART), landed] ** 2) / (per[:, 1:] ** 2).sum(1)
    amp_at_slice = AMP * np.exp(-((t0 + N / 2) / SR) / TAU)
    X = np.fft.rfft(cycle); resid = float(np.abs(np.fft.irfft(X, N) - cycle).max())

    # moved: the one change
    f_moved = landed * F1
    raw_m, _ = struck(f_moved)
    moved = raw_m * g * tail

    # loop: alone, then held under the third sentence, whose length is read from the narration
    try: s3 = json.loads((HERE / "narration.json").read_text())["sentences"][2]["audio_sec"]
    except Exception: s3 = 6.0
    loop_sec = LOOP_ALONE + 0.25 + s3 + 0.35
    reps = int(np.ceil(loop_sec * SR / N)); g_loop = LOOP_PEAK / np.abs(cycle).max()
    loop = np.tile(cycle * g_loop, reps); tl = np.arange(len(loop)) / SR
    duck = 10 ** (DUCK_DB / 20)
    env = np.interp(tl, [0, 0.015, LOOP_ALONE, LOOP_ALONE + 0.25, loop_sec - 0.35, len(loop) / SR], [0, 1, 1, duck, duck, 0])
    loop *= env

    # the loop once more, quiet, under the fifth sentence, so the pushed loop arrives as a change to a sound still in the ear
    try: s5 = json.loads((HERE / "narration.json").read_text())["sentences"][4]["audio_sec"]
    except Exception: s5 = 7.0
    under_sec = s5 + 0.2; ru = int(np.ceil(under_sec * SR / N)); under = np.tile(cycle * g_loop * duck, ru); tu = np.arange(len(under)) / SR
    under *= np.interp(tu, [0, 0.3, len(under) / SR - 0.06, len(under) / SR], [0, 1, 1, 0])

    # the back-to-back pair: the same cut for both
    m = int(AB_SEC * SR); cut = np.ones(m); cut[-int(0.12 * SR):] = np.linspace(1, 0, int(0.12 * SR))
    ab_bell, ab_moved = raw[:m] * g * cut, raw_m[:m] * g * cut

    # bent: the loop's first 24 harmonics, read at a phase a second oscillator pushes
    tb = np.arange(int(BENT_SEC * SR)) / SR
    fm = F1 * FM_RATIO
    beta = FM_INDEX * np.exp(-tb / FM_INDEX_TAU)
    theta = 2 * np.pi * F1 * tb + beta * np.sin(2 * np.pi * fm * tb)
    bent = np.zeros(len(tb)); flat = np.zeros(len(tb))
    for k in range(1, BENT_HARMONICS + 1):
        a, ph = np.abs(X[k]) * 2 / N, np.angle(X[k])
        bent += a * np.cos(k * theta + ph); flat += a * np.cos(k * 2 * np.pi * F1 * tb + ph)
    env_b = np.minimum(1.0, tb / ATTACK) * np.exp(-tb / BENT_TAU); env_b[-fade:] *= np.linspace(1, 0, fade)
    bent *= env_b; g_bent = BENT_PEAK / np.abs(bent).max(); bent *= g_bent

    # measured: one second of bent, and for comparison the same loop unpushed under the same envelope
    a0, a1 = int(MEASURE[0] * SR), int(MEASURE[1] * SR)
    pk = peaks(bent[a0:a1]); pk_flat = peaks((flat * env_b * g_bent)[a0:a1])
    def off(p): return [(h, a) for h, a in p if abs(h - F1 * round(h / F1)) > 6.0]
    e = lambda p: sum(a * a for _, a in p)
    top = max(a for _, a in pk)

    for name, x in (("bell.wav", bell), ("loop.wav", loop), ("moved.wav", moved), ("ab-bell.wav", ab_bell), ("ab-moved.wav", ab_moved), ("bent.wav", bent), ("loop-under.wav", under)):
        save(name, x)
    np.savez(HERE / "arrays.npz", bell=bell.astype(np.float32), moved=moved.astype(np.float32), loop=loop.astype(np.float32),
             ab_bell=ab_bell.astype(np.float32), ab_moved=ab_moved.astype(np.float32), bent=bent.astype(np.float32),
             cycle=cycle.astype(np.float32), spec=spec, partial_hz=f, moved_hz=f_moved, amp_at_slice=amp_at_slice, t0=t0,
             bent_peaks=np.array(pk))
    db = lambda x: round(float(20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-12)), 2)
    num = {
        "sample_rate": SR, "table_samples": N, "f1_hz": F1, "slice_ms": round(1000 * N / SR, 3),
        "rule": "f_n = f1 * n**1.5 (the page, Part IV)", "seed": SEED,
        "partials": [{"n": int(a), "hz": round(float(b), 1), "ratio": round(float(b / F1), 3), "amp": float(AMP[i]), "tau_sec": float(TAU[i]),
                      "amp_at_slice": round(float(amp_at_slice[i]), 4), "moved_to_multiple": int(landed[i]), "moved_hz": float(f_moved[i]),
                      "shift_hz": round(float(f_moved[i] - b), 1), "shift_cents": round(float(1200 * np.log2(f_moved[i] / b)), 1),
                      "on_a_line_already": bool(abs(f_moved[i] - b) < 1e-9), "energy_share_on_that_multiple": round(float(share[i]), 3)}
                     for i, (a, b) in enumerate(zip(n, f))],
        "tones_between_the_lines": int(sum(abs(f_moved - f) > 1e-9)), "tones": NPART,
        "slice_start_sample": t0, "slice_start_sec": round(t0 / SR, 5), "seam_jump_over_cycle_peak": round(seam / float(np.abs(cycle).max()), 5),
        "loop_fft_amp_first_16": [round(float(v), 4) for v in spec[1:17]],
        "loop_energy_above_16th_multiple": round(float((spec[17:] ** 2).sum() / (spec[1:] ** 2).sum()), 5),
        "loop_resynth_from_whole_multiples_max_error": resid,
        "bell_sec": BELL_SEC, "bell_slowest_partial_db_at_end": round(float(-20 * np.log10(np.e) * BELL_SEC / TAU[0]), 1),
        "loop_sec": round(len(loop) / SR, 4), "loop_under_sec": round(len(under) / SR, 4), "loop_alone_sec": LOOP_ALONE, "loop_duck_db": DUCK_DB, "ab_sec": AB_SEC,
        "bell_and_moved_gain": float(g), "bell_minus_moved_max_abs_before_first_partial_period": float(np.abs(bell[:8] - moved[:8]).max()),
        "moved_differs_from_bell_only_in": "the frequencies of the partials not already on a multiple",
        "bent": {"method": "the page's method 2: FM applied to the phase ramp", "loop_rate_hz": F1, "modulator_hz": round(float(fm), 2),
                 "ratio": round(float(FM_RATIO), 4), "index_rad_at_start": FM_INDEX, "index_tau_sec": FM_INDEX_TAU, "harmonics_kept": BENT_HARMONICS,
                 "envelope_tau_sec": BENT_TAU, "sec": BENT_SEC, "measured_window_sec": list(MEASURE), "peak_floor_db": -40, "off_line_means_hz_from_a_multiple": 6.0,
                 "peaks_found": len(pk), "peaks_between_the_lines": len(off(pk)),
                 "energy_between_the_lines": round(e(off(pk)) / e(pk), 4),
                 "same_loop_not_pushed": {"peaks_found": len(pk_flat), "peaks_between_the_lines": len(off(pk_flat)),
                                          "energy_between_the_lines": round(e(off(pk_flat)) / max(e(pk_flat), 1e-30), 6)},
                 "peaks_within_20_db": len([1 for _, a in pk if a > top / 10]),
                 "peaks_within_20_db_between_the_lines": len([1 for h, a in off(pk) if a > top / 10])},
        "rms_db": {"bell_first_1.7s": db(ab_bell), "moved_first_1.7s": db(ab_moved), "loop_alone": db(loop[:int(LOOP_ALONE * SR)]),
                   "loop_under_voice": db(loop[int((LOOP_ALONE + 0.3) * SR):int((loop_sec - 0.4) * SR)]), "bent_first_1.7s": db(bent[:m])},
    }
    (HERE / "numbers.json").write_text(json.dumps(num, indent=2) + "\n")
    print(json.dumps(num, indent=1))


def mix(cues_path, out_path):
    from scipy.signal import resample_poly
    cues = json.loads(Path(cues_path).read_text())
    total = int(np.ceil(cues["total_sec"] * SR)); out = np.zeros(total); placed = []
    for ev in cues["events"]:
        sr, x = wavfile.read(HERE / ev["file"]); x = x.astype(np.float64) / 32768.0
        if sr != SR: x = resample_poly(x, SR // sr, 1)
        a = int(round(ev["t"] * SR)); b = min(total, a + len(x)); out[a:b] += x[:b - a]
        placed.append({"file": ev["file"], "t": ev["t"], "sec": round(len(x) / SR, 3), "cut_short_by_sec": round(max(0, a + len(x) - total) / SR, 3)})
    peak = float(np.abs(out).max())
    if peak > 0.99: out *= 0.99 / peak
    wavfile.write(out_path, SR, (out * 32767).astype(np.int16))
    print(json.dumps({"out": str(out_path), "sec": round(total / SR, 3), "peak_before_any_scaling": round(peak, 4), "placed": placed}, indent=1))


def srt(cues_path, out_path):
    """One cue per spoken phrase (split at . and :), timed from Kokoro's own word starts and ends."""
    sys.path.insert(0, str(HERE)); from script import SENTENCES, plain
    cues = json.loads(Path(cues_path).read_text()); narr = json.loads((HERE / "narration.json").read_text())["sentences"]
    stamp = lambda t: "%02d:%02d:%02d,%03d" % (t // 3600, t % 3600 // 60, t % 60, round(t % 1 * 1000) % 1000)
    rows = []
    for ev in [e for e in cues["events"] if e["kind"] == "voice"]:
        text = plain(SENTENCES[ev["i"] - 1]); words = narr[ev["i"] - 1]["words"]
        for mt in re.finditer(r"[^.:]+[.:]?", text):
            ws = [w for w in words if mt.start() <= w["char"] < mt.end()]
            if ws: rows.append((ev["t"] + ws[0]["start"], ev["t"] + ws[-1]["end"] + 0.25, mt.group().strip()))
    for i in range(len(rows) - 1):                                    # no cue runs into the next
        rows[i] = (rows[i][0], min(rows[i][1], rows[i + 1][0] - 0.02), rows[i][2])
    Path(out_path).write_text("".join(f"{i}\n{stamp(a)} --> {stamp(b)}\n{t}\n\n" for i, (a, b, t) in enumerate(rows, 1)))
    print(f"{len(rows)} cues -> {out_path}")


if __name__ == "__main__":
    if sys.argv[1] == "tones": tones()
    elif sys.argv[1] == "mix": mix(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == "srt": srt(sys.argv[2], sys.argv[3])
    else: sys.exit("usage: sound.py tones | mix <cues.json> <out.wav> | srt <cues.json> <out.srt>")
