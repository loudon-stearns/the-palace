#!/usr/bin/env python3
"""Draw "Blocked, Not Prompted — the words were already there" as SVG and PNG.

Run from this folder:  python3 make.py      (Pillow; PNG by headless Chrome)

Reads only files in this folder:
  kept/   copied from Shop/Blender/tests/ at commit d571eb7f (the renders, workflows and passes of
          the 2026-06-13 keystone test; nothing there was changed)
  renders/ the prompt-only seeds rendered through ComfyUI by render.py (seeds in preregistration.md)
  renders/check/ today's blocked fill, by rerun_blocked.py
  judgments.json  each frame judged by the rule in preregistration.md
Writes blocked-not-prompted.svg, blocked-not-prompted.png and blocked-not-prompted-check.json.
No randomness: nothing here is drawn by chance.
"""
import base64, hashlib, io, json, pathlib, subprocess, sys
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PAPER, INK, INK2, INK3, RULE, RED, FILL = "#f0eee5", "#1a1916", "#3a3a35", "#6a6862", "#b8b09a", "#c8261a", "#dcd9ca"
FONT = "font-family=\"'JetBrains Mono','IBM Plex Mono',ui-monospace,Menlo,monospace\""

KEPT_PO7 = HERE / "kept/prompt_only_sdxl_seed7.png"        # June's; not reproduced today, not drawn
KEPT_FILL = HERE / "kept/blocked_sdxl_fill.png"             # June's blocked fill
PO7 = HERE / "renders/prompt_only_seed7.png"                # today, render.py (same bytes on three servers)
BLOCKED_FILL = HERE / "renders/check/blocked_seed7_fill_today.png"   # today, rerun_blocked.py
CLAY, SKEL = HERE / "kept/rgb.png", HERE / "kept/openpose.png"
NEW_SEEDS = [1, 2, 3, 4, 5, 6, 8, 9]          # preregistration.md
TODAY = [1, 2, 3, 4, 5, 6, 7, 8, 9, 42]        # every seed render.py rendered, all drawn
OTHERS = [s for s in TODAY if s != 7]

W = 1000


def embed(path, w, h, quality=86):
    im = Image.open(path).convert("RGB").resize((w * 2, h * 2), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, "JPEG", quality=quality)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


def image(path, x, y, w, h):
    return (f'<image href="{embed(path, w, h)}" x="{x}" y="{y}" width="{w}" height="{h}"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{INK3}" stroke-width="1"/>')


def text(x, y, s, size=15, fill=INK2, anchor="start", weight="400"):
    return f'<text x="{x}" y="{y}" {FONT} font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{s}</text>'


def same_pixels(a, b):
    return Image.open(a).convert("RGB").tobytes() == Image.open(b).convert("RGB").tobytes()


def share_changed(a, b, step=16):
    """Share of pixels where any channel differs by more than `step` of 255."""
    x, y = Image.open(a).convert("RGB"), Image.open(b).convert("RGB")
    d = [max(abs(p - q) for p, q in zip(u, v)) > step for u, v in zip(x.getdata(), y.getdata())]
    return round(sum(d) / len(d), 3)


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def main():
    wf = {json.loads((HERE / f"kept/{n}.json").read_text())["6"]["inputs"]["text"]
          for n in ("control-prompt-only-s7", "control-prompt-only-s42", "blocked-two-pass")}
    assert len(wf) == 1, "the three kept workflows do not share one prompt"
    prompt = wf.pop()
    assert "dramatic low angle" in prompt
    judg = json.loads((HERE / "judgments.json").read_text())

    body = []
    # the prompt, with its three words
    y0 = 34
    body.append(text(20, y0, 'every frame, one prompt: "… lunging action pose,', 17, INK2))
    body.append(f'<text x="20" y="{y0 + 32}" {FONT} font-size="28" fill="{RED}" font-weight="700">dramatic low angle</text>')
    body.append(text(324, y0 + 32, ', cinematic rim light …"', 17, INK2))

    # the pair that shares a seed: both rendered today, same prompt, seed and steps
    py, pw, ph = 100, 300, 400
    body.append(image(PO7, 20, py, pw, ph))
    body.append(image(BLOCKED_FILL, 340, py, pw, ph))
    body.append(text(20, py + ph + 26, "seed 7 · words only", 17, INK, weight="700"))
    body.append(text(20, py + ph + 48, "faces the camera", 15, INK2))
    body.append(text(340, py + ph + 26, "seed 7 · words + block", 17, INK, weight="700"))
    body.append(text(340, py + ph + 48, "seen from below, behind", 15, INK2))

    # the block that the right-hand frame filled
    bx, bw, bh = 668, 150, 200
    body.append(image(CLAY, bx, py, bw, bh))
    body.append(image(SKEL, bx + bw + 12, py, bw, bh))
    body.append(text(bx, py + bh + 24, "the block", 15, INK2))
    body.append(f'<path d="M{bx - 6},{py + bh / 2} L{648},{py + bh / 2}" stroke="{INK3}" stroke-width="1.4"/>'
                f'<path d="M{654},{py + bh / 2 - 6} L{646},{py + bh / 2} L{654},{py + bh / 2 + 6}" fill="none" stroke="{INK3}" stroke-width="1.4"/>')

    # every other seed rendered, words only
    ty, tw, th, gap = py + ph + 92, 98, 131, 11
    body.append(text(20, ty - 12, "nine more seeds, words only: all face the camera", 15, INK2))
    for i, s in enumerate(OTHERS):
        x = 20 + i * (tw + gap)
        body.append(image(HERE / f"renders/prompt_only_seed{s}.png", x, ty, tw, th))
        body.append(text(x + tw / 2, ty + th + 18, str(s), 14, INK3, "middle"))
    H = ty + th + 32

    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
           f'<rect width="{W}" height="{H}" fill="{PAPER}"/>' + "".join(body) + "</svg>")
    (HERE / "blocked-not-prompted.svg").write_text(svg)

    html = HERE / "_raster.html"
    html.write_text(f'<!doctype html><meta charset="utf-8"><style>html,body{{margin:0;background:{PAPER}}}</style>{svg}')
    chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=2",
                    f"--window-size={W},{H}", f"--screenshot={HERE / 'blocked-not-prompted.png'}", html.as_uri()],
                   check=True, capture_output=True)
    html.unlink()

    # the count, from judgments.json, over every prompt-only frame drawn
    po = {f"today {s}": judg["frames"][f"today, prompt-only seed {s}"] for s in TODAY}
    count = {c: sum(1 for v in po.values() if v["camera"] == c) for c in ("eye-level", "low", "worm's-eye", "unreadable")}
    check = {
        "prompt": prompt,
        "prompt_only_frames_drawn": len(po),
        "camera_counts_prompt_only": count,
        "reached_low_angle_prompt_only": count["low"] + count["worm's-eye"],
        "default_all_three_prompt_only": sum(1 for v in po.values() if v["default"]),
        "seen_from_beneath_prompt_only": sum(1 for v in po.values() if v["seen_from_beneath"]),
        "frontal_prompt_only": sum(1 for v in po.values() if v["frontal"]),
        "centred_prompt_only": sum(1 for v in po.values() if v["centred"]),
        "camera_strict_counts_prompt_only": {c: sum(1 for v in po.values() if v["camera_strict"] == c) for c in ("eye-level", "low", "worm's-eye", "unreadable")},
        "blocked_seed7_fill": judg["frames"]["June, blocked seed 7 (fill)"],
        "blocked_fill_today_equals_june_pixels": same_pixels(BLOCKED_FILL, KEPT_FILL),
        "prompt_only_seed7_today_equals_june_pixels": same_pixels(PO7, KEPT_PO7),
        "prompt_only_seed7_today_vs_june_share_of_pixels_changed_over_16": share_changed(PO7, KEPT_PO7),
        "prompt_only_seed7_today_same_bytes_on_three_servers": sha(PO7) == sha(HERE / "renders/check/prompt_only_seed7_fresh-server.png") == sha(HERE / "renders/check/prompt_only_seed7_after-blocked.png"),
        "prompt_only_seed42_today_equals_june_pixels": same_pixels(HERE / "renders/prompt_only_seed42.png", HERE / "kept/prompt_only_sdxl_seed42.png"),
        "sha256": {p.name: sha(p) for p in [KEPT_PO7, KEPT_FILL, BLOCKED_FILL, CLAY, SKEL]
                   + [HERE / f"renders/prompt_only_seed{s}.png" for s in TODAY]},
        "size": [W, H],
    }
    assert sum(count.values()) == len(po)
    (HERE / "blocked-not-prompted-check.json").write_text(json.dumps(check, indent=1) + "\n")
    print(json.dumps({k: check[k] for k in check if k not in ("sha256", "prompt")}, indent=1))


if __name__ == "__main__":
    sys.exit(main())
