"""chord_shots.py — the editor's mock page and photographs, fed by a chord instead of the
template's single-note phrase: A2, E3, G3 and C4 entering 0.3 s apart and held.
  python3 check/voices/chord_shots.py      (writes proofs/chord-*.png and proofs/chord-tunnel-crt.html)
Each run is the real processor (the harness in plugin mode); the CRT replays its probes."""
import importlib.util, sys
from pathlib import Path
root = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("ui", root.parents[1] / "VST Template" / "machinery" / "tools" / "ui.py")
ui = importlib.util.module_from_spec(spec); spec.loader.exec_module(ui)
ui.FEED_NOTES = [(0.0, 7.8, 45), (0.3, 7.5, 52), (0.6, 7.2, 55), (0.9, 6.9, 60)]
ui.FEED_LEAD = 3.6
shots = [("chord-locked", ["tight=1.6", "life=0.1"]),
         ("chord-surging", ["tight=0.95", "life=0.1"]),
         ("chord-scattered", ["tight=0.5", "life=0.1"])]
for name, sets in shots:
    args = ["shot", str(root), "--size", "1100x700", "--out", str(root / "proofs" / f"{name}-1100x700.png"), "--feed"]
    for s in sets: args += ["--set", s]
    sys.argv = ["ui.py"] + args; ui.main()
sys.argv = ["ui.py", "mock", str(root), "--feed", "--clean", "--set", "tight=1.1", "--set", "life=0.1",
            "--out", str(root / "proofs" / "chord-tunnel-crt.html")]
ui.main()
