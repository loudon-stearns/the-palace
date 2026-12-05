#!/usr/bin/env python3
"""compare.py — the shipped tables against the same tables with the level held.

For every CLM table the three packers write: the buzz, how much the blur's
lost level moved along Position, the worst crossfade dip against the straight
line in power, and how much of each frame's sound (loudness aside) changed.
Also proves the switch off gives back the shipped tables.

    /usr/local/bin/python3 compare.py [/tmp/gwl-level-off]
"""
import json, sys
from pathlib import Path
import numpy as np, soundfile as sf

LT = Path(__file__).resolve().parent
B = LT.parent
sys.path[:0] = [str(LT), str(B / "loop-smoothing"), str(B / "akwf-scale-up-fmsynth")]
from smooth_tables import offnote_db, timbre_change_db   # noqa: E402
from level import lerp_dips_db                            # noqa: E402

SETS = {"akwf_fmsynth": "akwf-scale-up-fmsynth", "akwf_eorgan": "akwf-scale-up-eorgan",
        "ai_cycles": "ai-cycles"}


def load(p):
    t, _ = sf.read(p)
    return t.reshape(-1, 2048)


def db(x):
    return 10 * np.log10(np.mean(x ** 2, axis=-1) + 1e-20)


def main():
    off = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    rows, worst_off = [], 0.0
    for name, shipped_dir in SETS.items():
        for new in sorted((LT / "tables" / name / "tables").rglob("*.wav")):
            if new.stem.endswith(("_ableton", "_audition_sweep")):
                continue
            rel = new.relative_to(LT / "tables" / name / "tables")
            a, b = load(B / shipped_dir / "tables" / rel), load(new)
            if off:
                worst_off = max(worst_off, float(np.abs(load(off / name / "tables" / rel) - a).max()))
            move = db(b) - db(a)
            move -= np.median(move)                     # the table's overall gain aside
            dur = 24.0 if len(a) > 40 else max(6.0, len(a) * 0.25)
            rows.append({"set": name, "table": str(rel).removesuffix(".wav"), "frames": len(a),
                         "buzz_shipped_db": round(offnote_db(a, dur=dur), 1),
                         "buzz_level_db": round(offnote_db(b, dur=dur), 1),
                         "level_moved_range_db": round(float(move.max() - move.min()), 2),
                         "level_moved_worst_db": round(float(np.abs(move).max()), 2),
                         "dip_shipped_db": round(float(lerp_dips_db(a).min()), 2),
                         "dip_level_db": round(float(lerp_dips_db(b).min()), 2),
                         "timbre_changed_db": round(timbre_change_db(a, b), 1),
                         "overall_db": round(float(db(b.ravel()) - db(a.ravel())), 2)})
            r = rows[-1]
            print(f"{r['set']:13s} {r['table'][:40]:40s} buzz {r['buzz_shipped_db']:6.1f}->{r['buzz_level_db']:6.1f}"
                  f"  moved ±{r['level_moved_worst_db']:4.2f} (range {r['level_moved_range_db']:4.2f})"
                  f"  dip {r['dip_shipped_db']:5.2f}->{r['dip_level_db']:5.2f}  timbre {r['timbre_changed_db']:6.1f}"
                  f"  overall {r['overall_db']:+.2f}")
    out = {"tables": rows}
    if off:
        out["switch_off_vs_shipped_worst_sample"] = worst_off
        print("switch off vs shipped, worst sample difference:", worst_off)
    (LT / "compare.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
