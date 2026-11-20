---
title: "Wavetable Oscillator — baton — level"
born: 2026-11-19
links:
  - target: "[[Wavetable Oscillator]]"
    type: connects-to
    label: "baton-for"
forward_vector: "I carry the in-progress move on [[Wavetable Oscillator]] — level — across a boundary, waiting to be caught by the next Claude and deleted once the move is picked up."
---

# Baton: Wavetable Oscillator — level

## Move
Carry the level finding into the pages that teach wavetables. Wavetable Oscillator owns the house rule, so it gets this baton. Every change here is text, shown to Loudon before it is written.

## Why this move matters
- `Wavetable Oscillator.md:70` gives the house rule for blending between frames, recorded in [[Quadratic Interpolation in DSP]]: "linear is enough for a simple scanner, and the higher-dimensional designs start at cubic". That rule is about interpolation order, but the level dip happens at any order, and a reader can take the rule as covering it. Check the rule's home page too.
- The Position blend at `:43` has no level note.

The same gap runs through three neighbours:
- **The piece "position as a second clock"** should get a sentence, not a gain. Its blend (`Wavetable Oscillator/Wavetable Oscillator — rich — position as a second clock.html:167`) is what its prediction (`:180-186` there) is worked out from, and a gain driven fast would add sidebands and break it.
- **[[Wavetable Synthesis — Deep Research & Higher-Dimensional Design]]** (`:84`, `:88`, `:174`) needs the Gram-matrix level step.
- **`Shop/Web Audio Worklet.md:154`**, the gotcha "A position morph blends two frames at fractional phase", could name the gain.

## Cold start
COLD START — this work has not begun; no prior state, no tried-and-rejected.

## Next move
1. Draft each edit, and say for each whether it is a no-claim edit or a claim change (claim changes go through the Deposit map, on his yes). Show them to Loudon together.
2. Also show him this one-line no-claim edit, drafted here for his eye and not yet written. It goes on [[1D Wavetable Scanning]], at the end of the paragraph "The blend loses level in the middle, and the fix is exact", after "…Only blending the harmonics' strengths instead of the samples cures that.":

   > The [[Wavetable Scanner]] already does: it locks the phases, then blends each harmonic by power.

   If he takes it, re-stamp that section of the rich face (`node _ops/rich-face/fingerprint.mjs "1D Wavetable Scanning" --stamp "The morph is a 2D linear interpolation"`); the line falsifies neither of its pieces.
3. No page here has a steward. Write on his word, through the Concierge.

## The standard (the same in every level baton of 2026-11-19)

Blending two frames sample by sample loses level wherever they disagree. Which cure fits depends on what the code blends:

- **Where a spectrum exists**, the full cure is the Wavetable Scanner's law: lock the phases, then blend each harmonic by power, `m = √(A² + t·(B² − A²))` (`Projects/Wavetable Scanner/plugin/src/Algorithm.h:183`). The level holds, and the middle doesn't thin.
- **Where samples are blended**, use the exact gain. The blend's power is a parabola in Position, `P(p) = (1−p)²·Pa + 2p(1−p)·C + p²·Pb`, where C is the two frames' samples multiplied and averaged. The gain `g(p) = √(((1−p)·Pa + p·Pb) / P(p))` holds the level on the straight line between the ends. It needs three numbers per pair, worked out when the table loads. It is written up in [[1D Wavetable Scanning]] § The morph is a 2D linear interpolation, and its rich-face piece "level through the blend" lets you hear it. It does not cure the thinner middle; only the per-harmonic law above does.
- **For a 2D bilinear blend** of four corners with weights w: `g = √( Σ wᵢ·Pᵢ / wᵀ G w )`, with G the corners' Gram matrix (each corner's samples multiplied with each other corner's, averaged).
- **For an exported WAV** that a host will lerp, bake the gain into the frames at pack time.

An equal-power (cos/sin) crossfade is not the cure: it is right only for frames that share nothing and overshoots on alike ones (+2.4 dB on vgsqu → saw).

## Not opened by the survey

Two read-only surveys on 2026-11-19 did not open: some Generative Wavetable Libraries faces; `UserTables.h`, `Tables.h` and `make_tables.py`; the Kuramoto and Tier-1 codeboxes; Dissolutions' learning sequences; the Rank-N, Volterra and Synthesis Topologies pieces. If your work reaches them, check them; don't assume they are clean.

## Calibrations from this session

- Loudon heard "level through the blend" on 2026-11-19 and said: "wow, this perfect curve makes a huge difference!" Then he asked: "search though the palace for any project that has wavetable, including VST instruments, and see if this needs to be added into the device or interaction or notes … I wonder if we need to upgrade our other pages and devices to this standard." He said "Batons, then close" (2026-11-19).
- Level here means power, not loudness as the ear weighs it. Say so wherever you claim the level is held.
- Measure before you fix and after. Each number in the 1D Wavetable Scanning paragraph is asserted in its face's `check.mjs`; do the same here.

## Load these files first
1. `Wavetable Oscillator.md` (:43, :70) and its piece `Wavetable Oscillator/Wavetable Oscillator — rich — position as a second clock.html` (:160-190).
2. `1D Wavetable Scanning.md` § The morph is a 2D linear interpolation.
3. `Wavetable Synthesis — Deep Research & Higher-Dimensional Design.md` :80-90 and :170-178.
4. `Shop/Web Audio Worklet.md` around :154.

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
