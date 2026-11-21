"""Play the same tune through the maker's mapping, then through the blind one.

    .venvs/gsl-probe/bin/python audition.py runs/cello/cello.sfz "<maker's .sfz>" cello_AB.wav --low 36

A tiny SFZ player, enough to judge a mapping: region by key and velocity,
pitch from pitch_keycenter and tune, sample offset, a 3 ms fade-in and a
0.25 s release. No loops, no filters — the notes are short enough that only
the choice of sample and its tuning can differ between the two halves. If
the blind half sounds like the maker's, pitch alone found the instrument.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import soundfile as sf

sys.path.insert(0, str(Path(__file__).parent))
from check_against import parse_maker_sfz  # noqa: E402

SR = 48000
# an original tune in scale degrees (major), beats; leaps cross several zones
TUNE = [(0, 1), (4, 1), (7, 1), (9, 2), (7, 1), (4, 1), (5, 1), (2, 1),
        (0, .5), (2, .5), (4, 1), (11, 1), (12, 3), (7, 1), (4, 1), (0, 3)]
MAJOR = [0, 2, 4, 5, 7, 9, 11]


def degree_to_key(d: int, low: int) -> int:
    return low + 12 * (d // 7) + MAJOR[d % 7]


def regions_of(sfz: Path) -> list[dict]:
    by_name = parse_maker_sfz(sfz)
    out = []
    for name, rs in by_name.items():
        for r in rs:
            path = Path(r["sample"])
            if not path.is_absolute():
                text = sfz.read_text(errors="replace")
                dp = ""
                for line in text.splitlines():
                    if line.strip().startswith("default_path="):
                        dp = line.split("=", 1)[1].strip()
                if dp and not dp.endswith("/"):
                    dp += "/"
                path = sfz.parent / (dp + r["sample"])
            out.append(dict(path=path, kc=int(r.get("pitch_keycenter", 60)),
                            tune=float(r.get("tune", 0)), lo=int(r.get("lokey", 0)),
                            hi=int(r.get("hikey", 127)), lv=int(r.get("lovel", 1)),
                            hv=int(r.get("hivel", 127)), off=int(r.get("offset", 0))))
    return out


_cache: dict[Path, tuple[np.ndarray, int]] = {}


def note(regions: list[dict], key: int, vel: int, dur: float) -> np.ndarray:
    """Every region the key and velocity reach sounds, as in a sampler: stacked sections sum."""
    rs = [x for x in regions if x["lo"] <= key <= x["hi"] and x["lv"] <= vel <= x["hv"]]
    parts = [one(r, key, dur) for r in rs]
    out = np.zeros(max(len(p) for p in parts))
    for p in parts:
        out[:len(p)] += p
    return out


def one(r: dict, key: int, dur: float) -> np.ndarray:
    if r["path"] not in _cache:
        y, sr = sf.read(str(r["path"]), always_2d=True)
        _cache[r["path"]] = (y.mean(axis=1), sr)
    y, sr = _cache[r["path"]]
    y = y[r["off"]:]
    step = 2 ** ((key - r["kc"]) / 12 + r["tune"] / 1200) * sr / SR
    n = int((dur + 0.25) * SR)
    pos = np.arange(n) * step
    pos = pos[pos < len(y) - 1]
    out = np.interp(pos, np.arange(len(y)), y)
    env = np.ones(len(out))
    a = int(0.003 * SR)
    env[:a] = np.linspace(0, 1, a)
    rel_start = int(dur * SR)
    if rel_start < len(env):
        env[rel_start:] *= np.linspace(1, 0, len(env) - rel_start)
    return out * env


def play(regions: list[dict], low: int, beat: float, vel: int) -> np.ndarray:
    total = sum(b for _, b in TUNE) * beat + 1.0
    buf = np.zeros(int(total * SR))
    t = 0.0
    for d, b in TUNE:
        x = note(regions, degree_to_key(d, low), vel, b * beat * 0.95)
        i = int(t * SR)
        buf[i:i + len(x)] += x[:len(buf) - i]
        t += b * beat
    return buf


def main() -> int:
    blind, maker, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    if "--blind-only" in sys.argv:       # several blind builds in a row: maker is a comma list of more blind SFZs
        low = int(sys.argv[sys.argv.index("--low") + 1]) if "--low" in sys.argv else 48
        beat = float(sys.argv[sys.argv.index("--beat") + 1]) if "--beat" in sys.argv else 0.45
        vel = int(sys.argv[sys.argv.index("--vel") + 1]) if "--vel" in sys.argv else 90
        parts = []
        for s in [blind] + [Path(x) for x in str(maker).split(",") if x]:
            parts += [play(regions_of(s), low, beat, vel), np.zeros(SR // 2)]
        mix = np.concatenate(parts)
        mix *= 10 ** (-1 / 20) / (np.abs(mix).max() + 1e-12)
        sf.write(str(out), mix.astype(np.float32), SR, subtype="PCM_16")
        print(f"{out}: {len(mix) / SR:.1f}s")
        return 0
    low = int(sys.argv[sys.argv.index("--low") + 1]) if "--low" in sys.argv else 48
    beat = float(sys.argv[sys.argv.index("--beat") + 1]) if "--beat" in sys.argv else 0.45
    vel = int(sys.argv[sys.argv.index("--vel") + 1]) if "--vel" in sys.argv else 90
    a = play(regions_of(maker), low, beat, vel)
    b = play(regions_of(blind), low, beat, vel)
    mix = np.concatenate([a, np.zeros(SR), b])
    mix *= 10 ** (-1 / 20) / (np.abs(mix).max() + 1e-12)
    sf.write(str(out), mix.astype(np.float32), SR, subtype="PCM_16")
    print(f"{out}: maker {len(a) / SR:.1f}s, then blind {len(b) / SR:.1f}s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
