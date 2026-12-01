---
title: "Drawn SVG — tuning"
born: 2026-11-15
links:
  - target: "[[Drawn SVG]]"
    type: connects-to
    label: tuning-for
forward_vector: "I am the Drawn SVG page's record of what drawing by hand has taught it: a line for every job, and a numbered item when a job taught something, naming what changed because of it. The page keeps today's gotchas; I keep where each came from. Never prune what a real drawing taught."
ledger: tuning
standards:
  for: "what drawing SVG from a script taught the Drawn SVG page"
  run: "one figure or set of figures made through the Job Contract, or a probe of a route (a renderer, an animation, a plate)"
  line: "- run · <date> · <brief or probe>, <sketch | study | piece | probe> · nothing new | taught item N"
  read: "the last 40 lines with run lines set aside, plus every line not yet paid, before a Piece"
  writes: "by hand, in the job's commit — the Maker at delivery, or the elder placing a reviewed proposal"
  merge: union
  kept: git
  trim: never
---

# Drawn SVG — tuning

What each drawing taught the Drawn SVG page. Each item names what the job showed and what changed because of it, if anything did. Newest last. Items 1 to 6 are the house rules the light round of 2026-11 and the hook pilot's makers learned before the page existed, carried in from draft two of [[The Shop — sketch — the hand's pages]], where each is sourced to [[The Shop — sketch — discovery walk 2026-11-14]]. Seeded history carries no run lines.

## Carried in at birth — the light round of 2026-11 and the hook pilot

1. **Text overflowing or overlapping at band width was the commonest layout fault.** Changed: look at a figure at the size it will be shown.
2. **An unescaped `&` in a title shipped invalid SVG once.** Changed: escape `&` and `<` in every title and label.
3. **A naive frontmatter pattern miscounted pages by one.** Changed: parse frontmatter with a YAML reader when a figure counts pages.
4. **Nearly every fault the challengers found was a caption claiming more than the piece shows.** Changed: a caption states the claim and says what is real and what is a choice.
5. **A count without its source could not be checked.** Changed: a count names its source file and its date, in the figure.
6. **The dvisvgm route from PDF is broken on this Mac** (Ghostscript 10.07; [[LaTeX — tuning]] item 2). Changed: `sips` for SVG to PNG.

## From the split-way test and the birth — 2026-11-15

7. **The copied Drafting Table colours still match the system, and the fonts are a stack, not a file.** *Reviewed 2026-11-29 · no change: the Wears line already says the values matched and are copied, not linked. Written by the shop-tests-image session outside a ledger review.* The seven hex values on `Enrichment/light-round-2026-11/lib.py` line 10 (and the same line in `make-sound-images.py`, `make-figures*.py`, `make-sounds-2.py`) are paper `#f0eee5` = `--ground-000`, `#1a1916` = `--ink`, `#3a3a35` = `--ink-2`, `#6a6862` = `--ink-3`, `#b8b09a` = `--rule`, `#c8261a` = `--accent` and `--source-measure`, `#dcd9ca` = `--ground-200`, all in `_ops/drafting-table/design-system/colors_and_type.css`, whose last change was 2026-10-21. The SVG font stack (`'JetBrains Mono','IBM Plex Mono',ui-monospace,Menlo,monospace`) follows the system's `--font-mono` but drops `'SF Mono'` and adds `ui-monospace`; `lib.py`'s PIL sheets use Menlo, not JetBrains Mono. Changed: the card's Wears line says the values matched on this date and are copied, not linked.
8. **A diagram drawn over the busiest part of a generated plate reads poorly; over a quiet part, with a thin dark veil, it reads.** *Reviewed 2026-11-29 · no change: the veil gotcha stands as the maker's; Loudon's pick of the split moved the card through the 2026-11-29 seen line.* The fireflies split piece first sat the dials over the band of lights and was moved down to the dark water, with a 28% veil (`Shop/FLUX (Hugging Face)/proofs/2026-11-15-split-way/split.py`). Headless Chrome rasterised an SVG with a base64 plate inside it correctly; `sips` was not tried on it. Nobody but its maker has seen it. Changed: a gotcha on the page.
- run · 2026-11-15 · own hero and icon, drawn (`proofs/2026-11-15-own-face/face.py`), sketch · nothing new
- run · 2026-11-15 · split-way fireflies test, the drawn half and the all-drawn piece (`Shop/FLUX (Hugging Face)/proofs/2026-11-15-split-way/`), probe · taught items 7, 8
- run · 2026-11-17 · the second light enrichment round, fifty pieces (1 job: one-drop-a-second; `Enrichment/light-round-2026-11-2/pieces/Stable Audio Open/`), sketch · nothing new · by the bench
- run · 2026-11-17 · the second light enrichment round (1 job: one-rule-two-grounds; `Enrichment/light-round-2026-11-2/pieces/Like Water/`), sketch · nothing new · by the bench
- run · 2026-11-17 · the second light enrichment round (1 job: upstream; `Enrichment/light-round-2026-11-2/pieces/Search Before You Build/`), sketch · nothing new · by the bench
- run · 2026-11-17 · the second light enrichment round (1 job: every-door; `Enrichment/light-round-2026-11-2/pieces/Walk Ceremony/`), sketch · nothing new · by the bench
- run · 2026-11-17 · the second light enrichment round, fifty pieces (1 job: one-drop-a-second; `Enrichment/light-round-2026-11-2/pieces/Stable Audio Open/`), sketch · a lesson is noted on the next line, reviewed 2026-11-29 · no change: as the next line · by the bench
- from the bench · 2026-11-17 · one-drop-a-second · "The 2026-11-14 drip prompt at seed 1935, re-rendered 2026-11-17 on MPS, gave the same 40 onsets in 26 s by takes.py's detector, and the same single-drop seed (1935) was chosen by third.py's cut rule; the rate is still not held (its first 10 s: onsets 0.2 to 1.3 s apart, in bursts)." · noted by SAO light maker · reviewed 2026-11-29 · no change: the drip's rate is Stable Audio Open's, not drawing
- run · 2026-11-17 · the second light enrichment round, fifty pieces (1 job: one-drop-a-second; `Enrichment/light-round-2026-11-2/pieces/Stable Audio Open/`), sketch · nothing new · by the bench
- run · 2026-11-17 · the second light enrichment round (1 job: one-rule-two-grounds; `Enrichment/light-round-2026-11-2/pieces/Like Water/`), sketch · nothing new · by the bench
- run · 2026-11-17 · the second light enrichment round (1 job: one-rule-two-grounds; `Enrichment/light-round-2026-11-2/pieces/Like Water/`), sketch · nothing new · by the bench
- run · 2026-11-17 · the second light enrichment round (1 job: one-knock-five-rooms; `Enrichment/light-round-2026-11-2/pieces/Mycelial Reverb/`), sketch · a lesson is noted on the next line, reviewed 2026-11-29 · no change: as the next line · by the bench
- from the bench · 2026-11-17 · one-knock-five-rooms · "A project's own instrument cannot be named in a chain: the bench refuses anything not on the roster unless it starts with hand, so Mycelial Reverb's engine (Algorithm.h) had to go as a hand link and gets no ledger line of its own" · noted by mycelial maker · reviewed 2026-11-29 · no change: the bench's roster rule, not drawing
- run · 2026-11-17 · the second light enrichment round (1 job: one-step; `Enrichment/light-round-2026-11-2/pieces/Walk Ceremony/`), sketch · a lesson is noted on the next line, reviewed 2026-11-29 · as the next line · by the bench
- from the bench · 2026-11-17 · one-step · "A page's own icons, embedded as data URIs, make a link diagram read as pages rather than nodes; check every quoted phrase against its source file in the script so a caption cannot drift from the page" · noted by walk-ceremony maker · reviewed 2026-11-29 · a gotcha: check quoted phrases against their source; icons as data URIs, the maker's read
- run · 2026-11-17 · the second light enrichment round, fifty pieces (1 job: one-drop-a-second; `Enrichment/light-round-2026-11-2/pieces/Stable Audio Open/`), sketch · nothing new · by the bench
- run · 2026-11-17 · the second light enrichment round (1 job: same-miss; `Enrichment/light-round-2026-11-2/pieces/Search Before You Build/`), sketch · a lesson is noted on the next line, reviewed 2026-11-29 · as the next line · by the bench
- from the bench · 2026-11-17 · same-miss · "A count over the palace's code must search every spelling: the bracket written with spaces (min(dists) * 0.82) was missed in round one, and so was its first file." · noted by sbyb-maker · reviewed 2026-11-29 · a gotcha: a count over code searches every spelling
- run · 2026-11-17 · the second light enrichment round (1 job: one-knock-five-rooms-picture; `Enrichment/light-round-2026-11-2/pieces/Mycelial Reverb/`), sketch · nothing new · by the bench
- run · 2026-11-17 · the second light enrichment round (1 job: same-miss; `Enrichment/light-round-2026-11-2/pieces/Search Before You Build/`), sketch · nothing new · by the bench
- run · 2026-11-17 · the second light enrichment round (1 job: same-miss; `Enrichment/light-round-2026-11-2/pieces/Search Before You Build/`), sketch · nothing new · by the bench
- run · 2026-11-17 · the second light enrichment round (2 jobs: one-knock-five-rooms, one-knock-five-rooms-picture; `Enrichment/light-round-2026-11-2/pieces/Mycelial Reverb/`), sketch · nothing new · by the bench
- correction · 2026-11-17 · the bench line above for one-drop-a-second says onsets "0.2 to 1.3 s apart"; the measurement is gaps of 0.04 to 1.34 s. The same correction is on [[Stable Audio Open — tuning]], where the lesson belongs. · by the Concierge
- note · 2026-11-17 · reading the twenty lines above from the second light round: they are five pieces, not twenty. A job run again leaves a line each time (one-drop-a-second four, one-rule-two-grounds three, same-miss three), and the bench copies a maker's lesson to every Specialist in the chain, so two of the four lessons here are not about drawing: the drip's rate is Stable Audio Open's, and the refused instrument is the bench's. The two that are this page's: a page's own icons as data URIs make a link diagram read as pages; and check every quoted phrase against its source in the script. The jobs every-door and upstream are first versions their challengers sent back; they stay in the workshop and were not placed. · by the Concierge
- run · 2026-11-17 · the second light enrichment round (1 job: words-wait; `Enrichment/light-round-2026-11-2/pieces/Deposit Ceremony/`), sketch · nothing new · by the bench
- run · 2026-11-17 · the second light enrichment round (1 job: met-on-paper; `Enrichment/light-round-2026-11-2/pieces/Marcus Aurelius/`), sketch · nothing new · by the bench
- run · 2026-11-17 · the second light enrichment round (1 job: met-on-paper; `Enrichment/light-round-2026-11-2/pieces/Marcus Aurelius/`), sketch · nothing new · by the bench
- run · 2026-11-17 · the second light enrichment round (1 job: two-commas; `Enrichment/light-round-2026-11-2/pieces/Kokoro/`), study · a lesson is noted on the next line, reviewed 2026-11-29 · no change: as the next line · by the bench
- from the bench · 2026-11-17 · two-commas · "ffmpeg loudnorm asked for linear=true came back 'dynamic' on a 11.4 s Kokoro read (raw -25.76 LUFS, -6.95 dBTP; -16 LUFS needs 9.8 dB, which would put the true peak near +2.8): dynamic mode lifted the quiet between words, and a 140 ms pause measured on the raw take was 110 ms after it (40 dB cutoff). Check normalization_type in pass 2's JSON, and measure any timing claim after loudness, not before." · noted by Kokoro maker · reviewed 2026-11-29 · no change: ffmpeg's loudnorm lesson, not drawing
- run · 2026-11-17 · the second light enrichment round (1 job: placed-before-read; `Enrichment/light-round-2026-11-2/pieces/Deposit Ceremony/`), sketch · nothing new · by the bench
- run · 2026-11-17 · the second light enrichment round (1 job: placed-before-read; `Enrichment/light-round-2026-11-2/pieces/Deposit Ceremony/`), sketch · nothing new · by the bench
- run · 2026-11-17 · the second light enrichment round (1 job: tear-at-the-edge; `Enrichment/light-round-2026-11-2/pieces/Animate the Background/`), sketch · nothing new · by the bench
- run · 2026-11-17 · the second light enrichment round (1 job: met-on-paper-2; `Enrichment/light-round-2026-11-2/pieces/Marcus Aurelius/`), sketch · nothing new · by the bench
- run · 2026-11-17 · the second light enrichment round (1 job: met-on-paper-2; `Enrichment/light-round-2026-11-2/pieces/Marcus Aurelius/`), sketch · nothing new · by the bench
- run · 2026-11-17 · the second light enrichment round (1 job: two-commas-remake; `Enrichment/light-round-2026-11-2/pieces/Kokoro/`), study · a lesson is noted on the next line, reviewed 2026-11-29 · no change: as the next line · by the bench
- from the bench · 2026-11-17 · two-commas-remake · "A past Kokoro take's word timings can be recovered by re-rendering its own script: the two 2026-05-26 Kuramoto paragraphs (af_heart, 0.25 s between chunks, then loudnorm) came back the same length to the sample (36.475 and 36.375 s), at zero lag, with a linear 10 ms envelope correlation of 0.986 against the files in git; KPipeline's tokens then place each word on the take that was actually heard." · noted by Kokoro maker · reviewed 2026-11-29 · no change: Kokoro's re-render lesson, not drawing
- run · 2026-11-17 · the second light enrichment round (1 job: tear-at-the-edge; `Enrichment/light-round-2026-11-2/pieces/Animate the Background/`), sketch · nothing new · by the bench
- run · 2026-11-17 · the second light enrichment round (1 job: two-commas-remake; `Enrichment/light-round-2026-11-2/pieces/Kokoro/`), study · nothing new · by the bench
- run · 2026-11-17 · the second light enrichment round (1 job: tear-at-the-edge; `Enrichment/light-round-2026-11-2/pieces/Animate the Background/`), sketch · nothing new · by the bench
- note · 2026-11-17 · reading the fifteen lines above from the second light round's second five: they are four pieces. Three are placed as proposals (Marcus Aurelius, Kokoro, Animate the Background); Deposit Ceremony's is finished and held in the workshop for Loudon's word. The jobs met-on-paper and words-wait are first versions their challengers sent back. Neither lesson here is about drawing: both are the Kokoro maker's, one for ffmpeg and one for Kokoro, copied by the bench to every Specialist in the chain. · by the Concierge
- seen by Loudon · 2026-11-29 · `birth-2026-11-15` · "yes" · reviewed 2026-11-29 · the italic note records his yes to my face; no card line moved
- seen by Loudon · 2026-11-29 · `Shop/FLUX (Hugging Face)/proofs/2026-11-15-split-way/` · "The split version is the best aesthetically, but I would push to have the firefiles added by code so that they could be random on the left and coupled on the right. We don't need to try this, but it shows that creative ways of overlapping code and generation is best, also, we can go deeper with this by using code to create a structural reference and generating with the reference, then placing code based images on dop of that. · pick split.png" · reviewed 2026-11-29 · Best used for: the split seen and picked once; Not yet shown: reading, the drawn pond, the structural-reference recipe
- read · 2026-11-29 · the birth face · 'yes', the face says what the Specialist is · by the session holding the Shop baton · reviewed 2026-11-29 · no change beyond the seen line's
- read · 2026-11-29 · one piece three ways · the split (generated plate, drawn diagram over it) is the best aesthetically, his pick. He would have the fireflies placed by code, random on the left and coupled on the right; 'We don't need to try this'. The larger lesson in his words: creative overlaps of code and generation are best, and it goes deeper by using code to make a structural reference, generating against that reference, then placing code-made images on top. That last is a three-layer recipe for the Maker's decision tree, not for this card alone · by the session holding the Shop baton · reviewed 2026-11-29 · the unanswered parts kept in Not yet shown; the recipe left for the Maker
- taken up · 2026-11-29 · `birth-2026-11-15` · 2fb17ab7 · ledger: the face says what the Specialist is · by the session holding the Shop baton
- taken up · 2026-11-29 · `Shop/FLUX (Hugging Face)/proofs/2026-11-15-split-way/` · 2fb17ab7 · ledger: the split is his pick; code and generation overlapped, with a code-made structural reference, is the recipe he names · by the session holding the Shop baton
- run · 2026-11-29 · the second light enrichment round (1 job: time-not-motion; `Enrichment/light-round-2026-11-2/pieces/Comic and Cinema — Two Ways of Seeing/`), sketch · nothing new · by the bench
- run · 2026-11-29 · the second light enrichment round (1 job: one-character-three-times; `Enrichment/light-round-2026-11-2/pieces/Lao Tzu/`), sketch · nothing new · by the bench
- run · 2026-11-29 · the second light enrichment round (1 job: four-zones; `Enrichment/light-round-2026-11-2/pieces/The Scroll/`), sketch · nothing new · by the bench
- run · 2026-11-29 · the second light enrichment round (1 job: clock-not-motion; `Enrichment/light-round-2026-11-2/pieces/Comic and Cinema — Two Ways of Seeing/`), sketch · nothing new · by the bench
- run · 2026-11-29 · the second light enrichment round (1 job: one-card-whole; `Enrichment/light-round-2026-11-2/pieces/Preset Oracle/`), sketch · nothing new · by the bench
- run · 2026-11-29 · the second light enrichment round (1 job: one-character-three-times-v2; `Enrichment/light-round-2026-11-2/pieces/Lao Tzu/`), sketch · nothing new · by the bench
- run · 2026-11-29 · the second light enrichment round (1 job: one-character-three-times-v2; `Enrichment/light-round-2026-11-2/pieces/Lao Tzu/`), sketch · nothing new · by the bench
- run · 2026-11-29 · the second light enrichment round (1 job: one-card-whole-remake; `Enrichment/light-round-2026-11-2/pieces/Preset Oracle/`), sketch · nothing new · by the bench
- run · 2026-11-29 · the second light enrichment round (1 job: four-zones-v2; `Enrichment/light-round-2026-11-2/pieces/The Scroll/`), sketch · nothing new · by the bench
- run · 2026-11-29 · the second light enrichment round (1 job: words-already-there; `Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/`), sketch · nothing new · by the bench
- run · 2026-11-29 · the second light enrichment round (1 job: four-zones-v2; `Enrichment/light-round-2026-11-2/pieces/The Scroll/`), sketch · nothing new · by the bench
- run · 2026-11-29 · the second light enrichment round (2 jobs: words-already-there, what-the-block-held; `Enrichment/light-round-2026-11-2/pieces/Blocked, Not Prompted/`), sketch · nothing new · by the bench
- run · 2026-11-30 · the second light enrichment round (1 job: the-bright-line; `Enrichment/light-round-2026-11-2/pieces/Wavetable Scanner/`), sketch · nothing new · by the bench
- run · 2026-11-30 · the second light enrichment round (1 job: notes-against-controls; `Enrichment/light-round-2026-11-2/pieces/Review Layer/`), sketch · nothing new · by the bench
- run · 2026-11-30 · the second light enrichment round (1 job: notes-against-controls; `Enrichment/light-round-2026-11-2/pieces/Review Layer/`), sketch · nothing new · by the bench
- run · 2026-11-30 · the second light enrichment round (1 job: the-reckoning; `Enrichment/light-round-2026-11-2/pieces/Seneca/`), sketch · nothing new · by the bench
- run · 2026-11-30 · the second light enrichment round (1 job: the-reckoning; `Enrichment/light-round-2026-11-2/pieces/Seneca/`), sketch · nothing new · by the bench
- run · 2026-11-30 · the second light enrichment round (1 job: eight-tests; `Enrichment/light-round-2026-11-2/pieces/Steer the Generator/`), sketch · nothing new · by the bench
- run · 2026-11-30 · the second light enrichment round (1 job: eight-tests; `Enrichment/light-round-2026-11-2/pieces/Steer the Generator/`), sketch · nothing new · by the bench
- run · 2026-11-30 · the second light enrichment round (1 job: notes-against-controls-v2; `Enrichment/light-round-2026-11-2/pieces/Review Layer/`), sketch · nothing new · by the bench
- run · 2026-11-30 · the second light enrichment round (1 job: notes-against-controls-v2; `Enrichment/light-round-2026-11-2/pieces/Review Layer/`), sketch · nothing new · by the bench
- run · 2026-11-30 · the second light enrichment round (1 job: the-reckoning-2; `Enrichment/light-round-2026-11-2/pieces/Seneca/`), sketch · nothing new · by the bench
- run · 2026-11-30 · the second light enrichment round (1 job: the-current-waveform-line; `Enrichment/light-round-2026-11-2/pieces/Wavetable Scanner/`), sketch · nothing new · by the bench
- run · 2026-11-30 · the second light enrichment round (1 job: the-reckoning-2; `Enrichment/light-round-2026-11-2/pieces/Seneca/`), sketch · nothing new · by the bench
- run · 2026-11-30 · the second light enrichment round (1 job: one-clear-lead; `Enrichment/light-round-2026-11-2/pieces/Steer the Generator/`), sketch · nothing new · by the bench
- run · 2026-12-01 · the second light enrichment round (1 job: where-the-lead-lives; `Enrichment/light-round-2026-11-2/pieces/Steer the Generator/`), sketch · nothing new · by the bench
