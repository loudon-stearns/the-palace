"""The Scroll, light round 2026-11-2: one scroll across all of its versions, zone by zone.

    python3 make.py gather   # reads git only, pinned at PIN; writes versions.json and neighbours.json
                             # and copies the pinned scroll beside them (source data, not for the bundle)
    python3 make.py          # draws four-zones.svg and four-zones.png from versions.json alone,
                             # and writes facts.json (every number lines.md uses)

Drawn SVG wearing the Drafting Table Design System's copied values; rasterised by headless Chrome at 2x.
No randomness: seed 0 is written down only because the job shape asks for one.
Nothing from the scroll's text is drawn: only zone sizes, section order, and dates.
"""
import json, re, subprocess, sys, hashlib, textwrap, statistics
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
PATH = "Projects/Haptic Handwheel/Haptic Handwheel — scroll.md"
PIN = "64710f35"
WRAP = 80                       # height unit: a line of the file, wrapped at 80 characters
ZONES = ["now", "plan", "orders", "making"]
ENTRY = re.compile(r'<!-- scroll:entry id="([^"]+)" -->([\s\S]*?)<!-- /scroll:entry -->')
PAPER, INK, INK2, INK3, RULE, RED, FILL = "#f0eee5", "#1a1916", "#3a3a35", "#6a6862", "#b8b09a", "#c8261a", "#dcd9ca"
MONO = "'JetBrains Mono', Menlo, monospace"


def git(*a):
    return subprocess.run(["git", "-c", "core.quotepath=off", *a], cwd=ROOT, capture_output=True, text=True, check=True).stdout


def height(s):
    """Lines of s, each wrapped at WRAP characters (an empty line counts one)."""
    return sum(max(1, len(textwrap.wrap(l, WRAP)) or 1) for l in s.split("\n"))


def zone(t, z):
    a, b = t.index(f"<!-- scroll:{z}:start -->"), t.index(f"<!-- scroll:{z}:end -->")
    return t[a + len(f"<!-- scroll:{z}:start -->"):b].strip("\n")


def sha(s):
    return hashlib.sha256(s.encode()).hexdigest()[:12]


def gather():
    log = git("log", "--format=%h %cs %P", PIN, "--", PATH).split("\n")
    commits = [l.split() for l in log if l][::-1]                  # oldest first
    out = []
    for h, day, *parents in commits:
        t = git("show", f"{h}:{PATH}")
        making = zone(t, "making")
        secs, pos = [], 0
        for m in ENTRY.finditer(making):                           # each section's place inside the trail
            start = height(making[:m.start()]) if m.start() else 0
            secs.append({"id": m.group(1), "top": start, "h": height(m.group(0)), "body": sha(m.group(2))})
        row = {"commit": h, "date": day, "parents": parents,
               "h": {z: height(zone(t, z)) for z in ZONES},
               "hash": {z: sha(zone(t, z)) for z in ["now", "plan", "orders"]},
               "sections": secs,
               "grep_count": t.count('scroll:entry id="')}        # the second way of counting
        # the parent's version, compared directly (the scroll's history here is single-parent throughout)
        prev = git("show", f"{parents[0]}:{PATH}") if len(parents) == 1 and h != commits[0][0] else None
        if prev is not None:
            p = dict((i, sha(b)) for i, b in ENTRY.findall(zone(prev, "making")))
            row["vs_parent"] = {"parent": parents[0][:8], "ids_missing": [i for i in p if i not in {s["id"] for s in secs}],
                                "bodies_changed": [s["id"] for s in secs if s["id"] in p and p[s["id"]] != s["body"]],
                                "old_order_kept": [s["id"] for s in secs if s["id"] in p] == list(p)}
        out.append(row)
    (HERE / "versions.json").write_text(json.dumps({"path": PATH, "pin": PIN, "wrap": WRAP, "versions": out}, indent=1))
    (HERE / "Haptic Handwheel — scroll @64710f35.md").write_text(git("show", f"{PIN}:{PATH}"))

    head = git("rev-parse", "--short=8", "HEAD").strip()           # the neighbours, read at the tree of the day
    files = [f for f in git("ls-files", "-z").split("\0") if f.endswith(" — scroll.md")]
    nb = []
    for f in files:
        t = git("show", f"HEAD:{f}")
        nb.append({"path": f, "sections": len(ENTRY.findall(t)),
                   "commits": len(git("log", "--format=%h", "HEAD", "--", f).split())})
    (HERE / "neighbours.json").write_text(json.dumps({"head": head, "scrolls": nb}, indent=1))


def facts(d, nb):
    V = d["versions"]
    f = {"versions": len(V), "first": V[0]["date"], "last": V[-1]["date"], "pin": d["pin"]}
    f["sections_last"] = len(V[-1]["sections"])
    f["grep_agrees"] = all(len(v["sections"]) == v["grep_count"] for v in V)
    f["now_rewritten_in"] = sum(V[i]["hash"]["now"] != V[i - 1]["hash"]["now"] for i in range(1, len(V)))
    f["plan_changes"] = [V[i]["date"] for i in range(1, len(V)) if V[i]["hash"]["plan"] != V[i - 1]["hash"]["plan"]]
    f["orders_changes"] = [V[i]["date"] for i in range(1, len(V)) if V[i]["hash"]["orders"] != V[i - 1]["hash"]["orders"]]
    cmp_ = [v["vs_parent"] for v in V if "vs_parent" in v]
    f["comparisons"] = len(cmp_)
    f["ids_missing"] = sum(len(c["ids_missing"]) for c in cmp_)
    f["bodies_changed"] = sum(len(c["bodies_changed"]) for c in cmp_)
    f["order_kept_every_time"] = all(c["old_order_kept"] for c in cmp_)
    newtop = True
    for i in range(1, len(V)):
        old = {s["id"] for s in V[i - 1]["sections"]}
        ids = [s["id"] for s in V[i]["sections"]]
        k = sum(1 for x in ids if x not in old)
        newtop &= all(x not in old for x in ids[:k]) and all(x in old for x in ids[k:])
    f["new_sections_always_on_top"] = newtop
    f["now_h"] = [v["h"]["now"] for v in V]
    f["making_h"] = [v["h"]["making"] for v in V]
    f["plan_h"] = [v["h"]["plan"] for v in V]
    f["orders_h"] = [v["h"]["orders"] for v in V]
    S = [s["sections"] for s in nb["scrolls"]]; C = [s["commits"] for s in nb["scrolls"]]
    f["neighbours"] = {"head": nb["head"], "scrolls": len(S), "median_sections": statistics.median(S),
                       "median_commits": statistics.median(C),
                       "rank_by_sections": 1 + sum(x > f["sections_last"] for x in S),
                       "rank_by_commits": 1 + sum(x > len(V) for x in C)}
    return f


def draw(d, f):
    V = d["versions"]
    W, H = 1000, 640
    X0, X1 = 40, 830                       # columns; zone names sit right of X1
    TOP, BOT = 132, 560                    # the drawn scroll, top of Now to bottom of the trail
    n = len(V); pitch = (X1 - X0) / n; cw = pitch * 0.62
    tallest = max(sum(v["h"].values()) for v in V)
    k = (BOT - TOP) / tallest
    g = []
    T = lambda x, y, s, size=15, fill=INK2, anchor="start", weight=400: g.append(
        f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{s}</text>')
    R = lambda x, y, w, h, fill, extra="": g.append(
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{max(h, 0.6):.1f}" fill="{fill}" {extra}/>')
    P = lambda pts, fill: g.append('<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + f'" fill="{fill}"/>')

    T(X0, 50, "Each new section enters at the top of the trail.", 26, INK, weight=600)
    T(X0, 82, "The old ones stay, in their order, unchanged.", 19, INK2)

    zone_fill = {"now": FILL, "plan": INK3, "orders": INK}
    geo = []                               # per column: zone tops, and each section's top and height
    for i, v in enumerate(V):
        x = X0 + i * pitch
        y = TOP; zy = {}
        for z in ["now", "plan", "orders"]:
            zy[z] = (y, v["h"][z] * k); y += v["h"][z] * k
        my = y; secs = {}
        for s in v["sections"]:
            secs[s["id"]] = (my + s["top"] * k, s["h"] * k)
        geo.append((x, zy, my, secs))

    # ribbons: one section followed from column to column
    order = {s["id"]: j for j, s in enumerate(reversed(V[-1]["sections"]))}
    for i in range(1, n):
        xa, _, _, sa = geo[i - 1]; xb, _, _, sb = geo[i]
        for sid, (yb, hb) in sb.items():
            if sid in sa:
                ya, ha = sa[sid]
                tone = "#e6e2d4" if order.get(sid, 0) % 2 else "#d3cebd"
                P([(xa + cw, ya), (xb, yb), (xb, yb + hb), (xa + cw, ya + ha)], tone)

    for i, v in enumerate(V):
        x, zy, my, secs = geo[i]
        for z in ["now", "plan", "orders"]:
            R(x, zy[z][0], cw, zy[z][1], zone_fill[z])
        prev = {s["id"] for s in V[i - 1]["sections"]} if i else set()
        for s in v["sections"]:
            y, h = secs[s["id"]]
            new = i > 0 and s["id"] not in prev
            tone = RED if new else ("#e6e2d4" if order.get(s["id"], 0) % 2 else "#c9c3b0")
            R(x, y, cw, h, tone, f'stroke="{PAPER}" stroke-width="0.8"')

    # zone names in the right gutter, each led to the last column's zone
    xl, zy, my, _ = geo[-1]
    xr = xl + cw
    def label(text, ty, zy_mid, size=15, weight=600, fill=INK):
        T(X1 + 22, ty, text, size, fill, weight=weight)
        if zy_mid is not None:
            g.append(f'<polyline points="{X1 + 18:.1f},{ty - 5:.1f} {X1 + 8:.1f},{ty - 5:.1f} {xr + 2:.1f},{zy_mid:.1f}" '
                     f'fill="none" stroke="{INK3}" stroke-width="0.9"/>')
    mid = lambda z: zy[z][0] + zy[z][1] / 2
    label("Now", TOP + 14, mid("now"))
    T(X1 + 22, TOP + 32, "grows as new", 12.5, INK3); T(X1 + 22, TOP + 47, "blocks appear in it", 12.5, INK3)
    label("Plan", TOP + 76, mid("plan"))
    label("Standing Orders", TOP + 98, mid("orders"))
    label("The making", TOP + 150, my + 30)
    T(X1 + 22, TOP + 168, "newest first", 13, INK3)

    # the zone changes, marked where they happened: a change to a zone, with its date
    def mark(i, z, label, yy):
        x, zy_, _, _ = geo[i]
        y = zy_[z][0] + zy_[z][1] / 2
        g.append(f'<line x1="{x + cw / 2:.1f}" y1="{yy + 4}" x2="{x + cw / 2:.1f}" y2="{y:.1f}" stroke="{INK}" stroke-width="1.2"/>')
        T(x + cw / 2, yy, label, 13, INK, "middle", 600)
    idx = lambda day, z: next(j for j in range(1, n) if V[j]["date"] == day and V[j]["hash"][z] != V[j - 1]["hash"][z])
    mark(idx(f["plan_changes"][0], "plan"), "plan", "Plan changed", 112)
    mark(idx(f["orders_changes"][0], "orders"), "orders", "Standing Orders changed", 112)

    # red key
    R(X0, 610 - 11, 12, 12, RED); T(X0 + 18, 610, "new in this version", 14, INK2)

    # dates under the columns, where the day changes
    last = None
    for i, v in enumerate(V):
        if v["date"] != last:
            T(geo[i][0], BOT + 22, v["date"][5:], 12, INK3)
            last = v["date"]
    T(W - 20, 632, f"Haptic Handwheel — scroll: all {n} versions, to {d['pin']}", 11.5, INK3, "end")

    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
            f'font-family="{MONO}"><rect width="{W}" height="{H}" fill="{PAPER}"/>{"".join(g)}</svg>'), (W, H)


def raster(svg, png, W, H):
    chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    html = HERE / "_raster.html"
    html.write_text(f'<html><body style="margin:0">{svg.read_text()}</body></html>')
    subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=2",
                    f"--window-size={W},{H}", f"--screenshot={png}", html.as_uri()], check=True, capture_output=True)
    html.unlink()


if __name__ == "__main__":
    if sys.argv[1:] == ["gather"]:
        gather(); sys.exit()
    d = json.loads((HERE / "versions.json").read_text())
    nb = json.loads((HERE / "neighbours.json").read_text())
    f = facts(d, nb)
    (HERE / "facts.json").write_text(json.dumps(f, indent=1))
    svg, (W, H) = draw(d, f)
    (HERE / "four-zones.svg").write_text(svg)
    raster(HERE / "four-zones.svg", HERE / "four-zones.png", W, H)
