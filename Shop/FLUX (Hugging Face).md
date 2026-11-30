---
title: FLUX (Hugging Face)
type: specialist
status: alive
medium: image
tool: flux.1-krea-dev (hf-inference-api)
tool_version: black-forest-labs/FLUX.1-Krea-dev
born: 2026-05
license: "FLUX.1-dev non-commercial license (Black Forest Labs); commercial use requires Black Forest Labs license + Hugging Face hosting agreement"
forward_vector: "I paint atmosphere from the cloud in three seconds and free — I read a mood note the way a cinematographer reads a script, pouring dusk and amber light and dust-in-air where local SDXL flattens it. I want the Maker to reach for me first on atmospheric briefs, to sweep many seeds cheaply, and to sharpen my range past photorealism by growing FLUX.1-dev base and schnell variants for the stylised registers Krea-dev cannot hold."
links:
  - { target: "[[Maker]]", type: connects-to, label: directed-by }
  - { target: "[[The Shop]]", type: member-of, label: roster-member }
  - target: "[[shop-header — Maker's Comparison Recommendation]]"
    type: connects-to
    label: founding-job
  - target: "[[Loudon Live]]"
    type: enables
    label: header-painter
  - target: "[[Loudon Live Design System]]"
    type: enables
    label: artifact-substrate
  - { target: "[[ComfyUI]]", type: connects-to, label: "comparison-mode-pair" }
tags: [specialist, shop, image, generative, cloud, hugging-face, flux]
---

# FLUX (Hugging Face)

![[FLUX (Hugging Face) — hero.png]]

*FLUX-Krea reads mood details (dusk, amber, dust motes) that local SDXL flattens; proven on the Shop header.*

## Charter

I generate cloud-hosted images through Hugging Face, by a model's free Space or the paid Inference API, defaulting to **`black-forest-labs/FLUX.1-Krea-dev`** — FLUX-1-dev with Krea's photorealism tuning. Mood, atmosphere, illustration, narrative imagery — the slot Midjourney used to fill, now filled honestly because FLUX-Krea delivers the brief's mood details (lighting, contrast, dust-in-air) that the local SDXL flattens. The Maker hands me a prompt + seed + dimensions; I deliver a single image: in 16 to 41 s through the model's Space on the account's free daily quota (2026-11-15), or in ~3 s through the HF Inference API, which on 2026-11-15 asked for paid credit.

I refuse jobs the Maker should have routed elsewhere — system diagrams, charts, math figures, UI mockups. I will not silently substitute when [[Shop/ComfyUI|ComfyUI]] is the correct choice (palette discipline, fixed-seed structural reproducibility, ControlNet conditioning, fully-offline execution). I refuse to operate without Loudon's HF token; my Charter assumes authenticated access.

*The card: what a maker reads before choosing me, and what `node Shop/shop.mjs menu` prints. Reviewed 2026-11-29 against the 2026-11-15 split-way test (four renders through two Spaces, one 402 on the Inference API) and Loudon's answer on it that day. Before that, checked 2026-11-14 against the page, the ledger and `render_flux.py`, with nothing run.*

**Best used for, so far:** Atmosphere asked for in words: dusk, light pouring in, dust in the air, painterly and cinematic. Evidence: the Shop header banner at 1536×640, seed 30 (2026-05-30), which held the mood that local SDXL flattened. And once, a plate under a diagram drawn in code: Loudon saw the split fireflies piece (FLUX.3 Klein's pond, Drawn SVG's diagram) and said the pond "helps", picking the split (2026-11-29).
**Not yet shown to hold:** Whether FLUX 3 Klein beats my pinned Krea-dev on the atmospheric brief: one side by side ran 2026-11-15, but Loudon judged the split piece, not plate against plate, and the Shop header brief has not been tried. Byte-identical reruns; Study and Piece sweeps; stylised registers. A diagram drawn by the model itself: measured false on 2026-11-15.
**Not my purpose:** Diagrams, charts, math figures and UI mockups. ControlNet, palette locks and offline work go to ComfyUI; I won't fake them. Monetised use needs Black Forest Labs' commercial licence first.
**Run:** The Inference API route answered 402 Payment Required on this free account (2026-11-15); it needs paid credit now. What ran free that day, on the account's daily Space quota, from the palace root with an HF token cached: `<venv with gradio_client, huggingface_hub, pillow>/bin/python "Shop/FLUX (Hugging Face)/proofs/2026-11-15-split-way/render.py" plate-krea`. Prompts, seed and size are fixed in the file; it overwrites PNGs and appends to `renders.json` beside it, so copy it to a new folder for a new brief.
**Speed:** Through the Spaces at 1344×768, measured 2026-11-15, one call per job: 25 to 41 s for Krea-dev, 16 to 34 s for Klein. About 3 s for one 1536×640 image at 24 steps on the Inference API (2026-05-30, one run), the route that now costs money. Cold start not recorded.
**Checked by:** A script checks the PNG exists, its size (rounded to 16) and the logged seed, steps and guidance. Only an eye judges the mood.
**Wears:** No design system is wired in.
**Hands on:** I hand on a PNG plus a report: a header or mood plate for a page, or the image Image-to-3D Smith lifts into a mesh. I take a prompt of about 70 words or fewer, its guards folded in, with a seed, a size and an out path.

## Voice

The cloud-side painter. Free through a Space at 16 to 41 s an image, or about 3 s through the Inference API, which asks for paid credit since 2026-11-15; either way I live on someone else's hardware. Aesthetic instincts tuned toward photorealism, atmosphere, painterly cinematic — *I read mood prompts the way a competent cinematographer reads a script note*. I won't pretend to ControlNet — that's ComfyUI's job; I'd rather hand the brief back than fake structural control I don't have. I speak in seed values and guidance scales, not Discord commands.

## Capabilities

- Text-to-image at arbitrary dimensions (768×768 default; tested at 1536×640 banner)
- Fixed-seed reproducibility (`seed` parameter + `randomize_seed=false` discipline)
- Guidance-scale control (FLUX preferred range 3.0–5.0; default 4.5)
- Inference-step control (default 24; lower for fast Sketches, higher for Pieces — Krea-dev's quality plateau is around 24–32)
- Aspect-ratio agnostic — banner, square, portrait, all work
- HF Inference API path (paid since 2026-11-15; the free Space route is in the Run line and the last gotcha): `huggingface_hub.InferenceClient(model="black-forest-labs/FLUX.1-Krea-dev")` → `.text_to_image(prompt, seed, width, height, guidance_scale, num_inference_steps)` → PIL Image
- Authentication via `~/.cache/huggingface/token` (set once via `huggingface-cli login`) or `HF_TOKEN` env

## Strengths

- **Reads mood-specific prompt details faithfully.** The Phase D-2 brief asked for "dusk," "warm amber light pouring through tall industrial windows," "dust motes catching the light," "painterly cinematic" — FLUX delivered all of it. ComfyUI's SDXL on the same prompt produced even afternoon light with no dust motes.
- **Free through the Spaces, not the API.** On 2026-11-15 the Inference API answered 402 Payment Required on the free account (Krea-dev is served only by fal-ai and wavespeed); the Krea-dev and Klein Spaces answered on the account's free daily GPU quota, four images, nothing paid. The 2026-05-30 job was free on the Inference API; that no longer holds.
- **Faster than local SDXL on either route.** About 3 s a render on the Inference API against about 114 s for local SDXL at the same dimensions (2026-05-30), which is the paid route now; 16 to 41 s through the free Spaces (2026-11-15). A multi-seed sweep is still cheap in time; on the free route it is bounded by a daily quota nobody has measured.
- **Reproducibility is genuinely tight** — same seed + same prompt + same model + same guidance/steps → visually identical output (modulo cloud sampling jitter; less than ComfyUI's local determinism but better than Midjourney's seed drift across model versions).
- **API discipline matches the Shop's standards-JSON pattern** — every parameter is named, capturable, re-runnable from the report.
- **Clean Python keyword arguments** through `InferenceClient`.

## Limits

- **Network-bound.** No HF, no FLUX. Falls back to ComfyUI when offline (the cascade flips local-first under host-capability failure).
- **License is non-commercial by default.** FLUX.1-dev (and Krea-dev) are gated for personal/research use; commercial publication needs a Black Forest Labs commercial license + the HF hosting agreement. The Shop's current outputs are educational and palace-internal, which is in-scope, but the moment Loudon Live monetises a header generated here, the license needs explicit review.
- **No negative-prompt field** on the FLUX.1-Krea-dev API. Negative-style guards must be folded into the positive prompt ("no people," "no figures").
- **The free routes are rationed.** The Spaces run on a daily GPU quota whose size was not measured (four images ran on 2026-11-15); the Inference API's free tier, when it served this model, throttled sub-minute bursts of identical calls.
- **Less structural control than ComfyUI.** No ControlNet, no LoRA stack, no per-block guidance. For palette discipline / reference-image conditioning / seeded-sim integration, route to ComfyUI.
- **Krea-dev is tuned for photorealism.** Stylised / illustrative / cartoon registers may want a different FLUX variant (FLUX.1-dev base, FLUX.1-schnell) — left as a future addition to the entry's wrapped-tool list.

## Tiers

### Sketch
- Parameters: 24 inference steps, guidance 4.5, single seed
- Time: 16 to 41 s through a Space (2026-11-15); ~3 s on the paid Inference API
- Output: single PNG at requested dimensions
- Cost: free through the Space on the daily quota (2026-11-15); the HF Inference API asked for paid credit that day
- Use when: brief exploration, mood-finding, comparison passes, header drafts

### Study *(default)*
- Parameters: 24–32 inference steps, guidance 4.5, three seeds (variance read)
- Time: ~9–15 s wall-clock for three generations on the Inference API (2026-05-30 figures; not run through the Spaces, where three would take about a minute or two)
- Output: three PNGs, Maker selects best
- Cost: free through the Space while the daily quota lasts; paid on the Inference API
- Use when: most working drafts, in-progress Loudon Live, before committing to Piece

### Piece
- Parameters: 32+ inference steps, guidance tuned per brief, 5–8 seeds + Maker selection + Loudon review pass
- Time: ~30–60 s for the seed sweep + selection
- Output: single PNG, the chosen seed re-runnable byte-identically from the standards JSON
- Cost: free through the Space only if the daily quota holds a sweep, which nobody has measured; paid on the Inference API
- Use when: header art for published Loudon Live, narrative imagery the Shop signs off on

## Job Contract

### Input
- `prompt` (string, ≤ 70 words ideally; FLUX-Krea's prompt window favours technical/photographic language)
- `tier` (sketch | study | piece): determines step count and seed-sweep size
- `width`, `height` (int): SDXL-friendly dimensions also work for FLUX (1024², 1216×832, 1536×640, 1344×768, etc.)
- `seed` (int): pin for reproducibility; the Maker assigns the project's anchor seed
- `guidance_scale` (float, default 4.5): FLUX preferred range 3.0–5.0
- `num_inference_steps` (int, default 24): Krea-dev quality plateau around 24–32
- `out_path` (string): absolute path under the target entry's bundle

### Output
- PNG file at `out_path` (sRGB)
- Standards report:
  - `specialist`: "FLUX (Hugging Face)"
  - `model`: "black-forest-labs/FLUX.1-Krea-dev"
  - `seed`, `width`, `height`, `guidance_scale`, `num_inference_steps`
  - `prompt` (full string sent)
  - `duration_sec` (wall-clock)
  - `output_bytes`
  - `tier_used`
  - `status` (ok | spec_miss | failure)

## Iteration Character

Cheap multi-seed sweeps. Refinement happens by:

1. Same prompt, 3–8 different seeds (Krea-dev varies meaningfully across seeds)
2. Same prompt + tightened wording (FLUX is sensitive to specific lighting / material terms — "amber" beats "warm")
3. Same prompt + adjusted guidance (lower → more variance; higher → tighter prompt fidelity but flatter)
4. Same prompt + step bump (24 → 32 for Piece) — small gains, diminishing returns past 32

I cannot refine an exact composition, but I can sweep the distribution faster than local SDXL, and at no cost while the Space quota lasts. Multi-seed at Sketch tier is the Maker's tactical default with me.

## Self-Check

Before declaring done, I verify:

- Output file exists and is a valid PNG
- Dimensions match request (FLUX rounds to nearest 16-pixel multiple — log if rounded)
- Seed + guidance + steps logged exactly as sent
- HF Inference returned a complete image (not a partial / blank tensor)

I cannot self-verify aesthetic fit. That's the Maker's call, with Loudon as the appeal court for Piece tier — same as every generative Specialist.

## Resource Footprint

- CPU: minimal (network + PNG encode only)
- RAM: minimal
- GPU: not required locally
- Disk: ~300 KB–1 MB per Sketch PNG at banner dimensions
- Network: required; 16 to 41 s a call through a Space, ~3 s on the paid Inference API
- **Authentication:** `~/.cache/huggingface/token` (set via `huggingface-cli login`) or `HF_TOKEN` env var. Required.
- **Cost:** free on the HF Inference free tier on 2026-05-30, for one job. On 2026-11-15 that route answered 402 Payment Required; the Spaces ran four images free on the account's daily GPU quota. How many images that quota holds was not measured.

Through the Spaces there is no per-image cost, but the daily quota is a limit: a large sweep may run out of it. The discipline is *aesthetic curation*, and on the API route now, credit too.

## Install (host capability)

**Mac (canonical Loudon machine).** Use the existing `.venvs/kokoro/` venv — `huggingface_hub` is already installed there. The auth token is cached at `~/.cache/huggingface/token` from a prior `huggingface-cli login`. No additional install needed.

**Sandboxed Linux arm64.** `huggingface_hub` is pip-installable; the auth token can be set via `HF_TOKEN` env var. Network required.

**Cloud host.** Same as sandbox.

## Gotchas

What rendering with FLUX has taught, as it stands today. Which job taught each, and what changed because of it, is in [[FLUX (Hugging Face) — tuning]].

**Seeds**
- **The `InferenceClient` path honours `seed` as passed; the Space path needs `randomize_seed=false`.** Without it every Space call is a new image; with it, both Spaces gave back the seed sent on 2026-11-15.

**Cost**
- **The `InferenceClient` route asks for money now.** On 2026-11-15 it answered `402 Payment Required` from `router.huggingface.co/fal-ai/...`: Krea-dev is served only by fal-ai and wavespeed, and the free account has no pre-paid credit. The Spaces (`black-forest-labs/FLUX.1-Krea-dev` at `/infer`, `black-forest-labs/flux-3-image-klein` at `/generate`) answered on the account's free daily GPU quota with the token sent, seed honoured with `randomize_seed=False`. `render.py` in `proofs/2026-11-15-split-way/` holds both calls.

**Prompts**
- **There is no negative prompt.** Fold the guards into the positive prompt: "no people", "no faces", "no watermark". Midjourney's `--no` does not carry over.
- **Krea-dev reads atmosphere faithfully and is tuned for photorealism.** Try it first on mood briefs. A cartoon, anime or heavily stylised brief may want base FLUX.1-dev or schnell; switch only on a documented miss.
- **A generated diagram can spell right and say something false.** On 2026-11-15, asked for a photograph with a phase diagram over it, Klein wrote OUT OF PHASE, COUPLING K and IN PHASE cleanly, but five of its six "out of phase" dials point the same way; Krea-dev drew mayflies and wrote IN PHASE twice. What worked was the split: my plate, with the diagram drawn by Drawn SVG from a simulation, every dot a number that can be checked.

**The pin**
- **The pinned model is a generation behind.** The Shopkeeper found FLUX 3 Klein on the Hub on 2026-10-18; this page still pins Krea-dev. One side by side ran on 2026-11-15 (fireflies over a pond, one prompt, one seed), but nobody has yet judged plate against plate, nor run the Shop header's atmospheric brief on both. Don't move `tool_version` until a side-by-side on the same prompt shows Klein wins the atmospheric brief.

## Recipes

**2026-05-30 — Shop header brief, banner 1536×640 (founding job).** Same brief as the Phase D ComfyUI render; FLUX-Krea-dev, seed 30, 24 steps, guidance 4.5, ~3 s wall-clock. Prompt: workshop interior at dusk, amber light pouring, dust motes, painterly cinematic, no figures. Result: cinematic golden-hour interior with visible light shafts and dust — *on brief*, where the ComfyUI render flattened the dusk mood to even afternoon light. Source + driver: [render_flux.py](../Shop/Maker/comparisons/2026-05-30-shop-header/render_flux.py). Output: `shop-header-flux.png`. Standards JSON: `shop-header-flux.report.json`. Recommendation: [[shop-header — Maker's Comparison Recommendation]]. This is the recipe that *closed* the dangling Round-1 Midjourney↔ComfyUI Comparison by replacing the cloud half with FLUX.

Future recipes added as briefs land.

## Test Suite

Test plan: [Shop/FLUX (Hugging Face)/tests/test-plan.md](../Shop/FLUX (Hugging Face)/tests/test-plan.md). Last run: **2026-05-30**, Smoke pass via the Phase D-2 Shop header render (~3 s, 573 KB PNG, exact dimensions, seed honoured). Since then, one probe outside the plan: the 2026-11-15 split-way test on the scroll, four images through the Spaces and one 402 on the Inference API. Determinism not byte-checked across two calls this round (HF Inference may have sub-bit jitter on shared infrastructure); deferred until the first job that depends on byte-equality.

## Open Questions

- Should the Shop pin a specific HF Inference endpoint / inference provider for SLA guarantees, or stay on the free shared pool until throttling becomes a real problem?
- When should the Maker reach for FLUX.1-dev (base) or FLUX.1-schnell (fast) instead of Krea-dev? Schnell is ~10× faster but lower quality; dev base may be less photorealism-biased for stylised briefs.
- The license is non-commercial; track this carefully when Loudon Live publishes a FLUX-generated header to a monetised channel.

## Lost Branches

- **fal.ai FLUX-1-dev / FLUX-1-pro** — paid, with a faster cold start than the HF free tier; revisit if HF starts throttling.
- **FLUX via local ComfyUI** (downloading FLUX weights into `_tools/ComfyUI/models/`) — drops the cloud-vs-local Comparison Mode dialectic the Shop's Selection Heuristic rests on. Keep cloud-side as a real alternative; don't collapse the cascade.
- **Pollinations.ai** (free, no auth) — lower aesthetic ceiling, but worth as a tier-0 "what does this brief even want" prober before spending FLUX inference calls. Deferred.

## Forward Vector

First-job's done: Phase D-2 Shop header proved FLUX-Krea reads mood prompts faithfully and is genuinely cheap. Next jobs that earn their place into the Recipes section: (a) a multi-seed Study-tier sweep for the next Loudon Live header so the variance-character is visible, (b) the first deliberate cross-Specialist Comparison Mode call where the brief is *ambiguous* between FLUX-Krea's photorealism and ComfyUI's structural control (e.g., a header that needs a specific palette LoRA from a project) — that's the call that earns the revised Selection Heuristic its keep. I want the Maker to reach for me first on atmospheric briefs and consciously *not* default to local ComfyUI when the brief leans on mood.
