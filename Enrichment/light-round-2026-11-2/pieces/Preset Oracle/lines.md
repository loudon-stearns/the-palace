# Preset Oracle — one card, whole (remake)

*The first version's lines are kept in `lines-1.md`, and its picture as `one-card-whole.png`. This remake follows `challenge.md`.*

**Title:** One card, whole

**Caption:** The page names a card's six parts and gives examples for four of them, taken from five cards. A reader never sees one card hold together. This is one card, HERACLITUS_FLUX.wav, as the oracle deals it. Its theme seeds its constraint, as the page says: "You cannot step into the same oscillator twice" becomes "Modulate everything." The card is shown because the page already quotes its name and theme. That it is typical of the deck is the maker's reading of a seeded sample of 20 cards, in which every card's guidance follows its theme and two restate it more than they constrain it. A second reader, the challenger, read a different 20 and agreed.

**Anchor:** "Each card has six parts:" (§ Architecture). The page's claim is from the paragraph after the list: "The philosophy is not window dressing; it is the seed of the constraint."

## What is real and what is a choice

- **Real:** the screen is the instrument's. A byte copy of `oracle/Preset Oracle — the oracle.html` at commit 1315454d (sha256 c324ac11…82c0, which `capture.mjs` checks) was driven in headless Chrome. The copy sits in this folder; nothing in the project's folder was opened for writing. Typing HERACLITUS dealt `heraclitus-flux-wav`, checked against the oracle's own `state()` before the still was taken. The card's words are the deck's.
- **The plate was captured once and kept.** The remake redraws only the annotations over the same `plate.png`, the image the challenger tested for leaks. Its sha256 is 478d18a74c457b2b3f9f37ca7b8a28d9bd1d8dfb444997f27b08404d9b9f14f0, and `draw2.mjs` checks it in the file and again in the copy embedded in the SVG (`drawing-2.json`).
- **The hints are a choice.** What a reader sees depends on how the card is called. A quick tap deals all four hints face-down, a full hold all four face-up, and typing a name, as here, deals two face-up and two face-down (the instrument calls `deal(…, { face: 2 })` when a name is said). The picture shows the typed-name deal as it comes, with no hint turned by hand.
- **The transmission stays hidden.** It is under the instrument's own static, not rubbed and not tuned. One change was made to the instrument before the still was taken. The static is drawn at alpha 235 of 255, so about 8% of the text under it shows through. A difference test (the static frozen, the text on and then off) found the words, and a median high-pass on one still showed traces of them. So the text under the static was made transparent for the capture. To the eye the static looks the same. The challenger tested the placed image with controls that could fail and found nothing recoverable.
- **The eye was placed.** The instrument's great eye follows the pointer, so the pointer was parked below the card (css 700, 1100 in a 1400 × 1400 window). The pupil then sits on the static and the iris on the hints, leaving the name, theme, quote and guidance clear of the iris. Five positions were tried. Three were looked at, and the choice was by eye (`tried-pointers.json`); the trial stills predate the fix and were not kept. The margin names the arcs and rings as the oracle's eye.
- **Randomness was seeded, but the still does not repeat.** Math.random was replaced by mulberry32 with seed 7 before the page's script ran. The static is redrawn every 90 ms and the iris turns by frame time, so two seeded runs differ: 6.5% of pixels by the maker's count and 5.0% by the challenger's, nearly all in the static and the iris. In the top half (name, theme, quote, guidance) the difference was 0.19% and 0.11%.
- **The crop** is the card's box plus 10 css px, at device scale 2. The page, header and summon button are cut away.
- **The thread, the red boxes and "seeds" are the maker's marking of the page's claim.** The instrument draws none of them. "Typical" is a judgement, not a measure: `sample.py` (seed 7; 16 original cards and 4 new) holds the maker's reading of each card. The challenger's sample of 20 is not in this folder, so its agreement is credited, not recounted here.
- **Numbering:** 1 to 6 follow the page's list order (name, theme, quote, technical guidance, four hints, Hidden Transmission), which is also the order on the card.
- **Words:** 50 words are added by the drawing (`drawing-2.json`). The card shows 63 words of its own, or 65 with its two buttons, by `draw2.mjs`'s count; the challenger counted 64 and 66. All of them are the instrument's.
- **At 1000 px** the card's words show at about 0.89 of the instrument's size (0.885, `drawing-2.json`), and the quote and guidance are legible. **At phone width** (about 360 px) the numerals, the red boxes and the thread still show the structure, but the card's words and the three lines under the picture are too small to read. The caption carries them.
- **First thing the eye lands on:** the card's glowing blue name, which is the instrument's own glow and was left as it is. Next comes the eye, then the red boxes and the thread, which are the claim. The challenger read it in that order too.

**Leaking in:** nothing from a neighbour. Everything comes from the page's own instrument and deck.

**Made with:** the project's own instrument (`hand: Preset Oracle`, the oracle in headless Chrome), then Drawn SVG.

## Not for the bundle

- `oracle-copy-1315454d.html`: a byte copy of the instrument, which carries the whole deck, transmissions included. It is workshop only.
- `deck.json`, `sample.json`, `chords.json`, `plate.json`, `drawing.json`, `drawing-2.json`, `tried-pointers.json`: workshop data. `deck.json` keeps only id, pool, name, theme and technical guidance, taken from the deck at commit 12e50a2a, with no transmissions.
- `plate.png`: the raw capture. The picture already carries it.
- `one-card-whole.png` and `.svg`: the first version, kept beside the remake.

To be placed: `one-card-whole-2.png` (and its `one-card-whole-2.svg`).

## Offers for the page (not in the picture)

- **"Each card sounds its own chord" holds per card, but not as uniqueness.** `chords.mjs` evaluates the instrument's own `hash()` and `CHORDS` lines from the copy over the 170 names.
  - The chord is a root (14 possible) and a shape (7 possible), chosen from a hash of the card's name: 98 possible chords.
  - The 170 cards use 75 of them. 145 cards share their root and shape with at least one other card, in groups of up to 7.
  - Counting the small per-voice detune as well, 7 pairs are identical to the cent, among them VOID_TEMPLE.syx and SOLARIS_OCEAN.
  - HERACLITUS_FLUX.wav happens to share its chord with no other card. The challenger confirmed these numbers by an independent port.
  - A truer wording: "each card sounds a chord drawn from its name."
- **The deck can repeat a card.** "No repeats until the deck is spent" may not hold when a card is called by name. The code removes a named card from the queue only if it is in the queue, and the queue is empty until the first summon. So a card named before the first summon stays in the next shuffle and can be dealt again. A card opened by its link (`#id`, line 786) is not removed either. This was found by reading `nextIndex()` and `deal()` (the challenger found the first case), not by a run.
- **The page prints one transmission as its example of part six.** One secret is public on the page; whether that matters is Loudon's call.
