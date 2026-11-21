"""Rebuild every graded folder with the current folder_source.py and compare with its last check.

    .venvs/gsl-probe/bin/python regress.py

Run after any change to how pitch is read. It rebuilds each run's folder in
one piece (--together, as the first runs were built), grades it against the
same maker's SFZ, and prints old and new side by side. Nothing in runs/ is
overwritten; the rebuilds go to a scratch folder.
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).parent
PY = sys.executable


def maker_sfz(mapping: dict) -> Path:
    files = {Path(r["file"]).name for r in mapping["regions"]}
    best = max(Path(mapping["src"]).parent.glob("*.sfz"),
               key=lambda s: sum(f in s.read_text(errors="replace") for f in files))
    return best


def main() -> int:
    scratch = Path(tempfile.mkdtemp(prefix="gsl-regress-"))
    print(f"{'folder':18} {'right before':>12} {'right now':>10} {'octave before':>14} {'octave now':>11}")
    for check in sorted(HERE.glob("runs/**/check.json")):
        d = check.parent
        m = json.loads((d / "mapping.json").read_text())
        old = json.loads(check.read_text())["summary"]
        out = scratch / d.name
        subprocess.run([PY, str(HERE / "folder_source.py"), "--src", m["src"], "--name", d.name,
                        "--out", str(out), "--together"], check=True, capture_output=True)
        subprocess.run([PY, str(HERE / "check_against.py"), str(out / "mapping.json"), str(maker_sfz(m)),
                        str(out / "check.json")], check=True, capture_output=True)
        new = json.loads((out / "check.json").read_text())["summary"]
        flag = "" if (new["keys_right"], new["octave_errors"]) == (old["keys_right"], old["octave_errors"]) else "  <- changed"
        print(f"{d.name:18} {old['keys_right']:>5}/{old['graded']:<6} {new['keys_right']:>4}/{new['graded']:<5} "
              f"{old['octave_errors']:>14} {new['octave_errors']:>11}{flag}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
