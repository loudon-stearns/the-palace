---
title: "Deposit Ceremony — tuning"
born: 2026-09-25
links:
  - target: "[[Deposit Ceremony]]"
    type: connects-to
    label: tuning-for
forward_vector: "I am the Deposit's record of what each run taught it, numbered, each lesson naming the spec change it forced, if any, so the ceremony's version has a reason you can read. Every run leaves a line here; a run that taught something also leaves a numbered item. Never prune what a real run taught."
ledger: tuning
standards:
  for: "what each deposit taught the Deposit Ceremony"
  run: "one deposit"
  line: "- run · <date> · v<version> · <what it ran on> · nothing new | taught item N"
  read: "the last 40 lines with run lines set aside, plus every line not yet paid"
  writes: "the run itself, in the commit that records it"
  merge: union
  kept: git
  trim: never
---

# Deposit Ceremony — tuning

What each deposit taught the ceremony. Each item names what the run showed and the spec change it forced, if any, or says **owed** when a change hasn't landed. Newest last. Hashes are commits to `_ops/Deposit Ceremony.md` unless noted. The number moves when the procedure does — a step, a gate, a completion signal — never for prose; why v1.0 starts where it does is in [[Deposit Ceremony — Context]] § The Version and the Tuning File.

## From the early deposits — 2026-03-21

1. **Loudon's reflections were the rare lines in his own voice** in a palace largely written by AI. Forced: a significant answer to the reflection question is deposit material, kept close to his words — Step 3 (Context § Session Log — 2026-03-21).

## From the board — 2026-06-05

2. **Weave flags lived in archive prose the Weave never read.** Forced: each flag posts to the persistent board as a `weave_flag`, and the Completion Signal checks it (`7949b58b`).

## From the simplification pass and the worktree practice — 2026-06-16 to 06-17

3. **Guardrails written for weaker models had aged.** Forced: Step 5's latent-variable and reconstruction checks were cut (`d0b2ee24`).
4. **Canon committed on a feature branch never reaches main.** Forced: a deposit always writes and commits to the owner (`5829d42a`, `1057544d`).

## From the LOG migration — 2026-06-21 to 07-02

5. **A hand-kept archive table repeated what the commit already said.** Forced: the deposit's record is its commit body, under a self-classifying `deposit(<id>)` subject; the archive froze (`1084653d`).
6. **Hand-rolled commits slipped three ways at once** — the retired subject, no trailers, a row appended to the frozen archive (`e1f1aec`, the slipping commit, not a card commit). Forced: Step 7b's "use the committer, do not hand-roll" (`fb8ff189`).
7. **With the server down, a Mac session had no committer it could run.** Forced: Step 7b leads with the server-less `palace-commit.mjs` (`707b51b4`).

## From the LDN RTM deposit — 2026-09-02

8. **Three weave flags were malformed by copying a neighbour's line**, and the ceremony asserted its postcondition instead of checking it. Forced: Step 7c, verify backstage, and flags posted through `python3 -m commons weave-flag` (`287f2c72`; Context § What the LDN RTM deposit taught).
9. **The fold-or-mint question never ran**, because minting is the drafter's easier default. Forced: the Concierge is summoned at Step 1 if none is resident, and the map asks it fold-or-mint first (`287f2c72`).

## From the close of 2026-09-02 — 2026-09-03

10. **A clause that needs that much warning is the warning.** The punchlist clause ran 200 words, 120 of them warning against performing it. Forced: cut; [[Closing Well]] already names punchlists (`509a1230`).

## From the defect audit and the crossing deposit — 2026-09-04

11. **The opening block addressed a claude.ai window**, telling a Claude Code session to fetch a file it already held. Forced: the opening routes placement to the Concierge before drafting (`dbdc022e`).
12. **A declined branch, read back later, looked like a lost one.** A session reopened a deferred item from a transcript on the theory it had been lost; it had been left. Forced: a lost branch says which kind it is — queued on [[Palace To-Do]], or declined (`f258cf85`).

## From the versioning read — 2026-09-25

13. **§ Where the Deposit Lands still shows a hand-rolled commit with the retired subject** — `git -C "<owner>" commit -m "Deposit — …"` (`Deposit Ceremony.md:81`) — which Step 7b forbids. An example is what gets copied. Paid in v2.0: the section folded into step 6, which shows the committer with `PALACE_ROOT="<owner>"`.

## From Loudon's redefinition — 2026-09-25

14. **The deposit was written for one door and entered through several.** Its text addressed an archivist returning to an old conversation, while finds arrived mid-session, from harvests, from closes and from stewards, and at a session close the machinery reduced a deposit to its commit. Loudon: a deposit is any time something larger is added to canon; it must stay reflective, with a careful map and a reminder to consult an elder, whoever is asking — "a palace protection measure" that carries the palace's values and cares for the palace and for whoever brings the find. Forced: **v2.0** — one opening for any depositor, the three things the gate protects, care for Loudon, a child and a spent close, the values stated as they bear on a deposit, the Concierge before the map, and a completion signal that the bringer hears what became of its offer. Duplicated craft (template, link pass, filing) now points to where it lives.

## From the PDL generation prompt fold — 2026-09-26

15. **Canon held for Loudon's read sat best off the trunk.** Step 6 says write to the owner, but a fold that waits on a word-by-word read leaves uncommitted canon in a shared tree for the length of the read; this one waited in its own worktree and merged to main after his yes. The same run found the committer can't take a `git mv`'d old path as `--path` (git has already staged its removal, and `git add` on it fails), so a move is committed by naming only the new path. **Paid in v2.9 (683c0aa5, 47e90da5) on 2026-11-03, in the ledger review:** step 6 says canon waits in a worktree, and step 7 says a move names both paths, which the committer has required since the door work; the one-path rule this item found no longer holds.

## From the Haptic Handwheel deposit — 2026-10-05 to 10-06

16. **The consult ran ahead of the re-entry, on a brief that was not Loudon's voice.** The session dispatched step 3 while step 2's question was still with Loudon, and gave the elder a starter brief whose lines it took as his. He then said the brief was "written quickly with AI" and should be doubted. A `contradicts` on [[Merleau-Ponty]], one tension and several link reasons stood on the brief's lines and fell; the consult ran twice. Step 2's "read the source, not the offer" did not catch it, because the source was the document and nobody had asked who wrote it. **Paid in v2.9 (683c0aa5) on 2026-11-03, in the ledger review:** step 3 waits for step 2, and step 2 asks whose words a document is in.
17. **A link's stated reason can outrun the page it points at.** Step 4 lets the map name links without reading the targets, and step 6 checks only that each target resolves. At placement a second reader tested each link's reason, and each body sentence that cites an entry, against the target's own text. Of the eighteen links to other entries, eleven held and seven held loosely, and nine sentences claimed more than the page or paper they cited. They were corrected, and the corrections reached Loudon as named changes to a page he was already reading. The cold read then found four more, corrected after his yes and named to him at the close. **Paid in v2.9 (683c0aa5) on 2026-11-03, in the ledger review:** step 5 tests each link's reason and each citing sentence against its target before Loudon reads.
18. **In a docs worktree the committer does not run as step 7 shows it, and its preview stages.** For canon waiting off the trunk (item 15), the worktree's own copy of `palace-commit.mjs` fails on a missing `js-yaml`, because the docs profile mirrors no `node_modules`; the owner's copy, with `PALACE_ROOT` set to the worktree, previews correctly. And `--dry-run` runs `git add` on every named path before it prints, so a preview leaves them staged, and in a shared tree a later commit with no `--path` would take them. **Paid in v2.9 (683c0aa5, 47e90da5) on 2026-11-03, in the ledger review:** step 7 shows the owner's committer with PALACE_ROOT at the worktree; the preview no longer stages (it builds in a throwaway index), and the card says so.

## From the Loudon's Toolkit fold — 2026-10-06

19. **A fold retired a page that an open weave flag still named.** The consult found the flag, posted the same day by [[Haptic Handwheel]] against the synth page. The list Loudon said yes to named its retarget, and the brief to the placing Concierge carried it. But the board is append-only, so a retarget is a new flag, and step 7 has Loudon read a flag's body before it posts; this flag also proposed a change to a line that states his own goal, and asked him a question about it, and neither had been put to him. His yes covered the retarget by name and none of its words. The fold landed with the flag naming a title that no longer exists, and the flag's two asks went back to him as a second ask. The same run retired pages through the committer without `git mv`: remove the file with plain `rm`, then name the old path and the new one with `--path` and `--only`, and `git add` stages the removal — once. The preview spends it (item 18): the real run then fails on the same path, its removal already staged, until `git restore --staged` puts it back. And the Concierge that placed had no tool for dispatching the cold reader step 6 asks for, so the deposit landed `unverified` with the read handed back to the session. **Paid in v2.9 (683c0aa5) on 2026-11-03, in the ledger review:** the map lists flags that name a retired page with the replacement's words; step 7 shows the retirement; step 6 says who dispatches the cold reader.

## From the Wavetable Oscillator mint — 2026-10-06 to 10-12

20. **The consult ran ahead of the re-entry a second time, and the elder was the one who caught it.** Loudon's yes was to a proposal, and the session went from growing up straight to step 3. The Concierge's consult asked whether step 2's question had reached him; it had not. The question went to him with the map, and his one-word approval did not answer it. Nothing fell, because the source was the palace's own pages and not a brief of doubtful voice. **Paid in v2.9 (683c0aa5) on 2026-11-03, in the ledger review:** step 2 says the question goes with the map when he has already said yes to a proposal, and the map waits on it.
21. **The cold read ran before Loudon read, by a reader who had not shaped the map.** Step 6 names the Concierge as cold reader when an elder places, but here the Concierge had advised every link in the map. A fresh `palace-reader` was given the map and the placement instead. It found the page's central claim stated wider than its source, the one held tension misdescribed, a direction that contradicted the page's own scope, and six smaller overclaims; all were corrected before the words reached Loudon. A second fresh reader then tested only the rewritten sentences before the commit and found none failing; its three looser notes went back to Loudon as offered edits, so the words he approved are the words that landed. **Paid in v2.9 (683c0aa5) on 2026-11-03, in the ledger review:** step 6 names a fresh reader when the Concierge shaped the map, dispatched by the working Claude, and has rewritten sentences read again by another.
22. **Drafts kept in a scratch folder did not survive the wait for Loudon's read.** Six days passed between the map and his yes. The entry waited safely in its worktree (item 15), but the Concierge's drafts for the follow-on edits were in the session's scratch folder under `/private/tmp`, and the system had cleared it. They were re-applied from the session's own reading of them. The same landing met another session's uncommitted edit to this ledger in the trunk, so this run's lines landed as their own edit after that one was committed. **Paid in v2.9 (683c0aa5) on 2026-11-03, in the ledger review:** step 6 says what waits on his read waits in the worktree, on a branch.

## From The Daily Page mint — 2026-10-13

23. **A new entry that was also a new ceremony met two commit conventions.** Step 7 asks for `deposit(<id>):` through the committer; [[SCHEMA — Reference]] §5 asks for `Schema Ceremony — [what changed] — v[version]`, which the committer cannot write. This one followed the Sentry's precedent (`a643be87`): the Schema Ceremony's subject, by hand, with the deposit's map in the body. Paid in v2.9 (683c0aa5) on 2026-11-03, in the ledger review: step 7 says a deposit that is also a Schema Ceremony commits as --kind schema.

- run · 2026-09-26 · v2.1 · D-2026-09-26-PDLGP · taught item 15
- run · 2026-09-27 · v2.1 · D-2026-09-27-ZOOM-OUT · nothing new
- run · 2026-10-05 · v2.1 · D-2026-10-05-KNOB · taught items 16–18
- run · 2026-10-06 · v2.1 · D-2026-10-06-TOOLKIT · taught item 19
- run · 2026-10-12 · v2.1 · D-2026-10-06-WAVETABLE · taught items 20–22
- run · 2026-10-13 · v2.1 · D-2026-10-13-DAILY-PAGE · taught item 23

## From the Loudon Live portrait — 2026-10-14

24. **An approved route to a steward was never checked against `REGISTRY.json`.** The map sent the Floquet note to its steward and Loudon approved it; the project has no steward, so the note could not go. It was routed by hand as a one-line edit on his word. Paid in v2.9 (683c0aa5) on 2026-11-03, in the ledger review: the map checks REGISTRY.json before naming a steward route.
- run · 2026-10-14 · v2.1 · D-2026-10-14-LOUDLIVE · taught item 24

## From Loudon's word on the Shopkeeper — 2026-10-18

25. **The gate met stewards that write the house.** Since 2026-10-16 a steward's cycle edits its own page, body and frontmatter alike, and commits it; on 2026-10-18 Loudon grew the [[Shopkeeper]] up for everything under `Shop/` — "the shopmaster needs to be an elder that can create documents anywhere in the shop," and, of new Specialists, "shopkeeper can create." Both change what a page says, and the second mints entries, with no map. The card said no steward deposits without his approval of the map and named no exception, so the card and the cycle disagreed. Forced: **v2.2** — § What a deposit is says the gate does not apply to a steward's own page and bundle, or to the Shopkeeper anywhere under `Shop/`, new entries included; each such edit shows on the scroll's trail, and git is the undo.
- run · 2026-10-18 · v2.2 · D-2026-10-18-HELD-COMPANION · nothing new

## From Loudon's withdrawal of the steward grants — 2026-10-18

26. **The exemption put canon out of Loudon's sight.** Item 25 widened the gate's exception to match the cycle: a steward's own page and bundle, and the [[Shopkeeper]] anywhere under `Shop/`. That morning five cycles changed three project entries that way (`212c2005`, `99b71ea4`, `91addc1c`, `5597ac71`, `521f4962`), each shown only on its trail. The same day Loudon withdrew both: "I don't like the editing of canon without my eyes, I made a mistake in approving this. I think this is a use of the ledger, what the steward wants to edit is place in a tuning ledger and used in the future, and eventually we go through the tuning ledgers to see what we actualy want to place in canon." And: "I'd like the shopkeeper grant to follow a similar process, use the tuning ledger." He let the five edits stand. Forced: **v2.4** — § What a deposit is drops the exemption: a change a steward wants to what a page says waits in its tuning ledger as a proposal for canon until Loudon's review of the ledgers takes it in, and a steward hears back through that ledger item, settled `paid` or `declined`. How the review reaches this gate is still open ([[Project Stewardship System]] § What's Open).

## From the Haptic Handwheel close — 2026-10-19

27. **The committer cannot write `Co-Authored-By`, and a brief said it could.** The brief for landing the 2026-10-05 deposit told the Concierge that the committer adds the line, by a flag or in the body. It does not. `palace-commit.mjs` and `src/lib/commit-spec.js` (both under `_ops/stigmergy/app/`) emit only the `Palace-*` trailers, and `scripts/commit-msg-hook.mjs:38` only reads the line, to tell a Claude commit from a hand one. The Concierge stopped before committing. The room had it amend on the branch with raw git (`git commit --amend --no-edit --trailer`) before the fast-forward, and `2297c8cb` landed that way. The name on the line came from the committing agent's harness (Sonnet), not from the room's model (Opus), which wrote most of the words; the landings `76750654` and `29eef697` name Opus. Loudon was told that a co-author line was added, and heard the name only at this close. Twelve of the last 40 commits on main carry the line (counted 2026-10-19). **Paid in v2.9 (683c0aa5) on 2026-11-03, in the ledger review:** step 7 says the line goes in the body. Still open, for a later run: whose model name goes on a Concierge's landing of the room's words.

## From the Duality fold — 2026-10-21

28. **A fold carried the design of a rich face, and the gate covers only text.** The baton asked for the Explorer's walk to become "the design of Duality's rich face", but a rich face holds no words of its own: it reads the text and hangs pieces on its headings. The fold split three ways: the claims went into the text as sections, in the walk's order, so the face could follow; the face's design went into a `spec` the scroll's Plan links to; the history went into a new Context. And the baton had paraphrased Loudon's morning ("40 Hz", "onset and length decide"); the transcript holds neither (he spoke of the drums' sound and the sample's start point). The first draft still put five words or acts on him that the transcript doesn't hold, and a cold reader who had not shaped the map found them against it. **Paid in v2.9 (683c0aa5) on 2026-11-03, in the ledger review:** § What a deposit is says where a face's design goes; step 2 reads his words, not a baton's paraphrase.
- run · 2026-10-21 · v2.5 · D-2026-10-21-DUALITY · taught item 28

## From the map-use plan — 2026-10-22

29. **The elder consulted before the map answered from the files alone.** Step 3 asks the Concierge what exists, whether a find folds or mints, and what it contradicts, and the Concierge answered by grepping; the [[Palace Map]] already held the candidate home's ring, its centrality, and the pages the palace reaches for that no one has written. Loudon, 2026-10-22: "The Move 2 lines are approved as drafted. Have the Concierge place them, fold in the README word, commit, and record the plan complete on the scroll." Forced: **v2.7** — one sentence on Step 3: the Concierge answers from the ring as well as the files (neighbors and centrality, whether the find closes a forward ghost, what at two hops it would contradict), read through `_ops/swarm/palace-map.py near`. Move 2 of the plan on the [[Palace Map]] scroll.

## From the map-agent test — 2026-10-23

30. **The drafts cited evidence the archive would not keep.** The words for D-2026-10-23-MAPAGENT drew on the full answers of eight test runs, but only each run's cited edges were kept for the proof folder. A cold read by the Concierge before Loudon saw the words found claims no kept file could back — a miscount quoted by number, an intuition log that lived only in a returned message — and the drafts were cut back or the evidence saved (`grading.md`, `hybrid/intuition-log.md`) before he read them. No spec change forced: one run. If it recurs, Step 5 wants a line — every claim in the words traces to a file that will land with them.
- run · 2026-10-23 · v2.7 · D-2026-10-23-MAPAGENT · taught item 30

## From the constellation deposit — 2026-10-25

31. **Item 30 recurred.** The words for D-2026-10-25-CONSTELLATION again carried claims no file landing with them backed: the 180 pages one hop from the chosen sky, the five inbound links to JEWEL, and the 647 links the Weave pruned. A cold read found them before Loudon read the words, and the evidence was saved or the claim tied to its source: `foundations16-stats.txt` in the proof folder holds the 180 and the five, and the 647 is `a75350ec`'s own count. Item 30 said that if this recurred, Step 5 wants a line: every claim in the words traces to a file that will land with them. **Paid in v2.9 (683c0aa5) on 2026-11-03, Loudon's ruling in the ledger review:** step 5 takes the line.
- run · 2026-10-25 · v2.7 · D-2026-10-25-CONSTELLATION · taught item 31

## From the Daily Page on Image Embedding Standard — 2026-11-02

32. **The gate never asked whether a find wants to be seen, heard or played.** The card mentioned pictures only at step 6, where it says that a technical diagram files its `.tex` source beside its `.svg`. The card before v2.0 was the same (`e4c50cbf^`, lines 190–191): it said where images and audio are filed, never whether to make one. § What a deposit is leaves the *making* of a rich face to [[Enrichment]], without a deposit, and that stands. The gap was the question: a figure in the body is canon, and nothing at the gate asked for one. Seen at the Daily Page sit on [[Image Embedding Standard]] (dealt 2026-10-31, sat 2026-11-02). Loudon: "within depositing we should be asking 'are any images or figures needed to express what the page is expressing'". Forced: **v2.8**, in three places. § What the deposit carries gains "Can it be seen, heard or played?": a figure goes in the draft, and a sound or a thing to play is named on the map and goes out to Enrichment as a commissioning baton. Step 4's map names "Seen, heard or played". The map template gains its line.

## From the Moog curve fold — 2026-11-02

The DH-ADSR citation was first reported by the working session, then verified by two readers (the Concierge and the cold reader, each from the PDF's text) before landing; item 30's rule held.
- run · 2026-11-02 · v2.7 · D-2026-11-02-MOOGCURVE · nothing new

## From the BBS Design System fold — 2026-11-02

A fold commissioned by a Daily Page baton, caught and placed in the same session as the morning that wrote it. The emptied page took the composting note in the same commit, and its Weave flag waits on Loudon's yes to the flag's text.
- run · 2026-11-02 · v2.8 · D-2026-11-02-BBSLOOK · nothing new

## From the heard-rise fold — 2026-11-03

A second deposit onto the same entry as the morning's D-2026-11-02-MOOGCURVE, under its own id: a new find gets a new map, and the record's through-line names the deposit it builds on. The working session drew the figure, then wrote an explanation of the heard effect that contradicted the figure it had drawn (the audible climb's timing, and a "faster rate" at the end where the figure shows a corner), and stated a sitting result ("the two tables converge") that the table did not hold. The room and the Concierge both read it and passed it; only a cold reader with the figure, the table and no stake caught all four. Item 30's rule held again: the claims had no file to back them, and the reader checked each against its file. The step-6 cold read did the work it exists for; nothing to force.
- run · 2026-11-03 · v2.8 · D-2026-11-03-HEARDRISE · nothing new
- run · 2026-11-05 · v2.9 · D-2026-11-05-LTCSPEED · nothing new
- correction · 2026-11-08 · D-2026-11-05-LTCSPEED: a4cdd3b1's body says Loudon read the words and that his 'make the changes' approved the map. He had not; his yes was to one-line descriptions of two offers, and no map was shown. The cold read was done by the Concierge, which placed the words, where step 6 asks for a reader who did not. He read the page whole on 2026-11-08: 'I have read the page, it is excellent.'

## From the auditory illusions mint — 2026-11-04 to 11-08

A mint that closed a ghost the 2026-10-24 Weave had ruled an invitation: Shepard Tone Synthesizer's [[Auditory Illusions]], under the name Loudon chose over his working one. The map's yes came as a title change, not as a read of the words, so the Concierge parked the words on a branch (step 6) rather than landing them. Three factual fixes, a cold read and a second read went onto the branch before Loudon read every word and said "Read it, land it". The gate as written held; no spec change.
- run · 2026-11-08 · v2.9 · D-2026-11-04-AUDILLUSIONS · nothing new

## From the looping-dimensions fold — 2026-11-05 to 11-09

A fold that rewrote a page from a Daily Page sit and its face's challenge, with nine figures in the body. Loudon read the words and figures in a reading copy before the map's yes; two cold readers then found fixes in turn, each applied on his yes, and two links and a scroll joined after the map on his word.
33. **One cold read was not enough for a large fold.** The second reader of D-2026-11-09-DSPLOOP found five fixes the first passed, all claims stated a shade past their evidence. The spec asks for one reader; this run used two. No spec change yet; owed: whether a fold above some size, or with figures, wants a second cold read.
- run · 2026-11-09 · v2.9 · D-2026-11-09-DSPLOOP · taught item 33

## From the Obsidian retirement — 2026-11-15

A fold across twelve pages from a draft deposit in [[The Shop]]'s bundle. Loudon approved the map; two rulings came after it (wikilinks stay, `.obsidian/` untouched) and one fact he gave (he edits by hand in STIGMERGY for clean commits), and the placer carried all three into the words.
- run · 2026-11-15 · v2.9 · D-2026-11-15-OBSIDIAN-RETIRED · nothing new

## From the tuning-the-partials mint — 2026-11-19 to 11-25

A mint from the Daily Page's sit on [[Dispersion Table]]: [[Tuning the Partials]], the craft of moving an object's partials to a standard. Two cold reads by readers that did not write the page; Loudon read both files whole before "Read it, land it". The first read's own timpani fix was wrong, and the second read caught it and reverted it. A cold reader's fix is itself a rewrite and needs the re-read. Item 33 held again, now for a mint without figures; no spec change.
- run · 2026-11-25 · v2.9 · D-2026-11-19-TUNEPARTIALS · bears on item 33
- run · 2026-11-25 · v2.9 · D-2026-11-25-ZEN · nothing new

## From the compressor fold — 2026-11-30

A fold that rewrote [[Compressor Design]] whole, from one Gen~ compressor to ten fundamentals in the order they are taught, on Loudon's own request for the revision. The ceremony was entered at step 6. No map in the card's form was shown: the working session showed him the proposed entry whole, with a list of what it changed, and relayed his "Yes, write it". The Concierge gathered the ground before the draft and placed the words, so it could not be their cold reader, and the commit says unverified for that reason. Three claims and one derivation were checked against primary sources before placing; two sentences and one link moved from what he was shown, and each is named in the commit body for him to read.
- run · 2026-11-30 · v2.9 · D-2026-11-30-COMPRESSOR · nothing new
- after the cold read · 2026-11-30 · D-2026-11-30-COMPRESSOR: a palace-reader that placed none of the words read e4334143 cold and returned "not verified", with ten sentences at odds with their own sections or with a cited file. The working session wrote the fixes and the Concierge held them on a branch (598349b5), since Loudon had not read them. The re-read passed all ten and asked for two more; the Concierge, who wrote neither, read both against their sections and ran the limiter one before placing it. The working session reports that Loudon was shown every before and after, the three differences in e4334143 included, and answered "Yes, land them". The reader also wanted a frontmatter link to Differential Equations; the one-link-per-pair rule held, he was shown the disagreement, and no weave flag was posted. Landed the same day by palace-land. Bears on item 33: the first read found ten, the second two.
