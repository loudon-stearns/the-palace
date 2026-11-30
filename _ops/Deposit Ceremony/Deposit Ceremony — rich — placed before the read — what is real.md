---
title: "Deposit Ceremony — rich — placed before the read — what is real"
born: 2026-11-29
links:
  - target: "[[Deposit Ceremony]]"
    type: connects-to
    label: rich-face-of
forward_vector: "I keep, whole and in the maker's words, what is real and what is a choice in the piece beside me, so a reader of the face can tell a finding from a decision."
---

**What is real and what is a choice**

- **Real: the commits.** D-2026-11-04-AUDILLUSIONS is five commits on branch `deposit/auditory-illusions` (`4bee43f9`, `c5dc144a`, `fab93999`, `bd90c3bf`, `47a76840`) and the merge `f91572e2`.
  - `deposit-record.json` holds them, and every run checks the record against git.
  - The record also confirms that the five commits follow one another, that they are the only commits on the branch, and that the merge takes the last one.
- **Real: the times.** They are commit times, not event times. Each read happened before its commit, at a time the record does not give.
  - 08:48:13 to 09:01:38 on 4 Nov is 13 min 25 s.
  - The gap is 3 d 22 h 51 min. The picture shows "3 days 22 h", rounded down.
  - The last fix and the merge are 9 s apart.
- **Real: the fix counts.** Each is the commit body's own count, checked against git's numstat.

| Commit | What it is | Count in the body | Lines changed |
|---|---|---|---|
| `c5dc144a` | factual fixes | 3 bullets | 4 |
| `fab93999` | cold read | (1)–(21); items 18 and 21 share one line | 31 |
| `bd90c3bf` | second read | (1)–(6) | 6 |
| `47a76840` | the repeat | 1 | 1 |
| `4bee43f9` | the words written | — | 239 (166 page + 73 Context) |

  - A "fix" is whatever its body counts as one. Fixes vary in size, and the counts are not weights.
- **Real: the last fix.** `47a76840`'s body: "The repeat flagged after the second read".
  - The repeated `mirrors` was made by the second read's own fix commit. In `bd90c3bf`, the Context's Whisper line gained "`mirrors` names the shared move" but kept "Drawn as `mirrors`".
  - `47a76840` cut the second phrase. `make2.py` checks both diffs.
  - The label says only what the body says: a repeat, cut on landing.
- **Real: the verify state.** Each 4 Nov commit says `Palace-Verify: unverified`. The 8 Nov fix and the merge say `verified`.
- **Real: why it was placed before the read.** The tuning ledger (line 157 of `Deposit Ceremony — tuning.md`) reads: "The map's yes came as a title change, not as a read of the words, so the Concierge parked the words on a branch (step 6) rather than landing them." `make2.py` checks that sentence is still there.
- **"Read every word" is an agent's word, not a finding.** It is quoted from the merge's message and attributed on the picture.
  - The read is recorded in three places, all written by agents: the merge message, `47a76840`'s body ("read the words with that said"), and the ledger line above.
  - None of them dates the moment the words reached their reader.
  - A commit body has overstated a read before: see the ledger's correction line for D-2026-11-05-LTCSPEED.
- **Choice: the six, and how each met its read.** The six are every deposit with a run line under v2.8 or v2.9; the script checks the list against the ledger.

| Deposit | How it met its read | Source |
|---|---|---|
| BBSLOOK | read first | `94b53d49`: on the yes to the final text |
| HEARDRISE | read first | `77c674b9`: placed from the approved words |
| DSPLOOP | read first | `d659e922`: read whole in a reading copy before "Yes, place it" |
| OBSIDIAN-RETIRED | read first | `4f475baf`: yes to the final words; the draft waited as a file in The Shop's bundle, `1ab3271c` |
| LTCSPEED | landed on main before its words were read; read whole on 2026-11-08 | the ledger's correction line of 2026-11-08 |
| AUDILLUSIONS | placed on a branch, then read | this piece |

  - "Read first" rests on those agent-written bodies, so the picture says "by their commits". BBSLOOK's and OBSIDIAN's bodies say "yes to the final text/words", which implies a read without saying one.
  - BBSLOOK and HEARDRISE merged 5 min 53 s and 8 min after their first commits.
  - Before v2.8 the count is not taken. The rule this piece's anchor states was added to the page in v2.9 (`683c0aa5`, 2026-11-03), paying tuning items 15 and 22.
    - Item 22 says D-2026-10-06-WAVETABLE waited six days between the map and the yes, "safely in its worktree".
    - That deposit has only its landing commit in git (`8d3315d3`), so git cannot draw its wait.
- **Choice: the frame.**
  - The time axis is broken twice, and the two panels are on different scales (about 23 and 68 px a minute at 1000 px).
  - Where the branch leaves main is not drawn to time.
  - The frame ends at the merge. The deposit's commissioning baton to Enrichment (`01b19c9a`) came 5 min 54 s later, and its tuning run line (`7b9c1cd8`) 21 s later. Both are left out.
- **Choice: no person is named on the picture,** and the wait is not drawn as anyone's delay. The wait's figure is set smaller than the title and the exception line, so the picture's weight is on the claim, not the duration.

**Leaking in:** the Deposit Ceremony's own tuning ledger (the reason, and the six runs). There is no neighbour page.
