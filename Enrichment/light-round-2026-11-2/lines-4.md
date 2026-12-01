# The readers' lines — fourth five

2026-11-30. Written by the working session from each reader's Part one report (`brief-v4.md`). Loudon's word for this group: "Yes, next five". No line was stopped; each maker was woken with conditions, given below. Nothing here is verified by the session; each is the reader's account until a challenger has been through it.

## Manim CE

- **Place:** Gotchas, "Animating". Anchor: "In Manim CE 0.20.1, in-place point changes to a VMobject made from another mobject's updater never reach the render: the arrows freeze at `t=0` while the HUD keeps moving."
- **Gap:** the one gotcha caught only by eye, and the page shows no frozen arrow.
- **Claim (the reader's, not the page's, unrendered at the line):** order in the scene's list decides. The same in-place change from the same foreign updater freezes an arrow added before the driver and moves one added after it. `always_redraw` works and is not the only fix. Read from Manim 0.20.1's `scene.py` and the script at `a94481f0`.
- **Piece:** a 3 s looping WebP, three dials on one clock. Manim CE, ffmpeg, `hand: img2webp`.
- **Conditions:** run the order-swap re-render of the original script first, with the prediction written and hashed; three dials in one render; one script and one version is the scope.
- **Offers for the page:** the gotcha's "never" and the cause given in tuning item 3; "freeze at t=0" may be about 0.5 s (unmeasured at the line).

## Review Layer

- **Place:** § Granularity. Anchor: "The failure mode is the opposite — spraying a comment box onto every individual control until the review surface has more inputs than the artifact does…"
- **Gap:** the page never shows a review layer on a real artifact.
- **Claim:** Murmuration's prototype at `7e2aa52b` had 8 sliders and 1 button of its own, and a review panel of 12 note boxes plus 4 buttons. (The page: "twelve moments", "one per slider"; the reader counts 3 of 8 sliders with a moment.)
- **Piece:** Murmuration's page rendered from git with every note box empty; perhaps a VST Template mock beside it. `hand:` each instrument, Drawn SVG.
- **Conditions:** the counting rule written before the second artifact is counted; ask whether the side-by-side shows the cure or only that plugins have more knobs; no text from the oblique harvest deck; only a plugin already tracked.
- **Offers:** the harvest export's fields; "one per slider"; the 2026-05-31 date; a stale Kinship sentence; VST mock review has no Send.

## Seneca

- **Place:** "How his mind moves". Anchor: "His central argument, made in *On the Shortness of Life*, is that most people don't actually run short of time; they spend it on things that were never theirs to spend it on…"
- **Gap:** the page says twice that he reaches for the concrete image and shows no sentence of his.
- **Claim (the reader's):** his own list in *De Brevitate Vitae* 3.2 of what takes a life's time is a reckoning in money's words, nine items and a sum.
- **Piece:** the nine lines drawn as a reckoning, amounts left empty because he gives none. Drawn SVG.
- **Conditions:** Latin and Basore checked against a scan of the 1932 Loeb; which of the form is his and which the maker's; one language carries the picture; no biography; test "account book" against 3.1–3.3 whole.
- **Offers:** "no quoted sentence below" where nothing below quotes him; the speech file's "standard" first line is not Basore's; Gummere and Campbell translated only the Letters.

## Wavetable Scanner

- **Place:** the opening paragraph. Anchor: "Load a wavetable, see all its frames as a 3D ridge-landscape (each frame a `BufferGeometry` line, brightest at the back under a centroid sort)…"
- **Gap:** the page describes what the instrument draws and shows only a painted metaphor.
- **Claim:** the bright line is the frame being played (on the page). And, the reader's: in the opening view the last, colour-brightest frame is nearest the viewer, where the page says "at the back". Code plus screenshots of the same code: one witness at the line.
- **Piece:** one still of the Sketch's own render at Position 0.50, three labels. `hand: Wavetable Scanner`, Drawn SVG.
- **Conditions:** render first and settle back/front by measurement, prediction hashed; the correction on its own line, scoped to the opening view; the worklet check named as by construction; no silent swap of three.js.
- **Offer, worth more than the piece:** "brightest at the back" in the page, the gotchas, both instrument pages' lead text and comments, and `Shop/Three.js.md`.

## Steer the Generator

- **Place:** "The negatives that earned it", first bullet. Anchor: "**Flow-warped noise never beat seed-lock** at the render — not at a 482 px jump, not swept across deltas, not in a cumulative sequence."
- **Gap:** the page promises a negative proven by measurement and never shows one measured.
- **Claim (the reader's, beside the page's):** measured, "never beat" is a tie. The corrected warp's gaps from seed-lock are about the size of what one change of the warp's random fill moves (0.031, one pair). Only the naive warp and the chain lost by more.
- **Piece:** a strip of the gaps, one dot per test, with two kept frames. `hand: consistency_ruler`, Drawn SVG.
- **Conditions:** both bare-chested frames stay out; no download of model weights (fall back to the verdict JSONs and say so); the one-pair difference not drawn as an error bar; the inside/outside rule hashed first; PNG metadata stripped.
- **Offers:** 138 tracked BLUELINE files carry a `/Users/…` path against the project's own rule (that string only; most predate the rule); "six phrasings" where five are kept; two sentences in BLUELINE's M3.6 and M3.7 reports.
