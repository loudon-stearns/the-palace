# Challenge — Review Layer, "notes against controls"

2026-11-30, one challenger (Opus), brief `challenge-v4.md`. Condensed by the working session from the challenger's report. Read at HEAD 9ea8f06b; sources at 7e2aa52b and ad2cea1d. The challenger wrote nothing in the palace.

**Verdict: keep, with one small fix to the caption, the honest line and the face.**

**The gap is real:** the page has only its hero; § Granularity is abstract; a reader never sees Murmuration, and nothing sets the VST Template's cut beside the failure.

**Read cold:** the eye lands on the title, then the two rows of red diamonds: the claim. Against the anchor sentence it shows the anchor's measure on a real example. Two stumbles: the title says nine controls and the footer says "8 sliders" (only the caption says the ninth is Engage); in the Frustration screenshot seven controls can be counted, and two sit under the review panel, which `lines.md` admits and the face does not. At 1000 px readable, the 13 px footer weakest; at 375 px the rows hold and the footer does not.

**Counted by the maker's rule before opening `counts.json`:** every number agrees.
- Murmuration at 7e2aa52b (byte-identical to the last version before deletion at b3986b1e): 8 range sliders and Engage, 9 controls; 2 canvas gestures; 12 moments, one textarea each; 4 panel buttons and the tab; 3 moments anchored to a slider (`#cEta`, `#cBase`, `#cGr`).
- Frustration at ad2cea1d: `kParams` has 9 rows; the kept PNG (byte-identical to git) reads "0 of 6 moments"; 5 panel buttons and the tab. Today's table has 22 rows.
- 57 words in the picture by `wc -w` (the maker says about 55).

**What the evidence is worth:** Murmuration's counts are one exact witness. Frustration's six has two routes that agree (rebuilt from `ui.py`'s rule; read off the kept PNG). The rule's hash proves it was not edited after hashing; it names "40 / 64 / 96", so the maker had seen the Frustration render before writing it.

**The words:**
- **"Nine controls each"** depends on two clauses of the rule: counting Engage (9, not 8) and counting each segmented choice once (9, not 12). The real claim holds under every reasonable count: 12 note boxes against 8 to 11 controls; 6 against 9 to 12. The honest line does not own that the equality is the rule's.
- **"also has nine controls"** should be "had"; the plugin has 22 today.
- **"3 of its 8 sliders have a moment of their own"** is a little generous: two of those moments are broader than the slider they are pinned to. "Carry a pin" is exact. The page's "one per slider" is false under any reading.
- The piece does not lean toward its page; it corrects it. Its best find, said plainly only in `lines.md`: Murmuration's excess came mostly from moments that are not about controls (four canvas, two sound, text, skin, HUD), not from per-slider spraying, the mechanism the page blames.
- Not owned: the Murmuration render fetches p5 1.10.0 and Google fonts at render time, and `make.py` would not notice a failed load.

**Provenance:** `shop check` matches the PNG, SVG and render; flags the copied input, harmlessly. One command remakes all but the live render, which is owned.

**The small fix (no third verdict):**
1. Caption: "also had nine controls".
2. Honest line: the equal nine comes from counting Engage and each segmented choice once; without those it is 8 against 12, and the claim holds either way.
3. Face: a small note under the Frustration thumbnail that 2 of its 9 sit behind the panel.
4. Optional: footer to "3 of its 8 sliders carry a pin to a moment".
Before applying: recount the alternative counts from the sources; keep the face near 55 words.

**Page offers:** "twelve moments including one per slider" (12 moments; 3 of 8 sliders pinned; the excess is canvas, sound and framing; the advice in § Granularity stands, Murmuration is not the example of it the page says); the date (the prototype landed 2026-05-31, its overlay first appears in git 2026-06-05; an earlier uncommitted build cannot be shown either way).

**To the next maker:** when a rule makes two counts come out equal and the equality is in the title, say which clauses made it equal and show the claim survives without them.

## The small fix, applied by the maker — 2026-11-30

Seen by the working session at size; no third verdict. The piece to place is `Review Layer — notes against controls v2.png`; the first version's files are kept, its words as `lines-v1.md`.

- The maker checked each of the challenger's points from the sources. All held: 22 rows in today's table; the alternatives recomputed by `make2.py` (Murmuration 8 to 11 controls, all under its 12 note boxes; Frustration 9 to 12, all over its 6); two of the three pinned moments broader than their slider.
- Caption: "also had nine controls … and it got six". One sentence, marked as the maker's count, now carries the find: nine of Murmuration's twelve moments were about its canvas (4), its sound (2) or its framing (3); three carry a pin to a slider.
- Honest line: the equal nine is the rule's, and the direction holds either way. It also says the rule's "40 / 64 / 96" example came from having seen the Frustration render before the rule was written.
- Face: "8 sliders + Engage" under Murmuration's controls; "2 hidden by the review panel" under Frustration's; footer "Counted: 12 moments; 3 of 8 sliders carry a pin". 57 words.
- Network loading is now checked before the screenshot (p5 loaded, canvas made, four fonts with a loaded face), in a separate Chrome run, which is owned. The maker's first font check passed a made-up font name; it replaced the check and proved the new one fails on two broken copies (`load-check-v2.json`).
- Four lines on Drawn SVG's ledger in all. `shop check` flags only the copied input.

**To the next maker, from the maker:** when a check is your guard, make it fail before you trust it.
