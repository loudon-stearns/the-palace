---
title: "Kokoro — tuning"
born: 2026-11-08
links:
  - target: "[[Kokoro]]"
    type: connects-to
    label: tuning-for
forward_vector: "I am the Kokoro page's record of what speaking text has taught it: a line for every job, and a numbered item when a job taught something, naming what changed because of it. The page keeps today's gotchas; I keep where each came from. Never prune what a real narration taught."
ledger: tuning
standards:
  for: "what narrating with Kokoro taught the Kokoro page"
  run: "one job through the Job Contract — a Sketch, Study or Piece — or a probe of the tool itself"
  line: "- run · <date> · <brief or probe>, <sketch | study | piece | probe> · nothing new | taught item N"
  read: "the last 40 lines with run lines set aside, plus every line not yet paid, before a Piece or a change to the pinned version"
  writes: "by hand, in the job's commit — the Maker at delivery, or the elder placing a reviewed proposal"
  merge: union
  kept: git
  trim: never
---

# Kokoro — tuning

What each job taught the Kokoro page. Each item names what the job showed and what changed because of it, if anything did. Newest last. The nine items are the page's dated gotchas, moved here on 2026-11-08 when the page's Gotchas became present-tense rules; seeded history carries no run lines, as FLUX's doesn't, except the 2026-05-26 line, the date the page's `last_tested` kept.

## From the first job — 2026-05-10 — speech rhythm and groove narration, Sketch tier

1. **The install failed on Python 3.13:** Kokoro's transitive deps reach `spacy → thinc → blis`, and the `blis` wheel build fails there with clang errors during the native compile. Python 3.12 has prebuilt wheels for the whole tree. Changed: a per-Specialist venv on Python 3.12 (§ Install).
2. **Voice IDs were checked against the catalog:** `af_heart` (the Sketch default, the README's warm default), `af_bella` (Study; in the catalog, not yet tested at that tier), `af_nicole`, and the rest of the published catalog as of `kokoro` 0.9.4. There is no `af_default`. Changed: the tier defaults name real IDs.
3. **Output is 24 kHz mono natively and is not configurable below.** Changed: when 16 kHz is genuinely needed for video sync, resample with `ffmpeg -ar 16000` in the Maker's delivery pipeline, not inside Kokoro.
4. **The API surface is `KPipeline`, not a CLI.** `KPipeline(lang_code='a')(text, voice=..., speed=...)` is a generator yielding `(graphemes, phonemes, audio)` per chunk. Changed: the Maker dispatches a small Python script that imports `KPipeline` and concatenates the per-chunk audio, with optional inter-sentence silence, before writing the WAV.
5. **Audio comes back as `numpy.ndarray` or `torch.Tensor` depending on the version.** Changed: convert defensively, `audio.detach().cpu().numpy() if hasattr(audio, 'detach') else np.asarray(audio)`; `speech-rhythm-and-groove-narration.py` holds the working pattern.

## From the Study re-render — 2026-05-26 — speech rhythm and groove narration, Study tier

6. **misaki's phoneme overrides are IPA, not ARPABET.** Kokoro 0.9.4 ships the misaki G2P front-end; the page's `[word](/HH AH/)` example reads as ARPABET, but misaki's language is IPA-like (`ə`, `ɹ`, `ʌ`, `ɛ`, stress `ˈ` `ˌ`, plus shorthand `O` for /oʊ/ and `A` for /eɪ/). Passing ARPABET, as in `[word](/K UH R AH M OW T OW/)`, left the string in the phoneme stream literally, and Kokoro tried to voice the spelled-out letters: garbled audio. Changed: pass real IPA. The working Kuramoto override is `[Kuramoto](/kˌuɹəmˈOtO/)`; probe any unfamiliar word with `from misaki import en; en.G2P()(word)[0]`.
7. **A bare variable letter in prose ran into the next word.** "The coupling constant K is phrasing density" read K into "is" without a breath. Loudon, at the first sync-arriving review: *"whenever you have a voiceover that includes a variable like K, more pause is needed before the variable name for it to sound like natural speech."* Changed: commas around the letter ("The coupling constant, K, is…") give misaki a prosody boundary on each side; em-dashes (`-- K --`) work too but read less naturally. The fix lives in the input text, not in phoneme overrides.
8. **`pyloudnorm` alone could not hit the Study spec.** Raw output (af_heart, 24 kHz mono, default speed) lands near −25.6 LUFS with a crest factor high enough that gaining up to −16 LUFS pushes peaks above −1 dBTP; `pyloudnorm` only shifts gain, so its true-peak clamp pulled the result back to ≈−22 LUFS, a `spec_miss`. Changed: two-pass ffmpeg `loudnorm` — pass 1 measures `input_i / input_tp / input_lra / input_thresh / target_offset`, pass 2 applies them as `measured_*` with `linear=true`. Its built-in true-peak limiter lands within ~0.1 LUFS of target while holding TP ≤ −1 dBTP. Reference: `Kuramoto Coupling/speech-rhythm-and-groove-narration-study.py`.
9. **The Self-Check's `spec_miss` outside ±0.5 LUFS was verified for the first time.** The first Study render landed at −22.36 LUFS (single-pass `pyloudnorm` at the TP clamp) and the script returned `status: spec_miss` correctly. Changed: the assertion is verified, and the check gains a ~0.1 dB rounding tolerance on the true-peak ceiling so a delivered TP printed as exactly `-1.00 dBTP` is not flagged when the underlying value sits microscopically above it.
- run · 2026-05-26 · speech rhythm and groove narration, study · taught items 6, 7, 8, 9

## From the card check — 2026-11-14 — af_bella, Study, probe

Written by the session fixing the card; reviewed 2026-11-29 · no change: the 2026-11-14 card check already carried item 10 to the page.

10. **A bare `en.G2P()` is no probe for a rare word.** Item 6's way to get canonical phonemes, `from misaki import en; en.G2P()(word)[0]`, returned `❓` for Kuramoto: without a fallback it has nothing for words outside its lexicon, which are the words an override is for. `KPipeline` yields the phonemes it actually used, per chunk. The same check found RNBO read letter by letter (`ˌɑɹˌɛnbˌiˈO`), and af_bella, the Study default, rendering cleanly to −16.0 LUFS, −1.0 dBTP (not yet heard). Changed: the pronunciation gotcha, the RNBO open question, the Study tier, and the Capabilities example, which was ARPABET (`proofs/2026-11-14-card-check/`).

- run · 2026-11-14 · card check, three sentences in af_bella with RNBO and an overridden Kuramoto, study · taught item 10

## From the test scroll — 2026-11-15 — RNBO three ways, study

Written by the session giving the sound Specialists their test scrolls; reviewed 2026-11-29 · item 11 into Not yet shown (byte-identical), item 12 into the pronunciation gotcha.

11. **Two renders of one sentence in one process are not the same samples.** "The patch is written in RNBO, then exported from RNBO to a plugin" in af_bella, twice: the same length (5.83 s), different samples, the largest difference 0.12 of full scale. The card already says byte-identical output is not shown; this says by how much, inside one process. Whether the difference can be heard was not checked. Changed: nothing on the page yet; the card's test stands, now measured.
12. **A hand-written pronunciation of RNBO takes, both ways.** `[RNBO](/ɹˈɛnbO/)` and `[RNBO](/ɹˈɪnbO/)` came through the pipeline's phonemes exactly as written; left alone, misaki spells it `ˌɑɹˌɛnbˌiˈO`. Which one Loudon says is his ear's; the three takes are on the scroll. Changed: nothing yet.

- run · 2026-11-15 · RNBO three ways and a determinism check (`proofs/2026-11-15-rnbo-three-ways/rnbo.py`), af_bella, study · taught items 11–12 · unheard
- from the zoom-out · 2026-11-15 · no new Kokoro model: v1.0 (2025-01-27) is still the newest on https://huggingface.co/hexgrad/Kokoro-82M; kokoro-onnx 0.5.0 (2026-01-30, per a PyPI mirror) and mlx-audio 0.5.7 (2026-09-28, per a PyPI mirror; https://github.com/Blaizzy/mlx-audio) are other routes to the same model; rivals that run on a Mac through mlx-audio, per two 2026 blog round-ups (murmurtts.com, tryspeakeasy.io): Chatterbox (MIT, voice cloning), Qwen3-TTS (Apache-2.0), Dia 1.6B · not tried · reviewed 2026-11-29 · a blind pair against a rival into Not yet shown: a blind pair, Kokoro against one rival, is on the scroll's test list
- run · 2026-11-17 · Can a loop hold a bell (2 jobs: narration, film-vo; `Enrichment/shop-round-2026-11/pieces/wavetable/`), study · a lesson is noted on the next line, reviewed 2026-11-29 · no change: a run line; its lesson is settled on the next line · by the bench
- from the bench · 2026-11-17 · narration, film-vo · "Scene.add_sound is silently dropped after any animation served from the cache (renderer.skip_animations stays True), and a cached rerun advances the scene clock by asked time, not frames; render narrated scenes with --disable_caching and reset skip_animations before add_sound. manim-voiceover 0.4.0 held with a 40-line Kokoro speech service fed Kokoro's own word times; no Whisper needed for cues." · noted by wavetable maker · reviewed 2026-11-29 · Hands on: my word timings cue Manim; the add_sound trap is Manim's own, already on its ledger
- run · 2026-11-17 · Can a loop hold a bell, second cut (1 job: narration; `Enrichment/shop-round-2026-11/pieces/wavetable/`), study · a lesson is noted on the next line, reviewed 2026-11-29 · no change: a run line; its lesson is settled on the next line · by the bench
- from the bench · 2026-11-17 · narration · "ffmpeg's two-pass loudnorm left a 2.95 s sentence at -17.1 LUFS in 'linear' mode while its four longer neighbours reached -16.0 to -16.2 in 'dynamic' mode: on a clip under about 3 s, check the output figure, do not trust the target." · noted by wavetable maker · reviewed 2026-11-29 · a new loudnorm gotcha: read the output figure on a short clip
- run · 2026-11-17 · the second light enrichment round (1 job: two-commas; `Enrichment/light-round-2026-11-2/pieces/Kokoro/`), study · a lesson is noted on the next line, reviewed 2026-11-29 · no change: a run line; its lesson is settled on the next line · by the bench
- from the bench · 2026-11-17 · two-commas · "ffmpeg loudnorm asked for linear=true came back 'dynamic' on a 11.4 s Kokoro read (raw -25.76 LUFS, -6.95 dBTP; -16 LUFS needs 9.8 dB, which would put the true peak near +2.8): dynamic mode lifted the quiet between words, and a 140 ms pause measured on the raw take was 110 ms after it (40 dB cutoff). Check normalization_type in pass 2's JSON, and measure any timing claim after loudness, not before." · noted by Kokoro maker · reviewed 2026-11-29 · a new loudnorm gotcha: check normalization_type, measure timing after loudness
- run · 2026-11-17 · the second light enrichment round (1 job: two-commas-remake; `Enrichment/light-round-2026-11-2/pieces/Kokoro/`), study · a lesson is noted on the next line, reviewed 2026-11-29 · no change: a run line; its lesson is settled on the next line · by the bench
- from the bench · 2026-11-17 · two-commas-remake · "A past Kokoro take's word timings can be recovered by re-rendering its own script: the two 2026-05-26 Kuramoto paragraphs (af_heart, 0.25 s between chunks, then loudnorm) came back the same length to the sample (36.475 and 36.375 s), at zero lag, with a linear 10 ms envelope correlation of 0.986 against the files in git; KPipeline's tokens then place each word on the take that was actually heard." · noted by Kokoro maker · reviewed 2026-11-29 · a new gotcha: re-render a heard take to time it
- run · 2026-11-17 · the second light enrichment round (1 job: two-commas-remake; `Enrichment/light-round-2026-11-2/pieces/Kokoro/`), study · nothing new · by the bench
- heard and seen by Loudon · 2026-11-25 · `Enrichment/light-round-2026-11-2/pieces/Kokoro/` · "note two-commas.m4a: In this audio file, the better way to say it is the second version, with more space." · reviewed 2026-11-29 · the commas gotcha: Loudon's preference, once
- heard and seen by Loudon · 2026-11-25 · `test-2026-11-15-beats-teaching-clip` · "it works well as it is. · pick beats-teaching-clip.mp4" · reviewed 2026-11-29 · Best used for: the beats clip, seen and heard once
- heard by Loudon · 2026-11-25 · `Shop/Kokoro/proofs/2026-11-15-rnbo-three-ways/` · "none of these are right, it should be 'rainbow' like the colorful arc in the sky" · reviewed 2026-11-29 · RNBO out of Not yet shown and the open question answered, with the 2026-11-26 line
- read · 2026-11-25 · Loudon's answers, for the review. RNBO: "none of these are right, it should be 'rainbow' like the colorful arc in the sky". A take saying it that way is on the scroll (`proofs/2026-11-15-rnbo-three-ways/rnbo-rainbow.m4a`, phonemes `ɹˈAnbˌO`), unheard. Proposed for the card's pronunciation list once he confirms: RNBO is written `[RNBO](/ɹˈAnbˌO/)`. The beats clip made with Manim and ffmpeg: "it works well as it is." On two-commas, from the light round: "the better way to say it is the second version, with more space." · by the session holding the Shop baton · reviewed 2026-11-29 · RNBO into the pronunciation gotcha and the open question; two-commas and beats settled on their own lines
- read · 2026-11-26 · Loudon, on Whisper's rare-words proof: "it says 'Kurimoto'". Unaided, I say Kuramoto wrong. The fix is already on the page, `[Kuramoto](/kˌuɹəmˈOtO/)`; what changes is that it is needed every time, not only when someone thinks of it. Proposed for the card: a short list of words always written with their pronunciation (Kuramoto; RNBO once he confirms "rainbow"), checked by a script before a render. · by the session holding the Shop baton · reviewed 2026-11-29 · a new pronunciation gotcha for Kuramoto and RNBO; the pre-render check script is a follow-up
- heard by Loudon · 2026-11-26 · `Shop/Kokoro/proofs/2026-11-15-rnbo-three-ways/` · "perfect." · reviewed 2026-11-29 · RNBO into the pronunciation gotcha, out of Not yet shown
- read · 2026-11-26 · Loudon on RNBO said as rainbow: "perfect." Settled: RNBO is written `[RNBO](/ɹˈAnbˌO/)` in any script I read. Proposed for the card's pronunciation list, beside Kuramoto. · by the session holding the Shop baton · reviewed 2026-11-29 · RNBO into the pronunciation gotcha, beside Kuramoto
- taken up · 2026-11-26 · `Shop/Kokoro/proofs/2026-11-15-rnbo-three-ways/` · ad9b5aae · rainbow recorded on the ledger as how RNBO is said, for the card's review · by the session holding the Shop baton
- taken up · 2026-11-26 · `Enrichment/light-round-2026-11-2/pieces/Kokoro/` · c19cbafd · the roomier second reading of the two-commas line recorded on the ledger for the card's review · by the session holding the Shop baton
- taken up · 2026-11-26 · `test-2026-11-15-beats-teaching-clip` · c19cbafd · the clip stands as it is; recorded on the ledger, and it covers the same clip on Manim's and ffmpeg's scrolls · by the session holding the Shop baton
- taken up · 2026-11-26 · `Shop/Kokoro/proofs/2026-11-15-rnbo-three-ways/` · c19cbafd · a new take saying RNBO as rainbow was made and put on the scroll, which he then heard and passed · by the session holding the Shop baton
