---
title: "2D Torus Wavetable Synthesizer — baton — level"
born: 2026-11-19
links:
  - target: "[[2D Torus Wavetable Synthesizer]]"
    type: connects-to
    label: "baton-for"
forward_vector: "I carry the in-progress move on [[2D Torus Wavetable Synthesizer]] — level — across a boundary, waiting to be caught by the next Claude and deleted once the move is picked up."
---

# Baton: 2D Torus Wavetable Synthesizer — level

## Move
Implement the Y-axis level decision the page left open: bake the exact gain into each row when tables are built, and give the bank a gain per pair.

## Why this move matters
The page's Open Decisions (`Projects/2D Torus Wavetable Synthesizer.md:184`) names the RMS dip at the Y-axis middle and calls constant-RMS "the cheapest robust answer". That was never implemented, so the dip is baked into the tables: `Tools/rebuild_diagnostic.py:107`, and `Tools/build_catalog.py:120-121` (Sine Cycle Sweep) and `:139-140`. The exact gain is that constant-RMS answer, worked out in closed form.

## Cold start
COLD START — this work has not begun; no prior state, no tried-and-rejected.

## Next move
1. In `build_table()`, apply g(p) per row between anchors. Rebuild the diagnostic and the catalog, and measure each row's power before and after.
2. The bank crossfades whole tables (`RNBO/torus_2d_bank.codebox:83`, `Tools/warp_bank.py:223`), so it needs a gain table per pair, written by `warp_bank.py` and read by the codebox.
3. Leave the other codeboxes as they are. The VST/Hopf lock-change crossfade is low priority.
4. Note: the teaching piece "the RMS dip" targets a straight line in RMS, not in power, which is a different target from g(p). Decide which one the page teaches, and make the piece and the page agree.
5. Close the Open Decision at :184 only on Loudon's word. Offer the edit; the page is stewarded (`_ops/agents/permanent/2d-torus-wavetable-synthesizer`).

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
1. `Projects/2D Torus Wavetable Synthesizer.md`, § Open Decisions at :184.
2. `Projects/2D Torus Wavetable Synthesizer/Tools/build_catalog.py` :110-145 and `Tools/rebuild_diagnostic.py` around :107.
3. `Projects/2D Torus Wavetable Synthesizer/Tools/warp_bank.py` around :223 and `RNBO/torus_2d_bank.codebox` around :83.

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
