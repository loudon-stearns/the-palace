"""Redraw a Live device screenshot as phosphor line art, two ways.

  edge   - technique A: Sobel edges on the 3x-upscaled screenshot, coloured and
           bloomed in raster. Output: <name>-edge.png (RGBA, transparent ground).
  trace  - technique B: the screenshot is sorted into kinds of mark (dark display
           surfaces, light value boxes, black ink, greyed ink, white ink on the
           displays, Live's amber "on" state, Live's cyan values), each kind is traced
           to vector paths by potrace, and each is drawn its own way: surfaces as dim
           outlines, thick ink (knob rings) as outlines, thin ink (labels, rules) as
           solid strokes, amber as the BBS inverse block, cyan as the brightest marks.
           Output: <name>-trace.svg, viewBox in the screenshot's own pixels.

Usage: python3 -I restyle.py <device.png> <outdir> [--palette worn|neon]
numpy + scipy + PIL + potrace (/opt/homebrew/bin/potrace). Deterministic.
"""
import json, re, subprocess, sys, tempfile, time
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

S = 3                                   # trace at 3x: smoother curves from a 728 px source
POTRACE = "/opt/homebrew/bin/potrace"

PALETTES = {
    # Worn Broadcast (looks/worn-broadcast.html header): phosphor, dim, fg phosphor white
    "worn": dict(ink="#33ff66", dim="#1f8a3c", value="#eaf8ee", on="#33ff66", deep="#0b2a14", hole="#040805"),
    # Night Signal (looks/night-signal.html header): cyan structure, magenta values, acid on
    "neon": dict(ink="#00e5ff", dim="#2a6f9a", value="#ff2bd6", on="#c6ff00", deep="#10102a", hole="#03030a"),
}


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
    """potrace one mask; return the path d strings in 3x pixel space, y down."""
    if not mask.any():
        return []
    with tempfile.TemporaryDirectory() as td:
        pbm = Path(td) / "m.pbm"
        Image.fromarray(~mask).convert("1").save(pbm)   # potrace traces black
        out = subprocess.run([POTRACE, "-b", "svg", "-t", str(turd), "-a", "1.0", "-O", "0.4",
                              "-u", "1", "--flat", "-o", "-", str(pbm)], check=True, capture_output=True).stdout.decode()
    m = re.search(r'transform="translate\(([-\d.]+),([-\d.]+)\) scale\(([-\d.]+),([-\d.]+)\)"', out)
    tx, ty, sx, sy = map(float, m.groups())
    ds = re.findall(r'<path d="([^"]+)"', out)
    return [(d, (tx, ty, sx, sy)) for d in ds]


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
    counts = {k: int(v.sum() // (S * S)) for k, v in c.items()}
    return {"file": str(out), "px": [w, h], "seconds": round(time.time() - t0, 2), "steps": len(steps) if len(steps) >= 3 else 0,
            "class_px_at_1x": counts}


def make_edge(png, out, palette="worn"):
    t0 = time.time()
    (w, h), rgb, inside = load(png)
    P = PALETTES[palette]
    hexrgb = lambda s: np.array([int(s[i:i + 2], 16) for i in (1, 3, 5)], np.float32) / 255
    mag = np.zeros(rgb.shape[:2], np.float32)
    for ch in range(3):
        sm = ndi.gaussian_filter(rgb[..., ch], 1.0)
        mag = np.maximum(mag, np.hypot(ndi.sobel(sm, 0), ndi.sobel(sm, 1)))
    mag[~ndi.binary_erosion(inside, iterations=2)] = 0
    edge = np.clip((mag - 60) / 220, 0, 1)
    c = classes(rgb, inside)
    val = ndi.binary_dilation(c["cyan"] | c["amber"], iterations=2)
    col = np.where(val[..., None], hexrgb(P["value"]), hexrgb(P["ink"]))
    glow = ndi.gaussian_filter(edge, 4) * .9 + ndi.gaussian_filter(edge, 14) * .6
    a = np.clip(edge + glow, 0, 1)
    rgbo = np.clip(col * np.clip(edge + glow * .8, 0, 1)[..., None] / np.maximum(a, 1e-3)[..., None], 0, 1)
    img = np.dstack([rgbo * 255, a * 255]).astype(np.uint8)
    # the device body's double rule, as in the trace
    Image.fromarray(img, "RGBA").save(out)
    return {"file": str(out), "px": [w * S, h * S], "seconds": round(time.time() - t0, 2)}


if __name__ == "__main__":
    png, outdir = Path(sys.argv[1]), Path(sys.argv[2])
    pal = sys.argv[sys.argv.index("--palette") + 1] if "--palette" in sys.argv else "worn"
    which = sys.argv[sys.argv.index("--only") + 1] if "--only" in sys.argv else "both"
    outdir.mkdir(parents=True, exist_ok=True)
    stem = png.stem + ("" if pal == "worn" else f"-{pal}")
    rep = {}
    if which in ("both", "trace"):
        rep["trace"] = make_trace(png, outdir / f"{stem}-trace.svg", pal)
    if which in ("both", "edge"):
        rep["edge"] = make_edge(png, outdir / f"{stem}-edge.png", pal)
    print(json.dumps(rep))
