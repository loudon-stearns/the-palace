---
title: "Matplotlib — scroll"
born: 2026-11-15
links:
  - target: "[[Matplotlib]]"
    type: connects-to
    label: scroll-for
forward_vector: "I am Matplotlib's scroll — the page's front door, opening on where it stands now and the plan it is following, then reading down through what was made from it, newest first. My top is regenerated whenever anyone looks; my plan changes only when Loudon agrees; my standing orders are Loudon's; my trail only ever grows."
---

# Matplotlib — scroll

> The page's front door. **Now** is regenerated on every look; the **Plan** is the path agreed with Loudon, changed only with his yes; **Standing Orders** are Loudon's; **The making** is the trail, newest first. The entry [[Matplotlib]] stays the considered truth and this is the live one. See [[The Scroll]].

<!-- scroll:now:start -->
## Now

> _Regenerated 2026-11-15T13:58:21.866Z from the entry's frontmatter, its tuning ledger and git. This zone is machine-owned — the page is steered by the **Plan** and **Standing Orders** below, never here._

- **Status:** alive · **Stage:** — · **Steward:** none — this page has no permanent steward yet
- **Plan:** none agreed yet — the next run works from what the ledger owes and the forward vector
- **Runs:** 2 runs on 2 days, counted from the ledger's run lines
- **Last run:** 2026-11-14 — Bode plot in palace.mplstyle, sketch · taught item 4
- **Owed in the ledger:** nothing
- **Latest lesson:** item 4, from the card check — 2026-11-14 — a Bode plot in the new house style — [[Matplotlib — tuning]]

### Runs

- 2026-11-14 — Bode plot in palace.mplstyle, sketch · taught item 4
- 2026-06-16 — smoke test on mac · nothing new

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
<!-- scroll:entry id="test-2026-11-29-thinner-arrows" -->
### 2026-11-29 — The dial arrows, thinner

Loudon, of the Kuramoto paper figure: "these all look good, but the arrow at the middle of the dials should have thinner lineweight." The arrow's line is halved, 1.2 to 0.6, with a smaller head to match. Nothing else in the figure changed; the simulation behind it is the same.

**The question:** is the arrow now the right weight against the dots, or still too heavy, or too faint?

Nobody has seen this but the agent that made it.

**Artifacts:**
- [the dials, as they were above, as they are below](Shop/Matplotlib/proofs/2026-11-29-thinner-arrows/dials-old-against-new.png)
- [the whole figure on paper](Shop/Matplotlib/proofs/2026-11-29-thinner-arrows/kuramoto-paper.png)
- [the whole figure on Graphite](Shop/Matplotlib/proofs/2026-11-29-thinner-arrows/kuramoto-graphite.png)
- [the script](Shop/Matplotlib/proofs/2026-11-29-thinner-arrows/kuramoto_figure.py)

<sub>Matplotlib test proof, 2026-11-29 · Matplotlib 3.10.9, 300 dpi · one line of the 2026-11-15 script changed · the pale middle dots on paper, the other half of the 2026-11-15 question, are still unanswered · by the session holding the Shop baton</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="tests-2026-11-15" -->
### 2026-11-15 — The test list

- **A multi-panel publication figure at 300 dpi; the house style on paper.** Proof 2026-11-15; waiting on Loudon's eye.
- **Matplotlib 3.11.** Tried 2026-11-15 in a scratch venv; the page's pin stays 3.10.9 until someone moves it. The stale 3.11 font cache is a trap for whoever does.
- **text.usetex** (my math through LaTeX's install). Open.
- **A standalone phase diagram.** Open.
- **A brief through the Maker.** Open.
<sub>test list · shop-tests-image session · a maker who finds a better test runs it</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="test-2026-11-15-kuramoto-multipanel" -->
### 2026-11-15 — A four-panel Kuramoto figure at 300 dpi, on Graphite and on paper

Three things the card had not tried: a multi-panel publication figure, 300 dpi, and the house style on a ground other than Graphite. Panel (a) is how in step 2000 oscillators get as the coupling rises, the simulation beside the textbook curve; (b) to (d) are where their phases sit at three couplings. The simulation lands within 0.0007 of theory once coupling is well above the threshold. Every label is inside the frame, every bit of text is JetBrains Mono, and a rerun gives the same bytes. Matplotlib 3.11 is out; it drew the same figure, after a stale font cache first made it fall back to a default face without a word.

**Nobody but its maker has seen these.** The question for your eye: does the paper figure read as a page you would print, and do the pale middle dots in (b) to (d) disappear on paper?

**Artifacts:**
- [paper ground](<Shop/Matplotlib/proofs/2026-11-15-kuramoto-multipanel/kuramoto-paper.png>)
- [Graphite](<Shop/Matplotlib/proofs/2026-11-15-kuramoto-multipanel/kuramoto-graphite.png>)
- [paper, as SVG](<Shop/Matplotlib/proofs/2026-11-15-kuramoto-multipanel/kuramoto-paper.svg>)
- [paper, Matplotlib 3.11.2](<Shop/Matplotlib/proofs/2026-11-15-kuramoto-multipanel/mpl-3.11/kuramoto-paper.png>)
- [what was measured](<Shop/Matplotlib/proofs/2026-11-15-kuramoto-multipanel/measured.json>)

<!-- scroll:answer by="Loudon" date="2026-11-29" at="2026-11-29T21:08:23.553Z" files="Shop%2FMatplotlib%2Fproofs%2F2026-11-15-kuramoto-multipanel%2Fkuramoto-paper.png=b1d45700a8ba;Shop%2FMatplotlib%2Fproofs%2F2026-11-15-kuramoto-multipanel%2Fkuramoto-graphite.png=7507bb055309;Shop%2FMatplotlib%2Fproofs%2F2026-11-15-kuramoto-multipanel%2Fkuramoto-paper.svg=13e84defdfe7;Shop%2FMatplotlib%2Fproofs%2F2026-11-15-kuramoto-multipanel%2Fmpl-3.11%2Fkuramoto-paper.png=7b5bc9004bed" -->
**Seen.** Loudon, 2026-11-29: "these all look good, but the arrow at the middle of the dials should have thinner lineweight."
<!-- /scroll:answer -->

<sub>test proof, 2026-11-15 · matplotlib 3.10.9 and 3.11.2, kuramoto_figure.py and make.py beside the files · ledger item 5 · shop-tests-image session's agent</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-519ff53d76" -->
### 2026-11-14 — Bode plot in palace.mplstyle, sketch

taught item 4
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-a9dbef96ce" -->
### 2026-06-16 — smoke test on mac

nothing new
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->
<!-- scroll:making:end -->
