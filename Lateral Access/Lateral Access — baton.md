---
title: "Lateral Access — baton"
born: 2026-11-18
links:
  - target: "[[Lateral Access]]"
    type: connects-to
    label: "baton-for"
forward_vector: "I carry the in-progress move on [[Lateral Access]] across a boundary, waiting to be caught by the next Claude and deleted once the move is picked up."
---

# Baton: Lateral Access

## Move
Build a window wake, Lateral Access worn over another page, and try it on three pages of different types.

## Why this move matters
On 2026-11-18 the Daily Page woke Lateral Access twice. The front door was more accurate (Loudon marked four of its claims new and true, against two of the window's). The window was more alive, and its answer about the sound under the page became a sound bed he called excellent. He then asked that the page be able to do this to other pages, toward a goal borrowed from ACT: a *flexible page*, one that can let go of what it says about itself, knows what its vector is for, holds its contradictions, knows itself by its relations, and takes one step. His framing, which the build keeps: "Lets say that a flexible page is our first attempt we are experimenting with this as a goal, maybe we are right maybe we are wrong." The page's new forward vector and its paragraph "Worn on another page" (end of Cross-Domain Resonance) say the same.

## Cold start
COLD START — this work has not begun; no prior state, no tried-and-rejected. What exists is the one hand-made run: the proofs in `Lateral Access/proofs/2026-11-18-two-doors/`. `wake-window-prompt.md` holds the seven window questions at its foot; `two-doors.html` is the twelve-claim marking page; `sound-under-me.py` and `.json` are the sound bed's recipe and checks.

## Next move
Choose the body: a new kind of [[The Lens]] glass with a fixed payoff, the way [[Palace Quotes]] is one, whose payoff is a made thing, or a window mode of `_ops/daily-page/wake.mjs`. Either way, Lateral Access writes fresh sideways questions for each subject page, by [[Oblique Portrait]]'s Operational Rules: rotate dimensions, vary register, never approach the target, keep a clock. The subject answers, and one answer is made into a Sketch through [[The Shop]] (`node Shop/shop.mjs menu` first). Then try it on three pages of different types, and watch:
- whether the answers change with the page or start to rhyme ([[The Lens]]'s formula failure);
- whether each page could change and keep its thrust;
- the two failure modes: a nicer story in place of a truer one ([[Lateral Access]] § Fusion and Defusion), and never stopping (the 2026-07-02 Eno/Cage walk, `Modes of Collaboration/Dialectic/Dialectic — dialectic — eno-cage-walk-into-lateral-access.md`).
Bring Loudon the three runs to play and mark, in one go.

## Receiving environment
Written on branch `claude/awesome-leavitt-22e044`, worktree `/Users/loudonstearns/Documents/The Palace/.claude/worktrees/awesome-leavitt-22e044`, which the 2026-11-18 Daily Page close is set to land on main. If it has landed, work from a fresh worktree of your own off main; the coordinate below is then stale, and the files are on main.

## Calibrations from this session
- The window is for voice, not facts. Anything it says about a page is checked before the page changes; in Two Doors the front door was the more accurate.
- Keep it short and keep the page's thrust: "don't let small discoveries seem like the focus of the page" (Loudon, 2026-11-18).
- The open seam: [[Oblique Portrait]]'s Plan move 3 already holds "wake one page twice, once with the direct questions [[The Daily Page]] asks and once obliquely". The overlap is named here and nothing is decided; that Plan changes only with his yes.
- The name: the mode is held, not yet added to [[Modes of Collaboration]], which names a mode once it holds up. Suggested name "The Window", from ACT and Lateral Access, 2026-11-18. The name is Loudon's.
- Lateral Access has no steward (`_ops/agents/permanent/REGISTRY.json`, checked 2026-11-18).

## Load these files first
1. `Lateral Access.md` — the vector, § Fusion and Defusion, and the paragraph "Worn on another page".
2. `Lateral Access/proofs/2026-11-18-two-doors/` — `wake-window-prompt.md` first, then `two-doors.html`, and listen to `sound-under-me.m4a`.
3. `Modes of Collaboration/Oblique Portrait.md` § Operational Rules, and its scroll's Plan.
4. `The Lens.md` (the formula failure, the Palace Quotes glass) and `_ops/daily-page/wake.mjs`.
5. `Lateral Access/Lateral Access — Context.md` § The vector, turned outward.

## On pickup (fixed — the catcher's checklist; do not rewrite per session)
*Identical in every baton. It rides along because the catching Claude loads the
baton and the entry, not this ceremony — so the catcher's obligations live where
the catcher will see them. Omit nothing here.*
A pickup has two beats: **claim** it when you catch it, **close** it when the move lands. The card stays visible in between — a claim that ages with no close is how a dropped baton (a "fumble") surfaces instead of vanishing. (A parent-entry baton that was never announced on the board has no card; skip the board posts — just remove the pointer and delete the file at close, step 8.)

**Catch it — claim:**
1. State the move back in one sentence. If you can't, the baton wasn't caught — stop and ask Loudon.
2. Check it may already be done before you commit to it. The baton is a snapshot from when it was written; the project may have moved past it. Re-read the parent entry and `git log` it since the baton's `born` date, and confirm the "Current state" the baton quotes still matches the file. For a board-announced baton, `node _ops/stigmergy/pickup-handoff.mjs <id>` prints exactly this reconciliation view — every commit that touched the entry since the baton posted — and then claims the card, so run it and read the list *before* you continue. If the move is already done, superseded, or no longer wanted, STOP — do not claim it; surface to Loudon, and if it plainly landed already, close it as a reconciler (step 7). A stale baton followed silently produces drift. (The auto-staleness heuristic is off by design — the freshness call is yours.)
3. If this baton or its board line is still uncommitted, commit them first. That commit is the git archive step 8 relies on.
4. Claim it. For a board-announced baton (it shows in `list-handoffs`), the `pickup-handoff.mjs` from step 2 has already posted the claim (`handoff_picked_up`, `lifecycle: claim`) — the card moves to **CLAIMED (in flight)**; it does *not* leave the board. Leave the "Active Baton" pointer and the baton file in place for now — they come out at close, so a fumble mid-move never erases the work.
5. If the baton names a receiving-surface capability delta or a worktree coordinate, confirm it holds before relying on it — for a worktree, check `git worktree list` and recreate it (`node _ops/worktree/new-worktree.mjs --name <branch> --profile <p>`) if it is gone. A build that was supposed to run here but can't is a finding to report, not a failure to hide.
6. Act on the move, holding the calibrations above.

**Close it — when the move lands:**
7. Post the close. `node _ops/stigmergy/close-handoff.mjs <id | entry> --commit <hash>` retires the card — an explicit close is the *only* thing that clears it (done is never inferred). Cite the commit that landed the move: it makes the close a checkable claim, not a self-report. **Complete, or re-baton the rest:** if you finished the whole move, close plain; if you did only part, `--partial --remainder "<what's left>"` posts the leftover as a fresh `handoff_ready` so it reappears as open work. Never let "in the spirit of the original" quietly drop scope — a gap becomes a new baton, not silence.
8. Delete the baton file (git is its archive) and remove the "Active Baton" section from the parent entry. Steward batons are the exception — updated in place, never deleted or closed, until their page ends and the steward leaves stewardship.
