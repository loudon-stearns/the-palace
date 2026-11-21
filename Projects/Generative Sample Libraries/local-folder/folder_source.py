"""Folder source — turn a folder of recorded notes into an SFZ, by ear-free measurement.

    .venvs/gsl-probe/bin/python folder_source.py --src "<folder>" --name "Flute" --out runs/flute

Grown from the June scaffold (_ops/sample-libraries/local-wav-folder/generate.py),
which was never run on a real folder. What running it on one asked for:

  * read flac and aiff too, not only wav (most libraries ship flac);
  * measure pitch on the body of the note, not the attack, and inside a band
    found first from the spectrum, so pYIN can't jump an octave (tuning item 5:
    a take can pass a pitch check and still read an octave off);
  * keep the cents: a recorded note is rarely dead on, and SFZ's `tune=` puts
    it right — the scaffold rounded the cents away;
  * several files on one note are velocity layers: rank them by how loud their
    attack is and split 1–127 between them;
  * ignore the filename. Names disagree about which octave C3 is, sometimes
    inside one library, so the file's own pitch decides. The name is read only
    to report whether it agreed.

The samples are not copied: the SFZ points at them where they live.
"""
from __future__ import annotations

import argparse
import json
import re
from dataclasses import dataclass, asdict
from pathlib import Path

import numpy as np
import soundfile as sf
import librosa

EXTS = {".wav", ".flac", ".aif", ".aiff"}
ONSET_DBFS = -45.0          # responsive-onset trim, as in phoneme-choir
CUSHION_MS = 2.0
ATTACK_S = 0.003
BODY_START_S = 0.12         # skip the strike / breath / bow bite
BODY_LEN_S = 1.2
NOTE_NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]


@dataclass
class Take:
    file: str
    path: str
    hz: float
    midi_f: float
    note: int
    cents: float
    voiced: float          # share of body frames pYIN called voiced
    spread_cents: float    # how much the pitch wanders across the body (IQR)
    attack_db: float       # loudness of the first 150 ms after onset (RMS dBFS)
    bright: float          # spectral centroid of the first 300 ms over f0 — harder playing is brighter
    offset: int
    sr: int
    name_note: int | None  # what the filename says, C4=60 reading
    name_octave_shift: int | None  # detected − named, in octaves (0 = agrees)


def note_name(n: int) -> str:
    return f"{NOTE_NAMES[n % 12]}{n // 12 - 1}"


def name_from_filename(stem: str) -> int | None:
    m = re.findall(r"(?<![A-Za-z])([A-G])(#|b)?(-?\d)(?!\d)", stem)
    if not m:
        return None
    letter, acc, octv = m[-1]
    pc = NOTE_NAMES.index(letter) + (1 if acc == "#" else -1 if acc == "b" else 0)
    return (int(octv) + 1) * 12 + pc


def onset_sample(y: np.ndarray, sr: int) -> int:
    win = max(1, int(0.005 * sr))
    c = np.concatenate(([0.0], np.cumsum(y.astype(np.float64) ** 2)))
    rms = np.sqrt((c[win:] - c[:-win]) / win + 1e-20)
    above = np.where(rms > 10 ** (ONSET_DBFS / 20))[0]
    return int(above[0]) if above.size else 0


def spectral_guess(body: np.ndarray, sr: int) -> float:
    """Fundamental from the body's spectrum — sets the band pYIN searches in.

    The fundamental is the spacing of the strong peaks, not the loudest one: a
    flute's low C is loudest at its third harmonic, and a recorded cello's low C
    has almost no fundamental at all. So: take the strong peaks (within 25 dB
    of the loudest, one per 2 %), try the loudest peak divided by 1–8 as
    candidates, and keep the one that explains the most strong peaks as whole
    multiples (within 1.5 %), less half a point per gap. A tie goes to the higher candidate, so an octave
    below never wins unless it explains something the octave above can't.
    Room rumble under a short high note can't win: every candidate is built
    from the loudest peak.
    """
    n = 1 << int(np.ceil(np.log2(len(body)))) + 1
    mag = np.abs(np.fft.rfft(body * np.hanning(len(body)), n))
    freqs = np.fft.rfftfreq(n, 1 / sr)
    lo_i, hi_i = np.searchsorted(freqs, [25.0, 8000.0])
    seg = mag[lo_i:hi_i]
    idx = lo_i + np.where((seg[1:-1] > seg[:-2]) & (seg[1:-1] >= seg[2:]))[0] + 1
    idx = idx[np.argsort(mag[idx])[::-1]]
    top = mag[idx[0]]
    strong: list[float] = []
    for i in idx:
        if mag[i] < top * 10 ** (-25 / 20) or len(strong) == 12:
            break
        if all(abs(freqs[i] / f - 1) > 0.02 for f in strong):
            strong.append(float(freqs[i]))
    loudest = strong[0]

    def level(f: float) -> float:
        a, b = np.searchsorted(freqs, [f * 0.985, f * 1.015])
        return float(mag[a:b + 1].max() / top)

    def fit(f: float) -> float:
        # strong peaks it explains as whole multiples, less half a point for
        # every multiple below its highest explained one that has no peak:
        # an octave or a fifth below the truth explains the same peaks but
        # leaves gaps between them, so it loses
        hit = set()
        for p in strong:
            h = round(p / f)
            if 1 <= h <= 10 and abs(p / (h * f) - 1) < 0.015:
                hit.add(h)
        # below the loudest peak, a candidate must stand on three peaks, or on
        # its own fundamental ringing within 12 dB of the loudest: a marimba's
        # bar rings at 1, 4 and 10 times its note, and two chance hits on room
        # noise must not outvote it, while a plucked bass's low note may show
        # only its first two harmonics
        if not hit or (f < loudest * 0.99 and len(hit) < 3
                       and not (1 in hit and level(f) > 10 ** (-12 / 20))):
            return -1.0
        gaps = sum(1 for h in range(2, max(hit)) if h not in hit)
        return len(hit) - 0.5 * gaps

    cands = [loudest / d for d in range(1, 9) if loudest / d >= 25]
    best = max(cands, key=lambda f: (fit(f), f))
    # refine on the spacing: least-squares fit of f to the peaks it explains
    hs = [(p, round(p / best)) for p in strong
          if 1 <= round(p / best) <= 10 and abs(p / (round(p / best) * best) - 1) < 0.015]
    return float(sum(p * h for p, h in hs) / sum(h * h for _, h in hs))


def analyse(path: Path) -> Take | None:
    y, sr = sf.read(str(path), always_2d=True)
    y = y.mean(axis=1).astype(np.float32)
    if not np.any(y):
        return None
    on = onset_sample(y, sr)
    a = on + int(BODY_START_S * sr)
    body = y[a: a + int(BODY_LEN_S * sr)]

    def rms(x):
        return float(np.sqrt(np.mean(x ** 2)) + 1e-12)
    # a struck note may be nearly gone by the time a held one settles: if the
    # body is 12 dB under the strike, read the ring just after the strike instead
    if len(body) < int(0.2 * sr) or rms(body[:int(0.05 * sr)]) < 0.25 * rms(y[on:on + int(0.05 * sr)]):
        body = y[on + int(0.01 * sr): on + int(0.31 * sr)]
    guess = spectral_guess(body, sr)
    fmin = guess / 2 ** (7 / 12)
    # the frame must hold two periods of the lowest pitch searched, at any rate
    frame = 1 << int(np.ceil(np.log2(2.2 * sr / fmin)))
    frame = max(2048, frame)
    if len(body) < 2 * frame:       # too short to track: the spectrum's answer stands
        f0 = np.array([np.nan])
        v = f0[:0]
    else:
        f0, vflag, _ = librosa.pyin(body, fmin=fmin, fmax=guess * 2 ** (7 / 12),
                                    sr=sr, frame_length=frame, hop_length=512,
                                    resolution=0.02)
        v = f0[vflag]
    if v.size < 3:
        hz, voiced, spread = guess, 0.0, float("nan")
    else:
        hz = float(np.median(v))
        voiced = float(v.size / len(f0))
        c = 1200 * np.log2(v / hz)
        spread = float(np.percentile(c, 75) - np.percentile(c, 25))
    midi_f = float(librosa.hz_to_midi(hz))
    note = int(round(midi_f))
    att = y[on: on + int(0.15 * sr)]
    attack_db = float(20 * np.log10(np.sqrt(np.mean(att ** 2)) + 1e-12))
    early = y[on: on + int(0.3 * sr)]
    spec = np.abs(np.fft.rfft(early * np.hanning(len(early))))
    fr = np.fft.rfftfreq(len(early), 1 / sr)
    bright = float((spec * fr).sum() / (spec.sum() + 1e-20) / hz)
    named = name_from_filename(path.stem)
    shift = None if named is None or (named - note) % 12 else (note - named) // 12
    return Take(path.name, str(path), round(hz, 3), round(midi_f, 3), note,
                round((midi_f - note) * 100, 1), round(voiced, 2),
                round(spread, 1) if np.isfinite(spread) else None,
                round(attack_db, 1), round(bright, 2), max(0, on - int(CUSHION_MS * sr / 1000)), sr,
                named, shift)


def layout(takes: list[Take]) -> list[dict]:
    """Key zones split between neighbouring notes; files on one note become velocity layers."""
    by_note: dict[int, list[Take]] = {}
    for t in takes:
        by_note.setdefault(t.note, []).append(t)
    notes = sorted(by_note)
    # Rank a note's files by loudness, unless the library was levelled: if
    # files on one note mostly sit within 3 dB of each other, loudness says
    # nothing about how hard they were played, and brightness does.
    spreads = [max(t.attack_db for t in g) - min(t.attack_db for t in g)
               for g in by_note.values() if len(g) > 1]
    loud_ranks = not spreads or float(np.median(spreads)) >= 3.0
    regions = []
    for i, n in enumerate(notes):
        lo = 0 if i == 0 else (notes[i - 1] + n) // 2 + 1
        hi = 127 if i == len(notes) - 1 else (n + notes[i + 1]) // 2
        layer = sorted(by_note[n], key=lambda t: t.attack_db if loud_ranks else t.bright)
        k = len(layer)
        for j, t in enumerate(layer):
            lovel = 1 + (127 * j) // k
            hivel = (127 * (j + 1)) // k
            regions.append(dict(take=t, lokey=lo, hikey=hi, lovel=lovel, hivel=hivel,
                                layer=j + 1, layers=k))
    return regions


def write_sfz(regions: list[dict], path: Path, name: str, src: Path) -> None:
    out = [f"// {name} — built from a folder of recordings by pitch alone",
           f"// source: {src}",
           "// filenames ignored; each file's root and tune measured from its sound",
           "", "<global>", f"ampeg_attack={ATTACK_S}", "ampeg_release=0.4", ""]
    for r in regions:
        t: Take = r["take"]
        out += ["<region>", f"sample={t.path}",
                f"pitch_keycenter={t.note} tune={-int(round(t.cents))}",
                f"lokey={r['lokey']} hikey={r['hikey']} lovel={r['lovel']} hivel={r['hivel']}",
                f"offset={t.offset}", ""]
    path.write_text("\n".join(out))


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--src", type=Path, required=True)
    p.add_argument("--name", required=True)
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args()
    files = sorted(f for f in a.src.iterdir() if f.suffix.lower() in EXTS)
    if not files:
        raise SystemExit(f"no audio in {a.src}")
    takes = [t for f in files if (t := analyse(f))]
    regions = layout(takes)
    a.out.mkdir(parents=True, exist_ok=True)
    write_sfz(regions, a.out / f"{a.name}.sfz", a.name, a.src)
    rep = dict(name=a.name, src=str(a.src), files=len(files), mapped=len(takes),
               notes=len({t.note for t in takes}),
               regions=[{**{k: v for k, v in r.items() if k != "take"}, **asdict(r["take"])}
                        for r in regions])
    (a.out / "mapping.json").write_text(json.dumps(rep, indent=1))
    print(json.dumps({k: rep[k] for k in ("name", "files", "mapped", "notes")}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
