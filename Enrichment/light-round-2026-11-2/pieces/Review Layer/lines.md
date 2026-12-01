# Review Layer — notes against controls (v2)

*Remake after the challenge (`challenge.md`). Version one's words are kept in `lines-v1.md`. Its files are kept under their first names, and the v2 outputs carry "v2".*

**Title:** Nine controls each: twelve note boxes, then six

**Caption:** Two review surfaces from the palace's own builds, counted the same way. The Murmuration prototype had nine controls of its own and twelve note boxes, so its review surface had more inputs than the artifact did. A Frustration plugin mock from the VST Template also had nine controls, and it got six note boxes: one for the whole, one for the header, one for the two big knobs, and one for each panel. By this count, nine of Murmuration's twelve moments were about its canvas, its sound or its framing, and three carry a pin to a slider.

**What is real and what is a choice**

- **Both surfaces are real.**
  - Murmuration is its page at git 7e2aa52b (2026-06-05), the last version before the file was deleted. It was rendered today by headless Chrome from that file and from the design-system files as they were at that commit.
  - Frustration is the VST Template's own kept render, `proofs/2026-10-21-ui-directions/frustration-review.png` at ad2cea1d, which is tracked in the public repository.
  - Every note box is empty in both. Neither shows anyone's review.
- **The page's claim and my count, each marked by its source.**
  - The page says Murmuration "carried twelve moments including one per slider".
  - Counted in the source: 12 moments, and 3 of its 8 sliders carry a pin to a moment (Disorder η, Base note, Grain shimmer).
  - Two of those three moments are broader than their slider: "Pitch mapping (height + Doppler)" is pinned to Base note, and "Grain character (shimmer, density)" to Grain shimmer.
  - By their own tags, the other nine are about the canvas (4, two of them about its drag and click gestures), the sound (2), and framing (3: the lead text, the skin, the readout).
- **The counting rule** was written, and hashed (`counting-rule.sha256`), before Frustration's count was taken. I had already seen its render, so the rule's "40 / 64 / 96" example comes from it.
  - An input on the review side is a note box. Pins and panel buttons are not counted: Murmuration's panel has 4 buttons and a tab, Frustration's has 5 and a tab.
  - A control is a slider, knob, button, checkbox or toggle on the artifact's own page, and a segmented choice counts once.
- **The equal nine in the title comes from two clauses of that rule.**
  - Murmuration's 9 counts the Engage button.
  - Frustration's 9 counts each segmented choice once: Partials 40/64/96 and Source bright/warm.
  - Recounted another way (`counts-v2.json`), Murmuration has 8 controls without Engage, 10 with its two canvas gestures but no Engage, and 11 with both. Frustration has 12 if every segment is its own button.
  - The claim holds under each count: 12 note boxes against 8 to 11 controls, and 6 against 9 to 12. The equality is the rule's. The direction on each side is not.
- **What the side-by-side shows, and what it doesn't.** With the controls equal under the rule, the difference is how the moments are cut. The mock's come from its layout by rule (`ui.py`: the whole, the header, the heroes, one per panel). Murmuration's were written by hand, and most are about things that are not controls. The two also differ in kind: Murmuration makes sound and moves, while the mock is a silent stand-in, so a mock has nothing to set against Murmuration's sound and canvas moments.
- **Two of Frustration's nine controls are hidden in the picture.** The kept render's review panel covers Pin partial 1 and Source, in the Partials panel. The face says "2 hidden by the review panel".
- **Frustration then, not now.** At ad2cea1d it had 9 parameters. Today's table (`plugins/Frustration/src/Algorithm.h`) has 22. The picture is the October mock.
- **The Murmuration render is a live sketch, loaded from the network.**
  - p5 1.10.0 comes from jsdelivr and the fonts from Google, at render time.
  - Before the screenshot, `make2.py` opens the same page once and checks that p5 loaded, that it made its canvas, and that each of the four fonts the text is set in (Anton, Cormorant Garamond, Manrope, JetBrains Mono) has a loaded face. It stops the run if any did not.
  - The check was made to fail first. `document.fonts.check()` answered true for a font that exists nowhere, so it was replaced with a check that reads the font faces themselves. Two broken copies, one with no p5 and one with no font import, must and do fail it (`load-check-v2.json`).
  - The check runs a moment before the screenshot's own Chrome run, not inside it.
  - The flock is drawn wherever it was when the screenshot fired, so the PNG differs from run to run. Nothing is counted from it. The window is 1640 × 1060 so that the fixed review panel clears the page's sliders.
- **The date.** The prototype first landed on 2026-05-31 (4b60e17c) with no review layer: that copy is kept here and has no `MOMENTS` or `REVIEW_MODE`. The overlay first appears in git on 2026-06-05 (7e2aa52b). An earlier build that was never committed cannot be shown either way.
- The face carries 57 words counted by whitespace, numbers and symbols included, a little over the round's 50.

**Leaking in:** [[VST Template]]. The page itself sends the reader there: § Format-fit says every mock page opens "with the review-layer kit mounted, its moments taken from the editor's own layout: the direction as a whole, the header, the heroes, and one per panel". Its proof README says of the kept render: "a mock page with its review surface open: six moments, drawn from the editor's own layout."

**Anchor:** "has more inputs than the artifact does". The phrase is from § Granularity: "spraying a comment box onto every individual control until the review surface has more inputs than the artifact does".

**Made with:** hand: Murmuration.html at 7e2aa52b, recovered from git and checked against git on every run → hand: the Murmuration prototype rendered by headless Chrome → hand: the load check, with two broken copies that must fail → hand: VST Template `ui.py`, its kept review render and Frustration's parameter table at ad2cea1d → hand: counts by `counting-rule.md` into `counts-v2.json` → Drawn SVG → hand: headless Chrome to PNG at 2×.

**Not for the bundle:** both `murmuration-*.html` copies, both renders, everything in `src/`, `counts.json`, `counts-v2.json`, `load-check-v2.json`, `counting-rule.*`, `make.py`, `make2.py`, `jobs.json`, `provenance.json`, `challenge.md`, `lines-v1.md`, and version one's picture. Only `Review Layer — notes against controls v2.png` (or its `.svg`) travels.
