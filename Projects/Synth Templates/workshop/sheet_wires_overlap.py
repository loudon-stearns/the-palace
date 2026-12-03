"""overlap.py DIR [--list] [--card ID]: over every .tex in DIR, find pairs of wire segments from DIFFERENT routes that are collinear
(within TOL cm) and share more than HAIR cm. Three kinds: fanout = both are the first run out of the same output jack;
samejack = both are the last run into the same input jack; true = anything else (two wires that read as one)."""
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
                    if si == 0 and sj == 0 and a["src"] == b["src"]: kind = "fanout"
                    elif si == len(a["segs"])-1 and sj == len(b["segs"])-1 and a["dst"] == b["dst"]: kind = "samejack"
                    else: kind = "true"
                    out.append((kind, f'{a["src"]}>{a["dst"]}', f'{b["src"]}>{b["dst"]}', round(d, 2), [tuple(round(v, 2) for v in p) for p in sa]))
    return out
if __name__ == "__main__":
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
