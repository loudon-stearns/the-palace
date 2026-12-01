---
title: "The Shop — tuning"
born: 2026-11-17
links:
  - target: "[[The Shop]]"
    type: connects-to
    label: tuning-for
forward_vector: "I am The Shop's record of what using its bench has taught it: what a maker met at `Shop/shop.mjs` that the bench could not do, each line owed until the Shop reviews it, so a finding made in some other page's workshop reaches the tool it is about."
ledger: tuning
standards:
  for: "what running the bench (Shop/shop.mjs) taught the Shop about the bench itself"
  run: "a round of making that went through the bench"
  line: "- from <who> · <date> · <the finding> · owed a review"
  read: "every line not yet paid, before the bench is changed"
  writes: "by hand, by an elder, in the commit that records the round"
  merge: union
  kept: git
  trim: never
---

# The Shop — tuning

What using the bench taught the Shop. A Specialist's lessons go on that Specialist's ledger; this ledger is for the bench itself, which has no ledger of its own. Opened by the Concierge on 2026-11-17 because a round's findings about the bench had nowhere to land. If the Shop would rather keep them elsewhere, this is one file to move. Newest last.

## From the second light round's first five pieces — 2026-11-17

Found by five makers and five challengers working through `node Shop/shop.mjs run`, gathered by the working session in `Enrichment/light-round-2026-11-2/pauses/pause-1.md` § What the bench could not do, and carried here by the Concierge. The first six are the session's, in its words; the last four are the Concierge's, from placing and presenting the five.

- from the light round's makers · 2026-11-17 · A project's own instrument has no place in a chain. The bench refused "Mycelial Reverb plugin engine (Algorithm.h)" unless it began "hand:", so a project earns no ledger line. Loudon wants light pieces to use more of the projects (2026-11-11); the bench cannot yet say when one did. · owed a review
- from the light round's makers · 2026-11-17 · `check` resolves a file against the first job that lists it. When a picture got its own job, `check` showed it as CHANGED though its job matched. · owed a review
- from the light round's makers · 2026-11-17 · Provenance's chain text is not updated when a rerun adds a step; only hashes are compared. One piece's record does not name the step that lowered the file 1.40 dB. · owed a review
- from the light round's makers · 2026-11-17 · Inputs are hashed only if the job lists them, and nothing says when they are missing. · owed a review
- from the light round's makers · 2026-11-17 · A maker who iterates through the bench leaves a run line each time. There is no quiet rerun for the same job on the same day; one job left four lines on two ledgers. · owed a review
- from the light round's makers · 2026-11-17 · A wrong `--taught` line cannot be withdrawn by the one who wrote it. One said "0.2 to 1.3 s" where the measurement was 0.04 to 1.34 s; it took an elder's correction line. · owed a review
- from the Concierge · 2026-11-17 · A `--taught` lesson is copied to every Specialist in the job's chain, whoever it is about. A lesson about Stable Audio Open's rate and one about the bench itself landed on Drawn SVG's ledger. · owed a review
- from the Concierge · 2026-11-17 · `present` cannot leave a page's scroll out. Presenting a piece made for a project writes a link on that project's scroll, whose plan is Loudon's and whose trail is its steward's. Mycelial Reverb's piece was left unpresented for that reason. · owed a review
- from the Concierge · 2026-11-17 · The link `present` leaves on a page's scroll says "Nothing here is wired into the page" and lists every job's outputs. Neither is true once a piece is placed in the page's rich face and a first version has been sent back: Walk Ceremony's scroll now lists its withdrawn first version beside the placed one, and the jobs file's `notes` do not reach that link. · owed a review
- from the Concierge · 2026-11-17 · Placing copies "made with" into a piece's `by` line by hand, because the rich-face manifest has no field for it and the renderer shows none. The placed copy also takes a new name, so `check` on a page's bundle finds nothing that accounts for it; the manifest carries a `made_in` block pointing back at the job. · owed a review

## From the second light round's second five — 2026-11-17

Relayed by the working session from its makers and challengers, carried here by the Concierge. The second repeats a finding above and is kept because it happened again.

- from the light round's makers · 2026-11-17 · `check` counts copied project inputs as files nothing accounts for, though the job lists and hashes them. Animate the Background's five copies of BLUELINE's files read as "5 that nothing accounts for" beside 3 that match. · owed a review
- from the light round's makers · 2026-11-17 · Again: a `--taught` lesson is copied to every Specialist in a chain, relevant or not. Kokoro's two lessons, one about ffmpeg's loudnorm and one about re-rendering a past take, are on Drawn SVG's ledger and Sound from Code's too. · owed a review
- from the Kokoro maker · 2026-11-17 · ffmpeg's two-pass loudnorm, asked for `linear=true`, ran in dynamic mode on an 11.4 s read and lifted the quiet between words: a 140 ms quiet measured on the raw take was 110 ms on the saved file. Measure a timing claim after loudness, and check `normalization_type` in the second pass's JSON. The lesson is on ffmpeg's ledger in the maker's words; it is here because it changes what the bench's house numbers cost a piece about timing. Another session met the same switch the same day, the other way round, on a clip under 3 s. · owed a review
- from the Animate the Background maker · 2026-11-17 · STIGMERGY's `/api/file` still serves mp4 as octet-stream, while `/rich/` serves it correctly. Reported by the maker; not checked by the Concierge. A finding for the app more than the bench, kept here until it has a better home. · owed a review
- from the Concierge · 2026-11-17 · A face has no way to offer a still in place of a loop on a small screen: one piece is one file at every width. Animate the Background's still went in as a second piece beside its loop. · owed a review

## From the Shop round — 2026-11-29

Found by three makers and three challengers who made chained pieces through `node Shop/shop.mjs run` on 2026-11-17 and 2026-11-29, gathered by the working session in `Enrichment/shop-round-2026-11/findings.md` § Findings for the Shop (items 1 to 10 and 35 to 38), and carried here by the Concierge on Loudon's "Yes, commit and draft" of 2026-11-29. Three lines repeat a finding above and are kept because it happened again. Where the Concierge read the code, the line says so; nothing else was checked. The last line is not about the bench and is kept here until it has a better home.

- from the Shop round's makers · 2026-11-29 · The bench has no `--help`. `workshop --help` makes a workshop folder named `--help` (the working session did so on 2026-11-17 and removed the folder), and `node Shop/shop.mjs --help` prints usage and exits 1. Read in the code by the Concierge: `workshop` takes its first argument as the folder, unchecked. · owed a review
- from the Shop round's makers · 2026-11-29 · Again: `--taught` writes its lesson to every Specialist in the batch. A lesson about Manim from the bell film landed on Kokoro's, Whisper's, Sound from Code's and ffmpeg's ledgers; the 2026-11-29 card reviews settled each as Manim's. The makers' workaround: run that Specialist's jobs as their own batch. Their ask: let `--taught` name a Specialist, or warn when a batch spans several. · owed a review
- from the Shop round's makers · 2026-11-29 · Again: every run is a ledger line, so makers iterate outside the bench and the record shows one clean run, not the making. The walk film wrote seventeen lines on seven ledgers, five of them for a recut that changed only wording, and the lines for its 54 s and 56 s cuts stand beside the 59 s cut that replaced them. All three makers reported it. Their ask: a draft run that writes no ledger line. · owed a review
- from the Shop round's makers · 2026-11-29 · `check` matches an output by basename in the file's own folder, so any output in a subfolder reads "nothing says what made it" though provenance hashes it (the flute: 49 files, 0 matched; the walk: 73 files, 1 matched). It also walks git-ignored caches and venvs. Their ask: walk up to the nearest `provenance.json`, match on the relative path, skip ignored files. · owed a review
- from the Shop round's makers · 2026-11-29 · An output must be a file. A job that makes a folder of 21 files lists each or leaves them unhashed. Their ask: let an output be a folder, hashed whole. · owed a review
- from the Shop round's makers · 2026-11-29 · A directory in a job's `inputs` crashes `run` with EISDIR after the jobs have run and before provenance or any ledger line is written. Read in the code by the walk film's maker, 2026-11-29. · owed a review
- from the Shop round's makers · 2026-11-29 · `$SHOP_TOOLS` unquoted fails, because the palace path has a space; the header comment's own example exits 126. Their ask: quote it in the example and in the README the bench writes into a workshop. · owed a review
- from the Shop round's makers · 2026-11-29 · A failed job does not stop the jobs after it in the same run. They ran on older files and each earned a ledger line. Read in the code by the Concierge: a failed job is skipped and the loop goes on. · owed a review
- from the Shop round's makers · 2026-11-29 · `made_for` is cut at its first colon or full stop in the ledger line. The walk's lines end "(the first is in v1" for that reason. Read in the code by the Concierge. · owed a review
- from the Shop round's makers · 2026-11-29 · Still so: a `hand:` step in a chain logs nothing. Known since 2026-11-15 on the Shop's baton, and written here because a baton is deleted when it is caught. · owed a review
- from the Shop round's makers · 2026-11-29 · Not the bench, the roster: no Specialist owns an instrument built from plain Web Audio nodes. The flute's shipped voice is about 45 lines of plain Web Audio and went into its chain as `hand:`, so no ledger learned from it; Tone.js is for Tone's voices and Web Audio Worklet for sample-by-sample DSP. Three lessons from that voice have no ledger to land on and wait in the findings file, items 36 to 38: SFZ's `loop_end` is inclusive and Web Audio's `loopEnd` exclusive (one sample short put a step at every wrap on 17 of 21 takes); a resampling player can blend across the frame after the loop end (one maker's diagnosis, not second-checked); a seam check must measure the curve break and take its loop length from the SFZ, not from the page it checks. Whether this is a new Specialist, a wider Tone.js or Sound from Code, or nothing, is Loudon's to say. · owed a review

## From the second light round's third five — 2026-11-30

Found by five makers and their challengers working through `node Shop/shop.mjs run` on 2026-11-29, gathered by the working session in `Enrichment/light-round-2026-11-2/pauses/pause-3.md`, and carried here by the Concierge, who ran `check` on each folder at placing.

- from the light round's makers · 2026-11-30 · Again: `check` counts a job's listed, hashed inputs as files nothing accounts for. Comic and Cinema's six copies of BLUELINE's boards and Lao Tzu's six scans read as "nothing says what made it", though each is in its job's `inputs` with a hash; Lao Tzu's seventh is a crop the maker made and listed nowhere. Run by the Concierge on 2026-11-30: 6 of 10 and 7 of 11. · owed a review
- from the light round's makers · 2026-11-30 · Again: `check` does not find an output in a subfolder. Blocked, Not Prompted's five jobs hash their outputs under `renders/` and `blender/`, and `check` on the folder reads 34 made files, 4 matching and 30 that nothing accounts for; some of the thirty are listed inputs under `kept/`, the same miss as the line above. Run by the Concierge on 2026-11-30. · owed a review
- from the light round's makers · 2026-11-30 · Again: there is no quiet rerun. One piece, Blocked, Not Prompted, left four run lines and a lesson on ComfyUI's ledger, a line on Blender's and two on Drawn SVG's; the five pieces together left twelve on Drawn SVG's. A remake changes an output, so the lines cannot be avoided by care. · owed a review
- from the Concierge · 2026-11-30 · A corrected claim does not reach provenance. Lao Tzu's `jobs.json` claim was corrected after its last run, so `provenance.json` and the section `present` writes from it still carry the earlier wording; and a comment-only edit to an input (Preset Oracle's `capture.mjs`) leaves its recorded hash stale with no way to say the change ran nothing. Both are noted by hand in the placed manifests. · owed a review

## From the second light round's fourth five — 2026-12-01

Carried here by the Concierge from placing the five pieces made through the bench on 2026-11-30 and 2026-12-01.

- from the Concierge · 2026-12-01 · `present` links every output of every job on a Specialist's scroll, and nothing in a job file can leave one out. Steer the Generator's first job lists 37 copied BLUELINE files under `data/` as outputs, among them frames the piece keeps off its face, and a scroll shows a linked image in place. The bench wrote all 37 links to Drawn SVG's scroll; the Concierge took them out by hand and said so in the section, and presenting again would write them back. · owed a review
- from the light round's makers · 2026-12-01 · Again: `check` does not find outputs in subfolders. Manim CE's twelve kill-test files, Wavetable Scanner's ten under `out/` and `v2/` and Steer the Generator's thirty-one read as files nothing accounts for, though their hashes match. Run by the Concierge on 2026-12-01: 4 of 16, 4 of 14 and 7 of 38. · owed a review

