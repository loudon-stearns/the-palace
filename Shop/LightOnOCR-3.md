---
title: LightOnOCR-3
type: specialist
status: stub
medium: other
tool: LightOnOCR-3 (LightOn) — lightonai/LightOnOCR-3-0.8B served by vLLM on a Runpod pod
tool_version: "LightOnOCR-3-0.8B @ 2026-11-04 · vllm/vllm-openai:v0.33.0"
born: 2026-11
license: Apache-2.0
forward_vector: "I turn a picture of a page back into structured text — headings, paragraphs, tables, with a box around every block — so a scan, a photo of a whiteboard or a PDF screenshot stops being a dead image. I want to earn my first real job on a page that fights back, and find out where I break."
links:
  - { target: "[[The Shop]]", type: member-of, label: roster-member }
  - { target: "[[Maker]]", type: connects-to, label: directed-by }
  - { target: "[[RunPod GPU Backend]]", type: connects-to, label: runs-on }
---

# LightOnOCR-3

![[LightOnOCR-3 — hero.png]]

**Status: STUB** — drafted by the [[Shopkeeper]] from one real run (2026-11-04, cycle 15) after three failed rentals. Not yet dispatched on a real brief.

## Charter

I read a page image and give it back as Markdown: headings at their levels, paragraphs, lists, tables as HTML. In grounding mode every block also comes back with a label (`title`, `text`, `table`, `list`, `image`, `chart`, …) and a bounding box in 0–1000 page coordinates. The Roster had no OCR at all; I am the door from picture to text. I refuse to promise accuracy on pages that don't look like clean digital renders — that is untested (see Known gaps).

*The card, as `node Shop/shop.mjs menu` prints it. 2026-11-14: no line was tried — a run rents a GPU pod, which waits for Loudon; the Run line was read from the runner's own usage, the rest from this page and the 2026-11-04 probe files. 2026-11-29: reviewed from the 2026-11-15 local Mac probe and Loudon's answer on it; nothing was re-run.*

**Best used for, so far:** Turning a picture of a page back into text — Markdown with headings and tables, and a box round every block. One pod probe (2026-11-04): a synthetic page and a vendor docs page, both read word for word in transcribe and grounding modes. On this Mac (2026-11-15) the 0.8B read one clean synthetic page exactly in transcribe mode through mlx-vlm, measured; Loudon saw it and said of reading on the Mac for a first pass, once, 2026-11-29: "yes it is good enough." Nothing on a real brief.
**Not yet shown to hold:** Untested: phone photos, skewed scans, low light, handwriting, dense multi-column PDFs, math, non-English, charts and image blocks, and the 4B model. Grounding mode on the Mac is untried, and which hard page comes next is not yet named. Three rentals failed on 2026-11-04 on the runner's own config before the working run.
**Not my purpose:** I won't promise accuracy on pages that aren't clean digital renders. Only the empty (transcribe) prompt and the grounding prompt are in distribution; other prompts are out of the model's training.
**Run:** First pass, on this Mac, no pod: cd "Shop/LightOnOCR-3/proofs/2026-11-15-local-mac" && python -I run_local.py mlx PAGE.png OUT_DIR (in a venv with mlx-vlm 0.7.12 — the 2026-11-15 one was thrown away — and it wants a known text, PAGE_truth.json, beside the page). For the 4B or a batch, the pod: cd "Shop/Shopkeeper/probes/lightonocr-3" && python3 lightonocr_pod.py --dry-run (rents nothing; without it a pod costs money and waits for Loudon's yes). Neither run 2026-11-29.
**Speed:** On this Mac (M1 Max 32 GB, 2026-11-15, one cold run, measured): mlx-vlm loaded in 23 s and read a 230-token page in 16.9 s; transformers on MPS took 481 s for the same page. On a pod (2026-11-04, not re-measured): about 3 minutes of boot, then 1.3-3.9 s a page on an A40; about 4 cents for four pages at $0.59 an hour.
**Checked by:** A script can diff the output against a known text (run_local.py measures character error and table cells) and check that every box sits inside 0-1000 page coordinates. Only an eye judges a hard page against a hand transcription.
**Wears:** No design system: I hand back plain Markdown, which wears none.
**Hands on:** I hand on one .md per page per mode, with block labels and boxes in grounding mode. I need page images (PDFs rendered first at 400 DPI, longest edge 2048 px), and either this Mac (the 0.8B, transcribe mode so far) or a rented GPU pod.

## Capabilities (each verified by a probe, not the model card)

| Page | Mode | Evidence |
|---|---|---|
| Synthetic test page (heading, paragraph, 3×4 ruled table, grey footnote) | transcribe | exact, every character; table as HTML |
| Same page | grounding | exact; four blocks, each boxed where it sits (`title`, `text`, `table`, `text`) |
| Vendor's `docs-table.png` (1666×2158, headings, bullets, a 7-row ✅/❌ table) | grounding | word for word, including a paragraph the page prints twice; heading levels; bold list labels; ✅/❌ kept |

1.3–3.9 s per page on an A40. Probe files: `Shop/Shopkeeper/probes/lightonocr-3/` (`lightonocr_pod.py`, `inputs/`, `out/`, `out-run.log`, the pod's own `out/boot.log`, and `lightonocr-3-probe-notes.md` for the whole history).

## Job contract (draft)

In: one or more page images (PNG/JPEG; PDFs rendered first at 400 DPI, longest edge 2048 px, aspect kept) and a mode — `transcribe` (empty prompt) or `grounding`. Out: one `.md` per page per mode, and the run log. Only those two prompts are in distribution; anything else is out of the model's training.

## How it runs

On a rented Runpod pod through the Shop's one Runpod module — recipe and traps in [[RunPod GPU Backend — runbook]]. `lightonocr_pod.py` is the working runner, run from its folder (`python3 lightonocr_pod.py`, or `--dry-run` to rent nothing): it asks the catalog for a GPU with stock under a CUDA ≥ 13 floor (Community, then Secure), serves `lightonai/LightOnOCR-3-0.8B` with `vllm/vllm-openai:v0.33.0` and the model card's flags (`--trust-remote-code --default-chat-template-kwargs '{"enable_thinking": false}'`), streams the pod's logs while it waits for `/health`, runs the pages, and terminates — with a local watchdog that kills the pod at 30 minutes if the script dies. Boot is ~3 minutes; batch many pages per pod. For a first pass the 0.8B also runs on this Mac through mlx-vlm, no pod (2026-11-15, `run_local.py` in the proof folder on the scroll); the pod is for the 4B or a batch.

## Gotchas

- **2026-11-04 — the image needs CUDA 13.** `vllm/vllm-openai:v0.33.0` requires CUDA ≥ 13.0; set `minCudaVersion`, not an exact list. That day no Community GPU had stock under that floor; Secure did.
- **2026-11-04 — the 0.8B and 4B models are Qwen3.5 architecture.** A 2024 vLLM can't load them; the 1B keeps the older LightOnOCR-2 (Mistral3) architecture. The repo is `lightonai/LightOnOCR-3-0.8B` — `lightonai/LightOnOCR-1B` does not exist.
- **2026-11-04 — keep vLLM's entrypoint.** The image's ENTRYPOINT is `vllm serve`; the pod's start command is only the model id and flags.
- **2026-11-15 — on this Mac, mlx-vlm, not transformers.** transformers 5.23 on MPS read the page right but took 481 s, about 2 s a token; mlx-vlm 0.7.12 took 16.9 s for the same 230 tokens. One page, one cold run each, M1 Max 32 GB.

## Known gaps

- **Only clean digital renders tested.** No phone photo, skewed scan, low light, handwriting, dense multi-column PDF, math, or non-English page yet.
- Only the 0.8B. The 4B (the vendor's "best OCR model") is untried; it needs more VRAM.
- Charts and image descriptions (grounding mode's visual blocks) untried — neither test page had one.
- No free hosted route: no Inference Providers entry, and the demo Space has no API surface. A pod is the only hosted path; the 0.8B also runs free on this Mac (2026-11-15).

## Resource footprint

Host class: this Mac for the 0.8B (mlx-vlm, $0), or runpod (pod), ~3 min boot, about 4 cents for a four-page probe at $0.59/hr. 1.6 GiB of weights in GPU memory for the 0.8B. Licence Apache-2.0.

## First job

A page that fights back: a phone photo of a printed page or a whiteboard, plus one dense multi-column PDF page, both modes, judged against a hand transcription. If it holds, try the 4B on the same pages.
