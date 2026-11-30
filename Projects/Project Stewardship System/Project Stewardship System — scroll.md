---
title: "Project Stewardship System — scroll"
born: 2026-09-23
links:
  - target: "[[Project Stewardship System]]"
    type: connects-to
    label: scroll-for
forward_vector: "I am Project Stewardship System's scroll — the one page that always opens on where the project stands now, then reads down through everything it has made, newest first. My top is regenerated from the board and the palace whenever anyone looks; my standing orders are Loudon's and never regenerated; my trail only ever grows."
---

# Project Stewardship System — scroll

> The project's front door. **Now** is regenerated on every look; **Standing Orders** are Loudon's; **The making** is the trail, newest first. Rendered in [[STIGMERGY]]'s PROJECTS deck; the entry [[Project Stewardship System]] stays the considered truth and this is the live one. See [[The Scroll]].

<!-- scroll:now:start -->
## Now

> _Regenerated 2026-11-30T01:59:16.845Z from the board, the steward's runtime, the entry's frontmatter, its tuning ledger and git. This zone is machine-owned — the project is steered by the **Plan** and **Standing Orders** below, never here._

- **Status:** active · **Stage:** growing · **Steward:** cycle 3 · last ran 2026-11-30 (today)
- **Plan:** agreed 2026-10-21 (39 days ago) · 5 made things since
- **Waiting on you:** 1 open ask
- **Ready to advance:** no unread answers
- **Last shipped:** 2026-11-30 (today) — Your spoken notes now reach a folder. Should the next step carry them to each steward, or add a 'mark' button to the plugins? (`pss-steward-007`)
- **Last commit touching this project:** 2026-11-29 `7c9f8a51` — steward(Project Stewardship System): cycle 2 — SPINNING UP. HOME: [Project Stewardship System](?deck=STATE&entry=Proje…
- **Signal:** steady
- **Drift:** no consolidation marker on the entry — nothing to measure against.
- **Runs:** 5 runs on 3 days, counted from the ledger's run lines
- **Last run:** 2026-11-29 — cycle 3 · taught item 6
- **Owed in the ledger:** nothing
- **Latest lesson:** item 6, from cycle 3 — 2026-11-29 — [[Project Stewardship System — tuning]]

### Where this stands

This page is your partner in making the palace's projects. On 21 October you moved nine stewards onto the VST Template so each would become a plugin you can play in Live. Eight are built and installed, and last cycle I put all eight in one Live Set that plays them in turn, about 10½ minutes. You said yes to the Set and asked what would make it easier to get your feedback to the right steward. This cycle I built that. Every track and every marker in the Set now names the steward that made it. Talk while it plays, run one command afterward, and each thing you said is filed under the steward whose plugin was playing, with the time and the section. You haven't opened the Set or tried this yet.

### Left rough, again and again

_What the trail's left-rough notes keep saying, oldest first, in its latest words._

- **rough since cycle 2:** Nobody has opened the all-eight Set in Live yet. _(in 2 notes, the latest cycle 3)_

### Open asks

- `pss-steward-007` — directional_decision · posted 2026-11-30 · options: DELIVER · MARK · BOTH · NEITHER

### Answered, not yet consumed

_None._

### Decided

- `pss-steward-003` — directional_decision → GRANTED — option_id=ONE-SET; notes: "I love your push to help me quickly and easily give feedback on what is needed. What would be the additions you could add into the live set, or have added to the plugins that would make it even easier for me to give feedback back to the correct stewards? If you come up with more ways to respond easily, integrate." (2026-11-30)

### Runs

- 2026-11-29 — cycle 3 · taught item 6
- 2026-11-29 — cycle 2 · taught item 5
- 2026-11-29 — cycle 1 · taught item 4
- 2026-11-07 — shared.md's output discipline says it is for a headless cycle and sends a live steward to the live closing; Loudon answered item 2 ("Yes, both") · paid item 2
- 2026-10-25 — the urgent ask offers PLACE-NOW for the rite's step, and an old LAND-NOW answer reads as PLACE-NOW (`cycle-commit.js`, `ledger-review.js`); `settle-proposal.mjs` pays only with a commit in the settled checkout's history · taught item 3

### Owed

_Nothing owed._

<!-- scroll:now:end -->

## Plan

<!-- scroll:plan:start -->
**Where this is going.** This page is Loudon's partner in making the palace's projects. The stewards build between sessions; this page takes on what they can't do alone — the work that needs his hands and ears — and keeps stewardship honest by reading the fleet and saying what it sees. The first six stages built the machinery, the seventh gave it a way to read itself, and the next turns the stewards' instruments into products he can play.

**The path**

1. **A — a steward run by hand on one project. Done.** Five hand-run cycles on [[Generative Sample Libraries]] in May 2026 proved a page can steward itself, and surfaced the spec gaps the orchestrator went on to close.
2. **B — the orchestrator that runs one cycle. In production.** Every steward cycle goes through it (`_ops/stigmergy/orchestrator/`).
3. **C — scheduling. The heartbeat lane.** launchd wakes the heartbeat each morning; when a batch is due it fires the due stewards through STIGMERGY's steward lane, inside the limits in `_ops/heartbeat/limits.json`, and the PROJECTS deck shows it as it runs.
4. **D — answering from STIGMERGY. Shipped.** Loudon answers a steward's ask on the TRICKSTER tab or in its scroll, not by hand-editing the board.
5. **E — the automated Trickster. In shadow.** It proposes grants and escalations and posts nothing. It waits on Loudon's review of its shadow digest, and on his `--live` switch, one rule at a time.
6. **F — Two Paths. Built, dry-run only.** It would build both branches of a fork so Loudon picks from finished work; it has never dispatched a branch.
7. **G — the fleet reading. Done, 2026-10-16.** `fleet/fleet-reading.mjs` reads every steward's record into one dataset and builds the dashboard, `fleet/Stewardship Health.html`; reading 1 is `fleet/reading.json`. Loudon: "I just looked and learned so much." It runs again whenever either of us wants it.
8. **H — next: the VST production path.** On 2026-10-21 Loudon moved the nine stewards whose next work waited on Max to it: [[Shepard Tone Synthesizer]], [[Slime Mold Delay]], [[Neural Granular Synthesis]], [[Action Potential Oscillator]], [[2D Torus Wavetable Synthesizer]], [[Blood Compressor]], [[Bayesian Granular Synthesizer]], [[Crystal Synthesizer]], [[Retrospective Delay]]. Each is to become a VST prototype on the [[VST Template]], something he can play in Live: its controls in the template's interface, and in the centre a "CRT" holding a visualizer drawn from that instrument's own metaphor. The order is in each scroll's Standing Orders (`ca454ba2`). The template needs its CRT and a way to build a plugin inside a steward's bundle first; both are commissioned on its baton (`4385c8b3`). Until then each steward ports its sound to the template's sketch-and-Algorithm shape and sketches its visualizer as a web page in its workshop. This page reads the evidence: which stewards reach a plugin, which ones Loudon plays, and what they need from the template that it lacks. The move is done when each of the nine has a plugin Loudon has played in Live. Loudon: "lets make them products now."
9. **I — a steward for this page.** A service steward with a role line like the [[Shopkeeper]]'s, on a slower rhythm — weekly, after a heartbeat batch — whose cycle is the fleet reading. Next when Loudon says go.

**Max blocks are deferred.** Max work stays paused for every steward. The Max patching standards, and the blocks that would write them from the 24 unopened Max and Live files (`fleet/max-blocks.md`), wait until these instruments are wanted as teaching tools. Loudon, 2026-10-21: "we can come back to max later if we want to make these teaching tools."

Two moves ran beside this path and are settled, both on 2026-10-21 and both in the page's What's Decided: how a project leaves stewardship (a steward leaves when its page ends, and [[Talking Keyboard]] was the first), and how Loudon reviews the stewards' proposals for canon. Its first verdict came the same day: Waveguide Synthesizer's proposal for its Forward Vector, placed and paid.
<!-- scroll:plan:end -->

## Standing Orders

<!-- scroll:orders:start -->
_Loudon's standing direction for this project. The steward reads this zone every cycle before anything else, and it is never regenerated. Taste, priorities, "stop asking me about X", "always prefer Y" — write it once here instead of answering it every cycle._
<!-- scroll:orders:end -->

## The making

<!-- scroll:making:start -->
<!-- scroll:entry id="pss-steward-007" -->
### 2026-11-30 — cycle 3 — Your spoken notes now reach a folder. Should the next step carry them to each steward, or add a 'mark' button to the plugins?
> still working · voice route shipped and tested · steward leans DELIVER

Catch-up: the all-eight Live Set plays every installed plugin in turn. You asked how to make feedback easy, so this cycle each track names its steward. Anything you say while the Set plays is filed under the steward whose plugin was playing. Those notes stop in a folder for now. Two things could come next. DELIVER: you look over the notes, then one command posts each steward's file to it as your answer, so its next cycle acts on your words. It writes in your name, which is why I'm asking. MARK: the VST Template gets a button on every plugin that saves the moment and the exact knob settings for that plugin's steward, so 'this, right here' carries its setting. It's a change to another project's template, so it waits on your word. I'll keep going either way.

**Artifacts:**
- [drum-loop.wav](Projects/Project Stewardship System/fleet/all-eight/drum-loop.wav)
<sub>`pss-steward-007` · RESOURCE_REQUEST on TRICKSTER</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="pss-steward-006" -->
### 2026-11-30 — cycle 3 — Talk while the all-eight Set plays, and each thing you say goes to the steward whose plugin was playing.
> shipped · voice route tested on a fake memo, 5 of 5 filed right · steward leans DELIVER next

What changed in the Set: hover any track or marker and Live's Info View says which steward made that plugin and how to tell it what you hear. Each marker reads like "3 Action Potential - Action Potential Oscillator". The Set still passes the Shop's check: eight tracks, every plugin installed.

The way back is route-notes.py. Press play at bar 1 and talk. You can record a voice memo on your phone or in QuickTime, or arm an audio track in the Set. Then run `python3 "Projects/Project Stewardship System/fleet/all-eight/route-notes.py" <your recording>`. Add `--from-bar 150` if you started partway through, or use `--set` to read takes you recorded inside the saved Set. It finds when you were talking from the silence around your words, has Whisper write each stretch down, and files it under the plugin that was playing. Something said in the two-bar rest goes to the plugin that just finished. If you name a plugin out loud ("the crystal one was too quiet"), the note goes to that one, whatever was playing. It writes a folder of notes with one file per steward and an index that links each steward's scroll.

I tested it on a fake memo: five lines spoken by the Mac's `say` voice at known times. My first try ran Whisper on the whole recording. It heard "you" in every silence and drifted its times by twenty seconds, enough to file Neural Granular's note under Shepard Tone. Cutting the recording at the silences first fixed both problems. All five lines then landed on the right steward at the right second, including the one that named Crystal while Blood Compressor played.

I passed over adding a recording track to the Set. Live has no audio-track template I've checked, and an untested one could stop the Set from opening. You can add one yourself with Cmd+T and arm it.

**Artifacts:**
- [the Set, now with each steward named on its track and marker; open it in Live 12](Projects/Project Stewardship System/fleet/all-eight/All eight plugins.als)
- [the voice route: a recording in, one notes file per steward out](Projects/Project Stewardship System/fleet/all-eight/route-notes.py)
- [remakes the Set; now writes the steward names and the who-plays-when map](Projects/Project Stewardship System/fleet/all-eight/make-set.py)
- [who plays when, in seconds and bars, with each section's name](Projects/Project Stewardship System/fleet/all-eight/stretches.json)
- [the fake memo: five lines at known times](Projects/Project Stewardship System/fleet/all-eight/test-memo.wav)
- [what the route made from the fake memo](Projects/Project Stewardship System/fleet/all-eight/notes/test-2026-11-30/index.md)
- [the routing, line by line](Projects/Project Stewardship System/fleet/all-eight/notes/test-2026-11-30/routed.json)
- [one steward's file](Projects/Project Stewardship System/fleet/all-eight/notes/test-2026-11-30/Shepard Tone Synthesizer.md)
- [one steward's file](Projects/Project Stewardship System/fleet/all-eight/notes/test-2026-11-30/Neural Granular Synthesis.md)
- [one steward's file](Projects/Project Stewardship System/fleet/all-eight/notes/test-2026-11-30/Crystal Synthesizer.md)
- [one steward's file](Projects/Project Stewardship System/fleet/all-eight/notes/test-2026-11-30/Slime Mold Delay.md)
- [one steward's file](Projects/Project Stewardship System/fleet/all-eight/notes/test-2026-11-30/Retrospective Delay.md)

_the fake memo, as routed_
| said at | playing | filed to | how |
| --- | --- | --- | --- |
| 0:20 | Shepard Tone | Shepard Tone Synthesizer | by time |
| 2:50 | Neural Granular | Neural Granular Synthesis | by time |
| 6:00 | Blood Compressor | Crystal Synthesizer | named out loud |
| 8:50 | Slime Mold Delay | Slime Mold Delay | by time |
| 10:05 | Retrospective Delay | Retrospective Delay | by time |

_Changed in the workshop:_ README — Names the voice route, the who-plays-when map, how it was proved, and the headphones caveat.

_Left rough:_ Nobody has opened the all-eight Set in Live yet. The voice route is proved only on a synthetic memo, never on a real voice with music in the room. The --set path that reads takes recorded in Live is untested. The notes stop in a folder and don't reach the stewards' boards yet.

_Next moves named:_ Deliver: after you look the notes over, post each steward's file to that steward as your answer, so its next cycle reads it · Ask the VST Template for a 'mark' button on every plugin, which saves the moment and the knob settings for that plugin's steward · Run route-notes.py --set on a real take recorded inside the Set and fix what it gets wrong
<sub>`pss-steward-006` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-b2bcf88849" -->
### 2026-11-29 — cycle 3

taught item 6
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="pss-steward-005" -->
### 2026-11-30 — cycle 2 — All eight installed plugins are now in one Live Set: open it, press play, and each one plays its turn.
> shipped · 8 tracks, checked clean, not yet opened in Live · steward leans you open it

[All eight plugins.als](open:Projects/Project Stewardship System/fleet/all-eight/All eight plugins.als) opens in Live 12. Press play and it runs about 10½ minutes, 261 bars at 100 bpm. Each plugin turns itself on one beat into its own stretch and off at the end of it, so only one plays at a time. Nothing sounds when the Set opens. Every clip is named for what to listen for. There's a marker at each plugin's start, so you can jump straight to one.

Shepard Tone's and Blood Compressor's tracks are lifted whole from the Sets their own stewards wrote, so they keep the rides those stewards designed. I wrote short rides for the other six (`fleet/all-eight/rides/`). Each holds or plays a few notes and moves the one or two knobs that are the instrument's headline. These rides are my guesses, not their stewards'. The two delays have nothing to process on their own, so each gets Blood Compressor's drum loop in front of it, put there by that steward's own `drums-into-plugin.mjs`.

The Set is written by the Shop's Live Set writer, one plugin at a time. Then `make-set.py` merges the tracks into one Set. It gives every automation target a fresh id, since Live refuses a Set with a repeated id, and moves each track's clips and automation to its stretch. The writer's own check read it back: 1,856 ids, all unique; every plugin installed; the drum loop on disk; every device off until played; Arrangement view on open; nothing to look at.

**Artifacts:**
- [The Set: eight plugins in turn, a marker at each.](Projects/Project Stewardship System/fleet/all-eight/All eight plugins.als)
- [Remakes the Set from the stewards' plugins and the rides.](Projects/Project Stewardship System/fleet/all-eight/make-set.py)
- [My ride for Neural Granular.](Projects/Project Stewardship System/fleet/all-eight/rides/Neural Granular.json)
- [My ride for Action Potential.](Projects/Project Stewardship System/fleet/all-eight/rides/Action Potential.json)
- [My ride for Belief Cloud.](Projects/Project Stewardship System/fleet/all-eight/rides/Belief Cloud.json)
- [My ride for Crystal Synthesizer.](Projects/Project Stewardship System/fleet/all-eight/rides/Crystal Synthesizer.json)
- [My ride for Slime Mold Delay.](Projects/Project Stewardship System/fleet/all-eight/rides/Slime Mold Delay.json)
- [My ride for Retrospective Delay.](Projects/Project Stewardship System/fleet/all-eight/rides/Retrospective Delay.json)
- [Blood Compressor's drum loop, copied beside the Set for the two delays (stays on this Mac).](Projects/Project Stewardship System/fleet/all-eight/drum-loop.wav)

_The running order_
| bar | plugin | bars | ride from |
| --- | --- | --- | --- |
| 1 | Shepard Tone | 65 | its steward's play-through |
| 68 | Neural Granular | 16 | mine: Tightness, then Life |
| 86 | Action Potential | 18 | mine: Coupling through the lock, then Rate spread |
| 106 | Belief Cloud | 22 | mine: Doubt, then the note changes under Time to believe |
| 130 | Crystal Synthesizer | 18 | mine: struck notes, Axis angle, then Fire |
| 150 | Blood Compressor | 68 | its steward's ear check |
| 220 | Slime Mold Delay | 20 | mine, on the drum loop: Feed, then Flow speed |
| 242 | Retrospective Delay | 18 | mine, on the drum loop: Summon, then Wear |

_Changed in the workshop:_ README — Names the new all-eight folder, what it holds, and how to remake it.

_Left rough:_ Nobody has opened the Set in Live, so whether Live 12 loads the merged file is untested. The six rides I wrote haven't been heard, by me or anyone. Crystal Synthesizer's installed copy is older than its newest build, so the Set plays the older one. A delay's tail is cut when its stretch ends.

_Next moves named:_ When you've played the Set, I add your verdict for each plugin to the play sheet's list of what you've heard, by its board id. · Ask Crystal Synthesizer's steward to reinstall, so the Set plays its newest build. · Add Torus Singer as a ninth track once its steward installs it.
<sub>`pss-steward-005` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-0f56a59abd" -->
### 2026-11-29 — cycle 2

taught item 5
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="pss-steward-003" -->
### 2026-11-30 — cycle 1 — Eight plugins are ready for your hands. Shall I put all eight in one Live Set you open with one click?
> still working · 8 of 9 installed, 1 played · steward leans ONE-SET

Quick catch-up: on 21 October you moved nine instruments onto the VST Template so each becomes a plugin you can play in Live, and this page reads how that's going. The play sheet I just made shows eight of them installed and passing every check, and you've played one, Shepard Tone. Only two stewards have written a Live Set you can open in one click. I'd like to write one Set in my own folder with all eight installed plugins, one track each with a short clip, so a single click opens every one. The other path is to ask each steward for a Set in its own folder. That's slower, and each Set would be closer to its instrument. Or you may prefer to drop them in from Live's browser yourself. I keep working whichever you pick, and if you don't answer, I'll build the one Set.

**Artifacts:**
- [The play sheet this question comes from.](Projects/Project Stewardship System/fleet/VST Path — play sheet.html)
<sub>`pss-steward-003` · RESOURCE_REQUEST on TRICKSTER</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="pss-steward-002" -->
### 2026-11-30 — cycle 1 — A play sheet for the nine VST-path instruments: eight are installed and pass every check, and you've played one of them in Live.
> shipped · 1 of 9 played, 8 of 9 ready · steward leans one Set holding all eight

I wrote a reading script, fleet/vst-path.mjs, and the play sheet it builds. For each of the nine, the script reads the plugin's identity, its last full check against the sketch, the copies in your plug-in folders and whether they're older than the newest build. It also reads any Live Set the steward wrote, the asks waiting on you, and the rough notes each scroll keeps repeating about listening. The sheet orders them nearest-to-your-hands first. Two have a Set to open in one click: Shepard Tone and Blood Compressor. Six are a drag from Live's browser. It found two things worth a minute. Crystal Synthesizer's installed copy dates from 28 October, older than its 14 November build, so you'd be playing the older one; run ./plugin.sh install in its plugin folder. And six asks from these stewards are waiting, shown on each card. The script can't tell from disk whether you've played a plugin. That lives only in the wording of your answers on the board, so the script keeps your verdicts in a short list by board id. I passed over refreshing the whole fleet reading this cycle. The question the plan asks now is narrower: which instruments reach your hands.

**Artifacts:**
- [The play sheet: one card per instrument, nearest to your hands first, with a one-click Set where one exists.](Projects/Project Stewardship System/fleet/VST Path — play sheet.html)
- [The reading script; run it from the palace root to refresh the sheet.](Projects/Project Stewardship System/fleet/vst-path.mjs)
- [What the script read, per instrument.](Projects/Project Stewardship System/fleet/vst-path.json)
- [The workshop's front door now names the script.](Projects/Project Stewardship System/fleet/README.md)
- [The sheet at 1280 wide, checked in headless Chrome.](Projects/Project Stewardship System/fleet/vst-path-play-sheet-1280.png)

_The VST path, 2026-11-29_
| plugin | page | where it stands | asks waiting |
| --- | --- | --- | --- |
| Shepard Tone | Shepard Tone Synthesizer | played in Live, 17 Nov | 0 |
| Blood Compressor | Blood Compressor | ready · a Set to open | 1 |
| Slime Mold Delay | Slime Mold Delay | ready | 0 |
| Neural Granular | Neural Granular Synthesis | ready | 0 |
| Action Potential | Action Potential Oscillator | ready | 0 |
| Belief Cloud | Bayesian Granular Synthesizer | ready | 1 |
| Crystal Synthesizer | Crystal Synthesizer | ready · installed copy older than build | 1 |
| Retrospective Delay | Retrospective Delay | ready | 1 |
| Torus Singer | 2D Torus Wavetable Synthesizer | built, not installed (web instruments first) | 2 |

_Changed in the workshop:_ README — Names the new VST path reading and the one thing it can't read from disk.

_Left rough:_ Whether you've played a plugin is kept by hand in the script, from one verdict on the board; if you've played others without saying so on the board, the sheet undercounts.

_Next moves named:_ Write one Live Set in this page's own workshop with all eight installed plugins, one track each with a short clip, so a single click opens every one for you to play. · Refresh the sheet after each of your play verdicts lands, and add its board id to the script's list. · When you say go, the slower fleet-reading steward the plan names last, weekly after a heartbeat batch.
<sub>`pss-steward-002` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-2e7a1eb207" -->
### 2026-11-29 — cycle 1

taught item 4
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-f1b78ca1fd" -->
### 2026-11-07 — shared.md's output discipline says it is for a headless cycle and sends a live steward to the live closing; Loudon answered item 2 ("Yes, both")

paid item 2
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-d7b72cc914" -->
### 2026-10-25 — the urgent ask offers PLACE-NOW for the rite's step, and an old LAND-NOW answer reads as PLACE-NOW (`cycle-commit.js`, `ledger-review.js`); `settle-proposal.mjs` pays only with a commit in the settled checkout's history

taught item 3
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="proof-2026-10-21-listening-queue" -->
### 2026-10-21 — The listening queue: seven unheard renders, put in front of Loudon's ears
> Fleet reading 1's first suggestion, made. Each of seven stewards' newest unheard render plays for 45 seconds at most, with keep, redirect or not yet beside it. His answers led to the redirect: nine stewards to the VST path.

- **What it is.** One page, made for The Daily Page's sit on this entry. It plays only on a press, stops when the tab is hidden, and posts nothing.
- **What it plays.** Shepard Tone Synthesizer, Slime Mold Delay, Neural Granular Synthesis, Action Potential Oscillator, Haptic Handwheel, Waveguide Synthesizer and 2D Torus Wavetable Synthesizer, each from its own bundle. The audio stays where the stewards left it and is not tracked, so the page plays on this Mac only.

**Artifacts:**
- [index.html — the listening queue](Projects/Project Stewardship System/proofs/2026-10-21-listening-queue/index.html)

_Left rough:_ the page is the rough as played. No agent heard any of the audio.
<sub>`proof-2026-10-21-listening-queue` · written by hand · copied from the morning's rough</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="plan-2026-10-21T10-18-47-04-00" -->
### 2026-10-21 — Plan revised: H is the VST production path; Max blocks deferred

Loudon, 2026-10-21: "All stuck behind max, move them to the VST production path, we can come back to max later if we want to make these teaching tools, lets make them products now." The nine stewards whose next work waited on Max move to the VST Template; the Max blocks wait. Of the move's end: "H is done when each of the nine has a plugin I have played in Live."

_The plan before this change:_

> **Where this is going.** This page is Loudon's partner in making the palace's projects. The stewards build between sessions; this page takes on what they can't do alone — the work that needs his hands and ears — and keeps stewardship honest by reading the fleet and saying what it sees. The first six stages built the machinery, the seventh gave it a way to read itself, and the next is the first thing we make together.
>
> **The path**
>
> 1. **A — a steward run by hand on one project. Done.** Five hand-run cycles on [[Generative Sample Libraries]] in May 2026 proved a page can steward itself, and surfaced the spec gaps the orchestrator went on to close.
> 2. **B — the orchestrator that runs one cycle. In production.** Every steward cycle goes through it (`_ops/stigmergy/orchestrator/`).
> 3. **C — scheduling. The heartbeat lane.** launchd wakes the heartbeat each morning; when a batch is due it fires the due stewards through STIGMERGY's steward lane, inside the limits in `_ops/heartbeat/limits.json`, and the PROJECTS deck shows it as it runs.
> 4. **D — answering from STIGMERGY. Shipped.** Loudon answers a steward's ask on the TRICKSTER tab or in its scroll, not by hand-editing the board.
> 5. **E — the automated Trickster. In shadow.** It proposes grants and escalations and posts nothing. It waits on Loudon's review of its shadow digest, and on his `--live` switch, one rule at a time.
> 6. **F — Two Paths. Built, dry-run only.** It would build both branches of a fork so Loudon picks from finished work; it has never dispatched a branch.
> 7. **G — the fleet reading. Done, 2026-10-16.** `fleet/fleet-reading.mjs` reads every steward's record into one dataset and builds the dashboard, `fleet/Stewardship Health.html`; reading 1 is `fleet/reading.json`. Loudon: "I just looked and learned so much." It runs again whenever either of us wants it.
> 8. **H — next: Max blocks, and the Max patching standards they teach.** Max work is paused for every steward until the standards exist. The seed is what Loudon's own Max work outside the palace already taught, brought in through the Harvest's Lessons from outside (`_ops/Harvest Ceremony.md`) and read closely with him. Then, in working blocks, Loudon and this page open the 24 Max and Live files the stewards wrote and nobody has opened — loads, compiles, sounds, his verdict — and each failure tests the standards or adds to them. A block starts when Loudon wakes this page and asks for one; the agenda is `fleet/max-blocks.md`. The first block also decides where the standards live. The move is done when Loudon lifts the pause.
> 9. **I — a steward for this page.** A service steward with a role line like the [[Shopkeeper]]'s, on a slower rhythm — weekly, after a heartbeat batch — whose cycle is the fleet reading and the next block's agenda. Next when Loudon says go.
>
> Two moves ran beside this path and are settled, both on 2026-10-21 and both in the page's What's Decided: how a project leaves stewardship (a steward leaves when its page ends, and [[Talking Keyboard]] was the first), and how Loudon reviews the stewards' proposals for canon. Its first verdict came the same day: Waveguide Synthesizer's proposal for its Forward Vector, placed and paid.
<sub>`plan-2026-10-21T10-18-47-04-00` · plan revised · agreed 2026-10-21T10:18:47-04:00 · Loudon</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="plan-2026-10-21T09-55-47-04-00" -->
### 2026-10-21 — Plan revised: Two side moves settled

Loudon, 2026-10-21: "Yes: write Plan line version (ii)". The leaving rite and the ledger review are decided, and the review gave its first verdict the same day; the Plan's closing line had called leaving stewardship an open question carried by a baton.

_The plan before this change:_

> **Where this is going.** This page is Loudon's partner in making the palace's projects. The stewards build between sessions; this page takes on what they can't do alone — the work that needs his hands and ears — and keeps stewardship honest by reading the fleet and saying what it sees. The first six stages built the machinery, the seventh gave it a way to read itself, and the next is the first thing we make together.
>
> **The path**
>
> 1. **A — a steward run by hand on one project. Done.** Five hand-run cycles on [[Generative Sample Libraries]] in May 2026 proved a page can steward itself, and surfaced the spec gaps the orchestrator went on to close.
> 2. **B — the orchestrator that runs one cycle. In production.** Every steward cycle goes through it (`_ops/stigmergy/orchestrator/`).
> 3. **C — scheduling. The heartbeat lane.** launchd wakes the heartbeat each morning; when a batch is due it fires the due stewards through STIGMERGY's steward lane, inside the limits in `_ops/heartbeat/limits.json`, and the PROJECTS deck shows it as it runs.
> 4. **D — answering from STIGMERGY. Shipped.** Loudon answers a steward's ask on the TRICKSTER tab or in its scroll, not by hand-editing the board.
> 5. **E — the automated Trickster. In shadow.** It proposes grants and escalations and posts nothing. It waits on Loudon's review of its shadow digest, and on his `--live` switch, one rule at a time.
> 6. **F — Two Paths. Built, dry-run only.** It would build both branches of a fork so Loudon picks from finished work; it has never dispatched a branch.
> 7. **G — the fleet reading. Done, 2026-10-16.** `fleet/fleet-reading.mjs` reads every steward's record into one dataset and builds the dashboard, `fleet/Stewardship Health.html`; reading 1 is `fleet/reading.json`. Loudon: "I just looked and learned so much." It runs again whenever either of us wants it.
> 8. **H — next: Max blocks, and the Max patching standards they teach.** Max work is paused for every steward until the standards exist. The seed is what Loudon's own Max work outside the palace already taught, brought in through the Harvest's Lessons from outside (`_ops/Harvest Ceremony.md`) and read closely with him. Then, in working blocks, Loudon and this page open the 24 Max and Live files the stewards wrote and nobody has opened — loads, compiles, sounds, his verdict — and each failure tests the standards or adds to them. A block starts when Loudon wakes this page and asks for one; the agenda is `fleet/max-blocks.md`. The first block also decides where the standards live. The move is done when Loudon lifts the pause.
> 9. **I — a steward for this page.** A service steward with a role line like the [[Shopkeeper]]'s, on a slower rhythm — weekly, after a heartbeat batch — whose cycle is the fleet reading and the next block's agenda. Next when Loudon says go.
>
> How a project leaves stewardship is not a step on this path. It stays an open question, carried by the baton, until Loudon wants to design it with this page.
<sub>`plan-2026-10-21T09-55-47-04-00` · plan revised · agreed 2026-10-21T09:55:47-04:00 · Loudon</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="plan-2026-10-16T08-07-41-04-00" -->
### 2026-10-16 — Plan revised: H is seeded by the lessons from Loudon's outside Max work

Loudon, 2026-10-16: bring the lessons of his outside Max project into the palace without its contents, through the Harvest inbox ("I love the idea of a harvest inbox"); they seed the Max patching standards before the first block.

_The plan before this change:_

> **Where this is going.** This page is Loudon's partner in making the palace's projects. The stewards build between sessions; this page takes on what they can't do alone — the work that needs his hands and ears — and keeps stewardship honest by reading the fleet and saying what it sees. The first six stages built the machinery, the seventh gave it a way to read itself, and the next is the first thing we make together.
>
> **The path**
>
> 1. **A — a steward run by hand on one project. Done.** Five hand-run cycles on [[Generative Sample Libraries]] in May 2026 proved a page can steward itself, and surfaced the spec gaps the orchestrator went on to close.
> 2. **B — the orchestrator that runs one cycle. In production.** Every steward cycle goes through it (`_ops/stigmergy/orchestrator/`).
> 3. **C — scheduling. The heartbeat lane.** launchd wakes the heartbeat each morning; when a batch is due it fires the due stewards through STIGMERGY's steward lane, inside the limits in `_ops/heartbeat/limits.json`, and the PROJECTS deck shows it as it runs.
> 4. **D — answering from STIGMERGY. Shipped.** Loudon answers a steward's ask on the TRICKSTER tab or in its scroll, not by hand-editing the board.
> 5. **E — the automated Trickster. In shadow.** It proposes grants and escalations and posts nothing. It waits on Loudon's review of its shadow digest, and on his `--live` switch, one rule at a time.
> 6. **F — Two Paths. Built, dry-run only.** It would build both branches of a fork so Loudon picks from finished work; it has never dispatched a branch.
> 7. **G — the fleet reading. Done, 2026-10-16.** `fleet/fleet-reading.mjs` reads every steward's record into one dataset and builds the dashboard, `fleet/Stewardship Health.html`; reading 1 is `fleet/reading.json`. Loudon: "I just looked and learned so much." It runs again whenever either of us wants it.
> 8. **H — next: Max blocks, and the Max patching standards they teach.** Max work is paused for every steward until the standards exist. In working blocks, Loudon and this page open the 24 Max and Live files the stewards wrote and nobody has opened — loads, compiles, sounds, his verdict — and each failure becomes a lesson for the standards. A block starts when Loudon wakes this page and asks for one; the agenda is `fleet/max-blocks.md`. The first block also decides where the standards live. The move is done when Loudon lifts the pause.
> 9. **I — a steward for this page.** A service steward with a role line like the [[Shopkeeper]]'s, on a slower rhythm — weekly, after a heartbeat batch — whose cycle is the fleet reading and the next block's agenda. Next when Loudon says go.
>
> How a project leaves stewardship is not a step on this path. It stays an open question, carried by the baton, until Loudon wants to design it with this page.
<sub>`plan-2026-10-16T08-07-41-04-00` · plan revised · agreed 2026-10-16T08:07:41-04:00 · Loudon, written by this page grown up</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="plan-2026-10-16T00-36-56-04-00" -->
### 2026-10-16 — Plan revised: G done; next, Max blocks and the patching standards they teach

Loudon, 2026-10-16, after reading the dashboard: this page is his partner in making the projects; pause Max work until we develop Max patching standards, and work the unopened patches together in blocks he asks for.

_The plan before this change:_

> **Where this is going.** Every stewarded page advances at the rhythm its stage asks for, and Loudon can see at a glance how the whole fleet is faring, so he and this page keep improving stewardship together. The first six stages built the machinery. The next two give the system a way to read itself.
>
> **The path**
>
> 1. **A — a steward run by hand on one project. Done.** Five hand-run cycles on [[Generative Sample Libraries]] in May 2026 proved a page can steward itself, and surfaced the spec gaps the orchestrator went on to close.
> 2. **B — the orchestrator that runs one cycle. In production.** Every steward cycle goes through it (`_ops/stigmergy/orchestrator/`).
> 3. **C — scheduling. The heartbeat lane.** launchd wakes the heartbeat each morning; when a batch is due it fires the due stewards through STIGMERGY's steward lane, inside the limits in `_ops/heartbeat/limits.json`, and the PROJECTS deck shows it as it runs.
> 4. **D — answering from STIGMERGY. Shipped.** Loudon answers a steward's ask on the TRICKSTER tab or in its scroll, not by hand-editing the board.
> 5. **E — the automated Trickster. In shadow.** It proposes grants and escalations and posts nothing. It waits on Loudon's review of its shadow digest, and on his `--live` switch, one rule at a time.
> 6. **F — Two Paths. Built, dry-run only.** It would build both branches of a fork so Loudon picks from finished work; it has never dispatched a branch.
> 7. **G — next: the fleet reading.** This session hand-runs its first cycle, in the bundle's `fleet/` workshop: a script that reads every steward's record — the registry, each steward's state and history, the board, the scrolls, the heartbeat's batches — into one dataset; a first written reading of the fleet; and a visual dashboard of stewardship health. All three go to Loudon with suggestions. The move is done when he finds the reading useful enough to want it again.
> 8. **H — after the fleet reading proves useful: a steward for this page.** Stand up a steward for Project Stewardship System as a service steward, with a role line like the [[Shopkeeper]]'s, on a slower rhythm — weekly, after a heartbeat batch. What it ships each cycle is the fleet reading.
>
> How a project leaves stewardship is not a step on this path. It stays an open question, carried by the baton, until Loudon wants to design it with this page.
<sub>`plan-2026-10-16T00-36-56-04-00` · plan revised · agreed 2026-10-16T00:36:56-04:00 · Loudon, written by this page grown up</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="plan-2026-10-16T00-21-28-04-00" -->
### 2026-10-16 — Plan agreed: the stages as they stand, and two moves ahead

Loudon, 2026-10-16, "yes to all": the stage path from A to F becomes the Plan, each stage marked where it stands, with the fleet reading next and a service steward for this page after it.
<sub>`plan-2026-10-16T00-21-28-04-00` · plan agreed · agreed 2026-10-16T00:21:28-04:00 · the Concierge, on Loudon's yes</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="milestone-2026-10-15-grown-up" -->
### 2026-10-15 — A steward is grown up for its own page and bundle

Every cycle now reads ELDER, may edit its own page and bundle, lists each edit in its post as `page_edits`, and the cycle commits it by name once its frontmatter parses. Another page, a new entry and canon stay proposals. No live cycle has used it yet.
<sub>milestone · backfilled 2026-10-16 from git · `10751829`</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="milestone-2026-10-15-own-ledger" -->
### 2026-10-15 — A steward grows its own tuning ledger at its first offered lesson

The first time a cycle offers a lesson, the steward's page gains a tuning ledger and the lesson is filed straight in. A left-rough note never grows one.
<sub>milestone · backfilled 2026-10-16 from git · `61397b2f`</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="milestone-2026-10-15-recurring-rough" -->
### 2026-10-15 — The scroll's Now lists left-rough notes that keep recurring

A note a cycle leaves rough, said again in later cycles, shows on Now oldest first ("rough since cycle 22: nobody has heard it"), so an unpaid debt shows where Loudon already reads. No scroll has shown one yet.
<sub>milestone · backfilled 2026-10-16 from git · `1921ee8b`</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="milestone-2026-10-15-ignored-file" -->
### 2026-10-15 — A cycle commit leaves out an ignored file and names it

One ignored artifact no longer leaves a whole cycle uncommitted: the file is named in the commit body and the rest commits.
<sub>milestone · backfilled 2026-10-16 from git · `fb354c93`</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="milestone-2026-10-14-heartbeat-lane" -->
### 2026-10-14 — The heartbeat runs through STIGMERGY's steward lane, with limits

`batch.mjs` fires the due stewards through the same lane a deck click uses, so the PROJECTS deck shows the batch as it runs, inside the hard limits in `_ops/heartbeat/limits.json`. Made after one unlimited batch ran 35 cycles unseen.
<sub>milestone · backfilled 2026-10-16 from git · `52c00c0c`</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="milestone-2026-10-13-run-cap-three" -->
### 2026-10-13 — The run cap drops from ten cycles to three

Loudon's word, after watching a nine-steward queue: ten cycles unseen is a long way down a poor path.
<sub>milestone · backfilled 2026-10-16 from git · `e7c428b6`</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="milestone-2026-09-25-plan-zone" -->
### 2026-09-25 — Every scroll gains a Plan, the path agreed with Loudon

The Plan replaces `staging.md` and changes only with Loudon's yes; a steward proposes a revision with its evidence (SCHEMA v1.25, `d4cb3fa1`).
<sub>milestone · backfilled 2026-10-16 from git · `8c1cad61`</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="milestone-2026-09-25-daw-assets" -->
### 2026-09-25 — Stewards make Ableton, Max, Gen~ and RNBO assets and demo them

A steward tries the real asset, names what it could not verify, and records each failure as a Gotcha on the owning Specialist.
<sub>milestone · backfilled 2026-10-16 from git · `ce99d82d`</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="milestone-2026-09-25-shopkeeper" -->
### 2026-09-25 — The Shopkeeper becomes an ordinary steward

A steward can tend a service: one wake path and one commit path, with a `role` line in the manifest. The special sweep retired.
<sub>milestone · backfilled 2026-10-16 from git · `bbc3fb0e`</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="milestone-2026-09-25-commits-what-it-ships" -->
### 2026-09-25 — A steward's cycle commits what it shipped

The deterministic step commits the files a cycle's messages listed as made, scoped to its own bundle, with its machinery, scroll and the board. The model never runs git.
<sub>milestone · backfilled 2026-10-16 from git · `569574a5`</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="milestone-2026-09-25-interrupted" -->
### 2026-09-25 — A cycle the harness cut off is interrupted, not barren

A usage limit, an expired login or an unsupported model is read from the harness's own error records; no barren count, and a usage limit stops the batch.
<sub>milestone · backfilled 2026-10-16 from git · `4d33744c`</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="milestone-2026-09-23-scrolls-deck-run" -->
### 2026-09-23 — Scrolls, the PROJECTS deck, the run and the barren rule

Every project gets a scroll (36 backfilled, 20 `plan.md` files retired); the PROJECTS deck puts every project on one screen; an activation becomes a run; a second barren cycle marks a steward STALLED. Built in `40925997`, `a556fae3`, `c7333fac`, `c666210b`.
<sub>milestone · backfilled 2026-10-16 from git · `432ca9d4`</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="milestone-2026-06-09-mac-heartbeat" -->
### 2026-06-09 — The heartbeat moves to the Mac

The steward batch runs as a launchd job on the Mac, where the Shop's tools live, instead of a Cowork scheduled task in the Linux sandbox.
<sub>milestone · backfilled 2026-10-16 from git · `745a8902`</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="milestone-2026-06-09-bundle-local" -->
### 2026-06-09 — Bundle-local stewardship: what a steward knows lives with its page

The Machinery/Content Split: each steward's plan and decisions move into its page's bundle, `state.json` slims to runtime, stage and vector are read live from frontmatter. Built in `56864ccf` to `52774391`.
<sub>milestone · backfilled 2026-10-16 from git · `3ba3eab1`</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="milestone-2026-06-07-boldness" -->
### 2026-06-07 — Steward Boldness: every cycle ships a made thing

The rule that every cycle ends with a question is inverted; a cycle that only asks is a failed cycle.
<sub>milestone · backfilled 2026-10-16 from git · `733ea0d4`</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="milestone-2026-05-29-stage-f" -->
### 2026-05-29 — Stage F, Two Paths, built — dry-run only

Build both branches of a fork and let Loudon pick from finished work. Every phase defaults to dry-run; it has never dispatched a branch.
<sub>milestone · backfilled 2026-10-16 from git · `ffc5cd23`</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="milestone-2026-05-29-stage-e" -->
### 2026-05-29 — Stage E, the automated Trickster, built — shadow only

A deterministic rules engine triages the TRICKSTER inbox and proposes; it posts nothing until a rule is switched `--live`. Loudon's first shadow review followed the same day (`d2c8c7ac`).
<sub>milestone · backfilled 2026-10-16 from git · `77760f60`</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="milestone-2026-05-27-stage-c" -->
### 2026-05-27 — Stage C's thin path and the first multi-steward batch

`batch-plan.js` and `batch.md` choose the due stewards; GSL, Generative Wavetable Libraries and Shepard cycled in one batch (`aeee7f04`).
<sub>milestone · backfilled 2026-10-16 from git · `201d0332`</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="milestone-2026-05-04-stage-b" -->
### 2026-05-04 — Stage B, Orchestrator v0.1, complete

`runAgentCycle` built in six phases, each green.
<sub>milestone · backfilled 2026-10-16 from git · `9ac245d2`</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="milestone-2026-05-04-stage-d" -->
### 2026-05-04 — Stage D, STIGMERGY v0.2: Trickster posting

Loudon answers asks from STIGMERGY instead of hand-editing the board.
<sub>milestone · backfilled 2026-10-16 from git · `f0c9e8fa`</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="milestone-2026-05-03-stage-a" -->
### 2026-05-03 — Stage A, a steward run by hand on Generative Sample Libraries

Five hand-run cycles from Cowork, 2026-05-03 to 2026-05-04. It shipped GSL's Phase 2 and wrote back to its own page, and surfaced the nine spec gaps and four voice findings the Context keeps. The pilot ran uncommitted; its files were first committed in `a5ca537b` (2026-05-09).
<sub>milestone · backfilled 2026-10-16 from git · `a5ca537b`</sub>
<!-- /scroll:entry -->
<!-- scroll:making:end -->
