"""stage5_stretch_proof.py — the stretched octave: where does the wrap stop being free?

The plan's next move after the play-through: make the interval between the ten
voices adjustable (a stretched octave like a piano's, or another cycle such as
fifths) and find, by measurement, where the illusion stops working.

Three measurements, each on rendered audio or the stack's own partial list:
  1. the loop    — render the stack at a note and again one INTERVAL higher, and
                   at a note and one KEYBOARD OCTAVE higher; compare the spectra.
  2. roughness   — Plomp–Levelt roughness (Sethares' fit) of the held stack,
                   averaged over one period of the climb, for three timbres:
                   sine voices, saw voices with harmonic overtones, and saw
                   voices whose overtones are stretched to match the interval.
  3. beats       — the beat between each voice's 2nd overtone and the voice
                   above it, at the window's centre.
Then renders an endless climb at each interval to listen to. The figure needs
matplotlib (~/.venvs/palace-vital has it).

Same stack as the plugin: ten voices from C0, a Gaussian window in log-frequency
on each voice (centre 440 Hz, width 1.4 octaves), each saw through a two-pole
low-pass at 4x its own pitch. Run: python3 proofs/stage5_stretch_proof.py
"""
import json, math, os, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "stage5")
SR = 44100
N, LO = 10, 12.0
CENTER, WIDTH, TONE = 440.0, 1.4, 4.0
NPART = 48

INTERVALS = [("octave", 1200.0), ("piano-like stretch", 1212.0), ("stretched 30", 1230.0),
             ("stretched 60", 1260.0), ("compressed 60", 1140.0),
             ("fifth 3:2", 701.955), ("twelfth 3:1", 1901.955)]


def voices(p, I):
    """pitches (MIDI) and window gains of the ten voices for played pitch p."""
    ist = I / 100.0
    s = LO + np.mod(p - LO + ist * np.arange(N), N * ist)
    x = (s - 69.0) / 12.0 - math.log2(CENTER / 440.0)
    return s, np.exp(-x * x / (2 * WIDTH * WIDTH))


def partials(p, I, timbre):
    """(freqs, amps) of every partial of the stack."""
    s, g = voices(p, I)
    f0 = 440.0 * 2 ** ((s - 69.0) / 12.0)
    if timbre == "sine":
        return f0, g
    n = np.arange(1, NPART + 1)
    ratio = n ** (I / 1200.0) if timbre == "saw-matched" else n.astype(float)
    F = f0[:, None] * ratio[None, :]
    r = ratio[None, :] / TONE
    A = g[:, None] * (1.0 / n)[None, :] / (1.0 + r * r)
    keep = F < 0.45 * SR
    return F[keep], A[keep]


def roughness(F, A):
    i = np.argsort(F); F, A = F[i], A[i]
    keep = A > 1e-4 * A.max(); F, A = F[keep], A[keep]
    f1, f2 = np.meshgrid(F, F, indexing="ij")
    a1, a2 = np.meshgrid(A, A, indexing="ij")
    up = f2 > f1
    s = 0.24 / (0.0207 * f1 + 18.96)
    d = f2 - f1
    r = np.minimum(a1, a2) * (np.exp(-3.5 * s * d) - np.exp(-5.75 * s * d))
    return float(r[up].sum() / (A ** 2).sum())


def render(ptrack, I, timbre):
    """additive render of the stack along a pitch track (MIDI per sample)."""
    ist = I / 100.0
    k = np.arange(N)
    s = LO + np.mod(ptrack[:, None] - LO + ist * k[None, :], N * ist)
    x = (s - 69.0) / 12.0 - math.log2(CENTER / 440.0)
    g = np.exp(-x * x / (2 * WIDTH * WIDTH))
    f0 = 440.0 * 2 ** ((s - 69.0) / 12.0)
    ph = np.cumsum(f0, axis=0) / SR          # cycles, per voice
    out = np.zeros(len(ptrack))
    if timbre == "sine":
        return (g * np.sin(2 * np.pi * ph)).sum(1)
    for n in range(1, NPART + 1):
        ratio = n ** (I / 1200.0) if timbre == "saw-matched" else float(n)
        F = f0 * ratio
        a = g / n / (1.0 + (ratio / TONE) ** 2) * (F < 0.45 * SR)
        out += (a * np.sin(2 * np.pi * ratio * ph)).sum(1)
    return out


def spectrum(y):
    w = np.hanning(len(y))
    m = np.abs(np.fft.rfft(y * w))
    return m / (np.linalg.norm(m) + 1e-30)


def write_wav(path, y):
    y = y / (np.max(np.abs(y)) + 1e-12) * 0.5
    fade = int(0.05 * SR)
    y[:fade] *= np.linspace(0, 1, fade); y[-fade:] *= np.linspace(1, 0, fade)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((y * 32767).astype("<i2").tobytes())


def main():
    os.makedirs(OUT, exist_ok=True)
    report = {"intervals": []}
    one = np.full(SR, 0.0)
    for name, I in INTERVALS:
        row = {"name": name, "cents": I}
        # 1. the loop: one interval higher vs one keyboard octave higher
        for timbre in ("sine", "saw"):
            a = spectrum(render(one + 57.0, I, timbre))
            b = spectrum(render(one + 57.0 + I / 100.0, I, timbre))
            c = spectrum(render(one + 69.0, I, timbre))
            row[f"same_after_interval_{timbre}"] = round(float(a @ b), 6)
            row[f"same_after_keyboard_octave_{timbre}"] = round(float(a @ c), 4)
        off = (1200.0 % I)
        row["keyboard_octave_lands_off_cents"] = round(min(off, I - off), 1)
        # 2. roughness averaged over one period of the climb
        ps = 57.0 + np.linspace(0, I / 100.0, 24, endpoint=False)
        for timbre in ("sine", "saw", "saw-matched"):
            row[f"roughness_{timbre}"] = round(float(np.mean([roughness(*partials(p, I, timbre)) for p in ps])), 5)
        # 3. beat at the window: voice's 2nd harmonic against the voice above
        row["beat_hz_at_440"] = round(abs(440.0 * (2 ** (I / 1200.0) - 2.0)), 2)
        report["intervals"].append(row)
        print(row)

    # a fine sweep of roughness around the octave, for the figure
    sweep = np.linspace(1100, 1300, 41)
    ps0 = lambda I: 57.0 + np.linspace(0, I / 100.0, 12, endpoint=False)
    report["sweep"] = {"cents": sweep.tolist()}
    for timbre in ("sine", "saw", "saw-matched"):
        report["sweep"][timbre] = [float(np.mean([roughness(*partials(p, I, timbre)) for p in ps0(I)])) for I in sweep]

    # renders: an endless climb of 2 st/s for 9 s at each interval
    t = np.arange(int(9 * SR)) / SR
    climb = 57.0 + 2.0 * t
    files = []
    for name, I in INTERVALS:
        for timbre in ("sine", "saw") + (("saw-matched",) if I not in (1200.0,) else ()):
            tag = f"{int(round(I))}-{timbre}"
            path = os.path.join(OUT, f"climb-{tag}.wav")
            write_wav(path, render(climb, I, timbre)); files.append(os.path.basename(path))
    # the keyboard test: C up 24 keys, a key every 0.4 s, at 1230 and at 1200
    keys = 48.0 + np.floor(np.arange(int(24 * 0.4 * SR)) / (0.4 * SR))
    for I in (1200.0, 1230.0):
        path = os.path.join(OUT, f"keys-{int(I)}-saw.wav")
        write_wav(path, render(keys, I, "saw")); files.append(os.path.basename(path))
    report["renders"] = files
    with open(os.path.join(OUT, "report.json"), "w") as f:
        json.dump(report, f, indent=1)

    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(1, 2, figsize=(12, 4.4))
    for timbre, col, lab in (("sine", "#7cffb2", "sine voices"), ("saw", "#ffb347", "saw, harmonic overtones"),
                             ("saw-matched", "#6fa8ff", "saw, overtones stretched to match")):
        ax[0].plot(sweep, report["sweep"][timbre], color=col, label=lab, lw=2)
    ax[0].axvline(1200, color="#888", ls=":")
    ax[0].set_xlabel("interval between voices (cents)"); ax[0].set_ylabel("roughness (Plomp–Levelt, per unit energy)")
    ax[0].set_title("Roughness of the held stack, one climb period averaged"); ax[0].legend(fontsize=8)
    Is = np.linspace(700, 1900, 241)
    ax[1].plot(Is, [min(1200 % I, I - 1200 % I) for I in Is], color="#ff5454", lw=2)
    ax[1].set_xlabel("interval between voices (cents)"); ax[1].set_ylabel("cents off after twelve keys")
    ax[1].set_title("Where the keyboard octave lands in the stack's own loop")
    for _, I in INTERVALS: ax[1].axvline(I, color="#444", lw=0.6)
    for a in ax:
        a.set_facecolor("#0b0f0d"); a.grid(color="#222")
    fig.patch.set_facecolor("white"); fig.tight_layout()
    fig.savefig(os.path.join(OUT, "stretch.png"), dpi=130)


if __name__ == "__main__":
    main()
