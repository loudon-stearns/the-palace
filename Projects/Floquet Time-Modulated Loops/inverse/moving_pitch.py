"""Stage 4 third proof — loudness by design, any input, and a pitch that moves.

The second proof (pitch_taps.py) read the taps in pitch periods, so one solved
surface plays every held note. Two things were still loose:

1. The targets' loudness copied the sawtooth (partial k at 1/k). Here each
   target carries its own loudness, with silent partials among them, and the
   design divides by whatever input is coming: a sawtooth, or a square wave,
   which has no even harmonics to feed from. One input harmonic may now feed
   several partials (same tap-band, different rungs). The rule is unchanged:

       c = A_target / (a_input(h) · Σ window)

   only now h is the nearest harmonic the input actually has.

2. Every note was held. Here the pitch moves (vibrato, and an octave glide),
   so the tap spacing changes on every sample. Two ways to place the taps:

       now:      tap k reads x at  n − k·FS/(P·f0(n))       (the period as it is now)
       history:  tap k reads x at  the moment the pitch phase was θ(n) − k/P

   "history" is a delay line that remembers how the note got here; "now" is a
   delay line retuned on every sample. The scan row follows the pitch phase,
   θ(n)/RATIO, so the scan stays locked through the move.

Measuring a moving pitch: every designed line sits at (h + n/RATIO)·f0(t), all
proportional to f0. Resample the output onto an even grid of pitch phase (order
tracking) and the ideal output becomes a held note again, measured as before.

The anti-fold low-pass is idealised here: the input is built with harmonics
1..31 only, which is what a low-pass that follows the pitch perfectly gives.

Run:  /usr/local/bin/python3 inverse/moving_pitch.py   → moving_pitch_report.json, renders
"""
import json, sys, numpy as np
from pathlib import Path
from scipy.io import wavfile
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent / "kernel"))
from floquet_kernel import FS, L, norm
from inverse import R, RATIO, HANN, piano, bar
from pitch_taps import P, SPAN, surface, cubic_at

HMAX = P // 2 - 1            # 31: the input harmonics the pitch-following low-pass lets through

# --- inputs: amplitude of harmonic h ------------------------------------------
INPUTS = {"saw": lambda h: 1 / h, "square": lambda h: (1 / h) if h % 2 else 0.0}

# --- targets with their own loudness ------------------------------------------
def piano_struck(B=4e-4, K=24, strike=1 / 7):
    """Piano partials, loudness from where the hammer hits: |sin(π k·strike)| / k.
    Struck at 1/7 of the string, partials 7, 14 and 21 are silent."""
    out = []
    for (r, _), k in zip(piano(B, K), range(1, K + 1)):
        a = abs(np.sin(np.pi * k * strike)) / k
        out.append((r, 0.0 if a < 1e-9 else a))
    return out

def bar_voiced():
    """The glockenspiel bar with its second mode nearly as loud as its first,
    and the rest falling unevenly: not a copy of any input."""
    amps = [1.0, 0.8, 0.12, 0.3, 0.04, 0.06]
    return [(r, a) for (r, _), a in zip(bar(), amps)]

def design(target, inp, win=HANN, ratio=RATIO):
    a_in = INPUTS[inp]; G = win.sum()
    modes = []
    for r, amp in target:
        # the nearest harmonic the input has; one harmonic may feed several partials,
        # each its own mode on the same tap-band with its own rung
        h = min((h for h in range(1, HMAX + 1) if a_in(h) > 0), key=lambda h: (abs(h - r), h))
        n = int(round((r - h) * ratio))
        modes.append(dict(r=r, amp=amp, h=h, m=SPAN * h, n=n, c=amp / (a_in(h) * G)))
    assert max(abs(md["n"]) for md in modes) < R // 2
    return modes

# --- pitch paths ----------------------------------------------------------------
def held(f0, N): return np.full(N, f0)
def vibrato(f0, N, cents, rate): return f0 * 2 ** (cents / 1200 * np.sin(2 * np.pi * rate * np.arange(N) / FS))
def glide(lo, N, octaves=1.0, period_s=2.0):
    """Up an octave and back, straight in log pitch, period_s per round trip."""
    u = (np.arange(N) / FS / period_s) % 1.0
    return lo * 2 ** (octaves * (1 - np.abs(2 * u - 1)))

def theta_of(f0): return np.concatenate([[0.0], np.cumsum(f0[:-1])]) / FS   # pitch phase, in periods

def source(f0, inp):
    th = theta_of(f0); a_in = INPUTS[inp]
    return sum(a_in(h) * np.sin(2 * np.pi * h * th) for h in range(1, HMAX + 1) if a_in(h) > 0)

def run_moving(S, x, f0, taps="history", ratio=RATIO):
    N = len(x); th = theta_of(f0); idx = np.arange(N, dtype=float)
    phase = (th / ratio) % 1.0 * R
    j = np.floor(phase).astype(int) % R; w = phase - np.floor(phase)
    y = np.zeros(N); k = np.arange(L)[None]
    for a in range(0, N, 2048):
        b = min(a + 2048, N); n = np.arange(a, b)[:, None]
        if taps == "now":
            pos = n - k * (FS / (P * f0[a:b, None]))
        else:
            want = th[a:b, None] - k / P
            pos = np.interp(want, th, idx, left=-1e9)          # before the start reads zeros
        X = cubic_at(x, pos)
        y[a:b] = (1 - w[a:b]) * np.einsum('ik,ik->i', X, S[j[a:b]]) + w[a:b] * np.einsum('ik,ik->i', X, S[(j[a:b] + 1) % R])
    return y

def order_track(y, f0, fref):
    """Resample y onto an even grid of pitch phase, fref/FS periods a sample:
    a moving note comes out held at fref."""
    th = theta_of(f0)
    grid = np.arange(0, th[-1], fref / FS)
    return np.interp(grid, th, y)

def measure(y, modes, fref, ratio=RATIO):
    """Last 2 s of a held (or order-tracked) note. Per designed line: its level
    against the design (dB, after one best-fit gain); the level left at a silent
    partial (dB under the loudest); and the power away from every designed line."""
    fm = fref / ratio
    seg = y[-2 * FS:]; w = np.hanning(len(seg))
    Pw = np.abs(np.fft.rfft(seg * w, 8 * len(seg))) ** 2
    f = np.fft.rfftfreq(8 * len(seg), 1 / FS)
    near = np.zeros_like(f, bool); lev = []
    for md in modes:
        at = (md["h"] + md["n"] / ratio) * fref
        win = np.abs(f - at) < fm * 0.45
        near |= np.abs(f - at) < 3.0
        lev.append(np.sqrt(np.max(np.where(win, Pw, 0))))
    lev = np.array(lev); amp = np.array([md["amp"] for md in modes]); on = amp > 0
    g = np.exp(np.mean(np.log(lev[on] / amp[on])))
    err = 20 * np.log10(lev[on] / (g * amp[on]))
    sil = 20 * np.log10(lev[~on] / lev.max()) if (~on).any() else np.array([])
    off = float(Pw[~near & (f > 20)].sum() / Pw[f > 20].sum())
    return dict(level_err_db_max=round(float(np.max(np.abs(err))), 3),
                level_err_db_rms=round(float(np.sqrt(np.mean(err ** 2))), 3),
                silent_partials_db_under_loudest=[round(float(s), 1) for s in sil],
                power_off_designed_lines=float(f"{off:.2e}"))

TARGETS = {"piano struck at 1/7": piano_struck, "bar, voiced": bar_voiced}

if __name__ == "__main__":
    rep = {"fs": FS, "taps": L, "taps_per_period": P, "rows": R, "scan": f"f_mod = f0/{RATIO}, following the pitch phase",
           "input_harmonics": f"1..{HMAX} (the pitch-following low-pass, idealised)",
           "loudness_by_design_held_G3": {}, "moving_pitch": {}}
    (HERE / "renders").mkdir(exist_ok=True)
    G3 = 196.0; T = 4 * FS

    # 1 — loudness by design, held G3, from two different inputs
    for tname, tf in TARGETS.items():
        for inp in INPUTS:
            modes = design(tf(), inp); S = surface(modes)
            f0 = held(G3, T)
            m = measure(run_moving(S, source(f0, inp), f0), modes, G3)
            m["fed_from_harmonics"] = [md["h"] for md in modes]
            rep["loudness_by_design_held_G3"][f"{tname} · {inp}"] = m
            print(tname, inp, m)

    # 2 — the pitch moves. Piano target, sawtooth input, both ways to place the taps.
    modes = design(piano_struck(), "saw"); S = surface(modes)
    paths = {"held G3": held(G3, T),
             "vibrato ±30 cents, 5.5 Hz": vibrato(G3, T, 30, 5.5),
             "vibrato ±100 cents, 6 Hz": vibrato(G3, T, 100, 6.0),
             "glide C3 up an octave and back, 2 s": glide(130.81, T)}
    for pname, f0 in paths.items():
        x = source(f0, "saw"); fref = float(np.exp(np.mean(np.log(f0))))
        for taps in ("history", "now"):
            y = run_moving(S, x, f0, taps)
            m = measure(order_track(y, f0, fref), modes, fref)
            rep["moving_pitch"][f"{pname} · taps {taps}"] = m
            print(pname, taps, m)

    # 3 — renders for the ear
    fade = lambda n: np.minimum(1, np.minimum(np.arange(n) / 480, (n - np.arange(n)) / 2400))
    gap = np.zeros(FS // 4); reel = []
    def take(y, s0=FS // 2): z = y[s0:]; return norm(z * fade(len(z)))
    for tname, tf in TARGETS.items():
        for inp in INPUTS:
            S = surface(design(tf(), inp)); f0 = held(G3, int(2.5 * FS))
            z = take(run_moving(S, source(f0, inp), f0)); reel += [z, gap]
            if inp == "saw":
                wavfile.write(HERE / "renders" / f"G3_{'piano_struck' if 'piano' in tname else 'bar_voiced'}.wav", FS, z)
    S = surface(design(piano_struck(), "saw"))
    for pname, fn, out in (("vibrato", lambda N: vibrato(G3, N, 100, 6.0), "piano_vibrato_100c.wav"),
                           ("glide", lambda N: glide(130.81, N), "piano_glide_octave.wav")):
        f0 = fn(5 * FS); x = source(f0, "saw")
        for taps in ("history", "now"):
            z = take(run_moving(S, x, f0, taps), FS // 4)
            if taps == "history": wavfile.write(HERE / "renders" / out, FS, z)
            reel += [z, gap]
    wavfile.write(HERE / "renders" / "reel_9_loudness_and_moving_pitch.wav", FS, np.concatenate(reel).astype(np.float32))
    rep["reel_9_order"] = ["piano struck at 1/7 · saw", "piano struck at 1/7 · square", "bar voiced · saw", "bar voiced · square",
                           "vibrato ±100c · history taps", "vibrato ±100c · now taps", "octave glide · history taps", "octave glide · now taps"]
    json.dump(rep, open(HERE / "moving_pitch_report.json", "w"), indent=1)
