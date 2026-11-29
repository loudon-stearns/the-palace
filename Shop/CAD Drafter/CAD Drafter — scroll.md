---
title: "CAD Drafter — scroll"
born: 2026-11-15
links:
  - target: "[[CAD Drafter]]"
    type: connects-to
    label: scroll-for
forward_vector: "I am CAD Drafter's scroll — the page's front door, opening on where it stands now and the plan it is following, then reading down through what was made from it, newest first. My top is regenerated whenever anyone looks; my plan changes only when Loudon agrees; my standing orders are Loudon's; my trail only ever grows."
---

# CAD Drafter — scroll

> The page's front door. **Now** is regenerated on every look; the **Plan** is the path agreed with Loudon, changed only with his yes; **Standing Orders** are Loudon's; **The making** is the trail, newest first. The entry [[CAD Drafter]] stays the considered truth and this is the live one. See [[The Scroll]].

<!-- scroll:now:start -->
## Now

> _Regenerated 2026-11-15T13:58:23.685Z from the entry's frontmatter, its tuning ledger and git. This zone is machine-owned — the page is steered by the **Plan** and **Standing Orders** below, never here._

- **Status:** stub · **Stage:** — · **Steward:** none — this page has no permanent steward yet
- **Plan:** none agreed yet — the next run works from what the ledger owes and the forward vector
- **Runs:** 1 run on 1 day, counted from the ledger's run lines
- **Last run:** 2026-11-14 — Haptic Handwheel probe rebuild, probe · taught item 1
- **Owed in the ledger:** nothing
- **Latest lesson:** item 1, from the card check — 2026-11-14 — the Haptic Handwheel probe, rebuilt — [[CAD Drafter — tuning]]

### Runs

- 2026-11-14 — Haptic Handwheel probe rebuild, probe · taught item 1

### Owed

_Nothing owed._

<!-- scroll:now:end -->

## Plan

<!-- scroll:plan:start -->
_No plan agreed yet. Until there is one, the work leans on the page's forward vector. A plan is agreed with Loudon — he writes it here, or a steward proposes one as an ask and it lands here when he says yes._
<!-- scroll:plan:end -->

## Standing Orders

<!-- scroll:orders:start -->
_Loudon's standing direction for this page — never regenerated. A steward, if the page ever has one, reads it every cycle before anything else._
<!-- scroll:orders:end -->

## The making

<!-- scroll:making:start -->
<!-- scroll:entry id="tests-2026-11-15" -->
### 2026-11-15 — The test list

- **The prismatic mount block.** Proof 2026-11-15; held on a measurement nobody has taken.
- **Zero clearance and overflowing views.** Tried 2026-11-15: both pass silently. Open: a guard in `drawing.py` for each.
- **A leader for a small feature**, so a label never hides a hole. Open.
- **A printed sheet, measured; a fit confirmed.** Open; only calipers and Loudon's hand.
- **GD&T, assemblies, a bill of materials.** Open; build123d-drafting-helpers 0.15.5 is the candidate (tried for hole finding only).
- **A real brief; outside the Mac.** Open.
<sub>test list · shop-tests-image session · a maker who finds a better test runs it</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="test-2026-11-15-mount-block-edges" -->
### 2026-11-15 — The mount block, and two edges that pass without a word

The Haptic Handwheel's mount block, untried until now: an 80 mm square plate with a bore and four bench holes, drawn on a sheet with its checks. Six of six checks pass and a rebuild gives the same bytes. The motor's bolt pattern has never been measured, so the sheet says HOLD in red and no printable file is written.

Two edge cases: a ring at zero clearance, and one that interferes, both build without complaint; a view at three times scale spills off the sheet, also without complaint. And on the real sheet, the label for the four holes covers one of them.

**Nobody but its maker has seen these.** The question for your eye: on the mount block sheet, can you find all four bench holes, and does the red HOLD read clearly enough to stop you sending it to the printer?

**Artifacts:**
- [the mount block sheet](<Shop/CAD Drafter/proofs/2026-11-15-mount-block-edges/out/hh-mnt-01-mount-block.png>)
- [the sheet as SVG](<Shop/CAD Drafter/proofs/2026-11-15-mount-block-edges/out/hh-mnt-01-mount-block.svg>)
- [the 3:1 view spilling off the sheet](<Shop/CAD Drafter/proofs/2026-11-15-mount-block-edges/out/edge-overflow-3to1.png>)
- [what was measured](<Shop/CAD Drafter/proofs/2026-11-15-mount-block-edges/measured.json>)

<!-- scroll:answer by="Loudon" date="2026-11-29" at="2026-11-29T21:47:37.314Z" files="Shop%2FCAD%20Drafter%2Fproofs%2F2026-11-15-mount-block-edges%2Fout%2Fhh-mnt-01-mount-block.png=c42a5e8c3a64;Shop%2FCAD%20Drafter%2Fproofs%2F2026-11-15-mount-block-edges%2Fout%2Fhh-mnt-01-mount-block.svg=699fdf5ac236;Shop%2FCAD%20Drafter%2Fproofs%2F2026-11-15-mount-block-edges%2Fout%2Fedge-overflow-3to1.png=bf49dc7ba702" -->
**Seen.** Loudon, 2026-11-29: "labeling the hold right over the hole is a mistake, the dimensions and specificaions should never cover the feature. Giving a dimension between holes is not enough to locate them, we would need dimensions from an edge of the overall base in multiple dimensions to locate a hole. The hold is clear."
<!-- /scroll:answer -->

<sub>test proof, 2026-11-15 · build123d 0.13.0, build_mount.py beside the files · ledger item 2 · shop-tests-image session's agent</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-6c32394c4c" -->
### 2026-11-14 — Haptic Handwheel probe rebuild, probe

taught item 1
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->
<!-- scroll:making:end -->
