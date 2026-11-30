"""An offer for the page, not part of the piece: across every tracked scroll's history, which trail
section ids are present in a commit's parent and absent in the commit itself.

    python3 offer-lost-ids.py > offer-lost-ids.txt

Each commit is compared with its own parent(s), not with the previous line of `git log`: a first pass
that compared log neighbours counted a section "lost" on 2026-11-15 (Stable Audio Open, de6bfc62)
that was only on a parallel branch (30c68216 is not an ancestor of de6bfc62; the section,
comparison-2026-11-14-oliveros-room, is on the scroll at HEAD). No --follow: a renamed scroll's
history before its rename is not read. An id that is absent may be a re-keyed section with the same
text; this counts ids, not content.
"""
import re, subprocess, collections
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
R = re.compile(r'<!--\s*scroll:entry id="([^"]+)"\s*-->')


def g(*a):
    return subprocess.run(["git", "-c", "core.quotepath=off", *a], cwd=ROOT, capture_output=True, text=True).stdout


head = g("rev-parse", "--short=8", "HEAD").strip()
files = [f for f in g("ls-files", "-z").split("\0") if f.endswith(" — scroll.md")]
rows = collections.defaultdict(list)
for f in files:
    for h in g("log", "--format=%h", "--", f).split():
        cur = set(R.findall(g("show", f"{h}:{f}")))
        parents = g("rev-list", "--parents", "-n1", h).split()[1:]
        prevs = [set(R.findall(g("show", f"{p}:{f}"))) for p in parents]
        prevs = [p for p in prevs if p]
        if not prevs:
            continue
        gone = set.intersection(*[p - cur for p in prevs])      # a merge counts only what no parent kept
        if gone:
            rows[h].append((f, sorted(gone)))
print(f"tree {head}; {len(files)} tracked scrolls")
total = sum(len(x) for v in rows.values() for _, x in v)
print(f"ids gone: {total}, in {len({f for v in rows.values() for f, _ in v})} scrolls, in {len(rows)} commits")
for h, v in sorted(rows.items(), key=lambda kv: g("log", "-1", "--format=%cI", kv[0])):
    print(g("log", "-1", "--format=%h %cs %s", h).strip()[:120])
    for f, ids in v:
        print(f"    {len(ids):3d}  {f}")
