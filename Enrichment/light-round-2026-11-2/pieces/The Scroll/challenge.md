# Challenge — The Scroll, `four-zones.png`

2026-11-29, one challenger (Opus), brief `challenge-v3.md`. Condensed by the working session from the challenger's report.

**Verdict: remake.** The drawing is true for this one scroll and fills a real gap (the page describes four zones in prose and has no picture of them). The headline states the rule for every scroll, in the present tense; the subtitle's "unchanged" is not the page's rule and is false across the palace; and that this scroll was chosen, and chosen so the rule would hold, sits only in an 11.5 px footer and in `lines.md`.

**Read cold:** the eye lands on the title, then on the red blocks along the top of the stair: the claim. Stumbles:
- "Standing Orders changed" points at a column where nothing visibly changes. Standing Orders is about 1.4 px tall and its change about 0.3 px. Plan and Standing Orders are near-hairlines, so the anchor, "Four zones…", is served by two zones a reader can see.
- From 10-20 each version adds two sections; the second is a 6-line run section about 1.7 px tall and reads as a red divider.
- The columns are versions, not time: seven fall on one evening (10-13) and three within five minutes on 11-29. The honest line does not say so.
- At 375 px only the title and the stair survive, as the maker says.

**Recomputed with its own parser, git only, at 64710f35:**
- 16 versions; zones in order at every version; section counts 0, 1, 2, 3, 4, 6, 7, 8, 8, 10, 12, 14, 16, 18, 20, 22.
- Each version against its parent: 0 missing ids, 0 changed bodies, order kept, new sections always topmost. Confirmed.
- "Single parent": each of the 16 commits has one parent and each parent's copy equals the previous version. The file's history does pass through 11 merges, each equal to one of its parents, so no hidden version. Slightly loose, harmless.
- Plan changed only at `32f41142` (3→25 wrapped lines); Standing Orders only at `929de8c5` (4→5). Now changed in 14 of 15.
- Now's heights match but one (104 where the maker has 105). Trail heights differ by 1 to 14 lines, a wrapping difference.
- Now's blocks: confirmed from the headings, with two qualifications. The last step (11-29) is more items in existing blocks, not a new kind. And blocks appear when the code has them and the project has data for them, so "grows as new blocks appear in it" is fair only in the past tense and for this scroll.
- Neighbours: 111 scrolls, median 9 sections and 6 commits, commit rank 12th (tied). **Section rank is 18th, not 17th:** the maker's paired-marker pattern counts Splice Instrument Forge as 16 sections; it has 29 opening markers, 13 hand-written sections having no closing marker. The `gather` step reads neighbours at HEAD, unpinned.
- 49 words in the picture. No text from the scroll in it. Changes labelled as changes to a zone. No "he". `shop check` 2 of 2. No Specialist clearly better.

**The words:**
- "Each new section enters…" / "The old ones stay, in their order, unchanged" are present-tense rules about every scroll. The page says append-only and nothing deleted. It never says unchanged, and it allows a caveat line to be added to a wrong section.
- **Across the palace, section text is edited in place:** 70 edits of the same section id in 41 scrolls (tree `dcbe9d53`, all 111 scrolls, non-merge commits against their parents). Most are Loudon's answers recorded inside a section, mostly in Shop scrolls on 11-26 and 11-29; others are path fixes after folders moved, and a few rewrites. "Unchanged" holds for this scroll and is false in general.
- The selection is honestly owned in `lines.md`, not where the eye lands.

**What must change:**
1. Scope the headline and subtitle to this scroll, in the past tense.
2. Drop "the page's rules" for "unchanged", or say that elsewhere sections take answers and fixes in place.
3. "Chosen: busier than most (16 commits; median 6)" at readable size.
4. Make the Standing Orders change visible (a minimum drawn height, owned as a choice) or drop that mark.
5. Say that columns are versions, not time.
6. The Now note in the past tense.
7. Section rank 18th, or count opening markers. Pin `gather`.

**A better join, offered** (verified in the data; not verified how it reads once drawn): at `32f41142` the Plan zone changed and in the same version a section "Plan agreed…" entered at the top of the trail. That is the page's own rule in § The Plan: "every change lands at the top of the making trail as a dated section." Labelling that column's red sliver as the plan change's own trail section would join the page's Plan section to its trail.

**The offer about lost ids: the count is right, the framing is not.** 54 ids gone, 16 scrolls, 5 commits, all 2026-09-25, confirmed two ways. But 49 of the 54 are re-keys with the content kept (15 with exactly the same body under a new id; 34 the same once cited commit hashes are set aside, re-keyed on purpose after the history rewrite). Only 5 sections lost text: same-day "Plan agreed" sections in Crystal Synthesizer, Retrospective Delay and Shepard Tone Synthesizer, each rewritten in place within hours. The fair offer: no section's content was lost; 49 ids were re-keyed deliberately; 5 same-day plan sections were rewritten in place.

**Page offers:** the Forward Vector's counts are old (111 scrolls now: 44 Projects, 36 Shop, 11 _ops, 20 elsewhere); the page says what never happens to a section and not what may (answers recorded inside it, path fixes, caveats; practice does all three); the 2026-09-25 day could be owned as the GenAI Camera caveats are; a project with a tuning ledger also carries run-line sections on its trail, and the bullet names only board messages; Splice Instrument Forge's 13 hand-written sections have no closing marker (not verified whether the materializer minds); the hero has no curled roll.

**To the next maker:** when you pick an instance because the rule holds for it, put "chosen" and the scope in the headline. Test the rule across the whole palace before you write it in the present tense.

## The maker verified before remaking

2026-11-29. The split of the 54 lost ids held under the maker's own script (15 identical under a new id; 34 identical once cited hashes are set aside; 5 same-day plan sections replaced within 4 to 16 minutes). The 70 in-place edits in 41 scrolls held, none in this scroll; the maker counted them and did not sort them by kind. The join held: at version 5 the Plan's text changed and exactly one section, with a `plan-` id, entered the top of the trail.

## Second verdict, on the remake (`four-zones-v2`) — keep, with one small fix

Same challenger, reading cold first.

- The eye lands on the headline and the red at the top of the trail. The claim is scoped where the eye lands ("this scroll's trail"; the bold "Chosen:" line). All four zones can be seen; a placeholder is dashed and turns solid when the zone is filled, so "Standing Orders changed" points at a visible change. The bracket at version 5 joins the page's § The Plan to the trail.
- Stumble: "(median 5)" does not say what it is a median of.
- **The medians: the maker is right.** At 64710f35, 111 scrolls, median 5 versions and 7 sections, this scroll 10th and 15th. At a tree 104 commits later the same day the medians are 6 and 9, which is where the first version's numbers and the challenger's "18th" were read. The tree is stated in `facts-v2.json` and `lines.md`, not on the picture; acceptable.
- "Not yet set" is a fair reading of both placeholders.
- Fixed height for Plan and Standing Orders beside zones drawn to scale: a mild risk, owned in `lines.md`; the claim is not about zone size. "(not to scale)" under those labels would be better and is not required.
- "Older sections stayed unchanged" is scoped well enough. The challenger sampled 40 of the 70 in-place edits itself, enough to support "answers and fixes".
- **"Now grew on its own" is a small new overclaim.** It can read as growing without cause; it grew because the materializer gained kinds of block and the project gained data for them.
- Smaller facts all check: the ×7, ×2, ×2, ×3; 48 words; the one `plan-` section at version 5; the replacement gaps of 15.5, 14, 14, 5 and 4 minutes. `shop check` 4 of 4.

**The one small fix (no third verdict):** the note under Now to "grew in steps, not with the trail", matching the caption. Check it fits the margin and still points at the last column's Now; rerun `shop check`.

All five offers for the page are fair as worded.

## The small fix, applied by the maker — 2026-11-29

Seen by the working session at size; no third verdict.

- The Now note reads "grew in steps, / not with the trail", matching the caption; it fits the margin and its leader still points at the last column's Now.
- The bold line reads "Chosen: Haptic Handwheel's, 16 versions (median scroll: 5)." The median is of all tracked scrolls at the pinned commit, 64710f35; `lines.md` says so.
- "both not to scale" sits under the Standing Orders label and applies to Plan and Standing Orders.
- 56 words in the picture, over the fifty the brief aims for. The three additions were asked for by the session; the maker kept the footer, the "unchanged" line and the join, and says so in `lines.md`.
- Three lines left on Drawn SVG's ledger by this piece. `shop check`: 4 made files, all matching.
