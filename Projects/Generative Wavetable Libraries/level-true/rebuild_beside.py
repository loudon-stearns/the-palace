#!/usr/bin/env python3
"""rebuild_beside.py — rebuild the three packed sets with the level held,
into level-true/tables/<set>/, beside the shipped tables, touching nothing.

Each packer writes to its module's HERE; this points HERE at a folder here,
sets pack_wavetable.SMOOTH_LEVEL and runs the packer's own main().

    /usr/local/bin/python3 rebuild_beside.py [--off DIR]   # --off: the old blur, for the proof
"""
import sys, importlib
from pathlib import Path

LT = Path(__file__).resolve().parent
B = LT.parent
for d in ("akwf-import-pipeline", "akwf-scale-up-fmsynth", "akwf-scale-up-eorgan",
          "ai-cycles", "loop-smoothing"):
    sys.path.insert(0, str(B / d))
import pack_wavetable  # noqa: E402

ORGAN = Path.home() / "Library/CloudStorage/Dropbox/_Reference/AKWF/AKWF_eorgan"


def organ_142():
    """The same 142 organ cycles the shipped tables hold: the 12 that would
    not download in October are named in the set's metrics.json."""
    import json, tempfile
    skip = set(json.loads((B / "akwf-scale-up-eorgan/metrics.json").read_text())["skipped_unreadable"])
    d = Path(tempfile.mkdtemp(prefix="gwl-eorgan-142-")) / "AKWF_eorgan"
    d.mkdir()
    for p in ORGAN.glob("*.wav"):
        if p.name not in skip:
            (d / p.name).symlink_to(p)
    return d


SETS = [("akwf_fmsynth", "scale_up", lambda: []),
        ("akwf_eorgan", "scale_up_folder", lambda: ["--src", str(organ_142())]),
        ("ai_cycles", "pack_ai_tables", lambda: [])]


def main():
    off = sys.argv[sys.argv.index("--off") + 1] if "--off" in sys.argv else None
    pack_wavetable.SMOOTH_LEVEL = off is None
    root = Path(off) if off else LT / "tables"
    only = [a for a in sys.argv[1:] if a in {s for s, _, _ in SETS}]
    for name, mod, argv in SETS:
        if only and name not in only:
            continue
        m = importlib.import_module(mod)
        m.HERE = root / name
        m.HERE.mkdir(parents=True, exist_ok=True)
        npz = B / "ai-cycles" / "cycles.npz"            # pack_ai_tables reads its cycles from HERE
        if mod == "pack_ai_tables" and not (m.HERE / "cycles.npz").exists():
            (m.HERE / "cycles.npz").symlink_to(npz)
        sys.argv = [mod] + argv()
        print(f"== {name} (level {'held' if pack_wavetable.SMOOTH_LEVEL else 'off'}) -> {m.HERE}")
        m.main()


if __name__ == "__main__":
    main()
