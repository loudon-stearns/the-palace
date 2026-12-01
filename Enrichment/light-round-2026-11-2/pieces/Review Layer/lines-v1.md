# Review Layer — notes against controls

**Title:** Nine controls each: twelve note boxes, then six

**Caption:** Two review surfaces from the palace's own builds, counted the same way. The Murmuration prototype had nine controls of its own and twelve note boxes, so its review surface had more inputs than the artifact did. A Frustration plugin mock from the VST Template also has nine controls, and it gets six note boxes: one for the whole, one for the header, one for the two big knobs, and one for each panel.

**What is real and what is a choice**

- Both surfaces are real. Murmuration is its page at git 7e2aa52b (2026-06-05), the last version before the file was deleted. It was rendered today by headless Chrome from that file and from the design-system files as they were at that commit. Frustration is the VST Template's own kept render, `proofs/2026-10-21-ui-directions/frustration-review.png` at ad2cea1d, which is tracked in the public repository. Every note box is empty in both. Neither shows anyone's review.
- **The page's claim and my count, each marked by its source.** The page says Murmuration "carried twelve moments including one per slider". Counted in the source: 12 moments, and 3 of its 8 sliders have a moment of their own (Disorder η, Base note, Grain shimmer). The other nine moments are about the lead text, the skin, four canvas behaviours, the readout and two about sound.
- **The counting rule** was written, and hashed (`counting-rule.sha256`), before Frustration was counted. An input on the review side is a note box. Pins and panel buttons are not counted: Murmuration's panel has 4 buttons and a tab, Frustration's has 5 and a tab. A control is a slider, knob, button, checkbox or toggle on the artifact's own page, and a segmented choice counts once. Murmuration's 9 are its 8 sliders and the Engage button. Frustration's 9 are its 9 parameters at ad2cea1d: Stretch, Coupling, Inertia, Pitch, Voices, Level, Partials (40/64/96), Pin partial 1, and Source (bright/warm).
- **Gestures are not controls under the rule.** Murmuration also takes two gestures on its canvas: drag for an attractor, click for a predator. Counted in, it has 11 controls against 12 note boxes, so the review side still has more.
- **Two of Frustration's nine controls are hidden in the picture.** The kept render's review panel covers Pin partial 1 and Source. They are in its parameter table, in the Partials panel, and that panel's one note box covers them.
- **What the side-by-side shows, and what it doesn't.** The control counts are equal, so the difference is not that the plugin has more knobs. It is how the moments are cut. The mock's moments come from its layout by rule (`ui.py`: the whole, the header, the heroes, one per panel). Murmuration's were written by hand, and some are about things that are not controls at all: a canvas, a sound. The two artifacts also differ in kind. Murmuration is a sketch that makes sound and moves. The mock is a static stand-in with no sound to review, so some of Murmuration's moments have no counterpart on a mock.
- **Frustration then, not now.** At ad2cea1d it had 9 parameters. Today's table (`plugins/Frustration/src/Algorithm.h`) has 22, in more panels. The picture is the October mock.
- **The Murmuration render is a live sketch.** Its flock is drawn wherever it happened to be when the screenshot fired, so the PNG differs from run to run. Nothing is counted from it. The window is 1640 × 1060 so that the fixed review panel clears the page's sliders. At narrower widths the panel covers two of them.
- **The date.** The prototype first landed on 2026-05-31 (4b60e17c) with no review layer: that copy is kept here and has no `MOMENTS` or `REVIEW_MODE`. The overlay first appears in git on 2026-06-05 (7e2aa52b). The picture uses 7e2aa52b's date.
- There are about 55 words inside the picture, a little over the round's 50.

**Leaking in:** [[VST Template]]. The page itself sends the reader there: § Format-fit says every mock page opens "with the review-layer kit mounted, its moments taken from the editor's own layout: the direction as a whole, the header, the heroes, and one per panel". Its proof README says of the kept render: "a mock page with its review surface open: six moments, drawn from the editor's own layout."

**Anchor:** "more review surface … has more inputs than the artifact does". The phrase is from § Granularity: "spraying a comment box onto every individual control until the review surface has more inputs than the artifact does".

**Made with:** hand: Murmuration.html at 7e2aa52b, recovered from git and checked against git on every run → hand: the Murmuration prototype rendered by headless Chrome → hand: VST Template `ui.py`, its kept review render and Frustration's parameter table at ad2cea1d → hand: counts by `counting-rule.md` into `counts.json` → Drawn SVG → hand: headless Chrome to PNG at 2×.

**Not for the bundle:** `murmuration-4b60e17c.html`, `murmuration-7e2aa52b.html`, `murmuration-7e2aa52b-render.png`, everything in `src/`, `counts.json`, `counting-rule.*`, `make.py`, `jobs.json` and `provenance.json`. Only `Review Layer — notes against controls.png` (or its `.svg`) travels.
