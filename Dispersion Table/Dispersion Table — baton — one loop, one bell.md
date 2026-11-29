---
title: "Dispersion Table — baton — one loop, one bell"
born: 2026-11-29
links:
  - target: "[[Dispersion Table]]"
    type: connects-to
    label: "baton-for"
  - target: "[[Dispersion Table — rich.json]]"
    type: connects-to
    label: "targets"
forward_vector: "I carry the in-progress move on [[Dispersion Table]] — one loop, one bell — across a boundary, waiting to be caught by the next Claude and deleted once the move is picked up."
---

# Baton: Dispersion Table — one loop, one bell

## Move

Make the Daily Page's bell rough a face of Dispersion Table, through [[Enrichment]]. It is a live loop whose one knob bends a string's partials toward a church bell's. It goes beside the existing "the warp knob" piece, heard in the browser pane first, with its level and decay voiced honestly.

## Why this move matters

The page's claim is that a single warp knob selects which inharmonic mode structure a loop admits. The rough does exactly that, live, in a browser: one stored curve, one knob, a string at one end and a bell's ratios at the other. It is the page's claim made playable, and it also gives [[Tuning the Partials]] (D-2026-11-19-TUNEPARTIALS, `f08b2573`) its first knob.

## Current state

- The rough: `Dispersion Table/proofs/2026-11-16-one-loop-one-bell/`.
  - `bell.html` is built by `build.js` from `head.html`, `engine-inline.js`, `live-core.js` and `app.js`.
  - The offline engine is `engine.js`, with fits and renders in `fit2.js`, `half.js`, `render.js` and `render2.js`.
  - The checks are `check.cjs` (headless browser) and `livetest.cjs` (offline against the live core).
  - The trail entry is on [[Dispersion Table — scroll]].
- What it is: a blind test of six struck clips (the stored-curve loop, added sines, a plain string), and a live AudioWorklet loop. Two second-order allpass sections sharpen with one knob and bend the ringing partials toward a church bell's ratios.
- What it measured:
  - Within 9 cents of the bell's ratios at the top of the knob. The fit is L ≈ 215–216, r = 0.9995, θ = 0.0690 and 0.1532 rad/sample, at 48 kHz.
  - The live loop's partials match the round-trip prediction to under 0.2 cents, and 0.00 cents offline.
- What it found:
  - The 7th harmonic can't be skipped.
  - Past about 0.8 on the knob, the sharp sections set the decay and the partials nearly freeze.
  - Heard by ear in the session: the knob at 0.5 as a bell, the full knob as neither.
- Verified headless and offline. Heard in Chrome on this Mac. **Never heard in the browser pane.**
- The face: `Dispersion Table/Dispersion Table — rich.json`.
  - Four sections, all `status: proposal`: "The identity it rests on", "The round-trip phase condition", "From one curve to a table" and "Cross-Domain Resonance".
  - Five offers are open.
  - "the warp knob" piece sits under § Cross-Domain Resonance. Which heading the new piece belongs under is Enrichment's call; § From one curve to a table is the likely one.
  - None of the four sections or five offers was reached at the Daily Page. They stay as they are unless Loudon meets them.
- Seams to fix on the way:
  - `bell.html` and `head.html` load `../../../_ops/loudon-eval/answers.js`, re-pointed from the roughs folder. Whether answers reach the board from the proofs folder is unverified.
  - `check.cjs` requires Playwright from the STIGMERGY app by an absolute path (`/Users/loudonstearns/Documents/The Palace/_ops/stigmergy/app/package.json`), and writes `shot.png` beside itself when run. Keep that out of the bundle.
  - The WAVs, the screenshot, the failed fit (`design.js`) and the prep notes were left in the ignored roughs folder.

## Next move

Say "enrich Dispersion Table" and run [[Enrichment]] in its own worktree. Remake the rough as a rich-face piece in the Loudon Live dress. Keep the live loop and the one knob; the blind test may come too. Hear it working in the browser pane before anything else (item 107): the AudioWorklet module loads from a data: URL there, not a Blob URL (item 131). Voice level and decay honestly across the knob, since past 0.8 the decay is set by the sections, not the loop. Place it under the heading whose claim it tests, stamp it, run the challenge, and leave the section at `status: proposal` for Loudon.

## Calibrations from this session

- A sound rough checked headless is not proof in the player's browser. The canvas knob lost its backing store twice in Chrome while a 101-step headless sweep never failed. SVG fixed it ([[The Daily Page — tuning]] item 130).
- The numbers are measured against the round-trip prediction. A remake that moves the partials more than a fraction of a cent from it has changed the engine, not the voicing.
- Name what the knob does at its ends plainly. At the top it is past the bell, and the ear said so.

## Load these files first

1. `Dispersion Table.md`
2. `Dispersion Table/Dispersion Table — rich.json` and `… — rich — challenge.md`
3. `Dispersion Table/proofs/2026-11-16-one-loop-one-bell/` (start with `bell.html` and `live-core.js`)
4. `Enrichment.md` § Proposal and approval, and `_ops/rich-face/README.md`
5. `_ops/loudon-live/design-system/SKILL.md`
6. `Tuning the Partials.md` § Bell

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
