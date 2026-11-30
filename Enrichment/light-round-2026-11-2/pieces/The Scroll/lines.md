# The Scroll — lines (remake, `four-zones-v2`)

*The first version's lines are in `lines-v1.md`. Its files (`four-zones.*`, `make.py`) are kept.*

**Title.** One scroll's four zones, version by version

**Caption.** This is one scroll, chosen: Haptic Handwheel's. It is drawn as it stood after each of its 16 versions, oldest on the left. The Plan zone was filled once. In that same version, the change was logged as a new section at the top of the trail, which is the rule in "The Plan". Standing Orders were set once. Now grew in steps of its own. The trail took each new section at its top, and older sections stayed in order with their text unchanged. That last part is true of this scroll. Elsewhere in the palace, sections take answers and fixes in place.

**Anchor.** "Four zones, delimited by HTML-comment markers"

**What is real and what is a choice.**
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

**Made with.** hand: `make2.py gather` (git only, pinned at 64710f35) → Drawn SVG (`make2.py`, the Drafting Table Design System by copied values), rasterised by headless Chrome at 2x.

**Not for the bundle.** Everything but `four-zones-v2.png` (or `.svg`): the scripts, the `versions*.json`, `neighbours*.json` and `facts*.json` files, `second-count.txt`, `Haptic Handwheel — scroll @64710f35.md`, the `offer-*` files, `jobs.json`, `provenance.json`, `challenge.md`, `lines-v1.md`, and the first version's `four-zones.*`.

**Offers for the page.**
1. **§ Forward Vector's counts are two months old.** There are 111 tracked scrolls now: 44 under `Projects/`, 36 under `Shop/`, 11 under `_ops/`, and 20 elsewhere.
2. **The page says what never happens to a trail section, and not what may.** At dcbe9d53, 70 sections in 41 scrolls changed text under the same id: 54 of them under `Shop/`, and 48 of them between 2026-11-25 and 11-29. The challenger read these as recorded answers, path fixes and a few rewrites. I counted the edits but did not classify them.
3. **2026-09-25 is the one day ids vanished.** It could be owned the way the page owns the GenAI Camera caveats. On that day 54 section ids vanished, in 16 scrolls, in 5 commits:
   - 49 were re-keyed with their text kept. For 15 the text is identical under a new id. For 34 it is identical once cited commit hashes are set aside (57f7c67e re-keyed them after the history rewrite).
   - 5 were same-day "plan" sections in Crystal Synthesizer, Retrospective Delay and Shepard Tone Synthesizer. In each case a newer plan section replaced the old one within 4 to 16 minutes, by the ids' own timestamps.

   No other day loses an id. In my first report the 2026-11-15 case was my error: I had compared log neighbours across parallel branches.
4. **The bullet on "The making" names only board messages.** A project with a tuning ledger also carries run-line sections on its trail (ids beginning `run-`).
5. **The hero has no curled roll,** though its prompt asks for one.
