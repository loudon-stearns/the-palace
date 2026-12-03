"""sheet_wires_overlap.py DIR [--list] [--card ID] [--crossings]: over every .tex in DIR, find pairs of wire segments from DIFFERENT
routes that are collinear (within TOL cm) and share more than HAIR cm. Three kinds: fanout = both leave the same output jack and
have run together from it (one trunk, the same corners so far); samejack = both are the last run into the same input jack;
true = anything else (two wires that read as one).
--crossings counts right-angle crossings instead: between two source→mixer audio wires (mixer), and where a Keyboard wire is one
of the two (keyboard: against another Keyboard wire, or against any other wire), with the worst sheets.
--labels counts the amount labels that sit beside a stretch more than one wire runs along (a shared trunk, or two wires into one
jack): the reader cannot tell whose label that is. Add --list for the sheets."""
import glob, os, re, sys, collections
TOL, HAIR = 0.06, 0.05
num = r"(-?\d+(?:\.\d+)?(?:e-?\d+)?)"
def parse(tex):
    nodes = {}
    for m in re.finditer(r"\\node\[jack\] \(([^)]+)\) at \(" + num + "," + num + r"\)", tex): nodes[m[1]] = (float(m[2]), float(m[3]))
    for m in re.finditer(r"\\node\[perf\] \(([^)]+)\) at \(" + num + "," + num + r"\)", tex): nodes[m[1] + ".east"] = (float(m[2]) + 1.5, float(m[3]))
    wires = []
    for m in re.finditer(r"\\draw\[(wire|modwire|tastewire|gatewire),->\] (.*?);", tex):
        toks = re.split(r" (--|\|-) ", m[2]); pts = []; names = []
        for i in range(0, len(toks), 2):
            t = toks[i].strip()[1:-1]; mm = re.fullmatch(num + "," + num, t)
            p = (float(mm[1]), float(mm[2])) if mm else nodes[t]
            if i and toks[i-1] == "|-": pts.append((pts[-1][0], p[1]))
            pts.append(p); names.append(None if mm else t)
        segs = [(pts[i], pts[i+1]) for i in range(len(pts)-1) if abs(pts[i][0]-pts[i+1][0]) + abs(pts[i][1]-pts[i+1][1]) > 1e-6]
        wires.append(dict(style=m[1], src=names[0], dst=names[-1], segs=segs))
        wires[-1]["starts"] = [sg[0] for sg in segs]
    return wires
def shared(a, b):
    (ax0, ay0), (ax1, ay1) = a; (bx0, by0), (bx1, by1) = b
    av, bv = abs(ax0-ax1) < 1e-6, abs(bx0-bx1) < 1e-6
    ah, bh = abs(ay0-ay1) < 1e-6, abs(by0-by1) < 1e-6
    if av and bv and abs(ax0-bx0) < TOL: return min(max(ay0, ay1), max(by0, by1)) - max(min(ay0, ay1), min(by0, by1))
    if ah and bh and abs(ay0-by0) < TOL: return min(max(ax0, ax1), max(bx0, bx1)) - max(min(ax0, ax1), min(bx0, bx1))
    return 0
def check(tex):
    wires = parse(tex); out = []
    for i in range(len(wires)):
        for j in range(i+1, len(wires)):
            a, b = wires[i], wires[j]
            for si, sa in enumerate(a["segs"]):
                for sj, sb in enumerate(b["segs"]):
                    d = shared(sa, sb)
                    if d <= HAIR: continue
                    if a["src"] == b["src"] and si == sj and a["starts"][:si+1] == b["starts"][:sj+1]: kind = "fanout"
                    elif si == len(a["segs"])-1 and sj == len(b["segs"])-1 and a["dst"] == b["dst"]: kind = "samejack"
                    else: kind = "true"
                    out.append((kind, f'{a["src"]}>{a["dst"]}', f'{b["src"]}>{b["dst"]}', round(d, 2), [tuple(round(v, 2) for v in p) for p in sa]))
    return out
def crosses(a, b, eps=0.02):
    """The point where two segments cross at right angles, strictly inside both; else None."""
    (ax0, ay0), (ax1, ay1) = a; (bx0, by0), (bx1, by1) = b
    if abs(ax0-ax1) < 1e-6 and abs(by0-by1) < 1e-6: (ax0, ay0, ax1, ay1), (bx0, by0, bx1, by1) = (bx0, by0, bx1, by1), (ax0, ay0, ax1, ay1)
    if not (abs(ay0-ay1) < 1e-6 and abs(bx0-bx1) < 1e-6): return None       # a horizontal, b vertical from here
    return (round(bx0, 2), round(ay0, 2)) if min(ax0, ax1) + eps < bx0 < max(ax0, ax1) - eps and min(by0, by1) + eps < ay0 < max(by0, by1) - eps else None
def crossings(tex):
    """(mixer, keyboard×keyboard, keyboard×other) crossings on one sheet, counted as points on the page: a trunk that two wires out of
    one jack share crosses another wire once, not twice."""
    wires = parse(tex); mix, kk, ko = set(), set(), set()
    for i in range(len(wires)):
        for j in range(i+1, len(wires)):
            a, b = wires[i], wires[j]
            n = {pt for sa in a["segs"] for sb in b["segs"] for pt in [crosses(sa, sb)] if pt}
            if not n: continue
            ka, kb = (a["src"] or "").split("-")[0] in ("keyboard", "key.east", "vel.east", "wheel.east", "at.east"), (b["src"] or "").split("-")[0] in ("keyboard", "key.east", "vel.east", "wheel.east", "at.east")
            if a["style"] == "wire" and b["style"] == "wire" and (a["dst"] or "").startswith("mix-") and (b["dst"] or "").startswith("mix-"): mix |= n
            if ka and kb: kk |= n
            elif ka or kb: ko |= n
    return len(mix), len(kk), len(ko - kk)
def orphan_labels(tex):
    """(labels on the sheet, [(label, wires on the stretch it sits beside)] for those where that is not exactly one wire)."""
    wires = parse(tex); n = 0; bad = []
    for m in re.finditer(r"\\node\[font=\\tiny, text=\w+, anchor=(\w+), inner sep=1pt, rotate=(\d+)\] at \(" + num + "," + num + r"\) \{(.*?)\};", tex):
        x, y = float(m[3]), float(m[4]); n += 1
        px, py = ((x + 0.07 if m[1] == "south" else x - 0.07), y) if m[2] == "90" else (x, (y - 0.07 if m[1] == "south" else y + 0.07))
        k = sum(any(min(a[0], b[0]) - 0.03 <= px <= max(a[0], b[0]) + 0.03 and min(a[1], b[1]) - 0.03 <= py <= max(a[1], b[1]) + 0.03 for a, b in w["segs"]) for w in wires)
        if k != 1: bad.append((m[5], k))
    return n, bad
if __name__ == "__main__":
    if "--labels" in sys.argv:
        d = sys.argv[1]; rows = [(os.path.basename(f)[:-4],) + orphan_labels(open(f).read()) for f in sorted(glob.glob(os.path.join(d, "*.tex")))]
        print(f"{d}: {len(rows)} sheets | {sum(r[1] for r in rows)} labels | {sum(len(r[2]) for r in rows)} beside a stretch that is not one wire's alone, on {sum(bool(r[2]) for r in rows)} sheets")
        if "--list" in sys.argv:
            for r in rows:
                if r[2]: print(" ", r[0], r[2])
        sys.exit(0)
    if "--crossings" in sys.argv:
        d = sys.argv[1]; rows = [(os.path.basename(f)[:-4],) + crossings(open(f).read()) for f in sorted(glob.glob(os.path.join(d, "*.tex")))]
        print(f"{d}: {len(rows)} sheets | source→mixer crossings {sum(r[1] for r in rows)} on {sum(r[1] > 0 for r in rows)} sheets | Keyboard wire crossings {sum(r[2] + r[3] for r in rows)} on {sum(r[2] + r[3] > 0 for r in rows)} sheets ({sum(r[2] for r in rows)} Keyboard×Keyboard, {sum(r[3] for r in rows)} Keyboard×other)")
        print(" worst, mixer:", [(r[0], r[1]) for r in sorted(rows, key=lambda r: -r[1])[:5] if r[1]])
        print(" worst, Keyboard:", [(r[0], r[2] + r[3]) for r in sorted(rows, key=lambda r: -(r[2] + r[3]))[:10]])
        sys.exit(0)
    d = sys.argv[1]; tot = collections.Counter(); cards = collections.Counter(); per = {}
    only = sys.argv[sys.argv.index("--card")+1] if "--card" in sys.argv else None
    files = sorted(glob.glob(os.path.join(d, "*.tex")))
    for f in files:
        cid = os.path.basename(f)[:-4]
        if only and cid != only: continue
        res = check(open(f).read()); per[cid] = res
        for k in {r[0] for r in res}: cards[k] += 1
        for r in res: tot[r[0]] += 1
        if "--list" in sys.argv or only:
            for r in res:
                if r[0] == "true" or only: print(cid, *r)
    print(f"{d}: {len(per)} sheets | true overlaps {tot['true']} on {cards['true']} sheets | same-jack arrivals {tot['samejack']} on {cards['samejack']} | same-output fan-outs {tot['fanout']} on {cards['fanout']}")
