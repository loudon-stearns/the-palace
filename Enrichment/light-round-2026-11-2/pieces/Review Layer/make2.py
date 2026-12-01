"""Review Layer — the remake after challenge (challenge.md). Version one's files are kept as they were;
this writes the "v2" outputs beside them.

    python3 make2.py

What changed from make.py, and why:
  - counts-v2.json carries the alternative counts the challenger named, recomputed here from the same
    sources: Murmuration without Engage, and with its two canvas gestures; Frustration with every
    segment of a segmented choice counted as its own button. The claim (more note boxes than controls on
    Murmuration, fewer on Frustration) is asserted under every one.
  - Each of Murmuration's twelve moments is sorted by what it is about (control, canvas, sound, framing),
    from its own tag, so the caption can say where the twelve came from.
  - load-check-v2.json: before the screenshot, the same render copy is opened once with --dump-dom, and a
    script added to that copy only records whether p5 loaded, whether it made its canvas, and whether
    each of the four Google fonts the page's text is set in has a loaded face (two controls must fail). The run stops if any failed.
    The screenshot is a second Chrome run, so the check is of the same page and network a moment before,
    not of the screenshot's own run.
  - The face: a note under each control row ("8 sliders + Engage"; "2 hidden by the review panel"), and the
    footer's second line says "3 of 8 sliders carry a pin" (two of the three moments are broader than their
    slider: Pitch mapping covers height and Doppler, Grain character covers shimmer and density).
"""
import json, os, re, subprocess
import make
from make import HERE, CHROME, PAPER, INK, INK2, INK3, RULE, RED, esc, b64, raster, shoot

NAME = "Review Layer — notes against controls v2"
FONTS = ["Anton", "Cormorant Garamond", "Manrope", "JetBrains Mono", "Silkscreen"]


def render_copy():
    html = open(os.path.join(HERE, "murmuration-7e2aa52b.html")).read()
    html = html.replace("../../_ops/loudon-live/design-system/colors_and_type.css", "src/colors_and_type-7e2aa52b.css")
    html = html.replace("../../_ops/loudon-live/design-system/palace-tokens.js", "src/palace-tokens-7e2aa52b.js")
    css = open(os.path.join(HERE, "src/colors_and_type-7e2aa52b.css")).read()
    for f in FONTS: assert f.replace(" ", "+") in css, f   # the five the stylesheet imports
    return html


USED = ["Anton", "Cormorant Garamond", "Manrope", "JetBrains Mono"]   # the four the page's text is set in


def load_check(html=None):
    """document.fonts.check() is no test: it answered true for a font name that exists nowhere (tried
    2026-11-30). So this reads the FontFace entries themselves: a family counts as loaded only if one of
    its faces has status 'loaded'."""
    probe = ("<script>window.addEventListener('load',()=>document.fonts.ready.then(()=>{"
             "const st={};for(const f of document.fonts){const n=f.family.replace(/[\"']/g,'');"
             "st[n]=st[n]==='loaded'?'loaded':f.status;}"
             "const r={p5:typeof p5,canvas:document.querySelectorAll('#sketch canvas').length,fonts:st};"
             "document.body.setAttribute('data-load-check',JSON.stringify(r));}));</script></body>")
    tmp = os.path.join(HERE, "_load-check.html")
    open(tmp, "w").write((html or render_copy()).replace("</body>", probe))
    try:
        r = subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--virtual-time-budget=8000", "--dump-dom", "file://" + tmp],
                           capture_output=True, timeout=90)
    finally:
        os.unlink(tmp)
    m = re.search(r"data-load-check=\"([^\"]+)\"", r.stdout.decode(errors="replace"))
    assert m, "the load check never reported"
    res = json.loads(m.group(1).replace("&quot;", '"'))
    res["ok"] = res["p5"] == "function" and res["canvas"] >= 1 and all(res["fonts"].get(f) == "loaded" for f in USED)
    return res


def load_check_with_controls():
    """The check, and two copies it must fail on: one whose p5 address is broken, one whose
    stylesheet's font import is broken (both made here, used only for this test)."""
    good = load_check()
    no_p5 = load_check(render_copy().replace("cdn.jsdelivr.net/npm/p5@1.10.0", "cdn.jsdelivr.net/npm/p5@0.0.0-none"))
    css = open(os.path.join(HERE, "src/colors_and_type-7e2aa52b.css")).read().replace("fonts.googleapis.com", "fonts.invalid")
    bad = os.path.join(HERE, "src/_colors_and_type-broken.css"); open(bad, "w").write(css)
    try:
        no_fonts = load_check(render_copy().replace("src/colors_and_type-7e2aa52b.css", "src/_colors_and_type-broken.css"))
    finally:
        os.unlink(bad)
    assert good["ok"], good
    assert not no_p5["ok"] and not no_fonts["ok"], ("a control passed", no_p5, no_fonts)
    return {"render_copy": good, "control_p5_broken": no_p5, "control_fonts_broken": no_fonts}


def render(out_png):
    W, H = make.MURM_SIZE
    tmp = os.path.join(HERE, "_render-murmuration.html")
    open(tmp, "w").write(render_copy())
    try:
        shoot(["--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
               f"--window-size={W},{H}", "--virtual-time-budget=5000", "file://" + tmp], out_png)
    finally:
        os.unlink(tmp)


def alternatives(m, f):
    sl, btn, ges = len(m["sliders"]), len(m["buttons"]), len(m["gestures"])
    choice_segments = sum(len(p["choices"].split("|")) for p in f["parameters"] if p["kind"] == "Choice")
    n_choice = sum(1 for p in f["parameters"] if p["kind"] == "Choice")
    alt = {
        "murmuration": {"the rule (sliders + Engage)": sl + btn, "sliders only": sl,
                        "sliders + Engage + 2 canvas gestures": sl + btn + ges, "sliders + gestures, no Engage": sl + ges},
        "frustration": {"the rule (each parameter once)": f["controls"],
                        "each segment of a segmented choice as its own button": f["controls"] - n_choice + choice_segments},
    }
    for k, v in alt["murmuration"].items(): assert m["note_boxes"] > v, k
    for k, v in alt["frustration"].items(): assert f["note_boxes"] < v, k
    return alt


def sort_moments(m):
    kinds = {"control": "a control", "canvas": "the canvas", "sound": "the sound", "text": "framing", "design": "framing", "ui": "framing"}
    out = {}
    for mo in m["moments"]: out.setdefault(kinds[mo["tag"]], []).append(mo["label"])
    assert sum(map(len, out.values())) == m["note_boxes"]
    return out


def draw(m, f, murm_png, frus_png):
    W, H = 1000, 640
    colw, gap = 470, 20
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
           f'<rect width="{W}" height="{H}" fill="{PAPER}"/>',
           '<style>text{font-family:Manrope,"Helvetica Neue",Arial,sans-serif}.m{font-family:"JetBrains Mono",Menlo,monospace}</style>']

    def t(x, y, s, size=15, fill=INK, w=400, cls=""):
        c = f' class="{cls}"' if cls else ""
        out.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}"{c}>{esc(s)}</text>')

    words = {9: "Nine", 12: "twelve", 6: "six"}
    t(20, 38, f"{words[m['controls']]} controls each: {words[m['note_boxes']]} note boxes, then {words[f['note_boxes']]}", 24, INK, 700)
    cell, step, lab = 20, 27, 92
    sizes = {murm_png: make.MURM_SIZE, frus_png: (2200, 1200)}
    top = 104
    hidden = ["Pin partial 1", "Source"]
    assert all(any(p["name"] == h for p in f["parameters"]) for h in hidden)
    notes = (f"{len(m['sliders'])} sliders + Engage", f"{len(hidden)} hidden by the review panel")
    for i, (name, sub, d, png) in enumerate((
            ("Murmuration prototype", "2026-06-05 · 7e2aa52b", m, murm_png),
            ("Frustration plugin mock", "2026-10-21 · ad2cea1d", f, frus_png))):
        x = 20 + i * (colw + gap)
        t(x, 72, name, 17, INK, 700)
        t(x, 91, sub, 11.5, INK3, cls="m")
        pw, ph = sizes[png]; ih = round(colw * ph / pw)
        out.append(f'<rect x="{x - 1}" y="{top - 1}" width="{colw + 2}" height="{ih + 2}" fill="none" stroke="{RULE}"/>')
        out.append(f'<image x="{x}" y="{top}" width="{colw}" height="{ih}" xlink:href="{b64(png)}"/>')
        y = 452
        for row, (label, n, shape, colour) in enumerate((("controls", d["controls"], "sq", INK2), ("note boxes", d["note_boxes"], "dia", RED))):
            yy = y + row * 62
            t(x, yy + 15, label, 13.5, INK2, 600)
            for k in range(n):
                cx = x + lab + k * step
                if shape == "sq":
                    out.append(f'<rect x="{cx}" y="{yy}" width="{cell}" height="{cell}" fill="{colour}"/>')
                else:
                    c, cy, r = cx + cell / 2, yy + cell / 2, cell / 2 + 1
                    out.append(f'<path d="M{c},{cy - r} L{c + r},{cy} L{c},{cy + r} L{c - r},{cy} Z" fill="none" stroke="{colour}" stroke-width="2"/>')
            t(x + lab + n * step + 2, yy + 16, str(n), 17, colour, 700)
            if row == 0:
                t(x + lab, yy + cell + 17, notes[i], 12.5, INK3)
    yb = 594
    out.append(f'<line x1="20" y1="{yb - 22}" x2="{W - 20}" y2="{yb - 22}" stroke="{RULE}"/>')
    t(20, yb, "The page: “twelve moments including one per slider”", 14, INK2)
    on = len(m["moments_on_a_single_slider"]); ns = len(m["sliders"])
    t(20, yb + 22, f"Counted: {m['note_boxes']} moments; {on} of {ns} sliders carry a pin", 14, INK2)
    out.append("</svg>")
    return "\n".join(out), W, H


if __name__ == "__main__":
    make.check_sources()
    m, f = make.count_murmuration(), make.count_frustration()
    alt, sorted_m = alternatives(m, f), sort_moments(m)
    lc = load_check_with_controls()
    json.dump(lc, open(os.path.join(HERE, "load-check-v2.json"), "w"), indent=1)
    json.dump({"rule": "counting-rule.md", "rule_sha256": open(os.path.join(HERE, "counting-rule.sha256")).read().split()[0],
               "murmuration": m, "frustration": f, "alternative_counts": alt, "murmuration_moments_by_subject": sorted_m},
              open(os.path.join(HERE, "counts-v2.json"), "w"), indent=1, ensure_ascii=False)
    murm_png = os.path.join(HERE, "murmuration-7e2aa52b-render-v2.png")
    render(murm_png)
    svg, W, H = draw(m, f, murm_png, os.path.join(HERE, "src/frustration-review-ad2cea1d.png"))
    sp, pp = os.path.join(HERE, NAME + ".svg"), os.path.join(HERE, NAME + ".png")
    open(sp, "w").write(svg); raster(sp, pp, W, H)
    print(json.dumps({"alternatives": alt, "by_subject": {k: len(v) for k, v in sorted_m.items()}, "load": lc}, ensure_ascii=False, indent=1))
    print(sp); print(pp)
