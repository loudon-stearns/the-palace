"""Stage 4 second proof — taps read in pitch periods, so one surface plays every note.

The first proof solved a surface for G3 and it held for about a semitone: its
tap-bands sit fixed in hertz (m × 93.75 Hz), so a moved note walks its harmonics
off their bands. Here the tap axis is read in pitch periods instead of samples.
Tap k reads the input k·T0/P back, with P taps per period, so the filter is a
delay line whose length is a few pitch periods: the second instrument's string,
come back as the reader.

    y[n] = Σ_k  S(row(n), k) · x(n − k·FS/(P·f0))      row advances at f0/RATIO

With L = 512 taps and P = 64, the taps span 8 periods and harmonic h falls
exactly on band m = 8h at every note. The design is done once, in harmonic
numbers, and never mentions a frequency:

    m = h·L/P,  n = round((target_ratio − h)·RATIO),  c = A / ((1/h)·Σ window)

Reading in periods samples the input P times a period, so harmonic h and h ± P
fold onto each other. The input is low-passed at P/2 harmonics first (here a
brick wall per note, offline; in the codebox, a filter that follows the pitch).

Run:  /usr/local/bin/python3 inverse/pitch_taps.py   → pitch_taps_report.json, renders, surfaces
"""
import json, sys, numpy as np
from pathlib import Path
from scipy.io import wavfile
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent / "kernel"))
from floquet_kernel import FS, L, run, norm
from inverse import R, RATIO, HANN, piano, bar, harmonic, saw, measure, design as design_hz, surface as surface_hz

P = 64                       # taps per pitch period → 8 periods under 512 taps
SPAN = L // P                # harmonic h sits on band SPAN·h

def design(target, win=HANN, ratio=RATIO):
    """Note-free design: frequencies only as multiples of f0."""
    used, modes = set(), []
    G = win.sum()            # band response at its own harmonic: exact, every note
    for r, amp in target:
        h = max(1, int(round(r)))
        while h in used: h += 1
        used.add(h)
        assert h < P // 2, "a partial fed from above the fold"
        modes.append(dict(r=r, h=h, m=SPAN * h, n=int(round((r - h) * ratio)), c=amp / ((1 / h) * G)))
    assert max(abs(md["n"]) for md in modes) < R // 2
    return modes

def surface(modes, win=HANN):
    r = np.arange(R)[:, None] / R; k = np.arange(L)[None] / L
    S = np.zeros((R, L))
    for md in modes:
        c = md["c"] / np.sinc(md["n"] / R) ** 2
        S += np.real(c * np.exp(2j * np.pi * (md["n"] * r + md["m"] * k)))
    return S * win[None]

def lowpass(x, fc):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / FS)
    X[f > fc] = 0
    return np.fft.irfft(X, len(x))

def cubic_at(x, pos):
    """Catmull-Rom read of x at fractional positions pos (array), zeros outside."""
    i = np.floor(pos).astype(int); t = pos - i
    xp = np.concatenate([np.zeros(2), x, np.zeros(3)]); i = i + 2
    ok = (i >= 1) & (i < len(xp) - 2); i = np.clip(i, 1, len(xp) - 3)
    a, b, c, d = xp[i - 1], xp[i], xp[i + 1], xp[i + 2]
    v = b + 0.5 * t * (c - a + t * (2 * a - 5 * b + 4 * c - d + t * (3 * (b - c) + d - a)))
    return np.where(ok, v, 0.0)

def run_periods(S, x, f0, ratio=RATIO, prefilter=True):
    """Fixed note. Tap k reads x at n − k·D, D = FS/(P·f0) samples (fractional)."""
    if prefilter: x = lowpass(x, 0.5 * P * f0)
    N = len(x); D = FS / (P * f0); fm = f0 / ratio
    phase = (np.arange(N) * fm / FS) % 1.0 * R
    j = np.floor(phase).astype(int) % R; w = phase - np.floor(phase)
    y = np.zeros(N)
    for a in range(0, N, 2048):
        b = min(a + 2048, N); n = np.arange(a, b)[:, None]
        X = cubic_at(x, n - np.arange(L)[None] * D)
        y[a:b] = (1 - w[a:b]) * np.einsum('ik,ik->i', X, S[j[a:b]]) + w[a:b] * np.einsum('ik,ik->i', X, S[(j[a:b] + 1) % R])
    return y

def lines(modes, f0, ratio=RATIO):
    fm = f0 / ratio
    return [dict(target=md["r"] * f0, lands=(md["h"] + md["n"] / ratio) * f0) for md in modes], fm

NOTES = {"C2": 65.41, "G2": 98.0, "C3": 130.81, "G3": 196.0, "C4": 261.63, "G4": 392.0, "C5": 523.25}

if __name__ == "__main__":
    rep = {"fs": FS, "taps": L, "taps_per_period": P, "periods_under_the_taps": SPAN, "rows": R,
           "scan": f"f_mod = f0/{RATIO}, locked to the note", "one_surface_per_target": {}, "fixed_hz_surface_both_ways": {}}
    (HERE / "surfaces").mkdir(exist_ok=True); (HERE / "renders").mkdir(exist_ok=True)
    T = 3 * FS
    for tname, tgt in (("harmonic", harmonic()), ("piano", piano()), ("bar", bar())):
        modes = design(tgt); S = surface(modes)
        np.save(HERE / "surfaces" / f"{tname}_any_note_periods.npy", S.astype(np.float32))
        rows = {}
        for note, f0 in NOTES.items():
            y = run_periods(S, saw(f0, T), f0)
            ln, fm = lines(modes, f0)
            cents, off = measure(y, [dict(d, target=d["lands"]) for d in ln], fm)   # against where the design put it
            rnd = max(abs(1200 * np.log2(d["lands"] / d["target"])) for d in ln)
            rows[note] = {"partials": len(cents), "landed_off_design_cents_max": max(abs(c) for c in cents),
                          "design_rounding_cents_max": round(float(rnd), 2),
                          "power_off_designed_lines": float(f"{off:.2e}")}
            print(tname, note, rows[note])
        rep["one_surface_per_target"][tname] = rows

    # Why the prefilter: the same piano surface at G3, input not low-passed.
    modes = design(piano()); S = surface(modes)
    ln, fm = lines(modes, 196.0)
    for pf in (True, False):
        c, off = measure(run_periods(S, saw(196.0, T), 196.0, prefilter=pf), [dict(d, target=d["lands"]) for d in ln], fm)
        rep[f"G3_piano_prefilter_{pf}"] = {"power_off_designed_lines": float(f"{off:.2e}"), "landed_off_design_cents_max": max(abs(v) for v in c)}
        print("prefilter", pf, rep[f"G3_piano_prefilter_{pf}"])

    # The first proof measured its G3 surface upward only. Both ways, for the comparison.
    md0, fm0 = design_hz(piano(), 196.0, HANN); S0 = surface_hz(md0, HANN)
    for cents in (-200, -100, -50, 0, 50, 100, 200):
        f0 = 196.0 * 2 ** (cents / 1200); fm = f0 / RATIO
        moved = [dict(md, target=md["lands"] * f0 / 196.0, lands=md["lands"] * f0 / 196.0) for md in md0]
        c, off = measure(run(S0, saw(f0, T), fm), moved, fm)
        rep["fixed_hz_surface_both_ways"][cents] = round(off, 4)
        print("fixed-hz", cents, off)

    # A melody over two octaves on one surface: the piano, then the bar.
    fade = lambda n: np.minimum(1, np.minimum(np.arange(n) / 480, (n - np.arange(n)) / 2400))
    tune = ["C3", "G3", "C4", "G4", "C5", "G4", "C4", "G3", "C3", "G2", "C2"]
    gap = np.zeros(FS // 4); reel = []
    for tname in ("piano", "bar"):
        S = surface(design(dict(piano=piano(), bar=bar())[tname]))
        notes = []
        for nm in tune:
            f0 = NOTES[nm]; y = run_periods(S, saw(f0, int(1.4 * FS)), f0)[int(0.4 * FS):]
            notes.append(y / np.sqrt(np.mean(y ** 2)) * fade(len(y)))
        mel = norm(np.concatenate(notes)); wavfile.write(HERE / "renders" / f"melody_{tname}_one_surface.wav", FS, mel)
        reel += [mel, gap]
    # and the first proof's G3 surface pushed down and up a whole tone, for the ear
    for cents in (-200, 0, 200):
        f0 = 196.0 * 2 ** (cents / 1200)
        reel += [norm(run(S0, saw(f0, 2 * FS), f0 / RATIO)[FS // 2:] * fade(int(1.5 * FS))), gap]
    for cents in (-200, 0, 200):
        f0 = 196.0 * 2 ** (cents / 1200); S = surface(design(piano()))
        reel += [norm(run_periods(S, saw(f0, 2 * FS), f0)[FS // 2:] * fade(int(1.5 * FS))), gap]
    wavfile.write(HERE / "renders" / "reel_8_one_surface_every_note.wav", FS, np.concatenate(reel).astype(np.float32))
    json.dump(rep, open(HERE / "pitch_taps_report.json", "w"), indent=1)
