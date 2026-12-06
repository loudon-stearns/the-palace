#!/usr/bin/env python3
"""art -- a section's device art for the opener, from the manual's own screenshot.

Run it through the rig, which looks the section up in the series and passes the rest:

    python3 rtm.py opener art 29.9          (from Projects/LDN RTM/obs)

  1. Find the screenshot. The device's picture is taken to be the first image drawn in
     the section's pages, top of the first page that has one -- how the manual opens each
     device. The PDF shares image resources across pages, so get_images() lists hundreds;
     get_image_info(xrefs=True) lists only those drawn on a page.
  2. Redraw it as line art, twice: the Worn Broadcast trace (NUM-SLUG-trace.svg) and
     Night Signal's neon one (NUM-SLUG-neon-trace.svg). The screenshot is sorted into kinds
     of mark -- dark display surfaces, light value boxes, black ink, greyed ink, white ink
     on the displays, Live's amber "on", Live's cyan values -- each traced to vector paths
     by potrace and drawn its own way: surfaces as dim outlines, thick ink (knob rings) as
     outlines, thin ink (labels, rules) solid, amber as the BBS inverse block, cyan the
     brightest. Small cyan marks of one size inside a display (the Arpeggiator's pattern)
     are kept apart, one element each in left-to-right order, so the page can light them
     on the beat.

The screenshot itself is not kept; only the traces are written. Deterministic: the same
page gives the same files. Both steps are the opener proofs' own (workshop/opener-proofs-
2026-12-05/scripts/extract.py and restyle.py), joined; the raster "edge" look is left out.

    python3 art.py --pdf PDF --num 30.1 --title Arpeggiator --page 691 --pages 3 --out device/

numpy, scipy, PIL, PyMuPDF (fitz) and potrace (/opt/homebrew/bin/potrace). Prints a JSON
report: the page and image used, whether the section's title is on that page (a check
that the picture is the device's), the files, and the pattern steps found.
"""
import argparse
import json
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import fitz
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

S = 3                                   # trace at 3x: smoother curves from a ~728 px source
POTRACE = "/opt/homebrew/bin/potrace"

PALETTES = {
    # Worn Broadcast (looks/worn-broadcast.html header): phosphor, dim, fg phosphor white
    "worn": dict(ink="#33ff66", dim="#1f8a3c", value="#eaf8ee", on="#33ff66", deep="#0b2a14", hole="#040805"),
    # Night Signal (looks/night-signal.html header): cyan structure, magenta values, acid on
    "neon": dict(ink="#00e5ff", dim="#2a6f9a", value="#ff2bd6", on="#c6ff00", deep="#10102a", hole="#03030a"),
}


# ── 1. the screenshot ──────────────────────────────────────────────────────
def section_images(doc, first, pages):
    found = []
    for pn in range(first, min(first + max(1, pages), doc.page_count + 1)):
        page = doc[pn - 1]
        if not page.get_image_info():                 # instant; xrefs=True costs ~15 s a page here
            continue
        for i in sorted(page.get_image_info(xrefs=True), key=lambda i: i["bbox"][1]):
            if i["xref"]:
                found.append((pn, i))
        if found:                                     # the device opens the section: stop at its page
            break
    return found


def save_image(doc, xref, path):
    pix = fitz.Pixmap(doc, xref)
    if pix.alpha or (pix.colorspace and pix.colorspace.n > 3):
        pix = fitz.Pixmap(fitz.csRGB, pix)
    smask = doc.xref_get_key(xref, "SMask")
    if smask[0] == "xref":                      # carry the soft mask as alpha
        m = fitz.Pixmap(doc, int(smask[1].split()[0]))
        if (m.width, m.height) == (pix.width, pix.height):
            pix = fitz.Pixmap(pix, m)
    pix.save(path)
    return pix.width, pix.height


# ── 2. the trace ───────────────────────────────────────────────────────────
def load(path):
    im = Image.open(path).convert("RGBA")
    up = im.resize((im.width * S, im.height * S), Image.LANCZOS)
    a = np.asarray(up).astype(np.float32)
    return im.size, a[..., :3], a[..., 3] > 128


def classes(rgb, inside):
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    lum = .299 * r + .587 * g + .114 * b
    sat = rgb.max(-1) - rgb.min(-1)
    amber = inside & (r > 190) & (g > 110) & (g < 215) & (b < 90)
    cyan = inside & (b > 110) & (g > 100) & (r < 100) & ((b - r) > 70)
    colour = ndi.binary_dilation(amber | cyan, iterations=1)
    dark = inside & (lum < 75) & ~colour
    surf = ndi.binary_opening(dark, structure=np.ones((7 * S, 7 * S)))       # displays, not strokes
    surf = ndi.binary_fill_holes(ndi.binary_closing(surf, structure=np.ones((S, S))))
    surf_in = ndi.binary_erosion(surf, iterations=S)                         # inside, clear of its rim
    light = inside & ~ndi.binary_dilation(surf, iterations=S)
    amber_box = ndi.binary_fill_holes(amber)
    cyan_box = ndi.binary_fill_holes(cyan)
    ink = light & (lum < 112) & (sat < 60) & ~amber_box & ~cyan_box
    grey = light & (lum >= 112) & (lum < 142) & (sat < 40) & ~amber_box
    white = surf_in & (lum > 150) & (sat < 60) & ~colour
    grey_dark = surf_in & (lum >= 78) & (lum <= 150) & (sat < 40) & ~colour
    boxes = light & (lum > 182) & (sat < 45) & ~amber_box & ~cyan_box
    boxes = ndi.binary_opening(boxes, structure=np.ones((3 * S, 3 * S)))     # title bar, value fields
    return dict(surf=surf, boxes=boxes, ink=ink, grey=grey, white=white, grey_dark=grey_dark,
                amber=amber, cyan=cyan)


def split_thick(mask, t, span=20):
    """Knob rings go to 'thick': a stroke radius over t px (at 3x) AND at least `span`
    px across at 1x. Bold label letters reach a radius of 5.7 but stay under 15 px tall;
    ring arcs measure 6.7 to 8 and 26 to 70 px (Arpeggiator, 2026-12-05)."""
    lab, n = ndi.label(mask)
    if not n:
        return mask, mask
    dt = ndi.distance_transform_edt(mask)
    mx = ndi.maximum(dt, lab, index=np.arange(1, n + 1))
    big = np.array([max(sl[0].stop - sl[0].start, sl[1].stop - sl[1].start) >= span * S for sl in ndi.find_objects(lab)])
    thick_ids = np.flatnonzero((mx > t) & big) + 1
    thick = np.isin(lab, thick_ids)
    return thick, mask & ~thick


def trace(mask, turd=6):
    """potrace one mask; the path d strings in 3x pixel space, y down."""
    if not mask.any():
        return []
    with tempfile.TemporaryDirectory() as td:
        pbm = Path(td) / "m.pbm"
        Image.fromarray(~mask).convert("1").save(pbm)   # potrace traces black
        out = subprocess.run([POTRACE, "-b", "svg", "-t", str(turd), "-a", "1.0", "-O", "0.4",
                              "-u", "1", "--flat", "-o", "-", str(pbm)], check=True, capture_output=True).stdout.decode()
    m = re.search(r'transform="translate\(([-\d.]+),([-\d.]+)\) scale\(([-\d.]+),([-\d.]+)\)"', out)
    tx, ty, sx, sy = map(float, m.groups())
    return [(d, (tx, ty, sx, sy)) for d in re.findall(r'<path d="([^"]+)"', out)]


def group(paths, attrs):
    if not paths:
        return ""
    body = "".join(f'<path d="{d}" transform="translate({tx},{ty}) scale({sx},{sy})"/>' for d, (tx, ty, sx, sy) in paths)
    return f'<g {attrs}>{body}</g>'


def make_trace(png, out, palette="worn"):
    t0 = time.time()
    (w, h), rgb, inside = load(png)
    c = classes(rgb, inside)
    P = PALETTES[palette]
    ink_thick, ink_thin = split_thick(c["ink"], 6.2)
    # small cyan marks inside a display are a pattern (the Arpeggiator's steps): kept apart,
    # one element each in left-to-right order, so a page can light them on the beat
    lab, n = ndi.label(c["cyan"] & ndi.binary_erosion(c["surf"], iterations=2))
    steps = []
    for i, sl in enumerate(ndi.find_objects(lab), 1):
        hh, ww = (sl[0].stop - sl[0].start) / S, (sl[1].stop - sl[1].start) / S
        if 4 < hh < 30 and 3 < ww < 30:
            steps.append((sl[1].start, i, hh, ww))
    # a pattern is marks of one size (the Arpeggiator's blocks); a meter's or a wavetable's
    # cyan bits are not, and stay ordinary values (Compressor 23 and Wavetable 32 marks before this)
    if steps:
        mh, mw = np.median([s[2] for s in steps]), np.median([s[3] for s in steps])
        same = [s for s in steps if abs(s[2] - mh) <= .3 * mh and abs(s[3] - mw) <= .3 * mw]
        steps = same if len(same) >= 4 and len(same) >= .8 * len(steps) else []
    steps = [(x, i) for x, i, _, _ in sorted(steps)]
    step_svg = ""
    if len(steps) >= 3:
        for k, (_, i) in enumerate(steps):
            m = lab == i
            c["cyan"] &= ~m
            step_svg += group(trace(m, 2), f'class="step" data-i="{k}" fill="{P["value"]}"')
    ns = 'vector-effect="non-scaling-stroke" stroke-linejoin="round"'
    layers = [
        # the device body: the BBS double rule
        f'<rect x="1.5" y="1.5" width="{w - 3}" height="{h - 3}" fill="none" stroke="{P["dim"]}" stroke-width="1.2"/>'
        f'<rect x="5" y="5" width="{w - 10}" height="{h - 10}" fill="none" stroke="{P["dim"]}" stroke-width="1.2"/>',
        group(trace(c["boxes"], 30), f'class="boxes" fill="{P["deep"]}" stroke="{P["dim"]}" stroke-width="1" {ns}'),
        group(trace(c["surf"], 60), f'class="surf" fill="{P["hole"]}" stroke="{P["dim"]}" stroke-width="1.6" {ns}'),
        group(trace(c["grey_dark"]), f'class="grey-dark" fill="{P["dim"]}"'),
        group(trace(c["grey"]), f'class="grey" fill="{P["dim"]}"'),
        group(trace(ink_thick), f'class="ring" fill="none" stroke="{P["ink"]}" stroke-width="1.6" {ns}'),
        group(trace(ink_thin, 4), f'class="ink" fill="{P["ink"]}"'),
        group(trace(c["white"], 4), f'class="ink-on-dark" fill="{P["ink"]}"'),
        group(trace(c["amber"], 4), f'class="on" fill="{P["on"]}"'),
        group(trace(c["cyan"], 4), f'class="value" fill="{P["value"]}"'),
        step_svg,
    ]
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
           f'<g transform="scale({1 / S})">{"".join(layers[1:])}</g>{layers[0]}</svg>')
    out.write_text(svg)
    return {"file": str(out), "px": [w, h], "seconds": round(time.time() - t0, 2),
            "steps": len(steps) if len(steps) >= 3 else 0}


def slug(title):
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")


def main():
    ap = argparse.ArgumentParser(description="a section's device art for the LDN RTM opener")
    for k in ("--pdf", "--num", "--title", "--out"):
        ap.add_argument(k, required=True)
    ap.add_argument("--page", type=int, required=True, help="the section's first page, 1-based")
    ap.add_argument("--pages", type=int, default=1, help="how many pages to look through")
    a = ap.parse_args()
    t0 = time.time()
    doc = fitz.open(a.pdf)
    imgs = section_images(doc, a.page, a.pages)
    rep = {"num": a.num, "title": a.title, "page": a.page, "pages": a.pages,
           "drawn": [{"page": pn, "xref": i["xref"], "px": [i["width"], i["height"]]} for pn, i in imgs]}
    if not imgs:
        rep["status"] = "no image drawn on the section's pages — no art made; it keeps the layout without the device"
        print(json.dumps(rep, indent=1))
        return 1
    pn, pick = imgs[0]
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    stem = f"{a.num}-{slug(a.title)}"
    with tempfile.TemporaryDirectory() as td:
        png = Path(td) / f"{stem}.png"
        w, h = save_image(doc, pick["xref"], png)
        rep["picked"] = {"page": pn, "xref": pick["xref"], "px": [w, h]}
        rep["title_on_page"] = a.title.lower() in doc[pn - 1].get_text().lower()
        rep["worn"] = make_trace(png, out / f"{stem}-trace.svg", "worn")
        rep["neon"] = make_trace(png, out / f"{stem}-neon-trace.svg", "neon")
    rep["status"] = "ok" if rep["title_on_page"] else \
        "made — but the title is not on the picture's page; look before it goes on air"
    rep["seconds"] = round(time.time() - t0, 2)
    print(json.dumps(rep, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
