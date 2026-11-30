# The Shop — sketch — card review brief

*Kept 2026-11-29 by the session holding the Shop baton. This is the brief each drafting agent was given for the card reviews of 2026-11-29: one Opus agent per Specialist, each working in a worktree on its own page and ledger, each writing a sheet of changes for the elder to check. It is kept because it worked: thirty-two drafts, no page out of scope, no frontmatter touched, every quotation verbatim (103 checked), and the drafts caught four of the elder's own misreadings. The paths inside are that day's; change them before reuse. The method itself is on [[Maker]] § Testing and Improving a Specialist. Nothing here holds a more able reviewer back.*


You are drafting a card review for ONE Specialist of the Palace's Shop. An elder session will check your draft against Loudon's exact words and show it to him before anything lands. You draft; you do not decide.

## Where you work

Worktree root (call it W): `/Users/loudonstearns/Documents/palace-claude-shop-reviews-2026-11-29`
Work ONLY under W. Never touch `/Users/loudonstearns/Documents/The Palace` (the main checkout). Run no git commands. Run no renders, models, installs or web requests. Reading files and editing two files is the whole job.

For Specialist `<Name>` you may edit exactly two files:
- the page: `W/Shop/<Name>.md`
- the ledger: `W/Shop/<Name>/<Name> — tuning.md`

And you write one new file, the review sheet (path given in your task).

## What a review is (the method Loudon agreed, from Shop/Maker.md § Testing and Improving a Specialist)

- The ledger keeps what running and testing taught, as lines marked `owed a review`. Loudon's verdicts are there in his own words (`heard by Loudon` / `seen by Loudon` / `from Loudon`). Lines starting `- read ·` are another session's READING of his words: an interpretation, not his words.
- "At a review, the card changes. The page itself changes only then. A win moves a line into **Best used for, so far**, a loss or a gap into **Not yet shown to hold**, each with its date; a trap becomes a gotcha."
- "Each line it read changes from `owed a review` to `reviewed <date> · <what it moved> | no change: <why>`. 'No change' is a whole answer: the card held."
- "A card says what was seen to work, dated, never what must be done." Nothing on the page may read as a rule that holds a more able maker back.

## Steps

1. Read the whole page `W/Shop/<Name>.md` and the whole ledger. Read the scroll `W/Shop/<Name>/<Name> — scroll.md` sections that the owed lines point at, and any `measured.json`, report or README in the proof folders they name, enough to know what was actually measured.
2. For every line or item in the ledger that carries `owed a review` (including phrases like `*Owed a review: …*` inside numbered items), decide: does it move a card line, add or change a gotcha, correct a fact on the page (a Run command, a Speed, a version, a claim), or change nothing?
3. Edit the page:
   - The card lines (bold labels such as **Best used for, so far:**, **Not yet shown to hold:**, **Not my purpose:**, **Run:**, **Speed:**, **Checked by:**, **Wears:**, **Hands on:**) and the italic note above them that says what was tried and when. Update that note to say this review happened on 2026-11-29 and what it read.
   - The Gotchas section, and any other body sentence that the evidence now shows to be wrong.
   - Do NOT change frontmatter. Do not add or remove links. Do not restructure the page or rewrite sections the evidence does not touch.
   - Keep each card line short: the menu prints them. Two to four sentences. When a test in "Not yet shown to hold" has now been shown, take it out of there.
4. Edit the ledger: for each owed line you read, replace `owed a review` with `reviewed 2026-11-29 · <what it moved on the page, in a few words>` or `reviewed 2026-11-29 · no change: <why>`. Change nothing else on the line. Do not touch `taken up` lines. Do not reorder or delete lines. A line you could not judge stays owed, and you say so in the sheet.
5. Write the review sheet (format below).

## Honesty rules (these outrank everything else)

- Loudon's words are quoted EXACTLY as the ledger or scroll has them, typos included, in straight double quotes, with their date. Never tidy, merge or paraphrase inside quotation marks.
- "Heard" or "seen" on the card means Loudon judged it. A script's measure is "measured". A thing made once and judged by nobody is "run". Do not upgrade.
- Where he answered only part of a question, the unanswered part stays in "Not yet shown to hold". The `- read ·` lines usually say what he left unanswered: keep that.
- A `- read ·` line's interpretation may go on the card only where his quoted words carry it. Where it is the reader's inference, say "read as", or leave it in the ledger.
- One answer on one proof is one data point. Say "once", with the date. Do not generalise it into a law.
- If the ledger records something Loudon asked for that is WORK (a fix, a new test, a shelf or version move, a decision of his still open), do not pretend the page already reflects it. Put the open test in "Not yet shown to hold" if it belongs there, and list the work under Follow-ups in the sheet.
- If you find the page and the evidence disagree and you cannot tell which is right, do not guess: leave the page, and put it under Questions in the sheet.

## Voice

The page speaks as the Specialist, first person ("I"). Plain words, concrete, sentences of varied length. No hype, no jargon bought for brevity. Bold only the labels already bold. Use "Loudon" by name, not "he", on the page. Dates as 2026-11-29.

## The review sheet

Write it to the path in your task, in exactly this shape:

```
# Review: <Name> — 2026-11-29

## Changes to the page
(one block per changed line or passage; if none, write "None: the card held." and why)

### <which line, e.g. Best used for, so far>
**As it stands:** <the old text, verbatim>
**As drafted:** <the new text, verbatim>
**Behind it:** <the ledger line(s) and Loudon's exact words with date, or the measurement, that move it>

## Ledger lines settled
- <first ~12 words of the line> → <what you wrote after "reviewed 2026-11-29 ·">

## Ledger lines left owed
- <line> — <why you could not settle it>   (or "None.")

## Follow-ups (work this review points at, not done here)
- ...   (or "None.")

## Questions for Loudon or the elder
- ...   (or "None.")
```

## Your reply

When done, reply in at most six lines: how many page lines changed, how many ledger lines settled, how many left owed, and the one thing the elder most needs to look at. Nothing else.
