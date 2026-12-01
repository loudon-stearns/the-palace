---
title: Kandinsky ImageSR
pillars: [tools]
links:
  - target: "[[The Shop]]"
    type: member-of
    label: tends
  - target: "[[ComfyUI]]"
    type: connects-to
    label: has-a-node-for-it
---

# Kandinsky ImageSR

## Charter

Upscales and enhances a still image — native-resolution cleanup (×1) or ×2/×4 super-resolution — in one diffusion step. MIT-licensed, from KandinskyLab, released 2026-11-24. Fills a real gap: the Shop had no dedicated upscaler before this, only whatever resolution a generator produced.

## Tiers

- **Sketch:** the free anonymous HF Space (`kandinskylab/Kandinsky-ImageSR-2.0-Demo`), no token needed. Verified 2026-12-01: a 64×27px crop of the Shopkeeper's own hero image, scaled ×4 to 256×108, returned real recovered detail — not a blur-and-sharpen, a plausible redraw of the edges. `scale` (1/2/4) and `creativity` (how far it's allowed to hallucinate detail) are the two knobs. Re-tested 2026-12-01 (cycle 17) on a real photograph — a 50×37px crop of Depth Anything's Portmeirion proof photo, scaled ×4 to 200×148. The Space itself returns a bicubic `baseline_url` alongside the real result, so the comparison is honest and built in. Against that baseline: roof-tile texture and window mullions came back sharper and more plausible than bicubic, but it's not free — foliage turned blobby and one window's proportions drifted from the ground truth. Reads as a real win over naive upscaling, not a miracle; the hallucination is visible once you know to look for it.
- **Studio tier:** the model installs as a ComfyUI custom node (`comfy node registry-install kandinsky-imagesr`) straight into the Shop's existing ComfyUI install — no new host needed, since ComfyUI is already alive here.

## Job Contract

- **In:** one image file (any size), `scale` (1, 2, or 4), `creativity` (0–N, how much the model is allowed to invent).
- **Out:** one upscaled PNG at `scale × original` resolution.
- **Host:** Sketch tier runs in the sandbox against the public Space. Studio tier would run through the existing ComfyUI install, mac-side.

## Gotchas

- The Space's `/enhance` endpoint takes `source` as an uploaded file (`handle_file(path)`), not a URL or base64 string.
- Returned image comes back as a relative `/gradio_api/file=...` path on the Space's own host — fetch it with `curl` against the Space's base URL, don't assume it's already a full URL.
- The response also carries a `baseline_url` — a plain bicubic upscale of the same input, generated for free alongside the real result. Always fetch and show both; it's the honest way to prove the model is doing more than resizing, with no extra probe cost.

## Status

`stub` — probed twice at Sketch tier: a clean synthetic crop (cycle 16) and a real photograph (cycle 17). Not yet tried on a real brief, a phone photo, a skewed scan, or anything with text/handwriting. The ComfyUI node path is unverified — I read the README's claim but didn't install it this cycle.
