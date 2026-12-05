#!/usr/bin/env python3
"""survey.py — how far every shipped table's level sags between frames.

Reads each CLM table in the project, and for every neighbouring pair finds
the deepest point of a host's plain crossfade below the straight line in
power. Writes survey.json. Read-only on the tables.
"""
import glob, json, re, sys
from pathlib import Path
import numpy as np
from scipy.io import wavfile
sys.path.insert(0, str(Path(__file__).parent))
from level import lerp_dips_db

ROOT = Path(__file__).resolve().parent.parent


def frame_size(path):
    raw = open(path, "rb").read()
    i = raw.find(b"clm ")
    if i < 0:
        return None
    m = re.search(rb"<!>(\d+)", raw[i:i + 40])
    return int(m.group(1)) if m else 2048


def read_table(path):
    n = frame_size(path)
    _, x = wavfile.read(path)
    x = x.astype(np.float64)
    if x.ndim > 1:
        x = x[:, 0]
    if x.dtype.kind == "i" or np.abs(x).max() > 2:
        x = x / 32768.0
    return x[: len(x) // n * n].reshape(-1, n), n


def main():
    rows = []
    for p in sorted(glob.glob(str(ROOT / "**/*.wav"), recursive=True)):
        rel = str(Path(p).relative_to(ROOT))
        if "_reference" in rel or "_rt_test" in rel or "level-true" in rel:
            continue
        if frame_size(p) is None:
            continue
        f, n = read_table(p)
        if len(f) < 2:
            continue
        d = lerp_dips_db(f)
        rows.append({"table": rel, "frames": len(f), "frame_size": n,
                     "worst_dip_db": round(float(d.min()), 2),
                     "pairs_below_1db": int((d < -1).sum()),
                     "median_dip_db": round(float(np.median(d)), 3)})
    rows.sort(key=lambda r: r["worst_dip_db"])
    json.dump(rows, open(Path(__file__).parent / "survey.json", "w"), indent=1)
    for r in rows:
        print(f"{r['worst_dip_db']:7.2f} dB  {r['pairs_below_1db']:4d}/{r['frames']-1:<4d}  {r['table']}")


if __name__ == "__main__":
    main()
