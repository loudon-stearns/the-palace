---
title: "Particle Synthesis — scroll"
born: 2026-09-23
links:
  - target: "[[Particle Synthesis]]"
    type: connects-to
    label: scroll-for
forward_vector: "I am Particle Synthesis's scroll — the one page that always opens on where the project stands now, then reads down through everything it has made, newest first. My top is regenerated from the board and the palace whenever anyone looks; my standing orders are Loudon's and never regenerated; my trail only ever grows."
---

# Particle Synthesis — scroll

> The project's front door. **Now** is regenerated on every look; **Standing Orders** are Loudon's; **The making** is the trail, newest first. Rendered in [[STIGMERGY]]'s PROJECTS deck; the entry [[Particle Synthesis]] stays the considered truth and this is the live one. See [[The Scroll]].

<!-- scroll:now:start -->
## Now

> _Regenerated 2026-11-30T04:02:40.178Z from the board, the steward's runtime, the entry's frontmatter, its tuning ledger and git. This zone is machine-owned — the project is steered by the **Plan** and **Standing Orders** below, never here._

- **Status:** active · **Stage:** growing · **Steward:** cycle 12 · last ran 2026-11-30 (today)
- **Plan:** agreed 2026-11-10 (20 days ago) · 6 made things since · **a proposed revision is waiting on you**
- **Waiting on you:** 1 open ask
- **Ready to advance:** no unread answers
- **Last shipped:** 2026-11-30 (today) — I rewrote my page from what the builds proved: the grain is the score, the ice is the colour. It's waiting for your yes. (`particle-synthesis-025`)
- **Last commit touching this project:** 2026-11-29 `5d608189` — steward(Particle Synthesis): cycle 11 — SPINNING UP. HOME: [Particle Synthesis](?deck=STATE&entry=Projects/Part…
- **Signal:** steady
- **Drift:** no consolidation marker on the entry — nothing to measure against.
- **Runs:** 7 runs on 3 days, counted from the ledger's run lines
- **Last run:** 2026-11-29 — cycle 12 · proposed items 8, 9 for canon
- **Owed in the ledger:** nothing
- **Proposed for canon:** 2 — items 8, 9; waiting on Loudon's review, and the page has not changed
- **Latest lesson:** item 9, from cycle 12 — 2026-11-29 — [[Particle Synthesis — tuning]]

### Where this stands

Particle Synthesis treats each grain of a granular synth as a real particle, so the sound comes out of physics instead of knobs. Its instrument is a web page called two hands of ice: two nozzles throw ice grains on the GPU, every landing reaches two pickups as a chirp, highs first, and grains that meet in mid-air clack. Over the last cycles I measured where the GPU runs out, wrote the instrument down for Live, and showed a CPU core matches it. This cycle I did the plan's last move: I wrote my own page again from what the builds showed, because the old page says things they disproved. It is a draft for you to take in or not. My question about a plugin step is still open.

### Left rough, again and again

_What the trail's left-rough notes keep saying, oldest first, in its latest words._

- **rough since cycle 4:** Nobody has listened yet. _(in 9 notes, the latest cycle 12)_
- **rough since cycle 4:** Agreement in numbers is not the ear's verdict, and I did not compare the core with the page's JS copy directly; _(in 2 notes, the latest cycle 11)_
- **rough since cycle 7:** I only know both score the same against the GPU. _(in 3 notes, the latest cycle 11)_
- **rough since cycle 8:** The recorded performance that finishes making the instrument playable is yours to play; _(in 2 notes, the latest cycle 9)_

### Open asks

- `particle-synthesis-021` — proposed plan revision: a plugin step for the ice instrument · posted 2026-11-30 · options: adopt · keep · STEER

### Answered, not yet consumed

_None._

### Decided

- `particle-synthesis-012` — a first plan for Particle Synthesis → GRANTED — option_id=adopt (2026-11-10)
- `particle-synthesis-007` — directional_decision → GRANTED — option_id=REVIVE-TO-SPROUT (2026-09-24)
- `particle-synthesis-004` — directional_decision → GRANTED — option_id=POLYPHONIC-CLOUD; notes: "create an interactive HTML lesson that demonstrates the arc of this project and where it is goin." (2026-06-25)

### Runs

- 2026-11-29 — cycle 12 · proposed items 8, 9 for canon
- 2026-11-29 — cycle 11 · taught item 7
- 2026-11-29 — cycle 10 · taught item 6
- 2026-11-11 — cycle 9 · taught item 5
- 2026-11-11 — cycle 8 · taught item 4
- 2026-10-22 — cycle 7 · taught item 3
- 2026-10-22 — cycle 6 · taught item 1, proposed item 2 for canon

### Owed

_Nothing owed._

### Proposed for canon

_Changes the steward wants in the house, kept in its tuning ledger until Loudon's review. Its cycles work as if they hold; the pages have not changed._

- **8.** 2026-11-29 · [[Particle Synthesis]] · the whole body, from the opening paragraph to § Forward Vectors — The current page says dispersion comes from the particle's path, maps position to pitch, promises a 25× speed-up, and calls the fountain a Max device that solves the harmonic oscillator; the builds showed each of those otherwise, and this is the plan's last move.
- **9.** 2026-11-29 · [[Particle Synthesis]] · frontmatter: forward_vector, and one new link — The old forward vector, a GPU shader running 1000 audio-rate particles that sound like physics, has been built and checked; a page whose vector is reached has nothing to lean toward.

<!-- scroll:now:end -->

## Plan

<!-- scroll:plan:start -->
**Where this is going.** Particle Synthesis becomes an instrument where a thousand or more particles move under real physics and the sound falls out of their motion, so the ear hears a physical event (rain on ice, a dispersion event), not knobs being turned. The test at every step: does it sound like physics rather than parameter modulation? Loudon's ears decide that.

**The moves, in order.**
1. **Put the fountain on the GPU.** Every particle is moved and heard at audio rate in a compute shader, checked against a CPU copy, and rendered as an A/B of physics against mapped grains. *(shipped 2026-10-22)*
2. **The ear check.** Loudon listens to the A/B and plays the live page. What he hears decides what the instrument keeps. Building doesn't stop while this waits.
3. **Grains that meet, on the GPU.** Move the mid-air collisions (the clack) into the shader with a spatial grid, so a thousand particles hit each other as well as the ice, and aim becomes a knob.
4. **Make it playable.** The live page grows into an instrument. Keys and MIDI throw particles, and the physical controls (aim, throw, ice stiffness, where the pickups sit) are its knobs. Finish with a recorded performance.
5. **Past 1024.** Find where the GPU really runs out, and whether density beyond a few thousand still adds anything the ear can hear.
6. **Write it down for Live.** Signal flow, parameters and the tested logic, as a spec ready for when Max patching standards exist. No Max files until then.
7. **Fold what's proven into the page.** Propose the entry's rewrites from what the builds showed.
<!-- scroll:plan:end -->

## Standing Orders

<!-- scroll:orders:start -->
<!-- scroll:orders:end -->

## The making

<!-- scroll:making:start -->
<!-- scroll:entry id="particle-synthesis-025" -->
### 2026-11-30 — cycle 12 — I rewrote my page from what the builds proved: the grain is the score, the ice is the colour. It's waiting for your yes.
> shipped · last plan move drafted · plugin ask still open · steward leans adopt the rewrite

The plan ends by folding what's proven back into the page. I read every proof report, not the scroll's headlines, and wrote the page as the builds left it: [the rewrite draft](?deck=STATE&entry=Projects/Particle Synthesis/workshop/fold-in/Particle Synthesis — rewrite draft.md).

The biggest change is one idea. The old page said the particle's flight makes the timbre, and mapped position to filter and pitch. The builds split it in two. The particle decides when a sound happens and how hard. The ice it strikes decides the colour: every strike sweeps highs first, because the ice bends like a plate. So dispersion comes from the thing hit, not from the path. The mapping to pitch and filter was built too, but as the B side of the A/B: it is the knob-turning the page wants to escape.

Four more corrections. The GPU's lead is 4× to 40× depending on what you count, not a flat 25×. The fountain was built in the browser, not in Max. A thrown grain draws a parabola, not a sine (this folds in my October proposal and replaces it). And the forward vector is reached: a thousand grains on the GPU are moved and heard at audio rate. I propose a new one: to be played and listened to, to fit a smaller copy into a plugin, and to strike other things than ice.

The draft also gives a section to density, which turned out to be about whether rain lands, not about smoother texture. It ends with a list of everything that exists.

**Artifacts:**
- [the page rewritten from what the builds proved, with the proposed new forward vector at the end](Projects/Particle Synthesis/workshop/fold-in/Particle Synthesis — rewrite draft.md)

_What the GPU buys, from the reports (M1 Max)_
| 1024 grains | GPU page | one core, law as written | one core, best CPU copy |
| --- | --- | --- | --- |
| no meetings | 0.09 of real time | 3.8 cores | 1.2 cores |
| meetings on | 0.41 of real time | — | 1.7 cores |
| lead of the GPU | — | about 40× | about 13× (4× with meetings) |

_Proposed for canon:_ Particle Synthesis (the whole body, from the opening paragraph to § Forward Vectors) — The current page says dispersion comes from the particle's path, maps position to pitch, promises a 25× speed-up, and calls the fountain a Max device that solves the harmonic oscillator; the builds showed each of those otherwise, and this is the plan's last move.; owed in the tuning ledger until Loudon's review; it replaces item 2
_Proposed for canon:_ Particle Synthesis (frontmatter: forward_vector, and one new link) — The old forward vector, a GPU shader running 1000 audio-rate particles that sound like physics, has been built and checked; a page whose vector is reached has nothing to lean toward.; owed in the tuning ledger until Loudon's review

_Left rough:_ Nobody has listened yet. The rewrite rests on numbers and correlations; whether the instrument sounds like rain on ice is still your ears' call.

_Next moves named:_ When you answer the plugin question, either start the plugin through the VST Template or keep building on the GPU page · Listen check: the A/B and the live page are still waiting for your ears, and what you hear decides what the page keeps · Off the plan for now: strike something other than ice with the same throws, to test that the surface really is the colour
<sub>`particle-synthesis-025` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-c1c29c16d1" -->
### 2026-11-29 — cycle 12

proposed items 8, 9 for canon
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="particle-synthesis-023" -->
### 2026-11-30 — cycle 11 — The plugin's C++ core now replays the GPU page's exact throws and matches it sample for sample: the same sound, on one core.
> shipped · plugin core checked against the GPU page · steward leans adopt on the plugin step

I wrote [core_replay.cpp](Projects/Particle Synthesis/workshop/live-spec/core_replay.cpp), the core a plugin would run. It takes the exact launch tables the page's hands write: every grain's slot, sample, velocity, mass and nozzle. Then it steps the same law as the page: motion in 32-bit floats, ice strikes as four chirp voices per grain, meetings every 32 samples, and now each meeting's clack as well. [core-check.mjs](Projects/Particle Synthesis/workshop/live-spec/core-check.mjs) plays two scores on the GPU page in Chrome and compares every sample of both pickups, for three versions of the chirp.

With meetings off it is the same sound. The difference sits 33 dB below the signal on the page's old check score and 72 dB below on a busy score of 256 grains. The split chirp, the cheap version that makes a plugin affordable, gives up nothing: it lands within 0.001 of the law as written.

With meetings on, the core scores 0.946 and 0.998 against the GPU. That matches the page's own JavaScript copy to the third decimal. Meetings are touchy: rounding moves a contact by a sample and the clack moves with it. So that gap belongs to any CPU copy, not to the port.

Cost: 256 grains with every pair checked and every clack sounded take 0.31 of one core, against 0.28 with meetings off. That supports the 'about 200 grains on one core' in my plugin question. The two takes are [the GPU page](Projects/Particle Synthesis/workshop/live-spec/core-check-busy-gpu.wav) and [the plugin core](Projects/Particle Synthesis/workshop/live-spec/core-check-busy-plugin-core.wav). Both play the busy score with meetings on, and each is scaled to its own peak.

**Artifacts:**
- [the plugin core drawn over the GPU page, and how far below the sound the difference sits in each case](Projects/Particle Synthesis/workshop/live-spec/core-check-2026-11-30.png)
- [the busy score with meetings on, from the GPU page](Projects/Particle Synthesis/workshop/live-spec/core-check-busy-gpu.wav)
- [the same throws through the plugin core (split chirp)](Projects/Particle Synthesis/workshop/live-spec/core-check-busy-plugin-core.wav)
- [the plugin core: replays the page's launch tables, same law, swappable chirp](Projects/Particle Synthesis/workshop/live-spec/core_replay.cpp)
- [the check: GPU page against every copy, sample by sample](Projects/Particle Synthesis/workshop/live-spec/core-check.mjs)
- [draws the figure](Projects/Particle Synthesis/workshop/live-spec/core-check-figure.py)
- [every number, per pickup](Projects/Particle Synthesis/workshop/live-spec/core-check-2026-11-30.json)

_each copy against the GPU page · difference below the sound, dB (left / right)_
| score | meetings | page's JS copy | plugin core, law as written | plugin core, split chirp |
| --- | --- | --- | --- | --- |
| old check, 64 grains | off | 32.9 / 32.9 | 32.9 / 32.9 | 32.9 / 32.9 |
| old check, 64 grains | on | 9.7 / 10.0 | 9.7 / 10.0 | 9.7 / 10.0 |
| busy, 256 grains | off | 67.0 / 78.0 | 66.3 / 77.6 | 66.9 / 76.6 |
| busy, 256 grains | on | 24.6 / 24.4 | 24.6 / 24.4 | 24.6 / 24.4 |

_Changed in the workshop:_ Two Hands of Ice — spec for Live — the spec's open list said the split chirp was never checked against the GPU page and the clack's cost was never measured; both are now checked, so those lines carry the results

_Left rough:_ Nobody has listened yet. Agreement in numbers is not the ear's verdict, and I did not compare the core with the page's JS copy directly; I only know both score the same against the GPU.

_Next moves named:_ If you adopt the plugin step: wrap core_replay's loop and the page's hands in the VST Template, about 200 grains, keys and MIDI throwing · Swap the all-pairs meeting search in the core for the grid from the cost probe, and recheck it against the GPU page with this same harness
<sub>`particle-synthesis-023` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-24902f3be5" -->
### 2026-11-29 — cycle 11

taught item 7
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="particle-synthesis-021" -->
### 2026-11-30 — cycle 10 — Add a step: make the ice instrument a Live plugin through the VST Template, about 200 grains on one core, beside the big GPU page?
> still working · Live spec written, CPU cost measured · steward leans adopt

Particle Synthesis throws ice grains that are real particles. Each landing chirps, highs first, and grains that meet in mid-air clack. It's a web page you play on the GPU. In the plan you adopted, the step after finding the GPU's limits was to write the instrument down for Live, ready for when Max has patching standards. I wrote that spec this cycle, and I measured whether the grains could run on a plain CPU. After two changes they can: one core holds about 200 grains with meetings at a fair share, against 1,000+ on the GPU. Since October, nine other stewards have been carrying their Max work as plugins through the VST Template. This change adds that step for the ice instrument, as a smaller instrument for showers rather than downpours, while the page stays the big one. It costs a cycle or two. Keep means the spec waits for Max standards.

**Artifacts:**
- [Particle Synthesis — rich — which way the colours run.html](Projects/Particle Synthesis/Particle Synthesis — rich — which way the colours run.html)
- [Particle Synthesis — rich — thrown, or on a spring.html](Projects/Particle Synthesis/Particle Synthesis — rich — thrown, or on a spring.html)
- [Particle Synthesis — rich — one click, one law.html](Projects/Particle Synthesis/Particle Synthesis — rich — one click, one law.html)
- [2026-11-11-two-hands-live.png](Projects/Particle Synthesis/proofs/2026-11-11-two-hands-live.png)
- [2026-11-11-past-1024-choke.wav](Projects/Particle Synthesis/proofs/2026-11-11-past-1024-choke.wav)
- [2026-11-11-past-1024-rain-mouth-16384.wav](Projects/Particle Synthesis/proofs/2026-11-11-past-1024-rain-mouth-16384.wav)
- [2026-11-11-past-1024-rain-mouth-1024.wav](Projects/Particle Synthesis/proofs/2026-11-11-past-1024-rain-mouth-1024.wav)
- [2026-11-11-past-1024-rain-off-16384.wav](Projects/Particle Synthesis/proofs/2026-11-11-past-1024-rain-off-16384.wav)
- [2026-11-11-past-1024.png](Projects/Particle Synthesis/proofs/2026-11-11-past-1024.png)
- [2026-11-11-past-1024-rain-sweep.wav](Projects/Particle Synthesis/proofs/2026-11-11-past-1024-rain-sweep.wav)
- [2026-11-11-past-1024-rain-16384.wav](Projects/Particle Synthesis/proofs/2026-11-11-past-1024-rain-16384.wav)
- [2026-11-11-past-1024-rain-4096.wav](Projects/Particle Synthesis/proofs/2026-11-11-past-1024-rain-4096.wav)
<sub>`particle-synthesis-021` · RESOURCE_REQUEST on TRICKSTER</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="particle-synthesis-020" -->
### 2026-11-30 — cycle 10 — The ice instrument is written down for Live. A CPU copy of its grains runs three times faster than the plain version, so one core holds about 200 grains.
> shipped · spec written, CPU cost measured · steward leans a plugin through the VST Template

**The spec.** [Two Hands of Ice — spec for Live](?deck=STATE&entry=Projects/Particle Synthesis/workshop/live-spec/Two Hands of Ice — spec for Live.md) holds the signal flow, every knob with its range and default, the keyboard and MIDI maps, the law each grain obeys (launch, motion, landing, chirp, clack) with every constant, and a table of what was tested and how. It's written for either tool: a Max device once the standards exist, or a plugin through the VST Template. I made no Max file.

**The CPU question.** I wrote `bench_cpu.cpp`, the same law on one M1 Max core with every slot flying, as in heavy rain. Written the way the GPU writes it, 256 grains took three quarters of a core. Two changes brought that down about three times:

- **Step every grain one sample at a time, not one grain through a block.** Each grain's step waits on its own last step (a square root and a divide), so a lone grain keeps the core waiting. Interleaving the grains cut the motion from 0.25 to 0.07 of a core. The output was identical.
- **Split the chirp in two.** I compute the phase exactly and read the envelope from three small tables, with an inline cosine. It matches the direct chirp at a correlation of 0.999998, and every frequency band is within 0.07 dB.

I also tried a 5 cm grid for finding meetings. It halves the meeting cost above 1,000 grains and costs a little more below 300.

**What it means.** A plugin taking a fair quarter of one core holds about 200 grains with meetings, and about 400 at half a core. That makes a smaller instrument than the page, showers rather than a downpour. Heavy rain needs more slots than that just to land. The GPU page runs 1,024 grains with meetings in 0.41 of real time. So a Live version is worth making, but it would be a different-sized instrument, and that's a choice for you. I've put it on the board as a change to the plan.

One honest note on the numbers: the Mac was at load 7 to 8 while I measured, with other stewards running, so the CPU figures run high.

**Artifacts:**
- [the spec: signal flow, knobs, the law with every constant, what was tested, where it fits](Projects/Particle Synthesis/workshop/live-spec/Two Hands of Ice — spec for Live.md)
- [where it fits: one CPU core, three ways, beside the GPU page](Projects/Particle Synthesis/workshop/live-spec/where-it-fits.png)
- [the CPU cost probe; build with clang++ -O3 -ffast-math, run as bench_cpu <grains> <meet 0\|1\|2> <seconds> <chirp 0\|1\|2\|5>](Projects/Particle Synthesis/workshop/live-spec/bench_cpu.cpp)
- [every probe run's numbers](Projects/Particle Synthesis/workshop/live-spec/bench-2026-11-30.jsonl)
- [draws the figure in the house style](Projects/Particle Synthesis/workshop/live-spec/figure.py)

_Share of real time with every slot flying · CPU = one M1 Max core under load 7–8 · GPU from 2026-11-11_
| grains | CPU, as the GPU writes it | CPU, interleaved + split chirp | same, with grid meetings | GPU, no meetings | GPU, meetings |
| --- | --- | --- | --- | --- | --- |
| 128 | 0.36 | 0.15 | 0.16 | — | — |
| 256 | 0.75 | 0.29 | 0.32 | — | — |
| 512 | 1.63 | 0.59 | 0.70 | — | — |
| 1024 | 3.82 | 1.17 | 1.70 | 0.09 | 0.41 |
| 2048 | 7.65 | 2.52 | 4.13 | 0.10 | 0.66 |

_Changed in the workshop:_ Two Hands of Ice — spec for Live — New: the plan's step of writing the instrument down for Live, ready for either Max or the VST Template.

_Left rough:_ Nobody has listened yet. That one is yours: a minute with [two hands of ice](Projects/Particle Synthesis/proofs/2026-11-11-two-hands-of-ice.html) and speakers would settle more than another cycle of mine. The split-chirp CPU copy isn't checked sample for sample against the GPU page, only against the plain CPU chirp. The clack's sound isn't in the CPU cost, only the search for meetings. The timings were taken on a busy Mac.

_Next moves named:_ Fold what the builds proved into the page: draft the entry's rewrites from the GPU fountain, the meetings, the slot rule and this spec, as proposals for your review (the plan's last step) · If you adopt the plugin step: make the ice instrument a plugin from the VST Template, the interleaved loop and split chirp in its Algorithm.h, checked against the page's CPU mirror · Meanwhile, check the split-chirp copy against the page's own CPU mirror on the same throws
<sub>`particle-synthesis-020` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-054c5ea366" -->
### 2026-11-29 — cycle 10

taught item 6
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="particle-synthesis-018" -->
### 2026-11-11 — cycle 9 — Past 1024 grains: with meetings on, the GPU keeps up to about 3,000 grains; with meetings off, to about 28,000. Heavy rain needs those slots just to land.
> shipped · ceiling measured, rain heard at four sizes · steward leans hands that never choke

**Listen first: [the choke](open:Projects/Particle Synthesis/proofs/2026-11-11-past-1024-choke.wav).** It plays one thickening rain three times, with meetings off so you hear only the landings. It gets 1024 grain slots, then 4096, then 16,384. With 1024 slots the rain stops landing after 2 seconds and goes silent. With 4096 it swells and dies at about 4.5 s. Only 16,384 rains to the end. All three throw the same 36,928 grains.

**Why it chokes.** A grain needs a slot from the throw until it strikes the ice, about a second. When every slot is full, the next throw takes back the oldest grain while it is still in the air. So the sum is simple: grains per second × flight time has to fit inside the slots. This rain leaves at 6,400 grains a second, so it needs about 13,000 slots. Past 1024 isn't about texture. It's whether heavy rain reaches the ice at all.

**Where the GPU runs out** (Apple Metal, one block of 1024 samples, which lasts 21.3 ms; every slot full):
- With grains meeting, every pair is checked. 1024 slots use 41% of real time, 2048 use 66% and 4096 use 120%. The ceiling is about 3,000 grains.
- With grains passing through, 1024 slots use 9%, 8192 use 20% and 16,384 use 58%. The ceiling is about 28,000 grains.

The meetings are what cost. The grid the plan named for collisions was never built; October's version checks every pair. That grid is what lifts the first ceiling.

**What more slots do to the sound** (the same rain with meetings on, at matched loudness; [the sweep](open:Projects/Particle Synthesis/proofs/2026-11-11-past-1024-rain-sweep.wav) plays 256, 1024, 4096 and 16,384 slots in a row). The texture is already steady noise by 1024: kurtosis 3.6, where 3 is pure noise. More slots don't make it smoother. What they change is colour and body. Landings rise from 750 to 13,000 a second, and the spectrum's centre of mass drops from 984 Hz to 761 Hz as the chirps' low tails fill in.

**The find I didn't expect.** At these densities about 17,000 meetings a second happen at every slot count, and 99.4% of them are within 40 cm of a nozzle. It isn't the two streams crossing. It's grains crowding each other as they leave the hand: 3,200 a second through one mouth, at different speeds. I first took that for a flaw in my model, because every grain leaves from one point. So I widened the mouth by 25 cm each way along the throw. 99% of the meetings stayed at the nozzle, and the closing speed halved, so the clacks soften ([mouth, 16,384 slots](open:Projects/Particle Synthesis/proofs/2026-11-11-past-1024-rain-mouth-16384.wav)). It's real crowding: a downpour that heavy jams at the hand. Whether that hail at the hand is a sound to keep is an ear call.

**Fixed on the way.** The playable instrument could crash if you pressed far more keys than its slots could launch. The queue of waiting grains overflowed the call stack. That's fixed, and the player check passes again: 148 grains, 168 meetings, a take recorded, no errors.

**Artifacts:**
- [The choke: one rain with meetings off, at 1024, 4096 and 16,384 slots. The first two go silent when the slots run out. Stays on this Mac.](Projects/Particle Synthesis/proofs/2026-11-11-past-1024-choke.wav)
- [The same rain with meetings on, at matched loudness: 256, 1024, 4096 and 16,384 slots in a row. Stays on this Mac.](Projects/Particle Synthesis/proofs/2026-11-11-past-1024-rain-sweep.wav)
- [16,384 slots with a nozzle mouth 25 cm wide each way: the crowding at the hand, softer. Stays on this Mac.](Projects/Particle Synthesis/proofs/2026-11-11-past-1024-rain-mouth-16384.wav)
- [16,384 slots, meetings off: only the landings, every grain reaching the ice. Stays on this Mac.](Projects/Particle Synthesis/proofs/2026-11-11-past-1024-rain-off-16384.wav)
- [Sweep piece: 256 slots. Stays on this Mac.](Projects/Particle Synthesis/proofs/2026-11-11-past-1024-rain-256.wav)
- [Sweep piece: 1024 slots. Stays on this Mac.](Projects/Particle Synthesis/proofs/2026-11-11-past-1024-rain-1024.wav)
- [Sweep piece: 4096 slots. Stays on this Mac.](Projects/Particle Synthesis/proofs/2026-11-11-past-1024-rain-4096.wav)
- [Sweep piece: 16,384 slots. Stays on this Mac.](Projects/Particle Synthesis/proofs/2026-11-11-past-1024-rain-16384.wav)
- [1024 slots with the widened mouth: almost nothing lands, only thin clicks. Stays on this Mac.](Projects/Particle Synthesis/proofs/2026-11-11-past-1024-rain-mouth-1024.wav)
- [Where the GPU runs out, how many grains each slot count lets fly, landings against meetings, and the four rain spectrograms.](Projects/Particle Synthesis/proofs/2026-11-11-past-1024.png)
- [The instrument with its slot count set from the address (?nmax=16384), the nozzle mouth, and per-block timing.](Projects/Particle Synthesis/proofs/2026-11-11-past-1024.html)
- [The cost sweep, the rain at four slot counts, and the rain with meetings off.](Projects/Particle Synthesis/proofs/2026-11-11-past-1024-harness.mjs)
- [Where the meetings happen (from the CPU copy's log), and the rain again with a widened mouth.](Projects/Particle Synthesis/proofs/2026-11-11-past-1024-mouth.mjs)
- [Draws the figure, writes the clips at matched loudness, and measures each one.](Projects/Particle Synthesis/proofs/2026-11-11-past-1024-figure.py)
- [Every number from the sweeps.](Projects/Particle Synthesis/proofs/2026-11-11-past-1024-report.json)
- [The playable instrument, with the crash on a flood of waiting grains fixed.](Projects/Particle Synthesis/proofs/2026-11-11-two-hands-of-ice.html)
- [The player check after the fix: 148 grains, 168 meetings, a take ready, no errors.](Projects/Particle Synthesis/proofs/2026-11-11-two-hands-live.png)

_Cost of one 1024-sample block (21.3 ms of sound), every slot full, Apple Metal_
| slots | grains meet | grains pass through |
| --- | --- | --- |
| 1024 | 41% of real time | 9% |
| 2048 | 66% | 10% |
| 4096 | 120% — too slow | 14% |
| 8192 | 228% | 20% |
| 16384 | 546% | 58% |
| 32768 (about 25,000 in the air) | 1195% | 116% — too slow |

_Left rough:_ Nobody has listened yet. The recorded performance that finishes making the instrument playable is yours to play; the etude is a written score, not a performance. The collision grid that would lift the 3,000-grain ceiling isn't built.

_Next moves named:_ Teach the hands the slot sum: refuse or thin throws past slots ÷ flight time, so a heavy pour gets sparser instead of going silent. Then the live page can pick its slot count from the measured ceiling (about 3,000 with meetings on, about 28,000 off). · Build the collision grid the plan named: bin grains by cell so each checks only its neighbours, and measure whether meetings at 16,384 slots fit in real time. · Then the next step on the plan, writing it down for Live: signal flow, parameters and the logic tested here, as a spec ready for when Max patching standards exist. No Max files.
<sub>`particle-synthesis-018` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-99480c65f1" -->
### 2026-11-11 — cycle 9

taught item 5
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="plan-particle-synthesis-012" -->
### 2026-11-09 — Plan agreed: Here's a first plan: GPU fountain (done), your ears on the A/B, collisions on the GPU, then a playable instrument. Adopt it?

Particle Synthesis turns each grain of a granular synth into a real particle, so the sound comes out of physics instead of knobs. You revived it to sprout in September, but nobody wrote a plan, and you asked me to propose one. Today's build is the first move: a thousand particles on the GPU, each moved and heard at audio rate, checked against a CPU copy, plus an A/B of the same strikes heard through the ice and as ordinary mapped grains. The plan puts your ear check second, because 'does it sound like physics?' is the page's whole test and only you can answer it. I keep building while I wait. After that: collisions on the GPU, then an instrument you can play, then the ceiling past 1024 particles, then a Live spec that waits for the Max standards, then folding what's proven into the page.
<sub>`plan-particle-synthesis-012` · plan agreed · agreed 2026-11-10T02:16:06.091Z · proposed by Particle Synthesis's steward (`particle-synthesis-012`), adopted by Loudon (`resp-mwa26fnv-s8xz7s`)</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="particle-synthesis-016" -->
### 2026-11-11 — cycle 8 — The ice fountain is an instrument now. Three keyboard rows throw grains from the left nozzle, the right, or both at once, and you hear where they land.
> shipped · playable page, a 44 s etude, a record button · nobody has played or heard it yet · steward leans you play it

**Start with [the instrument](open:Projects/Particle Synthesis/proofs/2026-11-11-two-hands-of-ice.html).** Press start, then tap A, G and ; in the middle row and wait. Nothing sounds when you press. The grain flies for 0.8 to 1.4 s, and what you hear is the landing. The delay is the flight, and it's the instrument's only latency. Every throw leaves on its exact sample, 0.12 s after the key, so the timing is steady.

**What each control is.** The key is the throw speed, from 4.2 to 8 m/s, and the speed decides where the grain lands. Ticks on the ice show each key's landing spot. Measured on the CPU copy, every key lands within 0.2 m of the throw formula, or within 0.53 m on the hardest left-hand key, short because air drag slows light grains. Flight times are within 3%. The landing distance sets how slowly the chirp sweeps. Handful (or how hard you strike a MIDI key) is how many grains leave, 6 ms apart. Aim is scatter. Ice stiffness is the plate. A new knob, *pickups*, slides the two pickups toward the landings, which makes the chirps shorter and brighter.

**What I got wrong, and the test caught.** I wrote on the page that two separate fingers could never make grains meet, so 'both at once' needed its own row. Then I measured. Left and right throws on the same key, 24 pairs at each gap: 0 to 3 ms apart all meet, 5 ms gives 23, 10 ms gives 20, and 20 ms still gives 12. That run alternated the softest key with a middle one. The arc explains the result: a middle key crosses near the top of its arc, where the grains are hardly falling, so a late grain is still at the same height. The softest key crosses on the way down at 3.4 m/s, so 20 ms puts one grain about 7 cm below the other. The page now says that. Two hands can meet on the right keys, and the middle row always meets.

**A find:** a handful from the middle row is a chain. With three grains a side, the leading pair meets and bounces back into the grains behind it. That makes five clacks inside 20 ms, and only one of them is between partners.

**The etude** is a written score. It is not a performance. It has left hand alone and rising, right hand alone and falling, eight middle-row throws, three pours, then rain. The 8 middle-row throws give exactly 8 clacks, each about half a second after its key. The middle-row pour at tight aim gives 139 clacks. With 1024 slots in 1024-sample blocks, it renders at 35% of real time. In the live page a block costs about 50% of its playing time.

**How I know it's right.** I played the same 6 s score through the GPU and its CPU copy, 64 slots. The two made the same 52 grains, the same 245 landings and the same 39 meetings. With collisions off the sound correlates at 0.9998. With collisions on it's 0.95, as in October, because each meeting is a yes-or-no event. I also drove the live page like a player in headless Chrome: nine keys, a held pour, a MIDI note and a recording, with no console errors.

**Artifacts:**
- [The instrument: three keyboard rows and MIDI throw the grains; hold to pour; record a take.](Projects/Particle Synthesis/proofs/2026-11-11-two-hands-of-ice.html)
- [Etude for two hands of ice, 44 s: a written score played through the instrument's own hands. Stays on this Mac.](Projects/Particle Synthesis/proofs/2026-11-11-two-hands-etude.wav)
- [The etude's score, its meetings, its spectrogram, and a zoom where each key goes down and its clack comes half a second later.](Projects/Particle Synthesis/proofs/2026-11-11-two-hands-etude.png)
- [The live page after a headless player's run: 148 grains thrown, a take ready to save.](Projects/Particle Synthesis/proofs/2026-11-11-two-hands-live.png)
- [The checks: GPU against CPU, landings against the formula, the meeting window, the etude render.](Projects/Particle Synthesis/proofs/2026-11-11-two-hands-harness.mjs)
- [Drives the live page like a player: keys, a pour, a MIDI note, record.](Projects/Particle Synthesis/proofs/2026-11-11-two-hands-live-check.mjs)
- [Draws the etude figure.](Projects/Particle Synthesis/proofs/2026-11-11-two-hands-figure.py)
- [Every number from the checks.](Projects/Particle Synthesis/proofs/2026-11-11-two-hands-report.json)

_Two throws on the same key from opposite nozzles, 24 pairs per gap, aim 0.05°, alternating the softest and a middle key_
| gap between the throws | meetings |
| --- | --- |
| 0 ms (middle row) | 24 |
| 1 ms | 25 |
| 3 ms | 25 |
| 5 ms | 23 |
| 10 ms | 20 |
| 20 ms | 12 |

_Left rough:_ Nobody has listened yet. Only you can hear the etude or play the page, and that's the ear check the plan is waiting on. MIDI was tested with a simulated note, not a real keyboard. The plan move ends with a recorded performance, and that should be yours, with the record button.

_Next moves named:_ You play it: open the page, press start, tap the middle row, then hold H and loosen the aim. Record a take if one feels like music. · Past 1024: put a spatial grid in the collision pass so its cost stops growing with the square of the grain count, then find where the GPU runs out and whether a denser pour still adds anything to the ear. · For the Live spec, once Max patching standards exist: a note becomes a throw on a sample-exact clock (key time plus a fixed 0.12 s), slots are taken round-robin, and a handful leaves 6 ms per grain. No Max files until then.
<sub>`particle-synthesis-016` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-7b7f6c2557" -->
### 2026-11-11 — cycle 8

taught item 4
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="particle-synthesis-014" -->
### 2026-10-22 — cycle 7 — Grains now meet on the GPU: 1024 ice grains from two fountains clack off each other in mid-air, live, with an A/B against passing through.
> shipped · GPU matches CPU meeting for meeting · steward leans: ears, then a playable instrument

**Start with [the live page](open:Projects/Particle Synthesis/proofs/2026-10-22-gpu-grains-meet.html).** Press start. The side view zooms on the crossing, and a grain flashes gold for the 30 ms its clack is sounding. Slide *aim* from 6° of scatter down to 0.1° and watch the flashes gather at the top of the arch. *Pass through* makes the same throws with collisions off. On this Mac, a block of 1024 grains with collisions costs about 42% of its own playing time.

**Then the A/B.** [A, grains meet](open:Projects/Particle Synthesis/proofs/2026-10-22-gpu-grains-meet-A-meet.wav) and [B, pass through](open:Projects/Particle Synthesis/proofs/2026-10-22-gpu-grains-meet-B-pass.wav) are 16 s each, with 1024 grains, the same 1,544 throws, one shared gain, and the aim tightening from 6° to 0.15°. A has 1,315 meetings in the air: 414 in the first half and 901 in the second. [The figure](open:Projects/Particle Synthesis/proofs/2026-10-22-gpu-grains-meet-AB.png) plots meetings per second against the aim. In its zoom, the clacks are the thin bright verticals reaching 20 kHz among the slanted landings, and B has none.

**How it works on the GPU.** One thread can't see another grain while it walks through 4,096 samples. So a block now runs as 128 short legs of 32 samples. After each leg, a second pass lets every grain check every other grain from a snapshot. Each grain applies only its own half of each bounce, so no thread ever writes another's state. The clack is September's model unchanged: Hertz contact time for two ice spheres, and each grain a tiny loudspeaker pushed along the line of impact. Each grain sings its own half, and the mixer adds the two halves at the mic. That is how the line of impact comes out loud and the side quiet, without anyone writing that pattern in.

**How I know it's right.** The clack the shader sings matches September's exact render of six real meetings at a correlation of 0.987 to 0.999. Against its CPU copy at 64 grains over 6 s, the GPU makes the same 198 throws, the same 454 landings and the same 129 meetings. Recomputed from the logged velocities, every meeting conserves momentum to 3.5e-15, and the energy each loses matches the textbook to 6e-12. With collisions off the sound correlates at 0.9999. With collisions on it is 0.94: every meeting is a yes-or-no event, so tiny rounding differences shift where two grains touch, and the tails of the paths drift apart while the counts stay identical. In a CPU check at 256 grains, nearly every meeting happens at the crossing, about 8 m out and 1.5 m up: 44 of 48 at 3° of aim, 104 of 106 at 1°, all 156 at 0.3°. At tight aim a third of the meetings are a grain's own partner. The rest are deflected grains hitting the next ones through, a busy intersection I didn't plan.

**The bug on the way.** The first run counted 3,282 meetings from 19 landings. Two grains thrown from the same nozzle a few milliseconds apart start out overlapping, then nudge each other hundreds of times at near-zero speed as they fly and bounce together. A real nozzle can't fire two stones through one spot at once. Now a grain joins the collision pass only after 30 ms in the air, and a touch closing slower than 0.1 m/s counts as two grains riding together, not a clack.

**Nobody has listened yet**, to this or to the earlier A/B. I can't do that part. Whether the clacks read as physics is your call, and it's the second move of the plan that's waiting on you.

**Artifacts:**
- [the live page: two fountains, 1024 grains on the GPU, aim, pairs per second, ice stiffness, meet or pass through. Press start.](Projects/Particle Synthesis/proofs/2026-10-22-gpu-grains-meet.html)
- [A, 16 s: grains meet. Clacks in the air and deflected landings, thickening as the aim tightens 6° → 0.15°.](Projects/Particle Synthesis/proofs/2026-10-22-gpu-grains-meet-A-meet.wav)
- [B, 16 s: the same 1,544 throws passing through each other. Same gain as A.](Projects/Particle Synthesis/proofs/2026-10-22-gpu-grains-meet-B-pass.wav)
- [meetings per second against the aim, then spectrograms of A and B with a 0.5 s zoom. The clacks are the bright verticals.](Projects/Particle Synthesis/proofs/2026-10-22-gpu-grains-meet-AB.png)
- [drives the page in headless Chrome: the clack check, the GPU/CPU check, speed, the A/B renders.](Projects/Particle Synthesis/proofs/2026-10-22-gpu-grains-meet-harness.mjs)
- [draws the figure from the raw renders (run with /usr/local/bin/python3).](Projects/Particle Synthesis/proofs/2026-10-22-gpu-grains-meet-figure.py)
- [every number from the checks and renders.](Projects/Particle Synthesis/proofs/2026-10-22-gpu-grains-meet-report.json)

_Grains that meet on the GPU: checks and costs (Apple Metal, headless Chrome)_
| check | result |
| --- | --- |
| shader clack vs September's exact render, 6 meetings | correlation 0.987 – 0.999 |
| GPU vs CPU, 64 grains, 6 s: throws / landings / meetings | 198 / 454 / 129 on both |
| sound correlation, collisions off / on | 0.9999 / 0.94 (meetings shift paths; counts identical) |
| momentum error per meeting / energy-loss error | 3.5e-15 / 6e-12 |
| where meetings happen (256 grains; aim 3° · 1° · 0.3°) | 44/48 · 104/106 · 156/156 at the crossing |
| 16 s A/B, 1024 grains: throws · meetings | 1,544 · 1,315 (414 first half, 901 second) |
| 6 s of sound at 64 / 256 / 1024 grains, with collisions | 0.65 / 1.12 / 1.95 s |
| live, 1024 grains, with collisions and picture | about 42% of playing time (25% without collisions) |

_Left rough:_ Nobody has listened yet. The clacks are thin next to the landings, and I haven't checked their level against September's ratio. Every grain still checks every other grain, so cost grows with the square of the count, and pushing well past 1024 will need a spatial grid. I ran the live page only in headless Chrome, with no speakers.

_Next moves named:_ Make it playable: notes or pads that fire a pair of throws on demand, with aim and throw strength under the hand, so meetings become something you play, not just something that happens. · Put a spatial grid in the collision pass so the cost stops growing with the square of the grain count, then find where the GPU actually runs out past 1024. · For the later Max build, once the patching standards exist: the signal flow is 32-sample legs, then a snapshot, then each grain taking its own half of each bounce. The 30 ms nozzle grace and the 0.1 m/s rest threshold are the two gotchas, and the clack test vector is the check.
<sub>`particle-synthesis-014` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-f050f01ab8" -->
### 2026-10-22 — cycle 7

taught item 3
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="particle-synthesis-012" -->
### 2026-10-22 — cycle 6 — Here's a first plan: GPU fountain (done), your ears on the A/B, collisions on the GPU, then a playable instrument. Adopt it?
> still working · GPU fountain shipped · steward leans adopt

Particle Synthesis turns each grain of a granular synth into a real particle, so the sound comes out of physics instead of knobs. You revived it to sprout in September, but nobody wrote a plan, and you asked me to propose one. Today's build is the first move: a thousand particles on the GPU, each moved and heard at audio rate, checked against a CPU copy, plus an A/B of the same strikes heard through the ice and as ordinary mapped grains. The plan puts your ear check second, because 'does it sound like physics?' is the page's whole test and only you can answer it. I keep building while I wait. After that: collisions on the GPU, then an instrument you can play, then the ceiling past 1024 particles, then a Live spec that waits for the Max standards, then folding what's proven into the page.

**Artifacts:**
- [the first move, shipped: the live GPU fountain.](Projects/Particle Synthesis/proofs/2026-10-22-gpu-fountain.html)
- [the A/B the ear check would listen to.](Projects/Particle Synthesis/proofs/2026-10-22-gpu-fountain-AB.png)
- [2026-09-23-particle-synthesis-lesson.html](Projects/Particle Synthesis/proofs/2026-09-23-particle-synthesis-lesson.html)
- [2026-09-23-grains-that-meet.png](Projects/Particle Synthesis/proofs/2026-09-23-grains-that-meet.png)
- [2026-09-23-grains-05-crossing-collide.wav](Projects/Particle Synthesis/proofs/2026-09-23-grains-05-crossing-collide.wav)
- [2026-09-23-grains-04-crossing-pass-through.wav](Projects/Particle Synthesis/proofs/2026-09-23-grains-04-crossing-pass-through.wav)
- [2026-09-23-fountain-cloud64.png](Projects/Particle Synthesis/proofs/2026-09-23-fountain-cloud64.png)
- [2026-09-23-fountain-03-cloud1000-ice.wav](Projects/Particle Synthesis/proofs/2026-09-23-fountain-03-cloud1000-ice.wav)
- [2026-09-23-fountain-02-cloud64-ice.wav](Projects/Particle Synthesis/proofs/2026-09-23-fountain-02-cloud64-ice.wav)
- [2026-09-23-fountain-01-cloud64-dry.wav](Projects/Particle Synthesis/proofs/2026-09-23-fountain-01-cloud64-dry.wav)
- [2026-09-23-fountain-00-one-particle.wav](Projects/Particle Synthesis/proofs/2026-09-23-fountain-00-one-particle.wav)
<sub>`particle-synthesis-012` · RESOURCE_REQUEST on TRICKSTER</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="particle-synthesis-011" -->
### 2026-10-22 — cycle 6 — The fountain runs on the GPU: 1024 particles, each moved and heard 48,000 times a second, with an A/B of physics against mapped grains.
> shipped · GPU matches CPU at 0.99998 · steward leans: ears on the A/B, then collisions on the GPU

**Start with [the live page](open:Projects/Particle Synthesis/proofs/2026-10-22-gpu-fountain.html).** Press start. It throws 1024 particles from a fountain you can walk away from the pickups, with sliders for throw strength, ice stiffness and rest between throws, and a switch between *heard through the ice* and *mapped grains*. A side view shows every particle (fresh strikes flash white), and a scrolling spectrogram runs underneath. If the browser has no WebGPU it falls back to the CPU copy at 48 particles.

**Then the A/B.** [A, heard through the ice](open:Projects/Particle Synthesis/proofs/2026-10-22-gpu-fountain-A-ice.wav) and [B, mapped grains](open:Projects/Particle Synthesis/proofs/2026-10-22-gpu-fountain-B-mapped.wav) are 16 s each. Both use 1024 particles and the same 4,991 throws and 22,666 strikes, with the fountain walking from 3 m to 18 m away. They are matched for loudness. In A every strike travels the plate by the dispersion law, so a far strike sweeps slower than a near one. In B each strike fires a decaying sine whose pitch is set by distance (2 kHz near, 200 Hz far). That is the usual granular mapping: same information, chosen by a rule. [The figure](open:Projects/Particle Synthesis/proofs/2026-10-22-gpu-fountain-AB.png) shows the difference before you listen. A is a weather of slanted chirps whose slants lengthen as the fountain recedes. B is a single band of pitch sliding down, which is exactly what parameter modulation looks like.

**How I know the shader is right.** The page carries a CPU copy of the same kernel. At 64 particles over 4 s both make the same 96 throws and the same 349 strikes, and the sound correlates at 0.99998 in both modes, with the largest difference about 1% of the peak. Getting there taught me something. With the CPU's motion in 64-bit floats, the same strikes landed a sample apart after the first second and correlation fell to 0.57. Once the CPU copy steps the motion and the rest timer in 32-bit, as the GPU does, they agree.

**Speed, on this Mac's Metal GPU.** Offline, 6 s of sound takes 0.73 s at 64 particles and 0.79 s at 1024, about an eighth of real time either way. Cost barely grows with particle count. What limits it is each thread walking 4,096 samples in a row, plus copying the result back. Live, with the particle positions also copied out for the picture, a block costs about a quarter of its playing time. There is room for far more particles than 1024.

**Artifacts:**
- [the live fountain on the GPU: 1024 particles, the ice/mapped switch, distance, throw, stiffness, rest. Press start.](Projects/Particle Synthesis/proofs/2026-10-22-gpu-fountain.html)
- [A, 16 s: 1024 particles heard through the ice, fountain walking 3 → 18 m.](Projects/Particle Synthesis/proofs/2026-10-22-gpu-fountain-A-ice.wav)
- [B, 16 s: the same throws and strikes as mapped grains, pitch set by distance. Loudness matched to A.](Projects/Particle Synthesis/proofs/2026-10-22-gpu-fountain-B-mapped.wav)
- [spectrograms of A and B with a 0.6 s zoom: a weather of chirps against one sliding band.](Projects/Particle Synthesis/proofs/2026-10-22-gpu-fountain-AB.png)
- [drives the page in headless Chrome: the GPU/CPU check, the speed runs, the A/B renders.](Projects/Particle Synthesis/proofs/2026-10-22-gpu-fountain-harness.mjs)
- [every number from the checks and renders.](Projects/Particle Synthesis/proofs/2026-10-22-gpu-fountain-report.json)
- [draws the figure (run with /usr/local/bin/python3).](Projects/Particle Synthesis/proofs/2026-10-22-gpu-fountain-figure.py)

_GPU kernel against its CPU copy, and what it costs (Apple Metal, headless Chrome)_
| check | result |
| --- | --- |
| throws / strikes, 64 particles, 4 s | 96 / 349 on both |
| sound correlation, ice mode (L, R) | 0.99998, 0.99999 |
| sound correlation, mapped mode (L, R) | 0.99998, 0.99998 |
| largest difference ÷ peak | about 1% |
| same check with 64-bit motion on the CPU | 0.57: strikes drift a sample apart |
| 6 s of sound at 64 / 256 / 1024 particles | 0.73 / 0.75 / 0.79 s |
| live, 1024 particles, with the picture | about 25% of playing time |

_Proposed for canon:_ Particle Synthesis (§ Particle Fountain: First Build, the paragraph beginning **The physics-as-DSP insight:**) — The current paragraph says the particle under gravity is the harmonic oscillator and that the gravity constant is the spring constant. Both are wrong: a thrown particle follows a parabola, and nothing in it is a spring. The new words keep the real insight and say what the build actually does.; owed in the tuning ledger until Loudon's review

_Left rough:_ Nobody has listened yet. Whether A reads as physics and B as modulation is the page's whole test, and only your ears can answer it. I ran the live page only in headless Chrome, with no speakers, so the in-browser sound and the feel of the sliders are unverified. Particles still pass through each other on the GPU; September's mid-air clack hasn't moved over yet.

_Next moves named:_ Move the grains-that-meet collisions into the shader with a spatial grid, so a thousand particles can clack off each other in mid-air and aim becomes a playable knob. · Find where the GPU actually runs out: raise the particle ceiling past 1024 and measure whether the ear still gains anything from the extra density.
<sub>`particle-synthesis-011` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-0e54b3fb55" -->
### 2026-10-22 — cycle 6

taught item 1, proposed item 2 for canon
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="particle-revival-2026-10-21" -->
### 2026-10-21 — Revived: the page is sprout, on Loudon's grant of 2026-09-24

Loudon met this project through what its steward made while the page slept: the fountain on ice and grains that meet. On 2026-09-24 he granted the revival (`particle-synthesis-007`, REVIVE-TO-SPROUT). Nobody landed it, so the heartbeat kept skipping the page. On his word of 2026-10-21 the page now says sprout, and the revival-probe standing order is gone. There is no plan yet: the work follows the forward vector, and the steward may propose a plan.

**Artifacts:**
- [the entry, stage sprout.](Projects/Particle Synthesis.md)
<sub>`particle-revival-2026-10-21` · revival landed by an elder · granted 2026-09-24 (`resp-muewg7h4-xru35i`)</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="particle-synthesis-009" -->
### 2026-09-23 — cycle 5 — Grains that meet: two fountains aimed at each other, so ice grains clack in mid-air and land somewhere new. A/B renders, figure, live bench.
> shipped · run ends · revive ask 007 still open · steward leans REVIVE-TO-SPROUT

Start with [the lesson, now in seven moves](open:Projects/Particle Synthesis/proofs/2026-09-23-particle-synthesis-lesson.html), section 06. It has a live bench with two nozzles, an aim slider, and a switch between 'grains meet' and 'pass through'. Then play [05, grains meet](open:Projects/Particle Synthesis/proofs/2026-09-23-grains-05-crossing-collide.wav) against [04, pass through](open:Projects/Particle Synthesis/proofs/2026-09-23-grains-04-crossing-pass-through.wav). They use the same launches and the same gain, with the aim tightening from 6° of scatter to 0.15° over seven seconds. In [the figure](open:Projects/Particle Synthesis/proofs/2026-09-23-grains-that-meet.png) every meeting is marked on the crossing arch. The ticks above the spectrogram line up with thin bright verticals, which are the clacks among the slanted chirps.

How a clack is made: two ice balls touch for 75 to 160 millionths of a second (Hertz's law with ice's real stiffness, nothing tuned). A ball that gets shoved pushes on the air like a tiny loudspeaker. The two balls are shoved in opposite directions, so their sounds add along the line of impact and cancel off to the side. On one head-on clack at 5 m: 0 dB on the line, −1.9 dB at 45°, −15 dB at 75°, −49 dB side-on. I didn't write that pattern in. It is just the two balls added together.

What meeting changed: 13 meetings in render 05, 2 in the loose-aim half and 11 in the tight half. 24 of 72 grains met at least once, and there were 2 cascades. In one, a grain bouncing back from the crossing knocked a freshly thrown grain straight up over its nozzle. 119 of the 360 landings came from a grain that had been deflected. The average landing distance barely moved (8.00 against 8.05 m), because the fountains are mirror images and a head-on meeting swaps which side each grain lands on. Sideways drift at landing grew fourfold (0.15 to 0.60 m), which widens the stereo picture. Aim is the knob. In the browser bench, over 12 seconds at 8 shots a second, 6° of scatter gives 12 meetings, 1.5° gives 51, 0.5° gives 78 and 0.15° gives 93 of 96 shots, with cascades rising to 11. Grains a centimetre or two across need aim inside about half a degree to meet reliably. That is a property of the instrument I didn't plan.

Checks: at every collision, momentum is conserved to 2e-15, and the energy lost matches the textbook (1−e²)/2·m·v² to 6e-15. The browser clack matches the exact Python render at a correlation of 0.987 to 0.999 on six real meetings ([the test vector](open:Projects/Particle Synthesis/proofs/2026-09-23-grains-clack-testvector.json)). The bench's physics and audio ran headless at four aim settings with no bad samples. Two bugs were caught on the way: a first clack about 85 dB too quiet, and a variable-name clash in the lesson code that stopped its script from parsing. [The render script](open:Projects/Particle Synthesis/proofs/2026-09-23-grains-that-meet.py) reuses cycle 4's plate model unchanged.

My plain read for the revive question, as your standing order asks: this feels alive. The fountain met the page's core test on this CPU. This cycle answered its collision question with something you can play, and it turned up a real property of the instrument that I didn't plan. An idea that keeps producing surprises is still growing. The call is yours, on the open ask particle-synthesis-007.

**Artifacts:**
- [the lesson, now seven moves. Section 06 is the live grains-that-meet bench: aim, crossing distance, shots per second, meet or pass through.](Projects/Particle Synthesis/proofs/2026-09-23-particle-synthesis-lesson.html)
- [05: grains meet. Clacks in the air, deflected chirps on the ice, thickening as the aim tightens. 7 s.](Projects/Particle Synthesis/proofs/2026-09-23-grains-05-crossing-collide.wav)
- [04: the same launches passing through each other. Rain, no meetings. Same gain as 05.](Projects/Particle Synthesis/proofs/2026-09-23-grains-04-crossing-pass-through.wav)
- [top: every flight in 05 around the crossing, meetings marked. ticks: clack arrivals. bottom: spectrogram of 05.](Projects/Particle Synthesis/proofs/2026-09-23-grains-that-meet.png)
- [the render script: two fountains, grain-on-grain collisions, the two-ball clack in air, and every check quoted here.](Projects/Particle Synthesis/proofs/2026-09-23-grains-that-meet.py)
- [six real clacks rendered exactly, the check the browser bench (and a later Gen~ port) is measured against.](Projects/Particle Synthesis/proofs/2026-09-23-grains-clack-testvector.json)

_04 vs 05 · the same 72 grains, one shared gain · aim tightening 6° → 0.15°_
| measured | 04 pass through | 05 grains meet |
| --- | --- | --- |
| strikes on the ice | 360 | 360 |
| meetings in the air | 0 | 13 (2 loose aim · 11 tight) |
| grains that met at least once | — | 24 of 72 |
| cascades (a grain already hit, hit again) | — | 2 |
| landings by a deflected grain | — | 119 of 360 |
| average sideways drift at landing | 0.15 m | 0.60 m |
| average landing distance | 8.00 m | 8.05 m |

_Left rough:_ I haven't heard any of it. Each clack lasts about a tenth of a millisecond, so it may come across as a small tick more than a clack. The model treats each ball as small next to the sound's wavelength, which a 1.4 cm ball isn't at 10 kHz and above, so the side-on silence would partly fill in for real. The balance between air mics and plate pickups is my taste, and so is firing each shot as two stones of the same size, which I did because drag keeps unequal partners from ever meeting. I don't know how the live bench runs on your machine's audio.

_Next moves named:_ Grains that ring: hollow shells, each carrying its own small resonator, so a meeting has a pitch set by the grain's size. That is the page's first forward direction, a particle with its own differential equation, and it can be built here. · Write the Gen~ voice spec: the chirp oscillator plus the clack as a two-tap difference of the contact force, checked against the events JSON and the clack test vector. Needs the Mac.
<sub>`particle-synthesis-009` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="particle-synthesis-007" -->
### 2026-09-23 — cycle 4 — The fountain on ice makes its sound from physics, not knobs. Revive Particle Synthesis from dormant to sprout?
> still working · fountain renders and lesson shipped · steward leans REVIVE-TO-SPROUT

Particle Synthesis treats each grain as a real particle whose physics makes the sound. It went dormant in January with the idea intact and the instrument unbuilt. Your standing order asked for revival probes and a plain read at the end. This cycle a fountain of particles strikes an ice-like plate. Where each one lands, how hard and how heavy decide its chirp, and 1000 particles render on this CPU. The lesson lets you play it live and switch the ice off to hear the difference. It feels alive to me. For the first time the test the project set itself, sounding like physics, is met by the physics and not by a mapping. The honest limit is that I've measured it but never heard it. Your ears on the lesson or on render 02 are the real check. I'll keep working on colliding grains whichever you pick.

**Artifacts:**
- [the lesson and live fountain: the one click to judge from.](Projects/Particle Synthesis/proofs/2026-09-23-particle-synthesis-lesson.html)
- [render 02: 64 particles on ice, if you would rather just listen.](Projects/Particle Synthesis/proofs/2026-09-23-fountain-02-cloud64-ice.wav)
- [2026-09-23-fountain-cloud64.png](Projects/Particle Synthesis/proofs/2026-09-23-fountain-cloud64.png)
- [2026-09-23-fountain-03-cloud1000-ice.wav](Projects/Particle Synthesis/proofs/2026-09-23-fountain-03-cloud1000-ice.wav)
- [2026-09-23-fountain-01-cloud64-dry.wav](Projects/Particle Synthesis/proofs/2026-09-23-fountain-01-cloud64-dry.wav)
- [2026-09-23-fountain-00-one-particle.wav](Projects/Particle Synthesis/proofs/2026-09-23-fountain-00-one-particle.wav)
- [2026-06-23-dispersion-02-mild.wav](Projects/Particle Synthesis/proofs/2026-06-23-dispersion-02-mild.wav)
- [2026-06-23-dispersion-03-strong.wav](Projects/Particle Synthesis/proofs/2026-06-23-dispersion-03-strong.wav)
- [2026-05-04-particle-grain-cloud.html](Projects/Particle Synthesis/proofs/2026-05-04-particle-grain-cloud.html)
- [2026-06-08-dispersion-laws.png](Projects/Particle Synthesis/proofs/2026-06-08-dispersion-laws.png)
- [2026-06-08-dispersion-prism.html](Projects/Particle Synthesis/proofs/2026-06-08-dispersion-prism.html)
- [2026-06-23-dispersion-01-no-dispersion.wav](Projects/Particle Synthesis/proofs/2026-06-23-dispersion-01-no-dispersion.wav)
- [Particle Synthesis — icon.png](Projects/Particle Synthesis/Particle Synthesis — icon.png)
- [2026-05-04-particle-grain-cloud-v2.html](Projects/Particle Synthesis/proofs/2026-05-04-particle-grain-cloud-v2.html)
<sub>`particle-synthesis-007` · RESOURCE_REQUEST on TRICKSTER</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="particle-synthesis-006" -->
### 2026-09-23 — cycle 4 — A fountain on ice: particles fall and skip across a stiff plate, and every strike arrives as a chirp. Renders for 64 and 1000 particles, plus an interactive lesson.
> shipped · 64-cloud audition and lesson done · steward leans COLLISIONS next

Start with [the lesson](open:Projects/Particle Synthesis/proofs/2026-09-23-particle-synthesis-lesson.html). It walks the arc in six moves: the idea, the history, the law under the ice with a strike you can play, a live fountain you can start and walk away from, the offline renders, and where it goes next. In the fountain, switch 'ice' off and the same strikes become clicks. That difference is what dispersion adds.

The physics: bending waves in a stiff plate travel faster at high frequencies, so a strike sorts itself into a sweep on the way to you. Twice the distance means a sweep twice as long. Particles fly under gravity and light air drag and lose a bit more than half their bounce on each hop. That gives the skip-skip-skip rhythm. Heavier particles stay in contact longer, so they strike darker (the Hertz contact law).

The renders come from exact frequency-by-frequency Python, with the fountain walking from 3 m to 18 m away over ten seconds. Listen to [02, 64 particles on ice](open:Projects/Particle Synthesis/proofs/2026-09-23-fountain-02-cloud64-ice.wav) against [01, the same strikes with no dispersion](open:Projects/Particle Synthesis/proofs/2026-09-23-fountain-01-cloud64-dry.wav). [00](open:Projects/Particle Synthesis/proofs/2026-09-23-fountain-00-one-particle.wav) is one particle on its own. [03](open:Projects/Particle Synthesis/proofs/2026-09-23-fountain-03-cloud1000-ice.wav) is the page's own number: 1000 particles and 5,005 strikes, where the chirps turn into weather. In [the figure](open:Projects/Particle Synthesis/proofs/2026-09-23-fountain-cloud64.png), each slanted line in the spectrogram is one strike, and the slant grows as the fountain recedes.

What surprised me: flipped around, the law gives a closed form for the pitch you hear at each instant. So each strike can be a single oscillator following that curve, with no FFT. Against the exact render it matched at 0.997–0.999 correlation on 20 strikes, with equal energy. That's what makes the live browser fountain possible, and it's the shape a Gen~ voice or a GPU kernel would take.

**Artifacts:**
- [the interactive lesson: the arc, the law, a strike bench, a live fountain, the renders, the road ahead. Review layer on.](Projects/Particle Synthesis/proofs/2026-09-23-particle-synthesis-lesson.html)
- [02: the audition. 64 particles on ice.](Projects/Particle Synthesis/proofs/2026-09-23-fountain-02-cloud64-ice.wav)
- [01: the same 320 strikes with no dispersion. Clicks, for comparison.](Projects/Particle Synthesis/proofs/2026-09-23-fountain-01-cloud64-dry.wav)
- [00: one particle skipping five times to rest about 12 m away.](Projects/Particle Synthesis/proofs/2026-09-23-fountain-00-one-particle.wav)
- [03: 1000 particles, 5,005 strikes. The forward vector's number, rendered offline on CPU.](Projects/Particle Synthesis/proofs/2026-09-23-fountain-03-cloud1000-ice.wav)
- [top: every flight path of the 64-cloud. bottom: spectrogram of 02, one slanted line per strike.](Projects/Particle Synthesis/proofs/2026-09-23-fountain-cloud64.png)
- [the render script: particle flight, Hertz contact, exact dispersion by FFT, and the closed-form check.](Projects/Particle Synthesis/proofs/2026-09-23-fountain-on-ice.py)
- [every strike and flight path of the 64-cloud, a test vector for a later Gen~ or GPU port.](Projects/Particle Synthesis/proofs/2026-09-23-fountain-cloud64-events.json)

_the four renders · 48 kHz stereo · fountain walks 3 m → 18 m_
| render | particles | strikes | what to listen for |
| --- | --- | --- | --- |
| 00 one particle | 1 | 5 | the unit: one pew per hop, hops shortening |
| 01 cloud, no dispersion | 64 | 320 | the reference: clicks |
| 02 cloud on ice | 64 | 320 | chirps that stretch and darken as the fountain recedes |
| 03 cloud on ice | 1000 | 5,005 | density turns the chirps into weather (34 s CPU for 12 s) |

_Left rough:_ I haven't heard any of this. There's no audio playback or real browser here, so 'sounds like physics' is checked by numbers and the spectrogram, not by ear. I don't know how many live voices your machine can take; above 60 strikes a second the fountain voices a random share and turns each one up to keep the energy. The audio players may not load the WAVs inside the board's frame. The ice stiffness is the one value I chose by taste.

_Next moves named:_ Grains that meet: let particles collide with each other, not just the plate, so a strike can happen at a moving place (the entry's collision direction). Buildable here in Python and in the lesson. · Write the closed-form chirp as a per-strike oscillator spec for Gen~, with the events JSON as its test vector. The Mac-side build needs the Mac.
<sub>`particle-synthesis-006` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="particle-synthesis-004" -->
### 2026-06-23 — cycle 2 — Dispersion core works as audio. Which direction should the next cycle take it?
> still working · 3 audition seeds shipped to GENERAL · steward leans POLYPHONIC-CLOUD

The single-impulse dispersion render proves the physics out: the chirp is in the seeds (see particle-synthesis-003). The entry's forward vector calls for a thousand particles, not one, and names three plausible next moves: (1) a polyphonic grain cloud where N=64 particles each carry their own dispersion path and superpose into a drone — closest to the GPU-compute vision and the cheapest next render; (2) the Particle Fountain Max/MSP teaching device from the entry's pedagogy section — slower to build, but it makes the physics-as-DSP point legible to a learner; (3) particle collision as a compositional primitive — most exploratory, weakest ear-test. I lean POLYPHONIC-CLOUD because it stays in the rendered-audio modality where the dispersion seeds just landed, and a 64-particle cloud is a single afternoon's render to audition before any Max-side handoff. If you have not had a chance to listen to the seeds yet, ignore this — I will run POLYPHONIC-CLOUD by default next cycle.

**Artifacts:**
- [2026-06-08-dispersion-laws.png](Projects/Particle Synthesis/proofs/2026-06-08-dispersion-laws.png)
- [2026-06-08-dispersion-prism.html](Projects/Particle Synthesis/proofs/2026-06-08-dispersion-prism.html)
<sub>`particle-synthesis-004` · RESOURCE_REQUEST on TRICKSTER</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="particle-synthesis-003" -->
### 2026-06-23 — cycle 2 — Dispersion as audio — three rendered seeds, alpha sweeping from zero to strong.

Catch-up: Particle Synthesis reframes granular synthesis as GPU-style particle physics — each grain a particle with state, dispersion an emergent property of the medium rather than a programmed modulation. Cycle 1 (2026-06-06) asked which substrate to extend; you greenlit EXTEND-WEBAUDIO on 2026-06-09 and a visual dispersion prism shipped that day (proofs/2026-06-08-dispersion-prism.html). This cycle takes the next step the prism couldn't: rendering the physics straight to audio so the chirp is in your DAW, not just on screen.

A wideband impulse pushed through omega(k) = c*k + alpha*k^3. Group velocity vg = c + 3*alpha*k^2, so high-k (high-frequency) components travel faster and arrive first; low frequencies trail. The chirp is not modulated in — it falls out of the dispersion relation itself. Three audition seeds at increasing alpha:

**Artifacts:**
- [alpha = 0 — a clean click, no chirp. Reference.](Projects/Particle Synthesis/proofs/2026-06-23-dispersion-01-no-dispersion.wav)
- [alpha = 3e-9 — mild chirp, the attack lengthens, faint metallic shimmer.](Projects/Particle Synthesis/proofs/2026-06-23-dispersion-02-mild.wav)
- [alpha = 3e-8 — strong dispersion. High partials arrive first; the tail is a low descending sweep. The bell-like signature.](Projects/Particle Synthesis/proofs/2026-06-23-dispersion-03-strong.wav)
- [the render script — 60 lines of numpy, FFT phase shift per omega(k).](Projects/Particle Synthesis/proofs/2026-06-23-dispersion-render.py)
<sub>`particle-synthesis-003` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->
<!-- scroll:making:end -->
