# The Scroll — lines

**Title.** One scroll, sixteen versions: the trail grows from its top

**Caption.** One real scroll, drawn as it stood after each of its sixteen commits, oldest on the left. Each new section entered the trail at its top, under the Plan and the Standing Orders. Every older section was still there in the next version, in the same order, with its text unchanged. The Plan zone changed in one version and the Standing Orders zone in one. Now, the zone rebuilt from the board and the palace, grew in steps as new blocks appeared in it, not as the trail grew. *The page's rules; this instance is the maker's reading of its git history.*

**Anchor.** "Four zones, delimited by HTML-comment markers"

**What is real and what is a choice.**
- **The instance is chosen, not typical.** *Haptic Handwheel — scroll*, read from git at 64710f35 (2026-11-29), 16 commits from 2026-10-06. It has 22 trail sections. The median across the 111 tracked scrolls is 9 sections (it ranks 17th) and 6 commits (it ranks 12th), read at ac00fe19 (`neighbours.json`). I chose it for four reasons: it has enough versions to show a rhythm; each of Plan and Standing Orders changes in exactly one version; every commit has a single parent; and it was born after 2026-09-25, the one day other scrolls' section ids were re-keyed (see the offer below). Its page is also named on one of the pages every agent is born with.
- **What "unchanged" means here.** I compared each of the 15 later versions with its parent commit's version. Three things were checked: every section id in the parent is present, the parent's sections keep their order, and each section's text between its markers hashes the same. I found 0 missing ids, 0 changed bodies, and the order kept every time. In every version the new sections were the topmost ones. This holds for this scroll and these 16 versions only. Other scrolls' histories do lose ids (see the offer).
- **Height.** Lines of the file, each wrapped at 80 characters, so that the one long line of the Standing Orders counts for its length. The frontmatter, title and blurb above Now are not drawn; nor are the zone headings outside the markers. Columns are all on one vertical scale.
- **Colour.** The bands' two greys only alternate so that a reader can follow one section across. Red is "new in this version", set by id.
- **"Changed".** A zone's text hash differs from the version before. The Plan went from 3 to 25 lines on 2026-10-13. The Standing Orders went from 4 to 5 on 2026-10-16. Nothing of either zone's text is drawn, and no section title is drawn.
- **Now.** Its text differs from the version before in 14 of 15 versions. It is unchanged only on 2026-10-16, the version where only the Standing Orders changed. Its height runs 26 → 47 → about 45 → 79 → 95 to 105 lines. The steps line up with new kinds of block appearing in it (ready-to-advance, signal and drift on 2026-10-13; runs, owed, latest lesson and "left rough" on 2026-10-20, the day the project's tuning ledger was born; "proposed for canon" on 2026-11-07). "As new blocks appear in it" is my reading of those block headings. It is not a count of code changes.
- **Section count, a second way.** `second-count.txt` counts closing markers by `git show | grep -c`. It agrees with the script's opening-marker count at all 16 versions.
- **Words in the picture.** 50, not counting six dates or the em-dash.
- **At phone width (about 375 px)** the title, the red top edge and the descending stair survive. The zone names and the footer are too small to read.

**Leaking in.** None.

**Made with.** hand: `make.py gather` (git log and git show only, pinned at 64710f35) → Drawn SVG (`make.py`, the Drafting Table Design System by copied values), rasterised by headless Chrome at 2x.

**Not for the bundle.** `versions.json`, `neighbours.json`, `facts.json`, `second-count.txt`, `Haptic Handwheel — scroll @64710f35.md` (the pinned source, copied as data), `offer-lost-ids.py`, `offer-lost-ids.txt`, `provenance.json`, `jobs.json`, `make.py`. Only `four-zones.png` (or its `.svg`) travels.

**Offers for the page.**
1. **§ Forward Vector's counts are two months old.** They are "thirty-six project scrolls … as of 2026-09-23" and "twelve ceremony scrolls as of 2026-09-25". There are 111 tracked `— scroll.md` files now: 44 under `Projects/`, 36 under `Shop/`, 11 under `_ops/`, and the rest elsewhere.
2. **Some scrolls did lose trail sections.** The page says "Re-materializing never duplicates or deletes", and the forward vector says "deleted from never". Each commit was compared with its own parent(s) (`offer-lost-ids.txt`, tree dcbe9d53). 54 section ids went missing, across 16 scrolls, in 5 commits, all on 2026-09-25:
   - 57f7c67e, "cited commit hashes follow the rewritten history": a re-keying after the history rewrite.
   - 861367a1, the ceremony scrolls reading their ledgers.
   - 2790c42e, 6975e346 and ce99d82d, plan sections.

   This counts ids, not text, so some of these may be the same text under a new id. The 2026-11-15 case in my first report (Stable Audio Open, de6bfc62) was an error in my method, not a deletion. I had compared neighbours in the log across two parallel branches, and the section is on the scroll at HEAD. The page could own the 2026-09-25 day the way it owns the GenAI Camera caveats.
3. **The hero lacks the curled roll its prompt asked for.** Small.
