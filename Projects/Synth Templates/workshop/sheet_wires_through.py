"""through.py DIR: wires that pass through a block, or leave the paper, in every .tex of DIR."""
import glob, os, re, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sheet_wires_overlap import parse, num
d = sys.argv[1]; thr = collections.Counter(); off = collections.Counter(); nw = 0
for f in sorted(glob.glob(os.path.join(d, "*.tex"))):
    tex = open(f).read(); cid = os.path.basename(f)[:-4]
    blocks = [(float(m[3]), float(m[4]), float(m[1])) for m in re.finditer(r"\\node\[block, minimum height=" + num + r"cm\] \(([^)]+)\) at \(" + num + "," + num + r"\)", tex)]
    blocks += [(float(m[2]), float(m[3]), 0.7) for m in re.finditer(r"\\node\[perf[^\]]*\] \(([^)]+)\) at \(" + num + "," + num + r"\)", tex)]
    pm = re.search(r"\\fill\[paper\] \(" + num + "," + num + r"\) rectangle \(" + num + "," + num + r"\)", tex); px0, py0, px1, py1 = map(float, pm.groups())
    for w in parse(tex):
        nw += 1; hit = False; out = False
        for (x0, y0), (x1, y1) in w["segs"]:
            for bx, by, bh in blocks:
                L, R, B, T = bx-1.5+0.03, bx+1.5-0.03, by-bh/2+0.03, by+bh/2-0.03
                if min(x0, x1) < R and max(x0, x1) > L and min(y0, y1) < T and max(y0, y1) > B: hit = True
            if min(x0, x1) < px0 + 0.05 or max(x0, x1) > px1 - 0.05 or min(y0, y1) < py0 + 0.05 or max(y0, y1) > py1 - 0.05: out = True
        thr[cid] += hit; off[cid] += out
print(f"{d}: {nw} wires | through a block: {sum(thr.values())} on {sum(v > 0 for v in thr.values())} sheets | off the paper: {sum(off.values())} on {sum(v > 0 for v in off.values())} sheets")
if "--list" in sys.argv: print(" through:", {k: v for k, v in thr.items() if v}, "\n off:", {k: v for k, v in off.items() if v})
