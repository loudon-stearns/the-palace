"""Sound from Code: one sound for each kind of link the walk crosses, as plucked strings (Karplus-Strong).
A burst of noise goes round a delay line with a gentle low-pass in the loop; the loop's length is the pitch. That is
the mechanism the walk's last page describes (Frequency-Time Duality, The Bridge), so the film's notes are made the
way its last stop says a string is made. Each sound is shaped after the attention its link type asks for:
  mirrors       one note, then the same note again from the other side        ("hold two things together")
  connects-to   one plain note, in the middle                                 (the most open link)
  couples-with  two notes a third apart, struck together, stepping up together ("how these two things move together")
  deepens       a note, then the same note an octave down, left to ring        (SCHEMA: "the target is the ground")
The pitches (A minor pentatonic) and the shapes are choices. Nothing about them is measured from the palace.
Also here: the sixteen footsteps placed left and right (pan baked in, peak kept), ready for the film.
A try at Sound from Code's open test, "a synthesized sound that does not read as fake": the string is driven by noise,
each of its two sides is a separate string a few cents apart with its own noise, and the pick position differs per
note. Whether that reads as less fake only an ear can say. Unheard.
Run: python3 sound.py        -> film/public/audio/note-*.wav, step-*.wav, and sounds.json"""
import json
from pathlib import Path
import numpy as np, soundfile as sf

HERE = Path(__file__).parent; OUT = HERE / "film" / "public" / "audio"; SR = 48_000
A4 = 440.0
PITCH = {"A3": A4 / 2, "A4": A4, "C5": A4 * 2 ** (3 / 12), "D5": A4 * 2 ** (5 / 12), "E5": A4 * 2 ** (7 / 12), "F5": A4 * 2 ** (8 / 12), "G5": A4 * 2 ** (10 / 12)}


def pluck(f, sec, rng, t60=2.2, pick=0.23, bright=0.3, soft=8):
    """One Karplus-Strong string. f in Hz. The loop is N samples long with a fractional part done by linear
    interpolation; each pass is averaged with its neighbour (weight `bright`) and scaled so the note falls 60 dB in t60."""
    n = int(sec * SR); period = SR / f; loop = period - bright; N = int(loop); frac = loop - N      # the averaging filter delays by `bright` samples; take that out of the line so the pitch is f
    burst = rng.uniform(-1, 1, N + 2)
    for _ in range(soft): burst = (burst + np.roll(burst, 1)) / 2             # a softer pick: the burst is smoothed before it enters the loop
    k = max(1, int(pick * N)); burst = burst - np.roll(burst, k)            # pick position: a comb on the burst
    g = 10 ** (-3 * period / (t60 * SR))                                     # loss per pass for the wanted decay
    buf = np.zeros(n + N + 2); buf[: N + 2] = burst
    for i in range(N + 2, n + N + 2):
        a = buf[i - N - 1] * (1 - frac) + buf[i - N - 2] * frac
        b = buf[i - N] * (1 - frac) + buf[i - N - 1] * frac
        buf[i] = g * ((1 - bright) * b + bright * a)
    y = buf[:n]; fade = int(0.03 * SR); y[-fade:] *= np.linspace(1, 0, fade)
    return y


def string_pair(f, sec, rng, **kw):
    """Left and right are two strings 4 cents apart, each with its own noise burst."""
    return np.stack([pluck(f * 2 ** (-2 / 1200), sec, rng, **kw), pluck(f * 2 ** (2 / 1200), sec, rng, **kw)])


def put(mix, y, at_sec, left=1.0, right=1.0):
    j = int(round(at_sec * SR)); m = min(y.shape[1], mix.shape[1] - j)
    mix[0, j:j + m] += y[0, :m] * left; mix[1, j:j + m] += y[1, :m] * right


def notes():
    rng = np.random.default_rng(1129)
    out = {}
    # mirrors: the same note twice, left then right, 0.15 s apart
    m = np.zeros((2, int(1.5 * SR)))
    put(m, string_pair(PITCH["A4"], 1.3, rng, pick=0.21), 0.0, 1.0, 0.35)
    put(m, string_pair(PITCH["A4"], 1.3, rng, pick=0.21), 0.15, 0.35, 1.0)
    out["mirrors"] = (m, "A4, then A4 again from the other side 0.15 s later")
    # connects-to: one note, centre
    m = np.zeros((2, int(1.4 * SR))); put(m, string_pair(PITCH["C5"], 1.4, rng, pick=0.3), 0.0)
    out["connects-to"] = (m, "C5, once, in the middle")
    # couples-with: two notes a minor third apart together, then both up a tone together
    m = np.zeros((2, int(1.6 * SR)))
    put(m, string_pair(PITCH["D5"], 0.9, rng, pick=0.18, t60=1.0), 0.0, 1.0, 0.5); put(m, string_pair(PITCH["F5"], 0.9, rng, pick=0.18, t60=1.0), 0.0, 0.5, 1.0)
    put(m, string_pair(PITCH["E5"], 1.4, rng, pick=0.18), 0.2, 1.0, 0.5); put(m, string_pair(PITCH["G5"], 1.4, rng, pick=0.18), 0.2, 0.5, 1.0)
    out["couples-with"] = (m, "D5 with F5, then E5 with G5 0.2 s later: two notes moving up together")
    # deepens: a note, then an octave down, ringing
    m = np.zeros((2, int(3.4 * SR)))
    put(m, string_pair(PITCH["A4"], 1.0, rng, pick=0.25, t60=0.9), 0.0, 0.9, 0.9); put(m, string_pair(PITCH["A3"], 3.2, rng, pick=0.25, t60=9.0, bright=0.1), 0.18, 1.4, 1.4)      # the low note carries: it is the ground
    fade = int(0.6 * SR); m[:, -fade:] *= np.linspace(1, 0, fade) ** 2          # the ring is let go over its last 0.6 s
    out["deepens"] = (m, "A4, then A3 an octave down 0.18 s later, left to ring")
    return out


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rec = {"sample_rate": SR, "notes": {}, "steps": []}
    PEAK = 10 ** (-5 / 20)                                 # every note's peak sits at -5 dBFS: one level for all four
    for name, (m, what) in notes().items():
        m = m / np.abs(m).max() * PEAK
        onset = int(np.argmax(np.abs(m).max(0) > 0.1 * PEAK))
        sf.write(OUT / f"note-{name}.wav", m.T, SR, subtype="PCM_16")
        rec["notes"][name] = {"file": f"audio/note-{name}.wav", "what": what, "sec": round(m.shape[1] / SR, 3), "peak_dbfs": -5.0,
                              "rms_dbfs": round(float(20 * np.log10(np.sqrt((m ** 2).mean()))), 1), "onset_ms_in_file": round(onset / SR * 1000, 2)}
    steps = json.loads((HERE / "steps.json").read_text())["kept"]
    for i, s in enumerate(steps):
        y, sr = sf.read(HERE / s["file"], dtype="float64"); assert sr == SR
        pan = 0.5 + (-0.14 if i % 2 == 0 else 0.14)        # feet alternate, a little left, a little right (0 = left, 1 = right)
        st = np.stack([y * np.cos(pan * np.pi / 2), y * np.sin(pan * np.pi / 2)]) * np.sqrt(2) * 0.69    # centre would be unity; peak stays under 1
        name = f"step-{i + 1:02d}.wav"; sf.write(OUT / name, st.T, SR, subtype="PCM_16")
        rec["steps"].append({"file": f"audio/{name}", "from": s["file"], "seed": s["seed"], "pan": pan, "sec": s["sec"], "onset_ms_in_file": s["onset_ms_in_file"],
                             "peak_dbfs": round(float(20 * np.log10(np.abs(st).max())), 2)})
    (HERE / "sounds.json").write_text(json.dumps(rec, indent=1) + "\n")
    print(json.dumps(rec["notes"], indent=1)); print(len(rec["steps"]), "steps placed left and right")


if __name__ == "__main__":
    main()
