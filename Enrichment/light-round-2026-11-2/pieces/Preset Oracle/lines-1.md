# Preset Oracle — one card, whole

**Title:** One card, whole

**Caption:** The page lists six parts, each drawn from a different card. Here they are on one card, HERACLITUS_FLUX.wav, as the oracle deals it, and the theme seeds the constraint: "You cannot step into the same oscillator twice" becomes "Modulate everything." This card is typical of the deck, and it is shown because the page already quotes its name and theme.

**Anchor:** "Each card has six parts:" (§ Architecture). The caption carries the page's own claim from the paragraph after the list: "The philosophy is not window dressing; it is the seed of the constraint."

## What is real and what is a choice

- **Real:** the screen is the instrument's. A byte copy of `oracle/Preset Oracle — the oracle.html` at commit 1315454d (sha256 c324ac11…82c0, which `capture.mjs` checks before it runs) was driven in headless Chrome. The copy sits in this folder; nothing in the project's folder was opened for writing. Typing HERACLITUS dealt `heraclitus-flux-wav`, which the capture checks against the oracle's own `state()` before it takes the still. The card's words are the deck's.
- **The hints are a choice.** What a reader sees depends on how the card is called. A quick tap deals all four hints face-down, a full hold deals all four face-up, and typing a name, as here, deals two face-up and two face-down (the instrument's `deal(…, { face: 2 })` when a name is said). The picture shows the typed-name deal as it comes, with no hint turned by hand.
- **The transmission stays hidden.** It is under the instrument's own static, not rubbed and not tuned. One change was made to the instrument before the still was taken. The static is drawn at alpha 235 of 255, so about 8% of the text under it shows through. A difference test (the static frozen, the text on and then off) found the words, and a median high-pass on one still showed traces of them. So the text under the static was made transparent for the capture. To the eye the static looks the same.
- **The eye was placed.** The instrument's great eye follows the pointer, so the pointer was parked below the card (css 700, 1100 in a 1400 × 1400 window). The pupil then sits on the transmission and the iris on the hints, which leaves the name, theme, quote and guidance clear of the iris. The star cursor is out of frame. Five pointer positions were tried, and this is the one where the theme and guidance read cleanest.
- **Randomness was seeded.** Math.random was replaced by mulberry32 with seed 7 before the page's script ran. The page's timers still depend on frame timing, so a rerun is not byte-identical. In one rerun, 6.5% of pixels differed by more than 30 levels, nearly all in the static and the turning iris. In the top half (name, theme, quote, guidance) it was 0.19%.
- **The crop** is the card's box plus 10 css px, at device scale 2. The page, header and summon button are cut away.
- **The thread and the red boxes are the maker's reading.** The instrument draws neither. "Typical" rests on a seeded sample of 20 of the 170 cards (`sample.py`, seed 7, 16 original and 4 new). In the maker's reading, all 20 tie the guidance to the theme, and 2 of them (ZHUANGZI_BUTTERFLY, SHINTO_GATE.torii) restate the theme more than they constrain it. That reading is a judgement written into the script, not a measure. The five cards the page quotes from were read too, and all five tie the two plainly.
- **Numbering:** 1 to 6 follow the page's list order (name, theme, quote, technical guidance, four hints, Hidden Transmission), which is also the order on the card.
- **Words:** 47 words are added by the drawing (`drawing.json`). The card shows 68 words of its own (name, theme, quote, guidance, two face-up hints, section titles), all the instrument's.
- **At 1000 px** the card's words read at about 0.92 of the instrument's size, and the quote and guidance are legible. **At phone width** (about 360 px) the numerals, the red boxes and the thread still show the structure, but the card's words and the two notes under the picture are too small to read. The caption carries them.
- **First thing the eye lands on:** the card's glowing blue name, which is the instrument's own glow and was left as it is. Next come the two red boxes and the thread, which are the claim. The iris is in the lower half, over the hints and the static.

**Leaking in:** nothing from a neighbour. Everything comes from the page's own instrument and deck.

**Made with:** the project's own instrument (`hand: Preset Oracle`, the oracle in headless Chrome), then Drawn SVG.

## Not for the bundle

- `oracle-copy-1315454d.html`: a byte copy of the instrument, which carries the whole deck, transmissions included. It is workshop only.
- `deck.json`, `sample.json`, `chords.json`, `plate.json`, `drawing.json`: workshop data. `deck.json` keeps only id, pool, name, theme and technical guidance, taken from the deck at commit 12e50a2a, with no transmissions.
- `plate.png`: the raw capture. The picture already carries it.

To be placed: `one-card-whole.png` (and its `one-card-whole.svg`).

## An offer for the page (not in the picture)

"Each card sounds its own chord" holds per card, but not as uniqueness. `chords.mjs` evaluates the instrument's own `hash()` and `CHORDS` lines from the copy over the 170 names:

- The chord is a root (14 possible) and a shape (7 possible), chosen from a hash of the card's name, which gives 98 possible chords.
- The 170 cards use 75 of them. 145 cards share their root and shape with at least one other card, in groups of up to 7.
- Counting the small per-voice detune as well, 7 pairs are identical to the cent, among them VOID_TEMPLE.syx and SOLARIS_OCEAN, and CAGE_4'33" and AS_YOU_WISH.
- HERACLITUS_FLUX.wav happens to share its chord with no other card.

A truer wording might be "each card sounds a chord drawn from its name."
