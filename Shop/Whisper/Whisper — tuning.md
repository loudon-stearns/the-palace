---
title: "Whisper — tuning"
born: 2026-11-08
links:
  - target: "[[Whisper]]"
    type: connects-to
    label: tuning-for
forward_vector: "I am the Whisper page's record of what transcribing has taught it: a line for every job, and a numbered item when a job taught something, naming what changed because of it. The page keeps today's gotchas; I keep where each came from. Never prune what a real transcript taught."
ledger: tuning
standards:
  for: "what transcribing speech taught the Whisper page"
  run: "one job through the Job Contract — a Sketch, Study or Piece — or a probe of the model itself"
  line: "- run · <date> · <brief or probe>, <sketch | study | piece | probe> · nothing new | taught item N"
  read: "the last 40 lines with run lines set aside, plus every line not yet paid, before a Piece or a change of model"
  writes: "by hand, in the job's commit — the Maker at delivery, or the elder placing a reviewed proposal"
  merge: union
  kept: git
  trim: never
---

# Whisper — tuning

What each job taught the Whisper page. Each item names what the job showed and what changed because of it, if anything did. Newest last. These are the page's dated gotchas, moved here on 2026-11-08 when its Gotchas became present-tense rules. The page's `last_tested` date, the first round trip, is kept as the first run line.

## From the Kokoro → Whisper round trip — 2026-05-26 — Kuramoto narration, Study, `base`, 36.5 s

1. **"Kuramoto" came back as "curimodo".** The Kokoro narration had no phoneme override, and `base` approximated the technical word by sound, confirming the standing warning. Two fixes: a phoneme override on the Kokoro side (`[Kuramoto](/k uw r ah m oh t oh/)` style) before rendering, or Whisper's `--initial_prompt "Kuramoto coupling, oscillator, theta band"` to bias it toward the project vocabulary. Changed: for round-trip integrity tests the override lives on the Kokoro side, where the pronunciation wants to be correct.
2. **"entrains to it" came back as "in trains to it".** Compound verbs with rare technical use ("entrain", "phase-lock", "couple") fragment into common-word lookalikes. Changed: the same fix path — a project-glossary `initial_prompt`, or a Piece-tier `large-v3` pass.
3. **`base` was enough for clean Kokoro narration sync**, deciding the page's open question on the Study model. On a 24 kHz mono Kokoro WAV (no noise, no accent, no reverb), `base` (~150 MB) gave monotonic word timing, a mean segment avg_logprob of −0.15, and end-of-audio within 1 s of true duration; word timing sat well inside the ±10 ms `manim-voiceover` needs at that length. Changed: `base` for clean text-to-speech round trips, `small` for accented or low-SNR sources, `large-v3` for Piece-tier published work and technical-vocabulary recovery.

- run · 2026-05-26 · Kokoro → Whisper round trip on the Kuramoto narration, study · taught items 1–3

## From the card check — 2026-11-14 — Kokoro's af_bella check read back, `base`, probe

Written by the session fixing the card; reviewed 2026-11-29 · no change: the IPA gotcha, the determinism strength and the card already carry item 4.

4. **Item 1's override example was ARPABET-style, and the IPA one round-trips.** Item 1 suggested `[Kuramoto](/k uw r ah m oh t oh/)`; Kokoro's ledger (item 6) found ARPABET garbles. With `[Kuramoto](/kˌuɹəmˈOtO/)` on the Kokoro side, `base` heard "Kuramoto" right; unoverridden, it heard "Kokoro" as "Kakoro" and "RNBO" as "R&B O". Two runs gave byte-identical JSON, 5.1 and 5.0 s for 13.5 s of audio. Changed: the round-trip gotcha's example, the determinism strength, and the card (`proofs/2026-11-14-card-check/`).

- run · 2026-11-14 · card check, Kokoro's af_bella check read back twice, probe · taught item 4

## From the test scroll — 2026-11-15 — rare words, base against large-v3-turbo, probe

Written by the session giving the sound Specialists their test scrolls; reviewed 2026-11-29 · items 5–6 moved Best used for, Not yet shown, Run, Speed and two gotchas.

5. **large-v3-turbo through mlx-whisper heard what `base` did not.** On one 13.6 s Kokoro sentence with no overrides, `base` heard "Curimodo" and "Kakoro" (2 of 32 words wrong, 18 s with load); turbo heard "Kurimoto" from the 64 kbps m4a (1 of 32, 8 s with load) and all 32 from the wav. Install: `uv venv --python 3.11 ~/.venvs/mlx-whisper && VIRTUAL_ENV=~/.venvs/mlx-whisper uv pip install mlx-whisper`, model `mlx-community/whisper-large-v3-turbo` (about 1.6 GB). Changed: nothing on the page yet; reviewed 2026-11-29 · turbo's one run on Best used for, Run and Speed; left open: whether turbo becomes the page's default, and whether a read-back should be done on the wav, not the m4a.
6. **The audio's encoding moves a rare word.** The same take read "Kuramoto" from the wav and "Kurimoto" from the m4a. A read-back that checks a pronunciation reads the uncompressed file. Changed: nothing yet.

- run · 2026-11-15 · rare words, base against large-v3-turbo (`proofs/2026-11-15-rare-words/`), probe · taught items 5–6
- from the zoom-out · 2026-11-15 · mlx-whisper with large-v3-turbo (tried, item 5); parakeet-mlx, default `mlx-community/parakeet-tdt-0.6b-v3`, `pip install -U parakeet-mlx` (https://pypi.org/project/parakeet-mlx/), reported fastest on an M4 by one third-party single run (https://github.com/anvanvan/mac-whisper-speedtest) · not tried · the Open ASR Leaderboard of 2026-11-09 per one secondary blog (https://thinkscribe.ai/en/blog/open-speech-recognition-models-2026): Nemotron 3.5 Transcribe, Qwen3-ASR 1.7B (MLX route exists), Granite Speech 5.0 · not checked against the leaderboard itself · not tried
- run · 2026-11-17 · Can a loop hold a bell (1 job: readback; `Enrichment/shop-round-2026-11/pieces/wavetable/`), study · a lesson is noted on the next line, reviewed 2026-11-29 · settled with the next line · by the bench
- from the bench · 2026-11-17 · readback · "Scene.add_sound is silently dropped after any animation served from the cache (renderer.skip_animations stays True), and a cached rerun advances the scene clock by asked time, not frames; render narrated scenes with --disable_caching and reset skip_animations before add_sound. manim-voiceover 0.4.0 held with a 40-line Kokoro speech service fed Kokoro's own word times; no Whisper needed for cues." · noted by wavetable maker · reviewed 2026-11-29 · Hands on: Kokoro's word times cued without me, once; the add_sound trap is Manim CE's, not mine
- run · 2026-11-17 · Can a loop hold a bell, second cut (1 job: readback; `Enrichment/shop-round-2026-11/pieces/wavetable/`), study · nothing new · by the bench
- heard by Loudon · 2026-11-26 · `Shop/Whisper/proofs/2026-11-15-rare-words/` · "it says 'Kurimoto'" · reviewed 2026-11-29 · quoted on Best used for and the Kokoro-side gotcha
- read · 2026-11-26 · Loudon on the rare-words proof: "it says 'Kurimoto'". So large-v3-turbo heard Kokoro correctly and the fault was the voice's, not the reader's: turbo is the better check on a name, and `base` let a wrong name pass. Proposed for the card: read back names with turbo. · by the session holding the Shop baton · reviewed 2026-11-29 · the voice's fault went on the gotcha; "read back names with turbo" not put on the card: one sentence, and turbo on the wav wrote Kuramoto
- taken up · 2026-11-26 · `Shop/Whisper/proofs/2026-11-15-rare-words/` · 850ff692 · ledger: he hears Kurimoto, so the voice was wrong and Whisper turbo heard it right · by the session holding the Shop baton
- run · 2026-11-29 · One walk through the palace, a 54 s film for the Walk Ceremony page (1 job: check; `Enrichment/shop-round-2026-11/pieces/walk/`), study · nothing new · by the bench
- run · 2026-11-29 · One walk through the palace, a 56 s film for the Walk Ceremony page (1 job: check; `Enrichment/shop-round-2026-11/pieces/walk/`), study · nothing new · by the bench
- run · 2026-11-29 · One walk through the palace, a 59 s film, second cut after a challenge (the first is in v1 (1 job: check; `Enrichment/shop-round-2026-11/pieces/walk/`), study · nothing new · by the bench
- from the Shop round · 2026-11-29 · `base` read "wavetable" as "wave table" and "route" as "root"; large-v3-turbo agreed on the second, so that one may be the voice's · found by the bell film's maker and the walk film's maker; carried by the Concierge from `Enrichment/shop-round-2026-11/findings.md` item 24; not checked by the Concierge · owed a review
- from the Shop round · 2026-11-29 · `base` dropped a short word ("a" in "back to a page") and invented speech in trailing silence: given 4.7 s of quiet at the end of a track it appended a sentence that is not in it. Trim the tail before a read-back. This bears on the Charter's "I refuse to invent words I didn't hear" · found by the walk film's maker; carried by the Concierge from `Enrichment/shop-round-2026-11/findings.md` item 25; not checked by the Concierge · owed a review
- from the Shop round · 2026-11-29 · My word times are loose: one sentence start was 1.1 s off when two sentences merged. Cross-correlation against the placed files proved where the voice sat; my times did not · found by the walk film's maker; carried by the Concierge from `Enrichment/shop-round-2026-11/findings.md` item 26; not checked by the Concierge · owed a review
