"""The Scroll, remake after the challenge: the same scroll, all four zones visible.

    python3 make2.py gather   # git only, pinned at PIN: versions-v2.json (adds whether Plan and Standing
                              # Orders hold only their italic placeholder) and neighbours-v2.json
                              # (every tracked scroll AT PIN, sections counted by opening marker)
    python3 make2.py          # four-zones-v2.svg / .png and facts-v2.json, from those two files alone

The first version (make.py, four-zones.*) is kept. Choices this version makes, owned in lines.md:
Plan and Standing Orders are drawn at a fixed 13 px, whatever their length; a trail section is drawn
at least 2 px tall. Now and the trail are to one scale. Nothing of the scroll's text is drawn.
"""
import json, re, sys, statistics
from pathlib import Path
import make as v1                                     # git(), height(), zone(), sha(), raster(), inks

HERE = v1.HERE
PIN, PATH = v1.PIN, v1.PATH
OPEN = re.compile(r'<!--\s*scroll:entry id="([^"]+)"\s*-->')
PAPER, INK, INK2, INK3, RULE, RED, FILL, MONO = v1.PAPER, v1.INK, v1.INK2, v1.INK3, v1.RULE, v1.RED, v1.FILL, v1.MONO
ZMIN, SMIN = 13, 2.0


def gather():
    d = json.loads((HERE / "versions.json").read_text())
    for v in d["versions"]:
        t = v1.git("show", f"{v['commit']}:{PATH}")
        v["placeholder"] = {z: v1.zone(t, z).lstrip().startswith("_") and "\n\n" not in v1.zone(t, z).strip()
                            for z in ["plan", "orders"]}
        v["time"] = v1.git("log", "-1", "--format=%cI", v["commit"]).strip()
    (HERE / "versions-v2.json").write_text(json.dumps(d, indent=1))
    files = [f for f in v1.git("ls-tree", "-r", "-z", "--name-only", PIN).split("\0") if f.endswith(" — scroll.md")]
    nb = [{"path": f, "sections": len(OPEN.findall(v1.git("show", f"{PIN}:{f}"))),
           "commits": len(v1.git("log", "--format=%h", PIN, "--", f).split())} for f in files]
    (HERE / "neighbours-v2.json").write_text(json.dumps({"tree": PIN, "scrolls": nb}, indent=1))


def facts(d, nb):
    f = v1.facts(d, {"head": PIN, "scrolls": nb["scrolls"]})
    V = d["versions"]
    i = next(j for j in range(1, len(V)) if V[j]["hash"]["plan"] != V[j - 1]["hash"]["plan"])
    old = {s["id"] for s in V[i - 1]["sections"]}
    f["plan_change_version"] = i + 1
    f["plan_change_new_sections"] = [s["id"] for s in V[i]["sections"] if s["id"] not in old]
    f["plan_change_logged_on_top"] = V[i]["sections"][0]["id"].startswith("plan-") and len(f["plan_change_new_sections"]) == 1
    f["placeholder_plan"] = [v["placeholder"]["plan"] for v in V]
    f["placeholder_orders"] = [v["placeholder"]["orders"] for v in V]
    days = [v["date"] for v in V]
    f["versions_per_day"] = {x: days.count(x) for x in dict.fromkeys(days)}
    f["neighbours"]["tree"] = nb["tree"]
    return f


def draw(d, f):
    V = d["versions"]; n = len(V)
    W, H = 1000, 660
    X0, X1 = 40, 800
    TOP, BOT = 176, 590
    pitch = (X1 - X0) / n; cw = pitch * 0.64
    tallest = max(v["h"]["now"] + v["h"]["making"] for v in V)
    k = (BOT - TOP - 2 * ZMIN) / tallest
    g = []
    T = lambda x, y, s, size=15, fill=INK2, anchor="start", weight=400: g.append(
        f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{s}</text>')
    R = lambda x, y, w, h, fill, extra="": g.append(
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" {extra}/>')
    P = lambda pts, fill: g.append('<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + f'" fill="{fill}"/>')

    T(X0, 50, "Each new section entered at the top of this scroll's trail.", 25, INK, weight=600)
    T(X0, 88, f"Chosen: Haptic Handwheel's, {n} versions (median scroll: {f['neighbours']['median_commits']:g}).", 18, INK, weight=600)
    T(X0, 114, "Older sections stayed unchanged.", 17, INK2)

    geo = []
    for i, v in enumerate(V):
        x = X0 + i * pitch; y = TOP; zy = {}
        zy["now"] = (y, v["h"]["now"] * k); y += zy["now"][1]
        zy["plan"] = (y, ZMIN); y += ZMIN
        zy["orders"] = (y, ZMIN); y += ZMIN
        my = y; secs = {}; yy = my
        for s in v["sections"]:                         # stacked so a 2 px minimum never overlaps a neighbour
            h = max(s["h"] * k, SMIN); secs[s["id"]] = (yy, h); yy += h
        geo.append((x, zy, my, secs))

    order = {s["id"]: j for j, s in enumerate(reversed(V[-1]["sections"]))}
    tone = lambda sid: "#e6e2d4" if order.get(sid, 0) % 2 else "#cfc9b6"
    for i in range(1, n):
        xa, _, _, sa = geo[i - 1]; xb, _, _, sb = geo[i]
        for sid, (yb, hb) in sb.items():
            if sid in sa:
                ya, ha = sa[sid]
                P([(xa + cw, ya), (xb, yb), (xb, yb + hb), (xa + cw, ya + ha)], "#ddd8c8" if order.get(sid, 0) % 2 else "#d6d0bf")

    zc = {"plan": INK3, "orders": INK}
    for i, v in enumerate(V):
        x, zy, my, secs = geo[i]
        R(x, zy["now"][0], cw, zy["now"][1], FILL)
        for z in ["plan", "orders"]:
            y0, h = zy[z]
            if v["placeholder"][z]:
                R(x + 1, y0 + 1.5, cw - 2, h - 3, PAPER, f'stroke="{zc[z]}" stroke-width="1.4" stroke-dasharray="3 2"')
            else:
                R(x, y0 + 0.5, cw, h - 1, zc[z])
        prev = {s["id"] for s in V[i - 1]["sections"]} if i else set()
        for s in v["sections"]:
            y, h = secs[s["id"]]
            R(x, y, cw, h, RED if (i and s["id"] not in prev) else tone(s["id"]), f'stroke="{PAPER}" stroke-width="0.6"')

    # zone names, led to the last column
    xl, zy, my, _ = geo[-1]; xr = xl + cw
    def label(text, ty, ymid, size=15):
        T(X1 + 22, ty, text, size, INK, weight=600)
        g.append(f'<polyline points="{X1 + 18:.1f},{ty - 5:.1f} {X1 + 8:.1f},{ty - 5:.1f} {xr + 2:.1f},{ymid:.1f}" fill="none" stroke="{INK3}" stroke-width="0.9"/>')
    mid = lambda z: zy[z][0] + zy[z][1] / 2
    label("Now", TOP + 14, mid("now")); T(X1 + 22, TOP + 31, "grew in steps,", 12.5, INK3); T(X1 + 22, TOP + 46, "not with the trail", 12.5, INK3)
    label("Plan", TOP + 78, mid("plan"))
    label("Standing Orders", TOP + 100, mid("orders")); T(X1 + 22, TOP + 117, "both not to scale", 12.5, INK3)
    label("The making", TOP + 160, my + 24)
    R(X1 + 22, TOP + 214, 18, 9, PAPER, f'stroke="{INK3}" stroke-width="1.2" stroke-dasharray="3 2"'); T(X1 + 46, TOP + 223, "not yet set", 13, INK2)
    R(X1 + 22, TOP + 238, 12, 12, RED); T(X1 + 46, TOP + 249, "new section", 13, INK2)

    # the two zone changes; the Plan's is logged as a section at the top of the trail in the same version
    ip = f["plan_change_version"] - 1
    io = next(j for j in range(1, n) if V[j]["hash"]["orders"] != V[j - 1]["hash"]["orders"])
    x, zy_, my_, secs = geo[ip]; cx = x + cw / 2
    T(cx, 158, "Plan changed, and logged", 13, INK, "middle", 600)
    g.append(f'<line x1="{cx:.1f}" y1="{163}" x2="{cx:.1f}" y2="{zy_["plan"][0]:.1f}" stroke="{INK}" stroke-width="1.2"/>')
    sy, sh = secs[V[ip]["sections"][0]["id"]]
    g.append(f'<polyline points="{x - 3:.1f},{zy_["plan"][0] + 6:.1f} {x - 9:.1f},{zy_["plan"][0] + 6:.1f} {x - 9:.1f},{sy + sh / 2:.1f} {x - 2:.1f},{sy + sh / 2:.1f}" fill="none" stroke="{INK}" stroke-width="1.2"/>')
    x, zy_, _, _ = geo[io]; cx = x + cw / 2
    T(cx + 12, 158, "Standing Orders changed", 13, INK, "start", 600)
    g.append(f'<line x1="{cx:.1f}" y1="{150}" x2="{cx:.1f}" y2="{zy_["orders"][0] + 2:.1f}" stroke="{INK}" stroke-width="1.2"/>')
    g.append(f'<line x1="{cx:.1f}" y1="{150}" x2="{cx + 9:.1f}" y2="{150}" stroke="{INK}" stroke-width="1.2"/>')

    # versions, not days: a date only where the day changes, and how many versions fell on it
    last = None; per = f["versions_per_day"]
    for i, v in enumerate(V):
        if v["date"] != last:
            T(geo[i][0], BOT + 22, v["date"][5:], 12, INK3)
            if per[v["date"]] > 1:
                T(geo[i][0], BOT + 38, f"×{per[v['date']]}", 12, INK3)
            last = v["date"]
    T(X0, H - 12, "Columns: versions, not days.", 13, INK2)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
            f'font-family="{MONO}"><rect width="{W}" height="{H}" fill="{PAPER}"/>{"".join(g)}</svg>'), (W, H)


if __name__ == "__main__":
    if sys.argv[1:] == ["gather"]:
        gather(); sys.exit()
    d = json.loads((HERE / "versions-v2.json").read_text())
    nb = json.loads((HERE / "neighbours-v2.json").read_text())
    f = facts(d, nb)
    (HERE / "facts-v2.json").write_text(json.dumps(f, indent=1))
    svg, (W, H) = draw(d, f)
    (HERE / "four-zones-v2.svg").write_text(svg)
    v1.raster(HERE / "four-zones-v2.svg", HERE / "four-zones-v2.png", W, H)
