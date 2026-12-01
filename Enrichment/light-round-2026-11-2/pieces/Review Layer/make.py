"""Review Layer — one light piece: notes against controls, on two real review surfaces.

    python3 make.py            # checks the sources against git, counts, renders, draws

Counts follow counting-rule.md (hash in counting-rule.sha256, checked here). Every number in the
picture and in lines.md comes from counts.json, which this script writes.

Sources, all copied into this folder and checked against git on every run:
  murmuration-7e2aa52b.html   Artifacts/Murmuration Synth/Murmuration.html at 7e2aa52b (2026-06-05),
                              the last version before the file was deleted (b3986b1e)
  murmuration-4b60e17c.html   the same file at 4b60e17c (2026-05-31), the prototype with no review layer
  src/*-7e2aa52b.*            the design-system files that page loaded, as they were at 7e2aa52b
  src/*-ad2cea1d.*            Frustration's parameter table, plugin.json, ui.py and the kept review
                              render, at ad2cea1d (2026-10-21), the commit that made the render
No randomness: nothing is seeded. The Murmuration render is a screenshot of a live p5 sketch, so its
flock differs run to run; nothing is counted from the screenshot.
"""
import base64, hashlib, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
NAME = "Review Layer — notes against controls"
PAPER, INK, INK2, INK3, RULE, RED, FILL = "#f0eee5", "#1a1916", "#3a3a35", "#6a6862", "#b8b09a", "#c8261a", "#dcd9ca"

SOURCES = {
    "murmuration-7e2aa52b.html": ("7e2aa52b", "Artifacts/Murmuration Synth/Murmuration.html"),
    "murmuration-4b60e17c.html": ("4b60e17c", "Artifacts/Murmuration Synth/Murmuration.html"),
    "src/colors_and_type-7e2aa52b.css": ("7e2aa52b", "_ops/loudon-live/design-system/colors_and_type.css"),
    "src/palace-tokens-7e2aa52b.js": ("7e2aa52b", "_ops/loudon-live/design-system/palace-tokens.js"),
    "src/Frustration-Algorithm-ad2cea1d.h": ("ad2cea1d", "Projects/VST Template/plugins/Frustration/src/Algorithm.h"),
    "src/Frustration-plugin-ad2cea1d.json": ("ad2cea1d", "Projects/VST Template/plugins/Frustration/plugin.json"),
    "src/ui-ad2cea1d.py": ("ad2cea1d", "Projects/VST Template/machinery/tools/ui.py"),
    "src/frustration-review-ad2cea1d.png": ("ad2cea1d", "Projects/VST Template/proofs/2026-10-21-ui-directions/frustration-review.png"),
}


def check_sources():
    for local, (commit, path) in SOURCES.items():
        want = subprocess.run(["git", "-C", ROOT, "show", f"{commit}:{path}"], capture_output=True, check=True).stdout
        have = open(os.path.join(HERE, local), "rb").read()
        assert have == want, f"{local} differs from {commit}:{path}"
    rule = open(os.path.join(HERE, "counting-rule.md"), "rb").read()
    want = open(os.path.join(HERE, "counting-rule.sha256")).read().split()[0]
    assert hashlib.sha256(rule).hexdigest() == want, "counting-rule.md changed after it was hashed"
    # the review layer is absent from the first commit and present in the second
    first = open(os.path.join(HERE, "murmuration-4b60e17c.html")).read()
    assert "MOMENTS" not in first and "REVIEW_MODE" not in first


def count_murmuration():
    html = open(os.path.join(HERE, "murmuration-7e2aa52b.html")).read()
    # moments: the MOMENTS array, one { id:... } per line
    block = re.search(r"const MOMENTS = \[(.*?)\n\];", html, re.S).group(1)
    moments = re.findall(r"\{\s*id:'([^']+)',\s*label:'([^']+)',\s*tag:'([^']+)'\s*(?:,\s*sel:'([^']+)')?", block)
    # note boxes: one textarea per moment, made in the moments loop (route two: count the loop's createElement)
    # (the file's other textarea is the copy fallback's, made and removed inside one click)
    assert re.search(r"MOMENTS\.forEach\(m=>\{.{0,300}?createElement\('textarea'\)", html, re.S)
    assert re.search(r"const t=document\.createElement\('textarea'\); t\.value=md;.*?t\.remove\(\)", html, re.S)
    # artifact controls, from the static body only (the review panel is built by script)
    body = html.split("<body>", 1)[1].split("<script", 1)[0]
    sliders = re.findall(r'<input id="(c\w+)" type="range"', body)
    labels = {cid: lab for lab, cid in re.findall(r'<label>([^<]+?) <span id="v\w+">[^<]*</span></label><input id="(c\w+)"', body)}
    assert len(labels) == len(sliders)
    buttons = re.findall(r'<button[^>]*id="(\w+)"', body)
    other_inputs = re.findall(r"<(?:select|textarea)\b", body) + [i for i in re.findall(r'<input[^>]*>', body) if 'type="range"' not in i]
    gestures = [g for g, pat in (("drag: attractor", r"p\.mouseDragged="), ("click: predator", r"p\.mousePressed="))
                if re.search(pat, html)]
    panel_buttons = re.findall(r'<button[^>]*id="(rv-\w+)"', html)
    slider_ids = set(sliders)
    on_slider = [m for m in moments if m[3].lstrip("#") in slider_ids]
    return {
        "source": "murmuration-7e2aa52b.html (git 7e2aa52b, 2026-06-05)",
        "note_boxes": len(moments),
        "moments": [{"id": m[0], "label": m[1], "tag": m[2], "sel": m[3] or None} for m in moments],
        "moments_on_a_single_slider": [{"id": m[0], "slider": m[3], "slider_label": labels.get(m[3].lstrip("#"))} for m in on_slider],
        "sliders": [{"id": s, "label": labels.get(s)} for s in sliders],
        "buttons": buttons,
        "other_inputs": len(other_inputs),
        "controls": len(sliders) + len(buttons) + len(other_inputs),
        "gestures": gestures,
        "panel_buttons_not_counted": panel_buttons + ["rv-tab"],
    }


def count_frustration():
    h = open(os.path.join(HERE, "src/Frustration-Algorithm-ad2cea1d.h")).read()
    table = h.split("kParams[kNumParams] = {", 1)[1].split("};", 1)[0]
    rows = re.findall(r'\{\s*"(\w+)",\s*"([^"]+)",\s*"[^"]*",\s*[^,]+,\s*[^,]+,\s*[^,]+,\s*Taper::(\w+),\s*[^,]+,\s*"([^"]*)",\s*\w+,\s*"([^"]+)"(?:,\s*(true))?\s*\}', table)
    enum = re.search(r"enum Param \{([^}]*)\}", h).group(1).split(",")
    assert len(rows) == len([e for e in enum if e.strip() and e.strip() != "kNumParams"]), "parameter rows vs enum"
    ui = open(os.path.join(HERE, "src/ui-ad2cea1d.py")).read()
    assert '"whole"' in ui and '"header"' in ui and 'moments.push({ id: "heroes"' in ui and "section.panel[data-moment]" in ui
    heroes = [r for r in rows if r[5]]
    panels = []
    for r in rows:
        if not r[5] and r[4] not in panels: panels.append(r[4])
    moments = ["The bench direction, as a whole", "Header"] + (["The heroes: " + " and ".join(r[1] for r in heroes)] if heroes else []) + ["Panel: " + p for p in panels]
    return {
        "source": "src/Frustration-Algorithm-ad2cea1d.h and src/ui-ad2cea1d.py (git ad2cea1d, 2026-10-21); the kept render src/frustration-review-ad2cea1d.png reads '0 of 6 moments noted' (checked by eye)",
        "controls": len(rows),
        "parameters": [{"id": r[0], "name": r[1], "kind": r[2], "choices": r[3] or None, "group": r[4], "hero": bool(r[5])} for r in rows],
        "gestures": [],
        "note_boxes": len(moments),
        "moments": moments,
        "panels": panels,
        "panel_buttons_not_counted": ["Copy for Claude", "Download .json", "Download .md", "Hide", "Clear all", "◇ Review tab"],
    }


MURM_SIZE = (1640, 1060)   # wide enough that the fixed review panel clears the page's sliders


def render_murmuration(out_png, W=MURM_SIZE[0], H=MURM_SIZE[1]):
    html = open(os.path.join(HERE, "murmuration-7e2aa52b.html")).read()
    html = html.replace("../../_ops/loudon-live/design-system/colors_and_type.css", "src/colors_and_type-7e2aa52b.css")
    html = html.replace("../../_ops/loudon-live/design-system/palace-tokens.js", "src/palace-tokens-7e2aa52b.js")
    tmp = os.path.join(HERE, "_render-murmuration.html")
    open(tmp, "w").write(html)
    try:
        shoot(["--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
               f"--window-size={W},{H}", "--virtual-time-budget=5000", "file://" + tmp], out_png)
    finally:
        os.unlink(tmp)


def shoot(args, out_png):
    """Headless Chrome; on this Mac it can exit non-zero at teardown after writing the file
    ("Teardown watchdog expired"), so success is a fresh file that Chrome says it wrote."""
    if os.path.exists(out_png): os.unlink(out_png)
    r = subprocess.run([CHROME] + args + [f"--screenshot={out_png}"], capture_output=True, timeout=90)
    said = (r.stdout + r.stderr).decode(errors="replace")
    assert os.path.exists(out_png) and "bytes written to file" in said, said[-800:]


def b64(path):
    return "data:image/png;base64," + base64.b64encode(open(path, "rb").read()).decode()


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def draw(m, f, murm_png, frus_png):
    W, H = 1000, 612
    colw, gap = 470, 20
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
           f'<rect width="{W}" height="{H}" fill="{PAPER}"/>',
           '<style>text{font-family:Manrope,"Helvetica Neue",Arial,sans-serif}.m{font-family:"JetBrains Mono",Menlo,monospace}</style>']

    def t(x, y, s, size=15, fill=INK, w=400, cls=""):
        c = f' class="{cls}"' if cls else ""
        out.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}"{c}>{esc(s)}</text>')

    words = {9: "Nine", 12: "twelve", 6: "six"}
    t(20, 38, f"{words[m['controls']]} controls each: {words[m['note_boxes']]} note boxes, then {words[f['note_boxes']]}", 24, INK, 700)
    cell, step, lab = 20, 27, 92          # one mark per control or note box, the same grid on both sides
    sizes = {murm_png: MURM_SIZE, frus_png: (2200, 1200)}
    top = 104
    for i, (name, sub, d, png) in enumerate((
            ("Murmuration prototype", "git 7e2aa52b · 2026-06-05", m, murm_png),
            ("Frustration plugin mock", "VST Template proof · 2026-10-21", f, frus_png))):
        x = 20 + i * (colw + gap)
        t(x, 72, name, 17, INK, 700)
        t(x, 91, sub, 11.5, INK3, cls="m")
        pw, ph = sizes[png]; ih = round(colw * ph / pw)
        out.append(f'<rect x="{x - 1}" y="{top - 1}" width="{colw + 2}" height="{ih + 2}" fill="none" stroke="{RULE}"/>')
        out.append(f'<image x="{x}" y="{top}" width="{colw}" height="{ih}" xlink:href="{b64(png)}"/>')
        y = 452
        for row, (label, n, shape, colour) in enumerate((("controls", d["controls"], "sq", INK2), ("note boxes", d["note_boxes"], "dia", RED))):
            yy = y + row * 44
            t(x, yy + 15, label, 13.5, INK2, 600)
            for k in range(n):
                cx = x + lab + k * step
                if shape == "sq":
                    out.append(f'<rect x="{cx}" y="{yy}" width="{cell}" height="{cell}" fill="{colour}"/>')
                else:
                    c, cy, r = cx + cell / 2, yy + cell / 2, cell / 2 + 1
                    out.append(f'<path d="M{c},{cy - r} L{c + r},{cy} L{c},{cy + r} L{c - r},{cy} Z" fill="none" stroke="{colour}" stroke-width="2"/>')
            t(x + lab + n * step + 2, yy + 16, str(n), 17, colour, 700)
    yb = 566
    out.append(f'<line x1="20" y1="{yb - 22}" x2="{W - 20}" y2="{yb - 22}" stroke="{RULE}"/>')
    t(20, yb, "The page: \u201ctwelve moments including one per slider\u201d", 13, INK2)
    on = len(m["moments_on_a_single_slider"]); ns = len(m["sliders"])
    t(20, yb + 21, f"Counted in the source: {m['note_boxes']} moments; {on} of its {ns} sliders have a moment of their own", 13, INK2)
    out.append("</svg>")
    return "\n".join(out), W, H


def raster(svg_path, png_path, W, H, scale=2):
    html = os.path.join(HERE, "_raster.html")
    open(html, "w").write(f'<html><body style="margin:0;background:{PAPER}"><img src="{os.path.basename(svg_path)}" '
                          f'style="width:{W}px;height:{H}px;display:block"></body></html>')
    try:
        shoot(["--headless=new", "--disable-gpu", "--hide-scrollbars", f"--force-device-scale-factor={scale}",
               f"--window-size={W},{H}", "file://" + html], png_path)
    finally:
        os.unlink(html)


if __name__ == "__main__":
    check_sources()
    m, f = count_murmuration(), count_frustration()
    assert m["controls"] == 9 and m["note_boxes"] == 12 and f["controls"] == 9 and f["note_boxes"] == 6, (m["controls"], m["note_boxes"], f["controls"], f["note_boxes"])
    json.dump({"rule": "counting-rule.md", "rule_sha256": open(os.path.join(HERE, "counting-rule.sha256")).read().split()[0],
               "murmuration": m, "frustration": f}, open(os.path.join(HERE, "counts.json"), "w"), indent=1, ensure_ascii=False)
    murm_png = os.path.join(HERE, "murmuration-7e2aa52b-render.png")
    render_murmuration(murm_png)
    frus_png = os.path.join(HERE, "src/frustration-review-ad2cea1d.png")
    svg, W, H = draw(m, f, murm_png, frus_png)
    sp, pp = os.path.join(HERE, NAME + ".svg"), os.path.join(HERE, NAME + ".png")
    open(sp, "w").write(svg); raster(sp, pp, W, H)
    print(json.dumps({"murmuration": {k: m[k] for k in ("controls", "note_boxes", "gestures")},
                      "on_single_slider": m["moments_on_a_single_slider"],
                      "frustration": {k: f[k] for k in ("controls", "note_boxes", "moments")}}, ensure_ascii=False, indent=1))
    print(sp); print(pp)
