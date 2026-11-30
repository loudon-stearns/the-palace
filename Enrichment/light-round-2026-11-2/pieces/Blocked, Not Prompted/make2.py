#!/usr/bin/env python3
"""The remake: "Blocked, Not Prompted — what the block held", as SVG and PNG.

Run from this folder:  python3 make2.py      (Pillow; PNG by headless Chrome)

What changed from make.py (kept, with its outputs) after the challenge (challenge.md):
  - the contrast is the one thing the block authored and the fill kept: the camera below the
    figure. The block also authored a figure facing the camera; the fill turned it away.
  - the block is drawn as the ControlNet saw it: Blender's clay pass centre-cropped from 832x1216
    to 3:4 (ComfyUI's common_upscale "center", rows 53 to 1162), not squeezed.
  - a side view of the authored camera, drawn from the scene Blender re-emitted today
    (blender/authored_camera.json, read from blender/blocking/dramatic-lunge.blend).
Reads only files in this folder. No randomness.
"""
import json, math, pathlib, subprocess, sys
from PIL import Image
from make import embed, image, text, sha, same_pixels, PAPER, INK, INK2, INK3, RULE, RED, FILL, FONT

HERE = pathlib.Path(__file__).resolve().parent
PO7 = HERE / "renders/prompt_only_seed7.png"
FILL_IMG = HERE / "renders/check/blocked_seed7_fill_today.png"
CLAY = HERE / "blender/passes/rgb.png"
CAM = json.loads((HERE / "blender/authored_camera.json").read_text())
OTHERS = [1, 2, 3, 4, 5, 6, 8, 9, 42]
W = 1000
STEM = "blocked-not-prompted-v2"


def crop_as_controlnet(src, dst, w=768, h=1024):
    im = Image.open(src).convert("RGB"); ow, oh = im.size
    oa, na = ow / oh, w / h
    x = y = 0
    if oa > na: x = round((ow - ow * (na / oa)) / 2)
    elif oa < na: y = round((oh - oh * (oa / na)) / 2)
    im.crop((x, y, ow - x, oh - y)).save(dst)
    return {"x": x, "y": y, "kept": [ow - 2 * x, oh - 2 * y]}


def side_view(x0, y0, w, h):
    """The authored camera and figure, seen side-on to the camera's line of sight."""
    f = CAM["cam_forward"]; hl = math.hypot(f[0], f[1]); ux, uy = f[0] / hl, f[1] / hl
    U = lambda p: p[0] * ux + p[1] * uy            # distance along the camera's horizontal line of sight
    c = CAM["cam_location"]; cu, cz = U(c), c[2]
    pts = [p for ht in CAM["bones"].values() for p in ht]
    umin, umax = cu - 0.15, max(U(p) for p in pts) + 0.25
    zmin, zmax = -0.12, 1.85
    s = min(w / (umax - umin), h / (zmax - zmin))
    X = lambda u: x0 + (u - umin) * s
    Y = lambda z: y0 + h - (z - zmin) * s
    out = [f'<clipPath id="sv"><rect x="{x0}" y="{y0}" width="{w}" height="{h}"/></clipPath>',
           f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="{FILL}" stroke="{INK3}" stroke-width="1"/><g clip-path="url(#sv)">',
           f'<path d="M{x0},{Y(0):.1f} L{x0 + w},{Y(0):.1f}" stroke="{INK3}" stroke-width="1.2"/>']
    # the camera's view: centre line and the frame's top and bottom edges (vertical FOV, sensor on height)
    vfov = 2 * math.atan(CAM["sensor_width_mm"] / 2 / CAM["lens_mm"])
    pitch = math.radians(CAM["cam_pitch_deg"])
    L = (umax - cu) * 1.05
    for a, dash in ((pitch, "4 3"), (pitch + vfov / 2, "1.5 3"), (pitch - vfov / 2, "1.5 3")):
        out.append(f'<path d="M{X(cu):.1f},{Y(cz):.1f} L{X(cu + L * math.cos(a)):.1f},{Y(cz + L * math.sin(a)):.1f}" '
                   f'stroke="{INK3}" stroke-width="1" stroke-dasharray="{dash}"/>')
    # the figure, from the rig's bones
    for name, (a, b) in CAM["bones"].items():
        out.append(f'<path d="M{X(U(a)):.1f},{Y(a[2]):.1f} L{X(U(b)):.1f},{Y(b[2]):.1f}" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>')
    head = CAM["bones"]["neck"][1]
    out.append(f'<circle cx="{X(U(head)):.1f}" cy="{Y(head[2]):.1f}" r="{0.11 * s:.1f}" fill="{INK}"/>')
    # which way the figure faces: -Y in the scene (pose_and_emit.py line 36), drawn as its share along the line of sight
    fu = 0 * ux + -1 * uy
    hx, hy = X(U(head)), Y(head[2]) - 0.26 * s
    tx = hx + fu * 0.55 * s
    out.append(f'<path d="M{hx:.1f},{hy:.1f} L{tx:.1f},{hy:.1f}" stroke="{INK}" stroke-width="2"/>'
               f'<path d="M{tx + 7:.1f},{hy - 5:.1f} L{tx:.1f},{hy:.1f} L{tx + 7:.1f},{hy + 5:.1f}" fill="none" stroke="{INK}" stroke-width="2"/>')
    # the camera
    out.append(f'<circle cx="{X(cu):.1f}" cy="{Y(cz):.1f}" r="6" fill="{RED}"/></g>')
    geo = {"camera_height_m": round(cz, 3), "pitch_up_deg": CAM["cam_pitch_deg"], "vfov_deg": round(math.degrees(vfov), 1),
           "facing_share_toward_camera": round(-fu, 3), "head_height_m": round(head[2], 3)}
    return out, geo


def main():
    crop = crop_as_controlnet(CLAY, HERE / "blender/rgb_as_controlnet_saw_it.png")
    body = []
    body.append(text(20, 38, 'every frame\'s prompt: "… dramatic low angle …"', 18, INK2))

    py, pw, ph = 68, 300, 400
    body.append(image(PO7, 20, py, pw, ph))
    body.append(image(FILL_IMG, 340, py, pw, ph))
    body.append(text(20, py + ph + 26, "seed 7 · words only", 17, INK, weight="700"))
    body.append(text(20, py + ph + 52, "a mild low angle", 20, INK2))
    body.append(text(340, py + ph + 26, "seed 7 · words + block", 17, INK, weight="700"))
    body.append(text(340, py + ph + 52, "seen from beneath", 20, RED, weight="700"))

    bx, bw, bh = 668, 150, 200
    body.append(image(HERE / "blender/rgb_as_controlnet_saw_it.png", bx, py, bw, bh))
    body.append(text(bx, py + bh + 22, "the block", 15, INK2))
    sv, geo = side_view(bx + bw + 12, py, bw, bh)
    body += sv
    body.append(text(bx + bw + 12, py + bh + 22, "its camera:", 15, INK2))
    body.append(text(bx + bw + 12, py + bh + 41, "shin height,", 15, INK2))
    body.append(text(bx + bw + 12, py + bh + 60, "looking up 20°", 15, INK2))
    body.append(text(bx, py + bh + 96, "the block faces the camera;", 15, INK))
    body.append(text(bx, py + bh + 116, "the fill turned it away", 15, INK))

    ty, tw, th, gap = py + ph + 98, 98, 131, 11
    body.append(text(20, ty - 12, "nine more seeds, words only: none from beneath", 15, INK2))
    for i, s in enumerate(OTHERS):
        body.append(image(HERE / f"renders/prompt_only_seed{s}.png", 20 + i * (tw + gap), ty, tw, th))
    H = ty + th + 20

    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
           f'<rect width="{W}" height="{H}" fill="{PAPER}"/>' + "".join(body) + "</svg>")
    (HERE / f"{STEM}.svg").write_text(svg)
    html = HERE / "_raster2.html"
    html.write_text(f'<!doctype html><meta charset="utf-8"><style>html,body{{margin:0;background:{PAPER}}}</style>{svg}')
    chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=2",
                    f"--window-size={W},{H}", f"--screenshot={HERE / (STEM + '.png')}", html.as_uri()],
                   check=True, capture_output=True)
    html.unlink()

    judg = json.loads((HERE / "judgments.json").read_text())["frames"]
    ten = [1, 2, 3, 4, 5, 6, 7, 8, 9, 42]
    po = [judg[f"today, prompt-only seed {s}"] for s in ten]
    check = {
        "prompt_only_frames": "seeds 1-9 and 42 rendered 2026-11-29: eight new seeds, plus 7 and 42 re-rendering the June seeds (42 reproduced June's frame, 7 did not)",
        "prompt_only_seen_from_below": sum(v["seen_from_beneath"] for v in po),
        "prompt_only_frontal": sum(v["frontal"] for v in po),
        "prompt_only_camera_low_by_maker": sum(v["camera"] == "low" for v in po),
        "blocked_fill_seen_from_below": judg["June, blocked seed 7 (fill)"]["seen_from_beneath"],
        "authored": geo,
        "controlnet_crop": crop,
        "blender_passes_equal_kept": {f: same_pixels(HERE / f"blender/passes/{f}", HERE / f"kept/{f}") for f in ("rgb.png", "depth.png", "openpose.png", "canny.png")},
        "blocked_fill_today_equals_june_pixels": same_pixels(FILL_IMG, HERE / "kept/blocked_sdxl_fill.png"),
        "sha256": {p.name: sha(p) for p in [PO7, FILL_IMG, CLAY, HERE / "blender/authored_camera.json"]},
        "size": [W, H],
    }
    (HERE / f"{STEM}-check.json").write_text(json.dumps(check, indent=1) + "\n")
    print(json.dumps({k: v for k, v in check.items() if k != "sha256"}, indent=1))


if __name__ == "__main__":
    sys.exit(main())
