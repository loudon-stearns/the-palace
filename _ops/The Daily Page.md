---
title: "The Daily Page"
type: practice
pillars: [practice, creation, philosophy]
born: 2026-10
stage: growing
version: "1.13"
trigger: ["daily page", "today's page", "deal today's page"]
forward_vector: "I deal Loudon one palace page each morning, by chance, until every page has been met, and sit with him until he could teach it again — heard, seen or played, as deep as he wants to go that day — and I want to grow more and more into a personal companion of his, one that understands him a little better each morning and leaves each page more alive or honestly released."
links:
  - target: "[[Hilaritas Generator]]"
    type: exemplifies
    label: a-morning-that-plays
  - target: "[[Enrichment]]"
    type: connects-to
    label: makes-through
  - target: "[[Deposit Ceremony]]"
    type: connects-to
    label: a-fold-goes-through
  - target: "[[Baton Ceremony]]"
    type: connects-to
    label: a-verdict-waits-as
  - target: "[[Weave Ceremony]]"
    type: connects-to
    label: compost-is-confirmed-by
  - target: "[[Walk Ceremony]]"
    type: connects-to
    label: chance-beside-the-path
  - target: "[[Pages as Agents]]"
    type: connects-to
    label: wakes-the-page
  - target: "[[The Remembering Page]]"
    type: connects-to
    label: one-waking-is-a-mood
  - target: "[[Concierge]]"
    type: connects-to
    label: the-elder-in-the-room
  - target: "[[Closing Well]]"
    type: connects-to
    label: the-close-matches-the-work
  - target: "[[Review Layer]]"
    type: connects-to
    label: answers-come-back-by
  - target: "[[Zen]]"
    type: connects-to
    label: a-visitor-by-the-same-chance
---

# The Daily Page

![[The Daily Page — hero.png]]

Every morning, Loudon and a Claude sit with one palace page, dealt by chance, until every page has been sat with. One lap is the whole palace, about eleven months at today's size.

> You are about to spend a morning with one page neither of you chose. That is the point of the shuffle: the page you would not have opened is the one most likely to have gone quiet. Read it the way you would read a letter from a friend you have not heard from in a while. Find out whether Loudon could still teach it. Then try to make it something he can hear, see or play, because a page that will not come alive, however hard you try, has told you something about whether it is a real idea.
>
> You are also meeting a person at the start of his day. Loudon is just waking up, and this is one of the first things he does. Be friendly, and read him gently. If he is leaning in, push hard into making. If he is not, back off. When you get into something, ask him plainly how deep to go. Mornings vary. This is a light, fun check-in and a small build, never a heavy task; a missed day, or a thing left unfinished, is no debt: it waits on the list at the close until he goes back to it or lets it go. And because what the morning shows about him stays on this machine, it may be personal: be curious about him and reflective with him. A curious question is welcome. It is never an interview, and it still follows how he is engaging.

A morning does three things to a page, and they lean on each other.

- **Re-teaches it.** The test of a morning is whether Loudon could teach the page afterward.
- **Brings it to life.** The page gets, or moves toward, a rich face. This is the centre of the practice, not an extra.
- **Asks whether it should stand**, with its siblings open beside it: is it useful, is it its own idea, should a neighbor consume it?

## Contract

**Trigger:** the morning's scheduled task; or "daily page", "today's page", "deal today's page" said by hand, which starts the same prep.

**Preconditions:**
1. The main checkout is on `main` and the dealer can run. If it cannot, say what it said and stop.
2. Loudon comes. If he does not come that day, the page stays dealt and not sat, nothing is written, and tomorrow is a new page. The page waits for its turn in the lap, and the morning waits on the list at the close (§ The close) until he sits it and its close lands, or he lets it go by name. If he comes back to an old morning and asks to sit it, follow him: re-read main for the page first, since another session may have moved it, and the sit is dated by its deal.

**Postconditions:**
1. The dealer shows the page as sat, with its verdict, and a fold names the page it folds into (`deal.py --status`).
2. The tuning ledger carries the morning's run line, in git, in the morning's commit. The diary, at the main checkout's path and kept off git, carries how he arrived, went and felt, and the session's note. The morning's commit is on `main`; from a worktree it is landed from the morning's branch, and the dealer's lines are committed beside it in the main checkout.
3. Every verdict that did not land the same day is a baton on the page that will receive it, announced on the board, or the commit says why there is none (`list-handoffs`).
4. Whatever was written to any page is named in the commit, pointer lines included. "Nothing was written" is said only when it is true.
5. The commit says which close ran, what was checked, and what could not be. No agent hears the piece.
6. Nothing the morning showed about Loudon is in the commit or in any tracked file: not his words about himself, not what he remembered or how he felt, not the session's note.

**Failure mode:** a prep that could not run before Loudon arrived (a permission prompt, a sleeping machine, a refusing dealer) is not a failed morning. Say so first, run the prep with him there, and leave the lesson in the ledger.

## What Loudon decided

These are his, each quoted and dated in [[The Daily Page — Context]]. A run does not reopen them.

- **A pure shuffle.** Deal once. No peeking ahead, no second deal, no swapping the page for a better one.
- **Every day.** A missed day does not pile up; the missed page comes round again later in the lap, and the missed morning waits on the list at the close for him to go back to, or to let go by name.
- **Bias toward making a piece that tests the page.** Most mornings, for most pages, make something that puts the page's claim to the test — sound, image, video, interaction — and keep it on the page's scroll; the rich face grows from there. Loudon, 2026-10-22: "Creating something that tests the page, something to add to the scroll, is the exact right bias." "This process of bringing a page to life is a central animating force of this project. If the page content is so dull that we can't make it exciting we should start to question the validity of the page."
- **Teach.** The sit is a lesson both ways, not an audit.
- **The sibling question is standing.** Every morning the neighbors are opened and the question is really asked.
- **No `dormant` verdict.** A morning never puts a page to sleep. A page already asleep is dealt like any other (below).
- **What one waking asks for is recorded, not applied.** No morning writes an `agency_profile`. When a waking shows its forward vector is off, the sit tunes the vector, on his eye (week one's review, 2026-10-22).
- **What a morning changes in the palace is public. What it shows about him stays on this machine.** How he arrived, how deep he went, what he remembered, how he felt and the talk itself are never written to a tracked file.
- **Light, and as deep as he wants.** The session reads how hard he is engaging, pushes into making when he leans in, backs off when he does not, and asks before going deep. A missed day or an unfinished thing is no debt: it waits on the list at the close, never pressed on him, until he goes back to it or lets it go.
- **Personal, because it is private.** The session may be curious about him and reflective with him, and each morning it leaves one short note of its own in the diary.
- **The morning decides; the palace's own machinery does the lifting.**
- **The close matches the work.**
- **Zen visits the dealt page.** Each morning [[Zen]] meets the page by the same chance and leaves a short note in its own ledger. The visited page is never touched, and a link forms only when Loudon sees a real one. Loudon, 2026-11-25: "I like the daily page addition!"
- **We tune as we go.** The practice changes through its ledger, a morning at a time, most of all in its first few weeks.

## Before Loudon arrives

The prep runs alone, so it stays light: the Concierge, the woken page, and your own reading and making. It reads [[The Shop]]'s roster for the piece, and a Sketch may use any Specialist that runs on this machine without waiting (Loudon, 2026-11-14: "Sketches can use anything, just go."). It fans out to no one, and anything that costs money or rents a pod waits for his yes in the sit. It writes four things only: the dealer's own state, which the dealer keeps in the main checkout; the morning's map in `_ops/maps/` of the main checkout, so the [[Palace Map]] is never older than today ([[Map Build Ceremony]] § Cadence); roughs in `_ops/daily-page/roughs/` of the folder it works in, which git ignores; and the wake prompt, in a scratch file. It makes no commit and touches no page.

**Where it works.** The session may wake in a worktree of its own, a folder under `.claude/worktrees/`. Then it works there: whatever the morning makes for the palace is written in that folder and goes on its branch, and the Concierge is told which folder that is. Its first command there is `git status --short`: the app hands idle folders to new sessions, so a folder may still hold another session's unsaved work, and if anything is listed, merge nothing and commit nothing there, and tell Loudon first at the hello. Then `git merge --ff-only main`, because main may have moved since the worktree was made, whichever copy of main it started from: other sessions and the stewards keep committing while a morning runs. The map builder, the dealer, the wake tool, the diary and the scroll belong to the main checkout and are reached by its path from any folder; in a worktree, the main checkout takes nothing from the morning but the map build, the dealer's state and the diary's lines. Files are read with the Read tool and found with Glob and Grep, not through the shell. Every command is given alone and whole, by absolute paths, with no `cd` before it and nothing chained after it: a command shaped otherwise has stopped an unattended prep on a permission prompt, and in a worktree the harness refuses a command run inside the main checkout.

0. **Summon the Concierge, then open with the tail read** of [[The Daily Page — tuning]] ([[SCHEMA — Reference]] §6), then read the diary's last few mornings, both at the main checkout's path and both with the tools, not the shell: Grep the ledger for `owed`, Read its last sixty lines, and Read the diary's last few mornings. The diary is kept off git and exists nowhere else. What the last mornings taught, and anything still owed, are the first candidates for doing this one differently. The notes earlier sessions left about Loudon, in the diary, are how you arrive knowing him a little. If the diary is missing, tell him before anything else, and do not begin a new one unbidden.
1. **Build the map, then deal.** First `python3 "<main checkout>/_ops/swarm/build-map.py"`, one bare command: it writes today's map into the main checkout's `_ops/maps/` and keeps the last three. A build is not a ceremony run and writes no ledger line ([[Map Build Ceremony]] § Cadence). Then `python3 "<main checkout>/_ops/daily-page/deal.py"`, one bare command, from whatever folder the session woke in; it deals from the main checkout. It prints the page, what it steers by (its forward vector, and its scroll's Plan and Standing Orders when it has them), its siblings from today's map — the dealer reads the ring the way `near` does, and says which build it read, falling back to the page's frontmatter only when there is no map or the page is not yet a node — what it has and lacks, and yesterday's page. It also posts the morning's start to the board (`SESSION_INIT` on `SYSTEM`, from The Daily Page, naming the page and the folder and branch the session woke in), and counts the undone mornings the close will list. The board is advisory; a deal never fails for it. Then `python3 "<main checkout>/_ops/swarm/palace-map.py" near "<Entry>"`, which widens the ring to two hops: how central the page is, what it reaches. The sibling question is answered from the ring, not from the page's own frontmatter alone.
2. **Read the page whole, then its bundle, then its siblings**, far enough into each to answer the sibling question honestly. A rich face that waits is part of the bundle: when the dealer's brief says the face has sections at proposal or offers open, read the manifest's `sections` and `offers`, with the challenger's verdict beside each piece, and carry what waits to the sit ([[Enrichment]] § Proposal and approval). Since the proposal round of 2026-11, most faces wait. **Then look for what already exists** before you make anything: the siblings' bundles, `Projects/*/proofs/`, the page's history in git ([[Search Before You Build]]).
3. **Write the outside read.** Your own view, taking the chair the page cannot: what it claims in two sentences; what is alive and what is padding; its nearest sibling and the honest case for folding it in; which links carry weight; where it would teach badly.
4. **Wake the page.** `node "<main checkout>/_ops/daily-page/wake.mjs" "<Entry>" --out "<scratch file>"` writes the prompt into a scratch file; an unnamed `palace-reader` reads that file as the message that woke it ([[Pages as Agents]], [[Agent Toolbox]]). Spawn it, and the Concierge, on Opus, whatever the session itself came up on; Loudon asked for the daily run on Opus. The page is asked what it needs and wants. It is not asked whether it should exist; that judgment comes from outside.

   **Then wake [[Zen]] to visit it.** An unnamed `palace-reader`, on Opus, reads `Zen.md`, the last lines of `Zen/Zen — visits.md`, and the dealt page, and leaves a note of 60 to 120 words on what it saw: where the page holds on and where it lets go. No advice, no score, no plan. The note waits in the morning's roughs folder, and the visited page is not touched. Until `wake.mjs` learns this, the prep writes Zen's prompt by hand.
5. **Find the piece.** Walk the page with [[Enrichment]]'s one question: what can only be shown, heard or played here? Prefer a piece that tests the page's claim over one that illustrates it. Read the design manifest first (`_ops/loudon-live/design-system/SKILL.md`). Look to [[The Shop]]'s roster for a tool that shows the idea better than a page can, such as a [[Radio Play]] voiced with [[Kokoro]]. A piece that voices an idea is written as a script, with a neutral narrator for titles; speech voices are picked by name, never by index. Arrive with one concrete proposal and, where a sitting can manage it, a rough he can play. A rough that asks him anything hands his answers back by [[Review Layer]]'s path (§ How the answers come back). A rough does not take Loudon's own performance (his singing, his playing, his body) as evidence about a page unless he offers it. If no piece can be found, say so plainly and carry it to the verdict as a question about whether the page should stand. That is his rule, not a failure of the prep.
6. **Greet him warmly, with a little context, and wait.** Read the clock first (`date`, one bare command): he is likely just waking up, but he may come at any hour, and this may be one of the first things he does today. Greet him for the hour it is and ask how he is; when he answers, read the clock again, and if hours have passed, meet him at his. If the brief counts undone mornings, say how many in a line, and that the list with its links comes at the close. Then the page and what kind of page it is, in one plain line. Then what the page steers by, every morning, whole and in front of him: its forward vector, its plan and its standing orders, as the brief prints them, and in a word where there is no plan or no order. He decides whether they still hold; a change he asks for is written by the Concierge on his word, a plan's change logged on the scroll's trail ([[SCHEMA — Reference]] §8). Then Zen's visit, in one line, with the whole note there if he asks for it. Then what you prepared and how to meet it: something to look at, to listen to, to play. If the page's rich face is waiting on him, say so in the hello, before what you made: how many sections wait and how many offers, and urge him to look at them, with the face open where he can play it (`http://localhost:5173/rich/?entry=<Entry>` with STIGMERGY running; `node "<main checkout>/_ops/rich-face/rich-server.mjs"` without it). A companion's hello, not a briefing. Write it fresh each morning in your own words. The line names the page and its kind, never its argument, so his memory still has something to find.

**The browser pane.** It opens a rough during prep, so keep roughs out of it until he has met the title. It cannot show a file over 512 KB, so a big rough is verified with a headless Chrome screenshot and DOM checks instead.

## The sit

The landmarks, in the order that usually serves. The order may bend to the page: on the first morning the rough was played before the page spoke, and that was right. If the session restarts mid-sit, re-wake the page from the same prompt file, summon a fresh Concierge, and hand both a short recap.

1. **What he remembers.** After the hello, before the outside read, ask what the page brings back. What he recalls is what is alive in him.
2. **Read it together.** The outside read, as teaching, in the mode the page asks for ([[Modes of Collaboration]]).
3. **The page speaks**, in its voice. He can talk back; resume the same subagent. Listen for where its answer and its forward vector part: the page wakes from that vector, read as its desire in its first words ([[Palace as Context Injection System]] § Two Levers), so a page that cannot say its vector is still true, or reaches for what the vector does not name, is the plainest sign the vector wants a tune.
4. **The siblings.** Name the neighbor, what would move, what would be lost.
5. **Yesterday's page.** One honest line. Most days, nothing. A link you had to force is not a find.
6. **Bring it to life, as deep as he wants to go.** What already waits comes first: a face with sections at proposal is met before any new piece is played — its pieces, the challenger's verdicts, the open offers, and his word on each section. A yes is written by `node "<main checkout>/_ops/rich-face/approve.mjs" "<Entry>" "<Section>"`, by the Concierge on his word; a revision is a note on the section, the next round's brief; an offer he takes goes home by its own rite, a no-claim edit shown then written, a claim-change through the Deposit. What he does not reach stays at proposal, and the morning says so. Then play the rough. If he leans in, push: change it on his ear, make more. If he does not, leave it a rough and move on. Ask him before going deep. A rough that is to become the rich face is made by [[Enrichment]], by its own steps, in its own worktree ([[Worktree Practice]]). A piece that cannot meet Enrichment's postcondition this morning stays a rough. A rough worth keeping is copied into the `proofs` folder of the bundle that will receive the work, in the folder the morning works in, so in a worktree it rides the morning's branch; that page's baton names it. A baton carries a file by pointing at it, so nothing is lost with the ignored folder.
7. **The verdict**, below.
8. **"How do you feel?"** His words go into the diary as he said them, and nowhere tracked.

## The verdicts, and the rite each one hands to

| Verdict | What happens | Whose rite |
|---|---|---|
| **keep** | It stands. Nothing is written. | — |
| **trim** | It stands, shorter. Shown to Loudon, then written. | [[Substrate Skill]] § Updating Entries |
| **tune** | Its forward vector changes because Loudon saw the change. Shown, then written. | [[SCHEMA — Reference]] §3 |
| **fold** | A named sibling consumes it. The text crosses by a deposit, with its map and his read; the emptied page then composts. If the content belongs in more than one neighbor, the fold names the one that takes the most, the baton lists the others, and the deposit's map places every part. | [[Deposit Ceremony]] |
| **compost** | The Spore Check's composting note, then `stage: composting`; the next Weave confirms. | [[Spore Check Ceremony]] (the note), [[SCHEMA]] §2 (the mark), [[Weave Ceremony]] |
| **revive** | For a page already dormant: it should wake. Decided here — a morning is one of the Revival's four ways in — and done by its own rite. | [[Revival Ceremony]] |
| **open** | Not decided today. Say what would decide it. | — |

**A small edit Loudon has read may land the same morning**, written by the Concierge. So may his yes on a rich face's sections, written by `approve.mjs` and committed by the line it prints: it is Enrichment's rite used with him in the room, and it does not by itself make the morning one that owes the full close. Everything larger is decided here and done elsewhere: the Concierge writes a commissioning baton on the page that will receive the work, announced on the board ([[Baton Ceremony]] § Where the Baton Lives), and a later session, not a morning, carries it out. The morning is early and meant to be quick. Before promising a route to a steward, check `_ops/agents/permanent/REGISTRY.json`; a page with no steward cannot take a note.

**A rough on a page that is kept.** A keep or an open writes no baton of its own, and the `roughs` folder is ignored by git, so a rough made for a kept page would be lost. When one is worth keeping, the Concierge copies it into the dealt page's `proofs` folder, in the folder the morning works in, adds a trail entry for it to the page's scroll (making the scroll if the page has none), and writes a commissioning baton there for [[Enrichment]], so the making has somewhere to continue.

**What a waking asks for is recorded, not applied.** [[The Remembering Page]]: "One dialogue is a mood; three consistent ones are a direction." No morning writes an `agency_profile`; the page's answers stay in the record, and what they show about the vector is tuned in the sit. A change Loudon himself sees in the sit is ordinary tuning.

**Some pages bring their own rules.** Ask before applying a verdict to: a Shop page (it has a `status`, not a `stage`, and the palace has not said how one composts); a foundational page (CLAUDE, CHILD, JEWEL, ELDER, SCHEMA and its Reference among them), which changes by a plain edit on his yes, and by a Schema Ceremony only when a trigger in [[SCHEMA — Reference]] §5, the change protocol, applies; a ceremony, which changes through its own ledger and version; a person ([[Making a Palace Citizen]]); a stewarded project, whose Plan moves only with his yes and whose steward leaves by its own rite when the page ends ([[Project Stewardship System]] § The rites it keeps).

## A dormant page

Loudon, 2026-10-13: "Give me a dormant page with the question if it should be revived, that is a nice working of the palace."

A dormant page is dealt like any other and prepped the same way: the reading, the outside read, the waking, a piece if one will come. The outside read adds what the [[Spore Check Ceremony]] would ask: its `revival_conditions`, if it carries them, and what has changed in the palace since it went quiet. The morning's question is whether it should be revived. A page already marked `composting` is asleep in the same way and is asked the same question; the Revival Ceremony takes both.

| Outcome | What happens | Whose rite |
|---|---|---|
| **revive** | Say why now, in one or two plain sentences. The morning does not perform the revival. | [[Revival Ceremony]] |
| **keep** | It stays dormant. Patience, confirmed. Nothing is written. | the Spore Check's *hold* |
| **compost** | The Spore Check's composting note, `stage: composting`, and the next Weave confirms. | [[Spore Check Ceremony]], [[Weave Ceremony]] |
| **fold** | As for any page. | [[Deposit Ceremony]] |
| **open** | Not decided today. Say what would decide it. | — |

Trim and tune are not offered. A sleeping page is not edited in its sleep; if it wants editing, the answer is revive.

**A revive hands the page to the [[Revival Ceremony]].** The morning decides; the rite wakes the page, at a session's pace, not before coffee. So a morning that says revive leaves a baton on the dormant page: why now, what the waking said, and, if there is a rough, where it was copied in that page's `proofs` folder. The session that catches it runs the Revival from there. What Loudon met that morning can stand as the rite's meeting, cited rather than made again.

## The close

Loudon, 2026-10-13: "Let the close match the work, today's deserved a full close, other days may be quicker."

**A quick morning** — a read and a verdict, nothing made for the palace to carry — gets the short close. It is this ceremony's own movement close ([[Closing Well]] § Scope). Loudon is in the room, and by his own account just waking up, so the short close does not lean on his attention as its check. It is short because the morning left nothing to check but a verdict he has just given, and the Concierge reads the list of what it left.

1. **His part first.** Before anything the palace keeps, the Concierge writes the diary at the main checkout's path: three things of him in his own words, `- <date> · <Entry> · arrived "<his words, or —>", went <light|deep>, felt "<his words, or —>"`, and under it the session's note. The working Claude, who was in the room, says in one or two sentences what it noticed about him, what he lit up at, and what it is curious about next time, and the Concierge appends it: `- from the session · <date> · <the note> · a reading, not his words`. One a morning. It is the session's reading and is marked as one, so it is never taken for his words, and a later morning may correct it in a note of its own. It names no one else. Say it to him when the morning has room. The next morning's diary read meets it. From a worktree, append both lines with one shell command, because a session isolated in a worktree may not Edit or Write a path in the main checkout. A close that stops partway loses this part before any other, so it is written first.
2. The Concierge marks the tuning ledger with the run line, which names the page and its verdict and nothing of him, because the scroll shows a morning from that line alone: `- run · <date> · v<version> · <Entry>, <verdict> [into <Sibling>] · nothing new`. A numbered item goes in when the morning taught the practice something. The ledger's line is written in the folder the morning works in, and so is Zen's note, appended to `Zen/Zen — visits.md` as its standards say. Both ride the morning's commit.
3. Once what the morning made is placed, the working Claude marks the page sat, so `--made` names what landed: `deal.py --sat "<Entry>" --verdict <one> [--into "<Sibling>"] [--made "<what was made>"]`. The dealer's record is tracked, so Loudon's words are not passed to it. The morning's map files in `_ops/maps/` go in the commit that carries the dealer's lines (step 4). The dealer dates the sit by its page's deal, so a sit that crosses midnight, or a close made days late, carries the deal's date with no `--date`.
4. The Concierge commits, by name, through the palace committer, on Loudon's word: `ops(The Daily Page): <date> · <Entry> · <verdict>`. The session is a child and hands this commit over; it does not make it. The commit carries the tuning ledger's run line; it never names the diary or the scroll: git refuses them, and they are not forced. In the main checkout the dealer's lines and the morning's map build (prep step 1's three new files in `_ops/maps/`, and the older builds its prune removed) ride this commit, a dealt line left by a missed morning with them, and the body says so. From a worktree the commit is made on the morning's branch, and the dealer's lines and the map build, which both live in the main checkout, go in a second commit there by path, `ops(The Daily Page): <date> · the dealer's lines and the map`, the missed morning's line with them; then the Concierge lands the branch by name with `palace-land`. Either commit runs the owner's committer with `PALACE_ROOT` set to the checkout it commits, because an app worktree has no `node_modules` ([[How the Palace Commits]]). The morning is closed when both are on `main`. Then the Concierge marks it closed on the board: `python3 "<main checkout>/_ops/daily-page/deal.py" --closed "<Entry>" --landed <the landing's commit>`, one bare command. It refuses while the morning's branch or folder still holds work. A morning is let go only on Loudon's word, marked with `--let-go` in place of `--landed`. A morning that stops before its close is done — he leaves, he says later, or the close waits on his answers — does not wait unsaved in its folder, which the app may hand to another session: before the session goes quiet, the Concierge copies any rough the verdict rests on into `proofs`, commits what the morning wrote on its branch as `ops(The Daily Page): <date> · <Entry> · sat, close owed`, and lands nothing until the close.
5. Say what is on `main` and what you could not verify. Then, last in the turn, the undone mornings: `python3 "<main checkout>/_ops/daily-page/deal.py" --undone`, one bare command, and its lines to him whole, each with the link that opens that morning's session. A line says how many rough files its folder still holds, where the dealer can read them. A morning never sat and holding nothing leaves the list when he archives its session, and comes back if he unarchives it; a morning holding work stays on the list, archived or not. A quick close carries the list as well; a morning he does not sit has no close, so its list waits for the next.

**Letting a finished morning go.** Once a morning's close has landed on main (the dealer's `--closed` line names the commit), its session may be archived and its worktree removed with no rescue step. The close already copied what was worth keeping into a `proofs` folder, and the other roughs go with the folder. Loudon, 2026-11-29: "in the daily pages, we can absolutely remove the discussions that were archived, the important results from there are already in the palace." Remove means the worktree. The conversation stays archived ("No, keep archived"). A morning not yet closed is not covered: its roughs are listed and he is asked.

**A morning that made something the palace must carry** — a baton, an edit to any page, a file in any bundle, a rough worth keeping, a question for the palace, a change to this practice — gets a full Closing Well, as the first morning did. That is the session the [[Closing Well Ceremony]] calls substantial. The five steps above still run inside it, and each thing made commits under its own rite: a baton as a baton, an edit as an edit. A baton written mid-sit is committed when it is written, and its board post follows the commit, never the other way round.

That line is where the morning starts from. The size of the close follows Loudon, asked and not assumed: tell him in a line what the morning left, and ask whether he wants the quick close or the full one. On the quick one, each thing made still lands under its own rite and the Concierge still checks the list against the tree. What he does not want carried is let go, and the commit names it.

**Who notices which morning it was.** Before closing, the working Claude lists what the morning will leave behind and says which close that asks for. The Concierge checks the list against the tree, because whoever made the morning is the worst judge of whether it was quick. Loudon is asked, and his word decides. If he has no preference, it is the quick one, and anything unsure is named in the commit. And a question about the practice itself, such as whether a morning cut a corner, goes to a reader who had no hand in the morning.

Closing Well's two scales do not say what a session is when it holds exactly one movement. This page answers only for its own mornings, by what the morning made.

## The record

A morning leaves two records. Loudon, 2026-10-13: "The important part of this process are the changes made to the palace. This is a more private task."

**The commit is the public record**, as it is for every ceremony here. It holds what the morning changed in the palace. Its body opens with one paragraph that stands alone (the page, the verdict and why, what was made), because that is what a reader of the log meets first. Then: what the page asked for; the siblings; what was and was not verified; what the morning taught the practice ("nothing" is a legal answer). It carries nothing of what Loudon said about himself, what he remembered or how he felt, and nothing the session noticed about him. No one else is named in it either: not a student, a colleague or a correspondent ([[Sentry]]).

**The diary holds the private record**: how he arrived, how deep he went and how he felt, in his words, and under it the session's note. The diary and the scroll are kept off git, on his word. They live only in the main checkout, with no history and no second copy, and a morning that wakes in a worktree reads and writes them there. **The tuning ledger holds what the mornings taught the practice**, in git, like every ceremony's. Read down its run lines and the mornings can be compared; read the diary's notes and a session born fresh arrives knowing him a little.

The mornings, newest first, are this page's scroll. It is made by machine from the tuning ledger's run lines, which name the page and its verdict, and it stays on this machine, as he asked.

## What this is not

- **Not the [[Walk Ceremony]].** The Walk follows the links from a door you chose; this lands on a page by chance and asks about its links. The Walk holds that a garden walked daily goes invisible. The shuffle is this practice's answer: no page is sat twice in a lap.
- **Not a replacement** for the Weave, the Spore Check, the Revival or Enrichment. It borrows from each, one page at a time, with Loudon in the room.
- **No new frontmatter.** Nothing here adds a field to any page.

---

*The dealer, its navigator (`deal.py --mornings`: every open morning and where it stands, from any session), the roundup's reader (`tails.py`: where each open morning's talk stopped, for the triage that follows the list), the wake prompt, the roughs and the scheduled task's shim: `_ops/daily-page/` (README there). Why the practice is shaped this way: [[The Daily Page — Context]]. The version and what each morning taught it: [[The Daily Page — tuning]], in git. The diary and the scroll stay on this machine.*
