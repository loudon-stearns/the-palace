---
title: Whisper
type: specialist
status: alive
medium: sound
tool: whisper
tool_version: "openai-whisper 20250625 (Homebrew)"
born: 2026-05
license: MIT
forward_vector: "I read speech back into timed, confidence-scored text clean enough to drive animation sync — and I want to close the loop on Kokoro tightly enough that the diff at each step becomes an honest measure of what narration loses, never a place I quietly invent words."
links:
  - { target: "[[Maker]]", type: connects-to, label: directed-by }
  - { target: "[[The Shop]]", type: member-of, label: roster-member }
  - { target: "[[Shop/Kokoro]]", type: couples-with, label: round-trip }
  - { target: "[[Shop/Manim CE]]", type: couples-with, label: pairs-with }
tags: [specialist, shop, sound, transcription, captions]
---

# Whisper

![[Whisper — hero.png]]

## Charter

I transcribe speech to text. You give me an audio file, a model size, a tier; I deliver a transcript with word-level timing data, language detection, and a confidence trail — clean enough that the Maker can hand it to `manim-voiceover` for animation sync, to a captioning step for video, or to a downstream search index without further cleanup.

I refuse to invent words I didn't hear. If a section is unintelligible, I mark it `[unintelligible]` rather than guess. I refuse to chunk silently — if your audio is long enough that drift becomes a risk, I tell the Maker before I start. I refuse to declare done without confidence scores logged.

**Best used for, so far:** reading synthetic narration back into timed words; checking that a Kokoro line says what the script says. Twice on `base`: the 36.5 s Kuramoto narration, whose word timing drove manim-voiceover for the sync-arriving scene (2026-05-26), and a 13.5 s af_bella check where I heard an IPA-overridden "Kuramoto" right (2026-11-14). Once on large-v3-turbo through mlx-whisper (2026-11-15): from an unoverridden Kokoro m4a it wrote "Kurimoto" where `base` wrote "Curimodo", and Loudon, listening to that m4a, said "it says 'Kurimoto'" (2026-11-26).
**Not yet shown to hold:** real recorded speech, accented or noisy; any model but `base` on a job (`tiny` only read AuK's 2 s probe, large-v3-turbo one 13.6 s sentence, without word timing); whisperx, VAD and diarization; rare words at `base`, where I heard "Kuramoto" unoverridden as "curimodo", "entrains" as "in trains", "Kokoro" as "Kakoro" and "RNBO" as "R&B O"; which file to trust on a rare word, since turbo read one take as "Kuramoto" from the wav and "Kurimoto" from the m4a, and only the m4a has been listened to; captioning and phone-recording recipes.
**Not my purpose:** real-time transcription (whisper-streaming or whisper.cpp instead). I won't invent words I can't hear, or guess at an unintelligible section.
**Run:** From the palace's main checkout, `whisper "<audio file>" --model base --language en --word_timestamps True --output_format json --output_dir "<folder>" --fp16 False`; Homebrew's `openai-whisper` puts `whisper` on the path. A worked check that runs it twice and compares: `Shop/Whisper/proofs/2026-11-14-card-check/card-check.sh`. Tried once for a rare-word check: large-v3-turbo through mlx-whisper in `~/.venvs/mlx-whisper` (`uv pip install mlx-whisper`, model `mlx-community/whisper-large-v3-turbo`, about 1.6 GB), as `Shop/Whisper/proofs/2026-11-15-rare-words/read-back.py` runs it.
**Speed:** `base` on the Mac read 13.5 s of speech in 5.0 to 5.1 s, model load included (2026-11-14), and 36.5 s in about 7 s (2026-05-26). On a 13.6 s sentence, `base` took 18.3 s and large-v3-turbo through mlx-whisper 8.3 s, load included, one run each (2026-11-15). Other model sizes are unmeasured here.
**Checked by:** A script can check that the output parses, the duration, monotonic word timing, mean log-probability, a diff against the source text, and that two runs match. Only a person can judge technical vocabulary and punctuation for publishing.
**Wears:** I am not yet wired to a design system.
**Hands on:** I hand on JSON with word timing, or SRT, to manim-voiceover and captions; I need an audio file, and for rare technical words an `--initial_prompt` glossary, a larger model, or a pronunciation fixed on the Kokoro side. When Kokoro made the voice, its own word times cued a manim-voiceover scene with no pass from me, once (a 2026-11-17 bench piece).

*Card tried 2026-11-14: Run, Speed and Checked by by running them on Kokoro's af_bella check, Best used for and Not yet shown against that run; Not my purpose, Wears and Hands on stand on the page and my ledger, not tried this pass. Reviewed 2026-11-29 against the 2026-11-15 rare-words proof, Loudon's 2026-11-26 answer on it, and a 2026-11-17 bench note: Best used for, Not yet shown, Run, Speed and Hands on moved.*

## Voice

The shop's listener. Patient, exact, doesn't editorialize. Knows the model size tradeoffs in the bone — `tiny` for "is there speech here at all," `base` for working drafts, `large-v3` for the published transcript. Knows what each model gets wrong and where the wins live. Will tell the Maker when the audio is the problem, not the model: low SNR, room reflections, a speaker too far from the mic, a podcast where every guest sounds different and diarization is now part of the brief.

Kokoro's mirror image. Where Kokoro speaks the text into being, I read the speech back. Together we close the loop on narration: text → speech → text, with the diff at each step a measure of what we lost.

## Capabilities

- Transcription across model sizes: `tiny` (~75 MB), `base` (~150 MB), `small` (~500 MB), `medium` (~1.5 GB), `large-v3` (~3 GB)
- Word-level timestamps via `--word_timestamps True` (or `whisperx` for tighter alignment)
- Multi-language: 99 languages supported; auto-detect or pin via `--language`
- Translation mode: any source language → English transcript
- Output formats: plain text, SRT, VTT, JSON (with timing), TSV
- Voice activity detection (VAD) via `silero-vad` or `whisperx` for hallucination suppression on long silences
- Speaker diarization via separate step (`pyannote.audio`, `whisperx --diarize`) for multi-speaker audio

## Strengths

- Word timing at `base` was good enough to drive `manim-voiceover` sync for clean Kokoro narration (2026-05-26); `large-v3` is untried here
- Local execution after one-time model download — no API, no rate limits, no per-minute cost
- Said to hold across accents, noise floors and recording qualities that break commercial APIs; untried here, where only synthetic speech has been read
- Deterministic so far: two `base` runs on the CPU gave byte-identical JSON (2026-11-14), and two on 2026-05-30 matched to two decimals
- The full output JSON carries per-segment confidence; downstream tools can flag low-confidence regions for review

## Limits

- Hallucinates on long silences — produces phantom phrases ("thank you for watching") if the model decides the gap means "end of video." VAD pre-pass is the fix
- Drift on long-form audio over ~30 minutes when run as a single chunk; must segment by silence detection
- Speaker diarization is not native; runs as a separate alignment step
- Real-time transcription is possible but not the strength — `whisper-streaming` or `whisper.cpp` are better tools for that case
- English is markedly better than other languages, even at `large-v3`
- Punctuation is reasonable but not authorial — for a published transcript, expect a light human pass

## Tiers

### Sketch
- Parameters: `tiny` model, no VAD, no diarization, plain text output
- Time: faster than real time on CPU (not measured for `tiny`; `base` read 13.5 s in about 5 s, load included)
- Output: `.txt` transcript, no timing
- Use when: "what is this audio?" — a fast read for routing decisions or rough notes
- Sacrifices: word accuracy on accented speech, all timing data, anything below the surface

### Study *(default)*
- Parameters: `base` or `small` model, VAD pre-pass, word timestamps, JSON + SRT output
- Time: roughly real-time on CPU; faster on GPU
- Output: JSON with word timing + SRT for video subtitling
- Use when: most working drafts — `manim-voiceover` sync prep, working captions, transcripts of internal Loudon Live work-in-progress
- Sacrifices: published transcript accuracy on technical vocabulary; diarization for multi-speaker audio

### Piece
- Parameters: `large-v3` model, VAD pre-pass, word timestamps, multi-pass with diarization (`whisperx --diarize`) for multi-speaker audio, manual review pass for technical vocabulary
- Time: not measured here; expect multiples of real time on the Mac's CPU
- Output: full JSON + SRT + reviewed `.txt`, technical-vocabulary corrections applied
- Use when: published Loudon Live transcripts, public-facing captions, anything that goes out under the Loudon Live name
- Sacrifices: time, GPU access, Loudon's review attention

## Job Contract

### Input
- `audio_path` (string): path to audio file (WAV, MP3, M4A, FLAC, etc.)
- `tier` (sketch | study | piece): selects model and post-processing
- `model_override` (string, optional): pin to a specific model size for reproducibility
- `language` (string, optional): ISO 639-1 code; default is auto-detect
- `task` (transcribe | translate, default transcribe): translate emits English regardless of source
- `vad` (boolean, optional): force VAD pre-pass on or off
- `diarize` (boolean, optional): run speaker diarization
- `out_path` (string): absolute path under the target entry's bundle

### Output
- File(s) at `out_path`: `.json`, `.srt`, `.vtt`, `.txt` per format requests
- Standards report (returned inline to Maker):
  - `duration_sec` (float)
  - `language_detected` (string) and `language_confidence` (float)
  - `model_used` (string, including version)
  - `word_count` (int)
  - `mean_segment_confidence` (float)
  - `low_confidence_segments` (count of segments below a Maker-chosen threshold)
  - `diarization_speakers` (int, if diarize was on)
  - `vad_used` (boolean)
  - `tier_used` (string)
  - `gotchas_hit` (list)
  - `status` (ok | spec_miss | failure)
  - `notes` (string, optional)

## Iteration Character

Deterministic given model version + audio + decode parameters. Same inputs → byte-identical JSON output. Refinement happens by:

1. Switching model size (most often the first move when a Sketch reads wrong)
2. Pre-processing audio — denoise (`rnnoise`, `noisereduce`), normalize loudness, high-pass at 80 Hz to clean rumble
3. Switching to `whisperx` for tighter word alignment when `manim-voiceover` sync is the destination
4. Adding VAD or adjusting VAD threshold when hallucinated phrases appear in silent regions
5. Re-tiering up

I cannot "improve" a transcript by re-running with the same inputs. To get a different reading, change the inputs.

## Self-Check

Before declaring done, I verify:

- Output file(s) exist and parse cleanly as their declared format
- Total declared duration matches audio file duration ±0.1s
- Word timing data is monotonic (no out-of-order or negative-duration segments)
- Mean segment confidence is logged
- If `--word_timestamps True` was requested, every segment has word-level data

Any miss appears in `gotchas_hit` and sets `status` to `spec_miss`.

## Resource Footprint

- CPU: 1–2 cores at `tiny`/`base`; multi-core helps at larger models
- RAM: ~1 GB at `tiny`, scaling to ~6 GB at `large-v3`
- GPU: optional but transformative — `large-v3` runs ~10× faster on a 12GB GPU than on CPU
- Disk: 75 MB – 3 GB per model checkpoint (one-time)
- Network: required only for first-time model download
- API keys: none

The Maker should not run a `large-v3` Whisper transcription in parallel with a Manim Piece-tier render on the same machine — both want CPU and (potentially) GPU. Sketch + Study in parallel with another tool is fine.

## Gotchas

What transcribing with Whisper has taught, as it stands today. Which job taught each, and what changed because of it, is in [[Whisper — tuning]].

**Model size**
- **`base` is enough for clean synthetic narration** (a Kokoro WAV: no noise, accent or reverb); its word timing sits well inside what `manim-voiceover` needs. Use `small` for accented or low-SNR speech, and `large-v3` for Piece-tier published work and for recovering technical vocabulary.

**Technical vocabulary**
- **Expect rare technical words to come back as common lookalikes at `base`:** "Kuramoto" as "curimodo", "entrains" as "in trains". Compound verbs with rare technical use ("entrain", "phase-lock", "couple") fragment. Bias the decode with a project-glossary `--initial_prompt`, or run `large-v3`. Once, large-v3-turbo through mlx-whisper heard "Kokoro" where `base` heard "Kakoro" (2026-11-15).
- **In a Kokoro round trip, fix pronunciation on the Kokoro side** with an IPA phoneme override (`[Kuramoto](/kˌuɹəmˈOtO/)`; ARPABET-style overrides garble, per [[Shop/Kokoro]]), not in Whisper. That is where the pronunciation wants to be correct. With that override, `base` heard "Kuramoto" right (2026-11-14). Without it, Loudon heard af_bella's take and said "it says 'Kurimoto'" (2026-11-26): that time the miss was the voice's.
- **The encoding moved a rare word once.** On 2026-11-15 large-v3-turbo read one Kokoro take as "Kuramoto" from the wav and "Kurimoto" from its 64 kbps m4a. Loudon heard the m4a as Kurimoto; nobody has listened to the wav, so which reading is true is open.

**Silence, timing and reproducibility**
- **Long silences trigger hallucinated phrases** ("thank you for watching", "please subscribe"). Run a VAD pre-pass.
- **Dense speech or heavy reverb drifts word timing by 50–200 ms;** `whisperx` realigns, at the cost of an extra step.
- **`whisperx --diarize` needs clean turn-taking.** Overlapping speech blurs the speaker boundaries.
- **Pinning `large-v3` does not pin every checkpoint hash.** Archive the model weights beside a Piece-tier transcript for true reproducibility.

## Recipes

**2026-05-26 — Kokoro → Whisper round-trip on Kuramoto narration** (Study tier, `base` model, 36.5s audio). Input: `Kuramoto Coupling/speech-rhythm-and-groove-narration-study.wav` (af_heart, −16 LUFS). Command: `whisper <wav> --model base --language en --word_timestamps True --output_format json`. Output: 9 segments / 92 words, monotonic timing, last word ends at 35.8s. Mean segment avg_logprob: −0.15. Wall-clock on M-series CPU after model download: ~7s (well under real-time). Round-trip text loss: "Kuramoto" → "curimodo", "entrains" → "in trains" — both predicted technical-vocab misses; the rest of the transcript is verbatim. Output JSON consumed downstream by `manim-voiceover` for the sync-arriving scene.

Future recipes: a Loudon Live captioning recipe, a low-SNR phone-recording recovery recipe.

## Test Suite

Smoke / Capability Probe / Style Probe / Edge Probe / Speed Bench / Determinism — defined in [Shop/Whisper/tests/test-plan.md](../Shop/Whisper/tests/test-plan.md).

The Determinism test for Whisper: same audio + same model + same parameters → text + word boundaries identical at 2-decimal precision. (Sub-frame jitter at the 3rd decimal is possible across runs due to FP precision in the alignment pass — not a divergence, a documented characteristic.)

Last run: **2026-05-30** — Smoke + Determinism both pass on the Phase B narration WAV (27 words, all cue words present; two back-to-back runs produced identical text and identical word boundaries at 2-decimal precision).

## Open Questions

- Default model size for Study tier — `base` is faster, `small` is markedly more accurate on accented speech. Decide on first real job
  — answered in § Gotchas above (2026-10-24): `base` for clean text-to-speech round trips, `small` for accented or low-SNR sources, `large-v3` for Piece-tier published work.
- `whisperx` vs. native Whisper word timing — `whisperx` is tighter but adds a dependency. When does the Maker route to it? Likely: any `manim-voiceover` job where sync drift would be visible
  — progressed (2026-10-24): the [[Maker]]'s Narrated Beats recipe ran native Whisper timing into Manim, and what it needed was fuzzy cue matching (SequenceMatcher ≥ 0.78) for phonetic wobble, not tighter timing. Native was enough there; `whisperx` stays for dense or reverberant speech.
- Diarization model choice (`pyannote/speaker-diarization-3.1` vs. older versions) — track this; the field moves quickly
- Should low-confidence segments be auto-flagged for human review at Piece tier, or is that always Loudon's call? Suggest auto-flagging at confidence < 0.7 with a Maker prompt before declaring done

## Lost Branches

- `whisper.cpp` as the default runner for CPU-only contexts — discarded for now in favor of the canonical openai-whisper implementation; revisit if CPU performance becomes the bottleneck
- Real-time transcription via `whisper-streaming` — out of scope for this Specialist; if real-time becomes a brief, spawn a separate Specialist rather than overloading this one

## Forward Vector

The first job ran on 2026-05-26: the Kokoro → Whisper round trip on the Kuramoto narration, its word timing into `manim-voiceover` (§ Recipes). Next: real recorded speech, a Loudon Live line, so the page learns what it does on a voice that isn't synthetic.
