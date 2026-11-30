"""Offers for the page (remake): across every tracked scroll's history, at a pinned tree,
  (a) section ids that vanish from a commit, and whether their text went with them, and
  (b) sections whose text changed in place under the same id.

    python3 offer-v2.py <tree> > offer-v2.txt

A section is read from its opening marker to the next opening marker (or the end of the trail), with
any closing marker removed, so a section written without a closing marker still counts. Each non-merge
commit is compared with its one parent. Text is compared after collapsing whitespace. "Same text once
cited hashes are set aside" replaces every 7-40 hex run with one token.
"""
import re, subprocess, sys, collections
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
OPEN = re.compile(r'<!--\s*scroll:entry id="([^"]+)"\s*-->')
TREE = sys.argv[1]


def g(*a):
    return subprocess.run(["git", "-c", "core.quotepath=off", *a], cwd=ROOT, capture_output=True, text=True).stdout


def sections(t):
    a, b = t.find("<!-- scroll:making:start -->"), t.find("<!-- scroll:making:end -->")
    m = t[a:b] if a >= 0 and b >= 0 else t
    hits = list(OPEN.finditer(m)); out = {}
    for i, h in enumerate(hits):
        end = hits[i + 1].start() if i + 1 < len(hits) else len(m)
        body = re.sub(r'<!--\s*/scroll:entry\s*-->', "", m[h.end():end])
        out[h.group(1)] = " ".join(body.split())
    return out


nohex = lambda s: re.sub(r"\b[0-9a-f]{7,40}\b", "H", s)
files = [f for f in g("ls-files", "-z", "--with-tree", TREE).split("\0") if f.endswith(" — scroll.md")]
files = [f for f in g("ls-tree", "-r", "-z", "--name-only", TREE).split("\0") if f.endswith(" — scroll.md")]
gone_rows, edits = [], []
for f in files:
    for line in g("log", "--no-merges", "--format=%h %P", TREE, "--", f).splitlines():
        h, *ps = line.split()
        if len(ps) != 1:
            continue
        cur, prev = sections(g("show", f"{h}:{f}")), sections(g("show", f"{ps[0]}:{f}"))
        if not prev:
            continue
        for i, body in prev.items():
            if i not in cur:
                same = [k for k, v in cur.items() if k not in prev and v == body]
                samex = [k for k, v in cur.items() if k not in prev and nohex(v) == nohex(body)]
                gone_rows.append((h, f, i, "same text, new id" if same else ("same text once hashes set aside, new id" if samex else "text not found under any new id")))
            elif cur[i] != body:
                edits.append((h, f, i))

day = {}
def d(h):
    if h not in day: day[h] = g("log", "-1", "--format=%cs", h).strip()
    return day[h]

print(f"tree {TREE}; {len(files)} tracked scrolls\n")
print(f"(a) ids gone: {len(gone_rows)}, in {len({r[1] for r in gone_rows})} scrolls, in {len({r[0] for r in gone_rows})} commits, days {sorted({d(r[0]) for r in gone_rows})}")
for k, n in collections.Counter(r[3] for r in gone_rows).most_common():
    print(f"    {n:3d}  {k}")
for r in gone_rows:
    if r[3].startswith("text not"):
        print(f"      {d(r[0])} {r[0]}  {r[1]}  {r[2]}")
print(f"\n(b) sections edited in place: {len(edits)}, in {len({e[1] for e in edits})} scrolls, in {len({e[0] for e in edits})} commits")
for k, n in collections.Counter(e[1].split('/')[0] for e in edits).most_common():
    print(f"    {n:3d}  under {k}/")
for k, n in sorted(collections.Counter(d(e[0]) for e in edits).items()):
    print(f"    {n:3d}  on {k}")
hh = [e for e in edits if "Haptic Handwheel" in e[1]]
print(f"    of which in Haptic Handwheel — scroll: {len(hh)}")
