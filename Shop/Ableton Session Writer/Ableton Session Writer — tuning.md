---
title: "Ableton Session Writer — tuning"
born: 2026-11-14
links:
  - target: "[[Ableton Session Writer]]"
    type: connects-to
    label: tuning-for
forward_vector: "I am the Ableton Session Writer page's record of what writing Live Sets has taught it: a line for every Set written, and a numbered item when one taught something, naming what changed because of it. The page keeps today's gotchas; I keep where each came from."
ledger: tuning
standards:
  for: "what writing Live Sets taught the Ableton Session Writer page"
  run: "one Set written and checked, with or without opening it in Live"
  line: "- run · <date> · <what the Set was for>, <plugin | library> · nothing new | taught item N"
  read: "the last 40 lines with run lines set aside, plus every line not yet paid, before a first job of a new kind or a change to the writer"
  writes: "by hand, in the job's commit — the Maker at delivery, or the elder placing a reviewed proposal"
  merge: union
  kept: git
  trim: never
---

# Ableton Session Writer — tuning

What writing Sets taught the Ableton Session Writer page. Newest last. The ledger starts on 2026-11-14; the 2026-10-21 probe and first job, and the 2026-10-24 fader gotcha from the Splice Instrument Forge, are on the page with their dates and in `Shopkeeper/probes/2026-10-20-ableton-session/probe-report.md`.

## From the card check — 2026-11-14 — Tear and Heal rewritten, library

Written by the session fixing the card; reviewed 2026-11-29 · no change: item 1's gotcha, Not yet shown, Speed, Known gaps, Test suite and First job were already on the page from 2026-11-14.

1. **A library Set outlives only the renders it points at.** `check` on the probe's `out/Tear and Heal.als` found all 240 samples missing: their absolute paths name a `gsl-instruments` worktree that has since been removed. Rewritten against the main checkout's renders, the Set found every sample, in 0.35 s to write and 0.12 s to check; every track still opens at −12 dB (Volume 0.251), the 2026-10-24 gotcha, still not fixed in the writer. Not opened in Live. Changed: a gotcha, Known gaps, the Test suite, First job's next step, and the card (`proofs/2026-11-14-card-check/`).

- run · 2026-11-14 · Tear and Heal for the card check, library · taught item 1

## From the test scroll — 2026-11-15

Written by the session giving the sound Specialists their test scrolls; reviewed 2026-11-29 · see the line below. Nothing was run: every open test needs Live, which is Loudon's to open. The tests are on the scroll.

- run · 2026-11-17 · One piece for Generative Sample Libraries (1 job: live-set; `Enrichment/shop-round-2026-11/pieces/flute/`), sketch · nothing new · by the bench
- from the zoom-out · 2026-11-15 · Live 12.4.16 (2026-10-30) is the newest stable release; its notes give no .als format change, but 12.4 renames Erosion to "Erosion Legacy" and 12.3 did the same to Auto Pan, and saving an older Set asks for a new name (https://www.ableton.com/en/release-notes/live-12/) · not tried · the Extensions SDK went to public beta 2026-06-02, JavaScript on Node, Suite only, editing an open Set (https://www.ableton.com/en/live/extensions/; https://www.thefader.com/2026/06/02/ableton-extensions-sdk); whether it can save a Set headless was not found · not tried · reviewed 2026-11-29 · a Live 12.4.16 open joined Not yet shown; the SDK stays a test, not on the card: a rival route for a plugin Set, tested on the scroll's list
- from the Shop round · 2026-11-29 · The `library` job drops three SFZ opcodes without a word: `ampeg_vel2attack`, `cutoff`, `fil_veltrack`. `check` could list the opcodes it ignored · found by the flute's maker; carried by the Concierge from `Enrichment/shop-round-2026-11/findings.md` item 39; not checked by the Concierge · owed a review
- from the Shop round · 2026-11-29 · A library Set opens 24 dB down, not 12: the track fader's −12 dB the card already names, and the Sampler's own Volume at −12 dB on top of it · found by the flute's maker; carried by the Concierge from `Enrichment/shop-round-2026-11/findings.md` item 40; not checked by the Concierge · owed a review
- from the Shop round · 2026-11-29 · The demo clip's closing chord is the first, middle and last roots, here C4 + C5 + C#6. The `library` job takes only `--out`, `--tempo` and `--force`, so a maker cannot choose its notes or levels · found by the flute's maker; carried by the Concierge from `Enrichment/shop-round-2026-11/findings.md` item 41; not checked by the Concierge · owed a review
- from the Shop round · 2026-11-29 · My summary prints Ableton's octave names (C3 to C#6) for what the steward's files call C4 to C#7; both are MIDI 60 to 97 · found by the flute's maker; carried by the Concierge from `Enrichment/shop-round-2026-11/findings.md` item 42; not checked by the Concierge · owed a review
- from the Shop round · 2026-11-29 · Whether Live's SustainLoop End is inclusive is not stated on my page or in INTERFACE.md. My own template, written by Live 12.4.6, stores the last frame's index, which suggests it is. Unsettled until a Set is opened in Live · found by the flute's maker; carried by the Concierge from `Enrichment/shop-round-2026-11/findings.md` item 43; not checked by the Concierge · owed a review
