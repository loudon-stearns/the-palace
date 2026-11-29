"""face.py — the face fed with phrases 2.5 s apart (probes-2.5.json), so the breath line has
something to hear. Writes the draggable page (../2026-11-29-drone-face.html) and two stills,
Spread at 1 s (still shimmer) and at 3 s (past the breath: drone). Uses VST Template's ui.py.
Run: /usr/local/bin/python3 face.py"""
import json, sys
from pathlib import Path
HERE = Path(__file__).parent
PLUG = HERE.parents[1] / "plugin"
sys.path.insert(0, str(HERE.parents[2] / "VST Template" / "machinery" / "tools"))
import ui
pr = json.loads((HERE / "probes-2.5.json").read_text())
# The editor's first tick replays only the feed's first 4 s, and the breath needs two phrase
# starts after a quiet to time one gap; so the replay starts at 7 s, in the quiet before a phrase.
fr = [f + [0.1] for f in pr["frames"]]; k = 7 * pr["rate"]
feed = dict(rate=pr["rate"], frames=fr[k:] + fr[:k], lead=4.0)

def info(spread):
    i = ui.mock_info(PLUG, None, [f"spread={spread}", "tail=3"], None, False, False)
    i["feed"] = feed
    return i

i = info(1000)
(HERE.parent / "2026-11-29-drone-face.html").write_text(ui.page(i["ui"], i, None, PLUG))
for sp, name in ((1000, "shimmer-1s"), (3000, "drone-3s")):
    i = info(sp); tmp = HERE / f"_shot-{name}.html"
    tmp.write_text(ui.page(i["ui"], i, None, PLUG))
    ui.shot(tmp, HERE / f"face-{name}.png", "900x560", live=True)
    tmp.unlink()
    print(name)
