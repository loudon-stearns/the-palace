---
title: Worktree Practice
type: practice
pillars:
  - tools
  - practice
born: 2026-06
stage: growing
forward_vector: "I keep every line of work on its own HEAD so no agent's commit lands on another's branch, and I teach each ceremony to reach back to the trunk for canon. I want to grow from a git convenience into the palace's default posture on parallel work — a swarm of isolated hands, one convergent trunk."
links:
  - target: "[[Deposit Ceremony]]"
    type: connects-to
    label: "routes-canon-home"
  - target: "[[Baton Ceremony]]"
    type: connects-to
    label: "carries-my-coordinate"
  - target: "[[STIGMERGY]]"
    type: connects-to
    label: "shares-one-write-path"
  - target: "[[SCHEMA]]"
    type: connects-to
    label: "honors-one-write-path"
  - target: "[[The Dichotomy of Control]]"
    type: mirrors
    label: "own-HEAD-own-control"
  - target: "[[Closing Well]]"
    type: connects-to
    label: "close-before-teardown"
  - target: "[[How the Palace Commits]]"
    type: deepens
    label: "the-worktree-stage"
---

# Worktree Practice

![[Worktree Practice — hero.png]]

For any sustained, commit-producing work in the palace, spin up an isolated **git worktree** — its own branch, its own HEAD, its own directory — before starting, rather than working in the shared primary checkout. The machinery lives in `_ops/worktree/` (`new-worktree.mjs` + the `symlinks.json` manifest + `SKILL.md`): a worktree is created with `node _ops/worktree/new-worktree.mjs --name <branch> --profile <p>` and torn down with `--remove`.

## Why it exists

Born 2026-06-16, after a concurrent agent switched the shared working tree's branch out from under an in-progress session and a commit landed on the wrong branch. Two failure modes, two fixes:

- **Branch thrashing.** Many agents sharing one checkout switch its branch continuously; a commit lands on whatever branch HEAD points to *at commit time*. An own-worktree has its own HEAD — immune.
- **Missing tooling.** A fresh worktree holds only *tracked* files, so the 16 GB gitignored `_tools/` (ComfyUI venv + weights) is absent. The companion practice — symlinking the heavy/secret state back from the canonical owner — fixes that without a re-download. Profiles (`docs`, `shop`, `blueline`, `stigmergy`, `full`) pick the smallest symlink set that fits the work. A mirrored `node_modules` is the owner's install itself, so a dependency change cuts those links before installing (`_ops/worktree/SKILL.md`).

## The primary is the canon trunk

A branch lives in only one worktree at a time, so `main` is checked out in exactly one place — the **primary checkout** (the same canonical worktree the symlink manifest calls the *owner*). That makes the primary the only path by which canon can reach `main`. The standing rule: **the primary stays permanently on `main` — no agent ever `git checkout`s it; if you need a branch, you make a worktree.** This is the worktree practice's own telos — when everyone works in their own worktree, nobody thrashes the primary, and it stays on `main` by itself. The committer refuses to commit there while it is off `main`, and says how to get back; restore it before writing canon, never commit canon blind.

The rules every session keeps at the trunk live in [[How the Palace Commits]] § Rules at the trunk.

## How the ceremonies live here

A worktree isolates HEAD, which is exactly what makes canon and coordination need a rule: **canon and coordination always write to the trunk (the primary, on `main`); in-progress work lives where it lives.**

- **[[Deposit Ceremony]]** is canon, and canon is `main` — so a deposit's entries and weave_flags reach `main` either way: written in the main checkout and committed there by name, or prepared on a branch in a worktree and landed with `palace-land`. The commit body *is* the record (`Palace-Kind: deposit`; the [[Deposit Ceremony — Deposit Archive|Deposit Archive]] is frozen, no row to append). A deposit never strands canon on a feature branch.
- **[[STIGMERGY]]**'s blackboard is a tracked, append-only file; per-branch copies fragment and merge-conflict, so every worktree **appends to the trunk's physical file**. This keeps the stigmergic field one shared field and *satisfies* [[SCHEMA — Reference]] §9's one-write-path rather than breaking it. (The Deposit Archive is no longer appended to — it is frozen; a deposit's record is its commit.)
- **[[Baton Ceremony]]** is the opposite case: a baton continues *in-progress work*, which legitimately lives on a feature branch. So a cross-worktree baton carries a **worktree coordinate** (branch · dir · profile) and must be announced on the trunk's board — the only globally-visible rendezvous.
- **The [[STIGMERGY]] server** writes to whichever board its launch checkout resolves to (`PALACE_ROOT`, else the checkout root). A server run *in a worktree* is for **developing/testing the app** — local throwaway board, never merged — while **real coordination runs on the primary** (root auto-resolves to the owner) or with `PALACE_ROOT=<owner>`. This is the seam where the worktree `node_modules` auto-mirror meets the canon-trunk rule: the mirror makes the app *runnable* in a worktree; the rule keeps *real* coordination on the trunk.

## Closing a worktree well

A worktree has a lifecycle, and teardown is a *close* — the same boundary [[Closing Well]] is about, in a new register (branch + directory, not session + instance). `--remove` is symlink-safe and `--delete-branch` **safe-deletes** (`git branch -d`, refusing to drop commits not merged to the trunk; `--force-delete` is the deliberate-discard escape), but the tool only guards *mechanical* loss. The close itself is yours: before tearing down, is the canon committed to the trunk, the in-progress move merged / cherry-picked / **batoned** (with its worktree coordinate), the lost branches parked in their owning entries, and the unverified named? A teardown that drops an unmerged thread with no punchlist is a failed close. And the canon-trunk rule is itself [[Closing Well]] at the branch boundary: canon stranded on a feature branch is work the next person, sitting on `main`, cannot pick up. The same goes for a desktop session: before Loudon archives one, `trunk-state.mjs --sessions` shows what its worktree and the branches it wrote still hold that main lacks, with the pile it seems to be in — a suggestion for him to check, never a verdict.

**A desktop session's worktree.** The app gives each session a folder under `.claude/worktrees/`, a full copy of every tracked file (about 3 GB on 2026-11-29), and nothing removes it. Archiving the session does not: the app keeps the folder, detaches it, and holds it ready for a new session. So the folder is removed as its own step. Loudon removes it, or an agent does on his yes for the folders it has named to him. No agent removes one on its own judgment, and the roll call's "can go" is a suggestion.

The order holds every time. He judges the session done. What git ignores in the folder is listed, because `git worktree remove` deletes ignored files without a word and a clean tree says nothing about them. What must be kept is rescued. Then the preview, then the removal through `new-worktree.mjs --remove`. The branch stays, and the archived conversation is not touched.

Rescued means this. A made thing with no other copy, such as a rough, a render or a draft, is copied to the main checkout and compared with its copy before the folder goes, or let go by name on his word. What a script rebuilds, such as a build tree, a cache or an install, is let go, and the large ones are named. A Daily Page morning whose close has landed needs no rescue: its close already chose what to keep ([[The Daily Page]] § The close). The steps are in `_ops/worktree/SKILL.md` § Teardown.

## Gotchas

- **Don't `git stash` in the shared primary.** It resets mtimes on every file it touches (dating evidence lost twice, 2026-09-22) and can sweep another session's uncommitted work along with yours — the same branch-thrashing risk this practice exists to end. Commit or move the work into your own worktree instead.

## The resonance

A worktree is [[The Dichotomy of Control]] in git: your own HEAD is the one thing fully yours, immune to what other agents do to the shared trunk. The practice draws the Stoic line — act within your worktree (*prohairesis*), converge on the trunk (the shared *fortuna* of canon) only deliberately.

## Forward Vectors

- Name the still-missing canon: is the 2026-06-16 branch-thrashing incident that birthed this worth its own breakthrough entry, or does it live well enough in machinery + memory?
- Watch whether a scheduler ever picks up cross-worktree batons from the trunk's board automatically — the announcement convention is built for that future ant.
- ✓ **Happy path verified 2026-06-17** (end-to-end run from a real `stigmergy`-profile worktree): owner-resolution from the worktree landed on `main`; the worktree's board was a separate inode (the fragmentation risk is real, so "append to the trunk" is earned); the `PALACE_ROOT` server seam resolved worktree-vs-owner as designed; the `node_modules` auto-mirror covered all 5 workspace dirs; teardown unlinked all 6 owner-pointing symlinks with the owner's install intact. Two writers racing the owner's index was the door's first test (2026-10-14): with one lock held through every write, 0 of 16 trials went wrong, against 9 of 17 without it.
- ✓ **Enforce vs. trust, answered by the door (2026-10-14).** Teardown's safe-delete refuses to strand unmerged work (2026-06-17), and the committer now refuses to commit while the main checkout is off `main` or a merge is half done, naming the way back. The ear hears whatever goes around it. In the door's first week (to 2026-10-21) main moved 263 times and none went around the door, so no fence went up; the measure is in [[Worktree Practice — spec — the door]].
