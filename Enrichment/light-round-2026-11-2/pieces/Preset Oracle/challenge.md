# Challenge — Preset Oracle, "One card, whole"

2026-11-29, one challenger (Opus), brief `challenge-v3.md`. Condensed by the working session from the challenger's report. No card's Hidden Transmission is quoted here or in the challenger's report.

**Verdict: the picture is kept. The caption and the honest line need remaking.**

**The gap is the biggest on the page:** a reader never sees a card. The piece also shows what § Interface Aesthetic only describes.

**Read cold:** the eye lands on the glowing blue name (part 1, the instrument's own glow), then the instrument's eye, then the red boxes and thread. The red is clearly second, which is acceptable. Minor stumbles: the arcs and iris are unexplained in the picture; "seeds" sits between the quote and guidance labels and for a moment reads as "quote seeds guidance".

**The Hidden Transmission: nothing can be recovered from the placed PNG or the SVG.** The challenger's own tests, each with a positive control that could fail:
- Metadata: only image chunks in the PNGs and the SVG's embedded image; 16 `<text>` elements, all annotation. The SVG carries the full 1776 px plate, so that was tested at full size too.
- A glyph mask made from its own copy of the instrument: gold signal on glyph pixels against a shifted-mask null. Control (capture without the maker's change) z = 7.4; its two captures with the change −0.9 and 0.3; `plate.png` 0.6; the placed PNG 0.9.
- Row profile against text rows: control 0.32, plate −0.06.
- Channel splits, contrast stretch, high-pass: noise and iris lines on the plate; text largely legible on the control.
- The fix is clean: the element has no text-shadow and its computed colour is fully transparent.

**What carries transmissions in the folder:** only `oracle-copy-1315454d.html` (170 of 170 found, which is also the search's positive control). `deck.json` and `sample.json` do not. The not-for-the-bundle list is complete as to transmissions.

**The live instrument leaks (for the project, not this piece).** The static is drawn at alpha 235 and re-rolled every 90 ms, so the eye averages it away. Forty stills of the unmodified static averaged, about 4 s, are fully legible; three frames, about 0.3 s, faint; a single still with a gold-channel stretch largely legible. The project's own committed `oracle/tools/oracle-full-reading.png` shows text-like traces under a stretch (traces seen, legibility not established).

**Driving the instrument:** the copy is byte-identical to the working tree and to `1315454d`. Typing the name deals this card on the final keystroke, two hints up and two down, as the code says. Reruns are not byte-identical (5.0% of pixels between two seeded runs, 0.11% in the top half), owned in `lines.md`, and it does not matter for placement since the placed file is kept and was itself tested.

**Numbers:**
- Chords, by an independent port of the instrument's hash, names from its embedded deck: 98 possible, 75 used, 145 cards sharing, largest group 7, 7 identical pairs, HERACLITUS alone. All confirmed. Folding octaves gives 65 distinct and 151 sharing, so the maker's count is the conservative one.
- 170 cards, 122 original and 48 new. The page's examples come from five cards. The seeded sample reproduces. 47 words added.
- **Wrong:** "about 0.92 of the instrument's size"; the maker's own `drawing.json` gives 0.885.
- Card words: 64, or 66 with the buttons, not 68 (not on the face).
- A comment in `capture.mjs` says seeding makes the static come out the same each run. It does not.
- Not verified: "five pointer positions were tried"; no record kept.

**Typical? The challenger's own sample** of 20 cards disjoint from the maker's: all 20 have guidance that follows the theme; about four turn the theme into mood rather than a constraint one could test. "Typical" holds, by two hand-read samples and two readers; both are judgement. On the face it sits in the same red sentence as the page's own claim with no mark that it is the maker's reading.

**Words:**
- **The caption's first sentence is false:** "The page lists six parts, each drawn from a different card." The page gives examples for four of the six parts, from five cards, and name and theme come from the same card. The caption's own last sentence contradicts it.
- "Typical" should be attributed.

**What must change:** (1) the caption's first sentence; (2) mark "typical" as the maker's reading from a hand-read sample, in the caption at least; (3) 0.92 → about 0.89; (4) the `capture.mjs` comment. Optional, not verified to help: a small label "the eye" on the arcs.

**Specialist passed over?** No.

**Page offers:** "each card sounds its own chord" (verified two ways; "a chord drawn from its name" is fair); the page prints one card's Hidden Transmission as its example of part six, so one secret is public on the page (Loudon's taste whether that matters); the live oracle's static leaks (for the project); from reading the code and not from a run, a card named before the first summon is not removed from the queue, so "no repeats until the deck is spent" may be untrue in that case.

**To the next maker:** give every leak test a positive control that can fail, and point the test at the live thing as well as your picture. Read your own "each" and "different" against the page's own lines before writing them.

## Second verdict, on the remake (`one-card-whole-2`) — keep

Same challenger, 2026-11-29. No card's transmission is quoted.

**The hard rule, tested on the file that will be placed.** `plate.png` is the plate first tested (sha256 478d18a7…14f0, modified before the remake); the new SVG embeds exactly one image with the same hash, in the same place; the new PNG's plate region differs from it only by resampling. New PNG: image chunks only; SVG: 19 `<text>` elements, all annotation. Leak tests on `one-card-whole-2.png` itself, with the challenger's unmodified capture pasted into the same place as the positive control: new PNG gold signal 1.14 levels, z = 0.86, row correlation −0.04; control 16.8 levels, z = 5.6, correlation 0.31. Stretches and high-pass show noise on the new PNG and readable text on the control. Folder search for all 170 transmissions: only the oracle copy carries them. The not-for-the-bundle list is complete.

**Read cold:** the eye lands on the name, then "theme seeds" with its leader and thread, which now reads as one move. The margin note answers the stumble about the eye. The red line carries only the page's claim and says so; the grey line attributes "typical" to the maker's reading. Both claims are marked by source.

**Checked against the files:** the caption's first sentence; "typical" marked in caption and on the face; 0.885; 50 added words; `capture.mjs` changed only in its comment, now true; `draw2.mjs` checks the plate's hash in the file and in the SVG; `shop check` 5 of 5. Not verified: the `#id` link case.

**One small thing, no third verdict:** `provenance.json`'s recorded input hash for `capture.mjs` no longer matches the file, because of the comment edit alone. A note at placing is enough.

**Carried to the page and the project:** the chord-sharing count; a card named before the first summon can repeat; the page prints one card's transmission as its example of part six; the live oracle's static leaks once averaged for about four seconds.
