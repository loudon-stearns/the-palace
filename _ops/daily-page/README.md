# daily-page — the Daily Page's machinery

The practice itself is a page: **[[The Daily Page]]**, `_ops/The Daily Page.md`. This folder holds what runs it.

**If a scheduled task sent you here to follow this file:** the practice moved. Read `_ops/The Daily Page.md` in the main checkout, do its "Before Loudon arrives" part, and stop at that part's last step: greet Loudon as its last step says, and wait. The trial's `record.md` is gone from this folder; it held nothing still waiting for him.

## Files

- `deal.py` — the dealer. One page a day, by a shuffle made once; its header explains the deck, the lap and a missed day. The deck is the map's nodes, by [[Map Build Ceremony]]'s rule (`_ops/Map Build Ceremony.md:74`), read from the build the prep makes just before the deal; with no map the dealer stops and asks for one. It does not use entry-use's `_entries`, which has drifted from the map (no `_ops` clause) and let gitignored roughs into the deck on 2026-11-11.
- `test_deal.py` — the dealer's count of a morning's roughs, proved on a throwaway repo: `python3 _ops/daily-page/test_deal.py`.
- `check-links.py` — checks the dealer's link lookup against the links it once called forward ghosts, and counts ghosts over the newest map. Reads only.
- `wake.mjs` — prints the prompt that wakes the day's page, built on the deck's own Enchant prompt; with `--out <file>` it writes the prompt there instead. It reads the page from the main checkout; `--root <palace>` reads it from another checkout, so a page made true on a branch wakes from that branch's text.
- `lap.json`, `visits.jsonl` — the dealer's state. Written by `deal.py`, never by hand. Tracked.
- `roughs/` — playable roughs made before and during a sit, one folder per page. Ignored by git (`.gitignore` here). A rough worth keeping is copied into the `proofs/` folder of the page that will receive the work, and that page's baton names it.
- `scheduled-task/SKILL.md` — the tracked copy of the scheduled task's shim. The live one is outside the palace, at `~/.claude/scheduled-tasks/daily-page/SKILL.md`; when this copy changes, the live one takes its text on Loudon's yes, pasted by him or pushed by a session with `update_scheduled_task`.

## Running the tools

The tools read the palace from the main checkout and keep one state there, whichever worktree the session woke in. Run each by the main checkout's path, as one bare command, with no `cd` before it and nothing chained after it:

```sh
python3 "/Users/loudonstearns/Documents/The Palace/_ops/swarm/build-map.py"             # today's map into _ops/maps/, keeping the last three; no ledger line
python3 "/Users/loudonstearns/Documents/The Palace/_ops/daily-page/deal.py"            # deal today's page and print its brief
python3 "/Users/loudonstearns/Documents/The Palace/_ops/daily-page/deal.py" --status   # where the lap stands
python3 "/Users/loudonstearns/Documents/The Palace/_ops/daily-page/deal.py" --peek     # what today's would be; records nothing
python3 "/Users/loudonstearns/Documents/The Palace/_ops/daily-page/deal.py" --sat "<Entry>" --verdict <one> [--into "<Sibling>"] [--made "<what was made>"]   # dated by the page's deal; --date only for tests
python3 "/Users/loudonstearns/Documents/The Palace/_ops/daily-page/deal.py" --closed "<Entry>" --landed <commit>   # after the landing: the board's "closed"; --let-go in place of --landed on Loudon's word
python3 "/Users/loudonstearns/Documents/The Palace/_ops/daily-page/deal.py" --undone   # the close's list of undone mornings, a link to each; --all for every line
python3 "/Users/loudonstearns/Documents/The Palace/_ops/daily-page/deal.py" --mornings   # the navigator: every open morning and where it stands, a link to each; --all for the put-away ones too; reads only
python3 "/Users/loudonstearns/Documents/The Palace/_ops/swarm/palace-map.py" near "<Entry>"   # the page's ring from today's map: who points at it, what it reaches
node "/Users/loudonstearns/Documents/The Palace/_ops/daily-page/wake.mjs" "<Entry>" --out "<file>"   # writes the prompt to <file>; without --out it prints it
```

The verdicts are `keep`, `trim`, `tune`, `fold`, `compost`, `revive` and `open`. A fold needs `--into`, and the dealer refuses one without it. `revive` is for a page that is dormant or composting. If the main checkout is off `main`, a deal or a `--sat` refuses and says why; tell Loudon and stop.

A deal posts the morning's start to the board's `SYSTEM` board and counts the undone mornings; `--closed` posts the close after the landing and refuses while the morning's branch or folder holds work; `--let-go` marks a morning let go on Loudon's word, and nothing is let go otherwise; `--undone` lists the mornings not yet done, each with a link to its session, read from the app's own session records, and marks one whose folder holds rough files with their count (read only while the folder is on the morning's branch, so an archived session's detached folder shows no mark; the app reuses folders, so a count may include an earlier morning's roughs); a morning never sat and holding nothing leaves the list when its session is archived, and comes back if it is unarchived. `--mornings` is the navigator, for finding a morning from any session: every morning, today's too, newest first, each with where it stands and a link to its session. It lists the open ones (a session not archived, or work he has not let go still on its branch or in its folder), counts the rest, and changes nothing about who `--undone` lists. Where `--undone` says only "greeted only", it reads the app's record of the run: whether Loudon spoke in it, whether its prep finished a turn at all, and the run's own last words, which are the run's claim and no more. It also lists the runs no deal claims: a second run of one morning, and a run that kept the task's own title. With `--state`, the board is used only when `--board FILE` names one.

The dealer still accepts `--feel`, and the practice no longer passes it. `visits.jsonl` is tracked, and Loudon's own words stay in the page's diary, which is kept off git.

## The scheduled task

The task's model, permission mode and Worktree setting live only in its Edit form in the app (Code tab → Scheduled → The Daily Page → Edit); `SKILL.md` holds only the prompt. Loudon wants the run on Opus. The permission mode is Auto, set by Loudon on 2026-10-20: every run before it began in Manual mode and waited on a prompt until he arrived ([[The Daily Page — tuning]] items 44–46). The map builder's, the dealer's, the map tool's and the wake tool's commands are also allowed in `~/.claude/settings.json`; the board's marks and the list ride the dealer's.

**Worktree** is a checkbox in the same form. With it ticked, each run gets its own worktree under `.claude/worktrees/`, and the practice says how a morning works there ([[The Daily Page]] § Before Loudon arrives). It has been ticked since 2026-10-22, and every run since 2026-10-23 has woken in a worktree, its tools reaching the main checkout with nothing refused ([[The Daily Page — tuning]] item 72). The app reuses idle worktree folders, so a folder's name may belong to an older session while its branch is new.

**Where a run's session shows.** A run is listed under its task: the task's page keeps a History list, one row a run, and the sidebar can show a Scheduled group with one row a task, which opens the latest run (Group and sort → Show → Scheduled; from the app's documentation, code.claude.com/docs/en/desktop-scheduled-tasks § Find a run's session, read 2026-11-30, and not seen drawn here: the group was switched off in Loudon's sidebar that day). A run cannot be made a sidebar row of its own. Tried on 2026-11-30, `mcp__ccd_sidebar__move_sessions` refused one: "is a scheduled task run. These runs show under their task, not as their own sidebar rows, so they can't be grouped, pinned or marked." So a morning is found by the title its run gives itself, "Daily Page · <Entry>", and by the navigator, `deal.py --mornings`. The dealer finds a morning's session by that exact title; a parenthesis after the entry is allowed, a date or a status before it is not (`session_for` in `deal.py`).

**What the app's record of a run knows.** Each run's record (`~/Library/Application Support/Claude/claude-code-sessions/*/*/local_<id>.json`) carries `scheduledTaskId: "daily-page"`. `scheduledRunContinued: true` means a person spoke in the run: checked on 2026-11-30 against four transcripts (Compressor Design, true, its second turn Loudon's words; Slime Mold Delay, absent, its second turn a background task's return; Bring In a Bigger Mind and Sentry, absent, no words of his). So `completedTurns` alone cannot say he spoke. A run with no `completedTurns` had a turn cut short: the two such records on 2026-11-30, Sentry and Maker, both carry `lastTurnCutShort` and an error. As the working session read them from `list_task_runs` for task `daily-page` (not seen by the one who filed this), Sentry (started 2026-11-29T00:29Z) read "API Error: Connection lost while your computer was asleep", and Maker (started 2026-11-21T03:30Z) read "API Error: Your computer went to sleep mid-response. The response above may be incomplete." `postTurnSummary` holds the run's own closing words, `status_detail` and `needs_action`. These are the app's fields, not the palace's, and a new version of the app may move them.

**A run starting another session** is not tested. The app's documentation for local tasks names no way for a run to start a second session, and no outside trigger for a local task; what a real run can do with the app's session tools has not been tried. The instructions the app gives a desktop session about starting other sessions say a start is refused on a turn that another session's message or an automated event began, and the session is told to propose instead; that clause is in no palace file and was never tried from a real scheduled run.

**The Mac must be awake.** A run fires only while the app is open and the Mac awake; one slept through is skipped, and on waking the app starts a single catch-up for the most recent missed time. **Keep computer awake** (Settings → This computer → System) stops idle sleep, but a closed lid still sleeps the Mac. Whether the Mac stays open overnight is Loudon's call.

## The record

A morning leaves two records. Its commit holds what it changed in the palace. [[The Daily Page — tuning]] holds what it taught the practice, in git; what it showed about Loudon is in the page's diary, which with the scroll is kept off git and lives only in the main checkout (`_ops/The Daily Page/.gitignore` says why). The trial's one hand-kept morning is in the page's bundle, under `Archive/`.
