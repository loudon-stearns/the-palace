---
title: "The Scroll — rich — four zones, version by version — what is real"
born: 2026-11-30
links:
  - target: "[[The Scroll]]"
    type: connects-to
    label: rich-face-of
forward_vector: "I keep, whole and in the maker's words, what is real and what is a choice in the piece beside me, so a reader of the face can tell a finding from a decision."
---

**What is real and what is a choice**
- **Chosen, not typical.** On the face: "16 versions (median scroll: 5)", the median of all tracked scrolls at the pinned commit. I read *Haptic Handwheel — scroll* from git only, pinned at 64710f35 (2026-11-29). It has 16 versions and 22 trail sections. At that same commit, the 111 tracked scrolls have a median of 5 versions (it ranks 10th) and 7 sections (it ranks 15th), counted by opening marker (`neighbours-v2.json`). I chose it because:
  - it has enough versions to show a rhythm;
  - Plan and Standing Orders each change in exactly one version;
  - every commit has one parent;
  - it was born after 2026-09-25, the day other scrolls' sections were re-keyed.

  I also knew the rule held for it before I drew it.
- **What "unchanged" was tested as.** I compared each of the 15 later versions with its parent commit's version:
  - every parent section id was present;
  - the parent's sections kept their order;
  - each section's text between its markers hashed the same.

  The result was 0 missing ids, 0 changed bodies, and the order kept every time. New sections were always the topmost. This holds for this scroll only. Across the palace, at dcbe9d53, 70 sections in 41 scrolls changed text under the same id (`offer-v2.txt`). 54 of those are under `Shop/`, and 35 are on 2026-11-29. None of them is in this scroll.
- **Plan and Standing Orders are not to scale**, and the picture says so under their labels ("both not to scale"). Each is drawn at a fixed 13 px so that all four zones can be seen. Their true heights are 3 then 25 lines (Plan) and 4 then 5 lines (Standing Orders), against 26 to 105 for Now. Now and the trail share one scale (lines of the file, each wrapped at 80 characters). A trail section is drawn at least 2 px tall.
- **"Not yet set"** (dashed). The zone holds only its italic placeholder paragraph. That is the case for Plan in versions 1 to 4 and for Standing Orders in versions 1 to 8. Nothing of either zone's text is drawn.
- **"Plan changed, and logged."** At version 5 (32f41142, 2026-10-13) the Plan's text changed. In the same version, exactly one new section entered, at the top of the trail, and its id begins `plan-`. The label is mine. No section title is drawn.
- **Now "grew in steps, not with the trail".** Its height went 26 → 47 → about 45 → 79 → 95 to 105 lines. That growth did not follow the trail. New kinds of block appeared on 2026-10-13, 2026-10-20 and 2026-11-07. The last step, on 2026-11-29, was more items in blocks it already had.
- **Columns are versions, not days.** Seven fall on 2026-10-13, and three on 2026-11-29. The dates under the columns mark where the day changes, with the number of versions that day.
- **The section count, a second way.** `second-count.txt` counts the closing markers with `git show | grep -c` and agrees at all 16 versions.
- **Words in the picture.** 56, not counting dates and the "×n" counts. That is over the fifty aimed for, because of three late additions after the second verdict: "median scroll", the Now note in full, and "both not to scale". "Chosen" is on the second line, in bold.
- **At phone width (about 375 px)** the title, the "Chosen" line, the red top edge and the stair survive. The zone names, the marks and the key are too small to read.

**Leaking in.** None.
