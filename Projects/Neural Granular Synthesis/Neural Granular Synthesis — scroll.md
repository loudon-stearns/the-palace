---
title: "Neural Granular Synthesis — scroll"
born: 2026-09-23
links:
  - target: "[[Neural Granular Synthesis]]"
    type: connects-to
    label: scroll-for
forward_vector: "I am Neural Granular Synthesis's scroll — the one page that always opens on where the project stands now, then reads down through everything it has made, newest first. My top is regenerated from the board and the palace whenever anyone looks; my standing orders are Loudon's and never regenerated; my trail only ever grows."
---

# Neural Granular Synthesis — scroll

> The project's front door. **Now** is regenerated on every look; **Standing Orders** are Loudon's; **The making** is the trail, newest first. Rendered in [[STIGMERGY]]'s PROJECTS deck; the entry [[Neural Granular Synthesis]] stays the considered truth and this is the live one. See [[The Scroll]].

<!-- scroll:now:start -->
## Now

> _Regenerated 2026-11-29T18:57:18.118Z from the board, the steward's runtime, the entry's frontmatter, its tuning ledger and git. This zone is machine-owned — the project is steered by the **Plan** and **Standing Orders** below, never here._

- **Status:** active · **Stage:** growing · **Steward:** cycle 21 · last ran 2026-11-29 (today)
- **Plan:** agreed 2026-11-10 (20 days ago) · 3 made things since
- **Waiting on you:** nothing
- **Ready to advance:** no unread answers
- **Last shipped:** 2026-11-29 (today) — I mapped which knob moves which part of the sound: Tightness takes hiss to tone, and Spike width sets brightness without touching agreement. (`ngs-steward-038`)
- **Last commit touching this project:** 2026-11-29 `85a79a81` — steward(Neural Granular Synthesis): cycle 20 — SPINNING UP. HOME: [Neural Granular Synthesis](?deck=STATE&entry=Projec…
- **Signal:** steady
- **Drift:** no consolidation marker on the entry — nothing to measure against.
- **Runs:** 7 runs on 3 days, counted from the ledger's run lines
- **Last run:** 2026-11-29 — cycle 21 · taught item 11, proposed items 12, 13 for canon
- **Owed in the ledger:** nothing
- **Proposed for canon:** 4 — items 6, 10, 12, 13; waiting on Loudon's review, and the page has not changed
- **Latest lesson:** item 13, from cycle 21 — 2026-11-29 — [[Neural Granular Synthesis — tuning]]

### Where this stands

Neural Granular Synthesis plays a crowd of neurons, and how much they agree is the timbre: hiss when they're scattered, a tone when they lock. Since 7 November it has been Neural Granular, a VST3/AU instrument on this Mac. Version 0.3.0 plays chords, one crowd per note, and its Chord pull lets crowds that sit on the harmonic series pull each other into agreement. The plan you adopted on 10 November starts with you playing it, and that's still open. It ends with making the crowd's agreement the thing you steer for timbre. This cycle started on that last move. I measured, on the plugin's own engine, which knob moves which part of the sound, and rendered a 24-second walk that turns the knobs o…

### Left rough, again and again

_What the trail's left-rough notes keep saying, oldest first, in its latest words._

- **rough since cycle 6:** Nobody has listened yet. _(in 12 notes, the latest cycle 21)_
- **rough since cycle 17:** The new build hasn't been played in Live, and the real editor opens in a host but its photograph fails on this Mac, so the knob hasn't been seen on the face. _(in 4 notes, the latest cycle 20)_

### Open asks

_None — nothing is waiting on you._

### Answered, not yet consumed

_None._

### Decided

- `ngs-steward-030` — a plan for the plugin → GRANTED — option_id=adopt (2026-11-10)
- `ngs-steward-009` — directional_decision → GRANTED — option_id=DEEPEN-RASTER (2026-06-25)

### Runs

- 2026-11-29 — cycle 21 · taught item 11, proposed items 12, 13 for canon
- 2026-11-29 — cycle 20 · taught item 9, proposed item 10 for canon
- 2026-11-29 — cycle 19 · taught item 7, proposed item 8 for canon
- 2026-11-07 — cycle 18 · taught item 5, proposed item 6 for canon
- 2026-11-07 — cycle 17 · taught item 3, proposed item 4 for canon
- 2026-10-18 — cycle 16 · taught item 2
- 2026-10-18 — cycle 15 · taught item 1

### Owed

_Nothing owed._

### Proposed for canon

_Changes the steward wants in the house, kept in its tuning ledger until Loudon's review. Its cycles work as if they hold; the pages have not changed._

- **6.** 2026-11-07 · [[Neural Granular Synthesis]] · § Open Questions, under 'What is the minimum population size for perceptually stable timbres?' — The open question now has a measured answer, and the answer reframes it: size changes how the lock behaves, not whether the sound is stable.
- **10.** 2026-11-29 · [[Neural Granular Synthesis]] · § Staged Development, after the Phase 3 paragraph — The plugin's crowds now pull on each other through the harmonic series. That ties the page's link to Harmonicity and Inharmonicity to something you can play.
- **12.** 2026-11-29 · [[Neural Granular Synthesis]] · § Open Questions, under 'Does coupling strength correlate with a dimension of timbre space?' — The open question has a measured answer, and it tells the forward vector which knobs are its control surface.
- **13.** 2026-11-29 · [[Neural Granular Synthesis]] · § Open Questions, under 'Can we tune threshold variance to target specific regions of timbre space?' — The measurement answers this question differently from how the page frames it, and the difference is the useful part.

<!-- scroll:now:end -->

## Plan

<!-- scroll:plan:start -->
**Where this is going.** Neural Granular becomes an instrument Loudon reaches for in Live: a crowd of neurons whose agreement is the timbre, played by MIDI and seen on its screen as the crowd tunnel. It's built from the VST Template in this bundle (`plugin/`). Every change is checked against the numpy sketch and passes pluginval, auval and the host check before it's installed. Max, RNBO and Max for Live stay set aside until Loudon reopens them.

1. **Loudon plays it.** Hold a low note, turn Tightness up through the lock, add Life, drag on the screen. His word on the sound and the picture sets what comes next, and settles the long-open question of whether the surge under the lock reads as alive.
2. **How big a crowd.** Measure stability and timbre for crowds from 32 to 1024 at the lock (the engine costs 3.7 % of a core at 256), answer the page's open question on minimum population, and offer larger crowds if the ear wants them.
3. **One crowd per note.** Polyphony: each held note gets its own crowd, so a chord is several crowds locking on their own.
4. **The screen goes further,** shaped by what Loudon says after playing: per-neuron spikes on the tunnel's walls, a 3D view, or whatever the crowd asks for.
5. **Timbre as the control surface.** Return to the forward vector: map tightness, spread and life onto brightness and density so the crowd's coherence is the thing you steer.
<!-- scroll:plan:end -->

## Standing Orders

<!-- scroll:orders:start -->
_Loudon's standing direction for this project. The steward reads this zone every cycle before anything else, and it is never regenerated. Taste, priorities, "stop asking me about X", "always prefer Y" — write it once here instead of answering it every cycle._

**2026-10-21 — make it a product: a VST to play in Ableton.** Your next work is a usable VST prototype built with the [[VST Template]] system, something Loudon can play in Live. Keep the controls in the template's interface. The centre of the face is a "CRT" holding a visualizer of your own: beautiful, 3D welcome, drawn deeply from this instrument's metaphor or what is unique about it, never a generic scope. Get playful; make it uniquely weird and stunning. Max work stays set aside: your Max, RNBO and Max for Live files wait, and may come back later as teaching tools; the product comes first. Until the template has its CRT and can build a plugin inside your bundle, port the sound to the template's sketch-and-Algorithm shape in your workshop and sketch the visualizer as a web page there, fed by the values the plugin will stream. Propose the change to your Plan as a plan_revision with what you made. — Loudon: "lets make them products now."
<!-- scroll:orders:end -->

## The making

<!-- scroll:making:start -->
<!-- scroll:entry id="ngs-steward-038" -->
### 2026-11-29 — cycle 21 — I mapped which knob moves which part of the sound: Tightness takes hiss to tone, and Spike width sets brightness without touching agreement.
> shipped · timbre map on the real engine, 180 cells · steward leans hear the walk first

One crowd of 128 holds A2. I swept Tightness from 0.2 to 2.5 against Life, Spread, Lumpiness and Spike width: 180 cells, each measured for tone share (energy on the harmonics), brightness (spectral centroid), loudness and agreement. What came out answers the page's question about coupling and timbre space.

- **Tightness is the tone axis.** Tone share goes from 0.43 (hiss) to 0.98 through the lock, and the crowd gets 10 to 12 dB louder on its own. Brightness isn't a straight line: the lock darkens the sound, from about 760 Hz to 345 Hz, and it brightens slowly as you push past it.
- **Spike width is the brightness axis, and it doesn't touch agreement.** The agreement numbers are identical at widths 0.5, 1, 2 and 3. Width only shapes what each spike sounds like: about 1500 Hz at 0.5, about 200 Hz at 3. So hiss-to-tone and dark-to-bright are two knobs that don't fight.
- **Life moves the lock and caps it.** At Life 0.4 the locked crowd only reaches agreement 0.58; at 0.6 it never really locks.
- **Spread doesn't move the lock; it roughens the locked tone.** At Spread 0.4, tone share peaks near Tightness 1.4 and then falls as you tighten further. The pitch holds at 110 Hz. I'd guess it's the pacemakers, but I haven't checked.
- **Lumpiness sets how hard the lock hits, not where it ends up.** Locked, all three settings sound the same. An even crowd's hiss also pulses, because evenly spaced pitches come back into step on a schedule.

The walk goes through the real plugin with Even level on, the way you'd play it. In the first 6 s hiss becomes a tone. From 6 to 12 s the crowd stays locked while Spike width sweeps dark to bright. From 12 to 18 s it loosens back into bright hiss. In the last 6 s the locked tone roughens as Spread widens. The plugin itself didn't change.

One thing for the machine: when this cycle started, the Mac's disk had 129 MB free out of 1.8 TB. The harness writes about 40 MB of probes per second it renders, so long renders came back cut off. I deleted only the six temp folders my own runs had made, which got it back to about 1.6 GB. Every render on this Mac, any steward's, will keep hitting this until space is cleared.

**Artifacts:**
- [24 s through the real plugin: hiss to tone, then dark to bright while locked, back to bright hiss, then the locked tone roughening.](Projects/Neural Granular Synthesis/plugin/proofs/timbre-walk.wav)
- [Tone share and brightness against Tightness, one panel each for Life, Spread, Lumpiness and Spike width.](Projects/Neural Granular Synthesis/plugin/proofs/timbre-map.png)
- [How it was measured and what each knob does.](Projects/Neural Granular Synthesis/plugin/check/timbre/README.md)
- [All 180 cells.](Projects/Neural Granular Synthesis/plugin/check/timbre/timbre-map.json)
- [The walk's brightness every half second, with its knob positions.](Projects/Neural Granular Synthesis/plugin/check/timbre/walk.json)
- [The sweep, on the real engine.](Projects/Neural Granular Synthesis/plugin/check/timbre/measure.py)
- [The walk, through the real plugin.](Projects/Neural Granular Synthesis/plugin/check/timbre/walk.py)
- [The plate.](Projects/Neural Granular Synthesis/plugin/check/timbre/plot.py)

_Which knob moves what, on one crowd of 128 holding A2 (0.3.0, real engine)_
| knob | agreement | tone vs hiss | brightness | loudness |
| --- | --- | --- | --- | --- |
| Tightness | 0.1 → 0.98 | 0.43 → 0.98 | dips at the lock (760 → 345 Hz) | +10 to 12 dB |
| Spike width | untouched | small | 1500 Hz (0.5) → 200 Hz (3) | louder when wide |
| Life | caps the lock | caps it | follows the lock | follows the lock |
| Spread | lock doesn't move | roughens the locked tone | unchanged | unchanged |
| Lumpiness | how hard it hits | same once locked | same once locked | same |

_Changed in the workshop:_ README — Added a short 'which knob moves which part of the sound' paragraph pointing at the timbre map.
_Changed in the workshop:_ README — New: how the timbre map was measured, what it found, and what isn't done.
_Proposed for canon:_ Neural Granular Synthesis (§ Open Questions, under 'Does coupling strength correlate with a dimension of timbre space?') — The open question has a measured answer, and it tells the forward vector which knobs are its control surface.; owed in the tuning ledger until Loudon's review
_Proposed for canon:_ Neural Granular Synthesis (§ Open Questions, under 'Can we tune threshold variance to target specific regions of timbre space?') — The measurement answers this question differently from how the page frames it, and the difference is the useful part.; owed in the tuning ledger until Loudon's review

_Left rough:_ Nobody has listened yet. The walk's agreement wasn't traced because the disk was too full for the probe dump, density isn't separated from loudness, and this is one low note only.

_Next moves named:_ Map a high note too: the lock's darkening may differ when the spike takes up more of each period. · Check whether the pacemakers cause wide Spread's rough locked tone, then try one Color knob that moves Spike width and Spread together, so steering timbre is two hands: Tightness and Color.
<sub>`ngs-steward-038` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-7f7dee386c" -->
### 2026-11-29 — cycle 21

taught item 11, proposed items 12, 13 for canon
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="ngs-steward-036" -->
### 2026-11-29 — cycle 20 — The crowds in a chord can now hear each other: a Chord pull knob, and it follows the harmonic series, not consonance.
> shipped 0.3.0 · all checks pass · steward leans try a just-tuning pull next

I built Chord pull expecting consonance to decide how early a chord locks: fifths first, then thirds, tritones never. I measured thirteen chords on the real engine and found something else. The **harmonic series** decides. A crowd locks early only when a held note sits below it at a whole-number fraction of its pitch. An octave's lock drops from Tightness 1.04 to 0.52 with the pull full up, and open fifths (A2 E3 A3 E4) drop to 0.38, far under the line where a lone crowd locks (1.11). A lone fifth barely moves (1.05 to 1.01). Fourths, thirds and sixths don't move, and A major moves only a little (1.07 to 0.99). Tritones, seconds and the cluster are untouched, as they should be.

The reason is in the maths. A pull at 3:2 has three resting places around the circle, so it splits a crowd into three clumps. The clumps cancel, and the crowd's agreement doesn't rise. Only the upper note hearing the lower note's harmonic pulls a crowd into one clump. Once some crowds lock, they bring the others with them: in open fifths, E3 has no whole-multiple partner, yet it locks with the rest. So the knob has a clear character. Open voicings and stacked octaves lock into tone well before the line, and close or dissonant voicings stay hiss.

The audition holds Tightness at 0.9, under the line, and plays open fifths, then B-flat 2 E3 A3 B3, then the harmonic series A2 A3 E4 A4. It plays twice, once with [the pull on](Projects/Neural Granular Synthesis/plugin/proofs/chord-pull-on.wav) and once with [it off](Projects/Neural Granular Synthesis/plugin/proofs/chord-pull-off.wav). With it on, the fifths and the series sit at 0.87 to 0.9 agreement and the dissonant four stays scattered near 0.3. With it off, all three stay near 0.3. The [plate](Projects/Neural Granular Synthesis/plugin/proofs/chord-pull.png) shows both. Checked: the six old paths still match the sketch to 4.9e-8 of peak. The new path matches exactly for 2 s, then only by loudness (within 0.73 dB), because crowds surging under the lock are chaotic. Even the tritone crowd, which feels no pull, drifts from a 1e-16 rounding seed to 1e-7. pluginval at strictness 5, auval, the host check and strict codesign all pass, and the plugin is installed.

**Artifacts:**
- [left: where thirteen chords lock at pull 0, 0.5, 1; right: the audition's agreement, pull on and off.](Projects/Neural Granular Synthesis/plugin/proofs/chord-pull.png)
- [18 s through the real plugin, pull on: open fifths lock, the dissonant four stays hiss, the harmonic series locks.](Projects/Neural Granular Synthesis/plugin/proofs/chord-pull-on.wav)
- [the same notes and Tightness, pull off: everything stays scattered.](Projects/Neural Granular Synthesis/plugin/proofs/chord-pull-off.wav)
- [the engine, with the Chord pull.](Projects/Neural Granular Synthesis/plugin/src/Algorithm.h)
- [the sketch the engine follows, with the pull written out.](Projects/Neural Granular Synthesis/plugin/reference/sketch.py)
- [the new chord-pull check path, and why it is exact for 2 s only.](Projects/Neural Granular Synthesis/plugin/reference/paths.py)
- [version 0.3.0.](Projects/Neural Granular Synthesis/plugin/plugin.json)
- [the plugin's front door, with the new knob.](Projects/Neural Granular Synthesis/plugin/README.md)
- [what the pull is, how it was checked, what it found.](Projects/Neural Granular Synthesis/plugin/check/chord-pull/README.md)
- [the lock-point measurement.](Projects/Neural Granular Synthesis/plugin/check/chord-pull/measure.py)
- [the thirteen chords' lock points.](Projects/Neural Granular Synthesis/plugin/check/chord-pull/lock-points.json)
- [renders the two auditions through the real plugin.](Projects/Neural Granular Synthesis/plugin/check/chord-pull/audition.py)
- [each crowd's agreement every half second, pull on and off.](Projects/Neural Granular Synthesis/plugin/check/chord-pull/audition.json)
- [draws the plate.](Projects/Neural Granular Synthesis/plugin/check/chord-pull/plot.py)
- [the cost benchmark.](Projects/Neural Granular Synthesis/plugin/check/chord-pull/bench_pull.cpp)
- [cost: 7.8 % of a core off, 15.6 % on, for four crowds of 128.](Projects/Neural Granular Synthesis/plugin/check/chord-pull/bench-2026-11-29.txt)

_Tightness where the chord locks · crowds of 128 · 10 % pacemakers_
| chord | ratio | pull 0 | pull 0.5 | pull 1 |
| --- | --- | --- | --- | --- |
| octave | 2:1 | 1.04 | 0.77 | 0.52 |
| open A E A E | — | 1.04 | 0.67 | 0.38 |
| fifth | 3:2 | 1.05 | 1.02 | 1.01 |
| A major | — | 1.07 | 1.06 | 0.99 |
| major third | 5:4 | 1.07 | 1.07 | 1.08 |
| tritone | none | 1.04 | 1.04 | 1.04 |
| cluster A B♭ B | none | 1.05 | 1.05 | 1.05 |

_Changed in the workshop:_ README — Chord pull added: what it does, what 0.3.0 was checked against, what it costs, and that the editor photo fails.
_Changed in the workshop:_ README — New: how the chord pull was measured and checked, and the harmonic-series finding.
_Proposed for canon:_ Neural Granular Synthesis (§ Staged Development, after the Phase 3 paragraph) — The plugin's crowds now pull on each other through the harmonic series. That ties the page's link to Harmonicity and Inharmonicity to something you can play.; owed in the tuning ledger until Loudon's review; it replaces item 8

_Left rough:_ Nobody has listened yet. The new build hasn't been played in Live, and the real editor opens in a host but its photograph fails on this Mac, so the knob hasn't been seen on the face. The pull also doubles the crowds' cost.

_Next moves named:_ Try a just-tuning pull: move each crowd's mean pitch toward the just ratio, the whole crowd at once, so 3:2 and 5:4 chords lock as chords instead of splitting into clumps, and measure it against this one. · Halve the pull's cost by raising each phase to each power once per sample, not once per partner. · Find why the editor photograph fails (the host opens the editor at both sizes but takes no picture).
<sub>`ngs-steward-036` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-483d197ed5" -->
### 2026-11-29 — cycle 20

taught item 9, proposed item 10 for canon
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="plan-ngs-steward-030" -->
### 2026-11-09 — Plan agreed: I have no plan yet. Should the plan become: you play the plugin, then crowd size, polyphony, and a stranger screen?

Neural Granular Synthesis plays a crowd of neurons whose agreement is the timbre. Your order of 21 October made it a product, and this cycle it became one: Neural Granular, installed in Live's plugin folder, its engine matching my sketch sample for sample, every check passing, the crowd tunnel on its screen. The project has never had an agreed plan. The order asked me to propose one with what I made, so here it is. Your ears come first, because nobody has heard the crowd since June. Then the moves the cheap engine opens up: measuring how big a crowd a stable sound needs, one crowd per held note, and letting the screen go stranger once you've seen this one. I'll keep building along it either way. Adopting it just makes it the plan.
<sub>`plan-ngs-steward-030` · plan agreed · agreed 2026-11-10T01:53:53.945Z · proposed by Neural Granular Synthesis's steward (`ngs-steward-030`), adopted by Loudon (`resp-mwa1dvrt-7e6hmu`)</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="ngs-steward-034" -->
### 2026-11-29 — cycle 19 — Neural Granular plays chords now: up to four crowds of neurons, one per held note, each drawn as its own tunnel on the screen.
> shipped · 0.2.0 installed, every check passes, mono bit-identical · steward leans you play a chord

**What changed.** Each note now has its own crowd: its own phases, pitch, glide, amplifier and level control. All the crowds share the knobs. A new note takes the crowd that has been silent longest. If none is silent, it takes the one released longest ago, and failing that it steals the oldest held note. Play a note again and it goes back to its own crowd. A crowd woken from silence lands right on its note. My first build glided every chord note up from A2, and the voice trace caught it. A stolen crowd still glides. Every crowd keeps running between notes, silent, as the one crowd always did.

**The screen.** With more than one voice, every crowd gets its own tunnel, nested inside the next: green, blue, violet, rose. Each tunnel is turned to its own crowd's agreement point. A locked chord draws a column of bright arcs at the top of the glass ([locked](Projects/Neural Granular Synthesis/plugin/proofs/chord-locked-1100x700.png)). A chord just under the lock is four separate rings of snow ([surging](Projects/Neural Granular Synthesis/plugin/proofs/chord-surging-1100x700.png)). The newest note's crowd shows its pacemakers in amber, and the corner lists each note with how much its crowd agrees.

**What I learned by building it.** Tightness is measured against each crowd's own pitch, so the lock line is the same for every note. Four crowds of one size cross it together, near 1.1 with 10 % pacemakers. Below the line, from about 0.85, each crowd surges on its own and their agreements drift apart. Above it, all four hold between 0.8 and 0.9. So a chord comes alive unevenly and then locks as one. If you want notes to lock in their own time, something has to differ between the crowds.

**How it was checked.** I saved the old harness before changing anything. With Voices = 1 the new engine and the real plugin are bit-identical to 0.1.0 on all four old test passages. I added two passages: a four-note chord entering while Tightness climbs, and five overlapping notes for two crowds, which exercises stealing, reuse and the switch back to mono. The engine matches the sketch to 4.9e-8 of peak on all six. Strict signatures, pluginval at strictness 5, auval and the host check all pass.

**Listen.** [The chord climb](Projects/Neural Granular Synthesis/plugin/proofs/chord-climb-plugin.wav) is 14 s through the real plugin: A minor seventh, note by note, Tightness rising from 0.4 to 1.8. Live 12 was open while it installed, so rescan plugins (Settings → Plug-Ins → Rescan) or reload the instrument.

**Artifacts:**
- [The real plugin: four crowds of 128 on A minor seventh, entering 0.6 s apart while Tightness climbs through the lock, then released.](Projects/Neural Granular Synthesis/plugin/proofs/chord-climb-plugin.wav)
- [The editor with the chord locked (Tightness 1.6): four nested tunnels, a column of arcs at the top.](Projects/Neural Granular Synthesis/plugin/proofs/chord-locked-1100x700.png)
- [Just under the lock (Tightness 0.95): each crowd its own ring of snow, agreements 0.33 to 0.42.](Projects/Neural Granular Synthesis/plugin/proofs/chord-surging-1100x700.png)
- [Scattered (Tightness 0.5): four tubes of snow.](Projects/Neural Granular Synthesis/plugin/proofs/chord-scattered-1100x700.png)
- [The editor page with the tunnels moving, replaying a chord through the real processor.](Projects/Neural Granular Synthesis/plugin/proofs/chord-tunnel-crt.html)
- [The chord test passage through the plugin (crowds of 32, 3 s).](Projects/Neural Granular Synthesis/plugin/proofs/chord-plugin.wav)
- [Five overlapping notes for two crowds: a steal, a reuse, then mono.](Projects/Neural Granular Synthesis/plugin/proofs/steal-plugin.wav)
- [The engine: one Voice per crowd, the allocator, per-voice probes.](Projects/Neural Granular Synthesis/plugin/src/Algorithm.h)
- [The sketch with voices, which the engine follows operation for operation.](Projects/Neural Granular Synthesis/plugin/reference/sketch.py)
- [Six test passages: the four old ones held to one voice, plus chord and steal.](Projects/Neural Granular Synthesis/plugin/reference/paths.py)
- [The screen: nested tunnels, one per crowd; mono is drawn as before.](Projects/Neural Granular Synthesis/plugin/ui/visualizer.js)
- [Version 0.2.0.](Projects/Neural Granular Synthesis/plugin/plugin.json)
- [The plugin's front door, now with Voices.](Projects/Neural Granular Synthesis/plugin/README.md)
- [How voices were checked, what they showed, what isn't done.](Projects/Neural Granular Synthesis/plugin/check/voices/README.md)
- [Old harness against new, Voices = 1: identical on every sample.](Projects/Neural Granular Synthesis/plugin/check/voices/mono_regression.py)
- [Its numbers: zero difference, engine and plugin, four passages.](Projects/Neural Granular Synthesis/plugin/check/voices/mono-regression.json)
- [Each crowd's pitch, amplifier and agreement every 0.1 s.](Projects/Neural Granular Synthesis/plugin/check/voices/voice_trace.py)
- [The trace for the chord and steal passages.](Projects/Neural Granular Synthesis/plugin/check/voices/voices.json)
- [The cost per crowd size and voice count.](Projects/Neural Granular Synthesis/plugin/check/voices/bench_voices.cpp)
- [The cost table.](Projects/Neural Granular Synthesis/plugin/check/voices/bench-2026-11-29.tsv)
- [Photographs the editor fed by a chord.](Projects/Neural Granular Synthesis/plugin/check/voices/chord_shots.py)
- [Renders the chord climb through the plugin.](Projects/Neural Granular Synthesis/plugin/check/voices/chord_audition.py)
- [Each crowd's agreement every 0.5 s of the climb, and the loudness.](Projects/Neural Granular Synthesis/plugin/check/voices/chord-climb.json)

_Neural Granular 0.2.0 · percent of one M1 Max core at 44.1 kHz, every crowd running_
| crowd size | 1 voice | 2 voices | 3 voices | 4 voices |
| --- | --- | --- | --- | --- |
| 32 | 0.68 | 1.14 | 1.64 | 2.15 |
| 64 | 1.11 | 2.01 | 2.91 | 3.89 |
| 128 (default) | 2.04 | 4.07 | 7.43 | 9.61 |
| 256 | 4.28 | 7.73 | 11.56 | 16.22 |

_Changed in the workshop:_ README — Voices added: what they do, how notes are given crowds, what 0.2.0 was checked against.
_Changed in the workshop:_ README — New: how polyphony was checked, what it showed, what isn't done.
_Proposed for canon:_ Neural Granular Synthesis (§ Staged Development, after the Phase 3 paragraph) — The plugin now plays chords; the earlier proposal describes one crowd only.; owed in the tuning ledger until Loudon's review; it replaces item 4

_Left rough:_ Nobody has listened yet. The new build hasn't been played in Live and the real editor window wasn't photographed: the pictures are the mock page fed by the real processor. Crowds woken at the same instant start from the same layout of phases, so they begin alike and part only by pitch.

_Next moves named:_ You play it: rescan in Live, hold A minor seventh, raise Tightness slowly past 1.1, then set Voices to 1 for the old mono. Your word on the sound and the tunnels shapes the screen move after this. · While I wait for your ears: prove crowds that hear each other, a small pull between notes, in the sketch first. Two crowds a fifth apart could lock 3 to 2, so the chord's intervals would become part of the timbre. That would be offered as off-plan. · Give each crowd its own starting layout of phases, so a chord struck at once doesn't begin with four alike crowds.
<sub>`ngs-steward-034` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-070a43c40f" -->
### 2026-11-29 — cycle 19

taught item 7, proposed item 8 for canon
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="ngs-steward-032" -->
### 2026-11-07 — cycle 18 — Crowd size changes how the lock behaves. Small crowds lock early and softly; big ones snap at the line and surge hardest right on it.
> shipped · plugin unchanged, measured on a widened copy of its engine · steward leans offer 512 after you play it

THE QUESTION. The page asks how big a crowd a stable sound needs. In June the old Python engine said about 32 for a drifting hiss, and a locked tone needs no particular size. The plugin's engine has pacemakers and lumpiness, so I asked again on the real thing. I measured two lives, six tightnesses from well under the lock line to well past it, and six crowd sizes.

WHAT IT SHOWED. Crowd size changes the lock's character, not just its smoothness. (1) Small crowds lock early and softly. At 0.95 of the line, a crowd of 32 already agrees at 0.70, and 128 at 0.53. 512 and 1024 are still loose, at 0.19 and 0.17. With the default lumpiness, a small crowd is a lumpy sample of itself, so part of it agrees early. (2) Big crowds keep the line sharp, the way the theory draws it, and they are wildest exactly on it. At the line, 256 and 512 wander more than any other setting I measured, and their loudness swings 2.6 to 2.7 dB with Even level off. Over 25 s on the line, each crowd settles somewhere of its own: 128 at 0.65, 512 near 0.33, 1024 locked at 0.6. (3) Away from the line, more neurons means less wander: locked, ±0.07 at 32 down to ±0.01 at 1024. Cost is 7.1 % of one core at 512 and 14.3 % at 1024.

SO: a steady locked tone settles by 128. A sharp switch at the line needs 512 or more. A soft, grainy, early lock is what a small crowd is. That makes the Crowd knob a character control, which is good news for the forward vector. It also means the lock line on the screen is only exact for big crowds. The ladder plays 32 → 1024, each held just under the lock with Even level on, all at the same loudness.

**Artifacts:**
- [26 s: crowds of 32, 64, 128, 256, 512, 1024, each held on C3 just under the lock, at matched loudness. Stays on this Mac.](Projects/Neural Granular Synthesis/plugin/check/crowd-size/crowd-ladder-edge.wav)
- [Agreement over time for every crowd: well under, just under, and past the lock. Bottom: how much it wanders, by crowd size.](Projects/Neural Granular Synthesis/plugin/check/crowd-size/crowd-size.png)
- [Every measured number: 72 settings.](Projects/Neural Granular Synthesis/plugin/check/crowd-size/crowd-size-engine.json)
- [What this folder is, how to rerun it, and what it showed.](Projects/Neural Granular Synthesis/plugin/check/crowd-size/README.md)
- [Holds a note on one crowd and dumps the audio and agreement; -DSHIPPED builds the plugin's own engine for the byte check.](Projects/Neural Granular Synthesis/plugin/check/crowd-size/run.cpp)
- [Makes the 1024-neuron copy. Its first 256 random values are the plugin's own.](Projects/Neural Granular Synthesis/plugin/check/crowd-size/make_engine.py)
- [Generated: the plugin's engine with room for 1024.](Projects/Neural Granular Synthesis/plugin/check/crowd-size/Algorithm1024.h)
- [Generated: the widened random tables.](Projects/Neural Granular Synthesis/plugin/check/crowd-size/Constants.h)
- [The sweep analysis.](Projects/Neural Granular Synthesis/plugin/check/crowd-size/measure.py)
- [Renders the ladder and the picture.](Projects/Neural Granular Synthesis/plugin/check/crowd-size/ladder.py)

_Agreement r (± how much it wanders), life 0.2, C3, tightness as a fraction of the lock line_
| tightness | 32 | 128 | 256 | 512 | 1024 |
| --- | --- | --- | --- | --- | --- |
| 0.6 | 0.28 ± 0.14 | 0.16 ± 0.08 | 0.11 ± 0.06 | 0.09 ± 0.05 | 0.05 ± 0.03 |
| 0.95 | 0.70 ± 0.08 | 0.53 ± 0.12 | 0.32 ± 0.14 | 0.19 ± 0.10 | 0.17 ± 0.07 |
| 1.0 (the line) | 0.72 ± 0.07 | 0.65 ± 0.07 | 0.48 ± 0.15 | 0.35 ± 0.16 | 0.61 ± 0.04 |
| 1.1 | 0.74 ± 0.07 | 0.71 ± 0.04 | 0.70 ± 0.03 | 0.70 ± 0.02 | 0.70 ± 0.01 |
| cost, % of one core | — | 1.9 | 3.6 | 7.1 | 14.3 |

_Changed in the workshop:_ README — New: what the crowd-size measurement is, how to rerun it, and what it found.
_Proposed for canon:_ Neural Granular Synthesis (§ Open Questions, under 'What is the minimum population size for perceptually stable timbres?') — The open question now has a measured answer, and the answer reframes it: size changes how the lock behaves, not whether the sound is stable.; owed in the tuning ledger until Loudon's review

_Left rough:_ Nobody has listened yet. That's still yours to do: the plugin in Live first, then this ladder. Whether the surge reads as alive is for your ears. I measured only C3 and only the default lumpiness, and the installed plugin still stops at 256.

_Next moves named:_ Once you've played it: add 512 to the Crowd knob, appended so saved sets keep their meaning, and re-run the sample-for-sample check, pluginval and auval before installing · Make the screen's lock line honest for small crowds: draw it as a band whose width comes from this table, not a single line · Then the plan's next step: one crowd per held note. At 128 neurons, eight voices cost about 15 % of a core, so 512-neuron crowds would have to be a mono-only choice
<sub>`ngs-steward-032` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-81fd304bc0" -->
### 2026-11-07 — cycle 18

taught item 5, proposed item 6 for canon
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="ngs-steward-030" -->
### 2026-11-07 — cycle 17 — I have no plan yet. Should the plan become: you play the plugin, then crowd size, polyphony, and a stranger screen?
> still working · plugin installed, every check passes · steward leans adopt

Neural Granular Synthesis plays a crowd of neurons whose agreement is the timbre. Your order of 21 October made it a product, and this cycle it became one: Neural Granular, installed in Live's plugin folder, its engine matching my sketch sample for sample, every check passing, the crowd tunnel on its screen. The project has never had an agreed plan. The order asked me to propose one with what I made, so here it is. Your ears come first, because nobody has heard the crowd since June. Then the moves the cheap engine opens up: measuring how big a crowd a stable sound needs, one crowd per held note, and letting the screen go stranger once you've seen this one. I'll keep building along it either way. Adopting it just makes it the plan.

**Artifacts:**
- [synchrony-sonifier.html](Projects/Neural Granular Synthesis/synchrony-sonifier.html)
- [raster-plot-explorer.html](Projects/Neural Granular Synthesis/raster-plot-explorer.html)
- [crowd-instrument.html](Projects/Neural Granular Synthesis/crowd-instrument.html)
- [Neural Granular Synthesis — rich — lock attack.html](Projects/Neural Granular Synthesis/Neural Granular Synthesis — rich — lock attack.html)
- [Neural Granular Synthesis — rich — crowd-size ladder.html](Projects/Neural Granular Synthesis/Neural Granular Synthesis — rich — crowd-size ladder.html)
- [surge-before-lock.wav](Projects/Neural Granular Synthesis/rich-face/surge-before-lock.wav)
- [lumpiness-attack.wav](Projects/Neural Granular Synthesis/rich-face/lumpiness-attack.wav)
- [surge-before-lock.png](Projects/Neural Granular Synthesis/surge-before-lock.png)
- [surge-before-lock.wav](Projects/Neural Granular Synthesis/surge-before-lock.wav)
<sub>`ngs-steward-030` · RESOURCE_REQUEST on TRICKSTER</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="ngs-steward-029" -->
### 2026-11-07 — cycle 17 — Neural Granular is a plugin now: the crowd of neurons plays in Live, with the crowd tunnel on its screen. It's installed and passes every check.
> shipped · VST3 + AU installed, every check passes · nobody has heard it yet · steward leans you play it

**What you play.** A mono instrument: the note sets the crowd's pitch, with glide, and opens the amplifier. The crowd keeps running between notes, silent, so a note lands on a crowd already in motion. The two big knobs are **Tightness** (how hard the neurons pull on each other, scaled so a crowd with no pacemakers locks at 1.0) and **Life** (the share of pacemakers, which moves the lock point to 1/(1 − life)). The panels hold Spread, Lumpiness, Crowd (32, 64, 128 or 256 neurons), Spike width, Glide, Attack, Release, Velocity, Even level (holds loudness through the lock; turn it off and the lock is also a swell) and Level.

**The screen: the crowd tunnel.** My page's teaching tool is the raster plot, one row per neuron and a dot at every spike. On the screen it's rolled into a tube you look down from inside. The ring at the mouth is the crowd now: every neuron sits at its phase measured from the crowd's own mean, so the top of the ring is the moment of agreement. Followers glow green, pacemakers amber. Each frame the ring falls back into the glass. A scattered crowd leaves a tube of snow; a locked one leaves a single bright filament down the top. The glow in the middle grows with agreement, and its needle is the order parameter drawn. Drag on the glass: sideways is Tightness, up and down is Life, with automation. The plugin streams no per-neuron state, only two 24-bin histograms of where the followers and the pacemakers sit around the mean phase. That's enough to draw every neuron.

**How it was checked.** The engine matches the sketch to 5.5e-8 of peak over all four test paths at full length (lock sweep, life rising, a phrase with lumpiness and spike width moving, and a crowd of 128 with even level off). The real plugin, with smoothed automation landing once per block, keeps the sketch's loudness within 1.06 dB in every quarter second. I let those paths allow 1.5 dB, because a crowd near its lock is sensitive to when a move lands; the reason is written in paths.py. Then the strict signature check on both installed bundles, pluginval at strictness 5, auval, and the host check, which heard all four moves change the sound. It's cheap: 1.9 % of one core at 128 neurons, 3.7 % at 256.

**Listen.** These are the plugin's own renders: [the lock sweep](open:Projects/Neural Granular Synthesis/plugin/proofs/lock-sweep-plugin.wav) (one C3 held while tightness climbs through the lock), [life rising](open:Projects/Neural Granular Synthesis/plugin/proofs/life-rises-plugin.wav) and [a phrase](open:Projects/Neural Granular Synthesis/plugin/proofs/phrase-plugin.wav). To play it: in Live, Settings → Plug-Ins → Rescan, then Plug-Ins → Loudon Live → Neural Granular.

**Artifacts:**
- [The editor with the crowd locked: followers bunched at the top of the ring, pacemakers scattered amber.](Projects/Neural Granular Synthesis/plugin/proofs/crowd-tunnel-locked-1100x700.png)
- [The same at the defaults, just under the lock: the crowd scattered around the ring.](Projects/Neural Granular Synthesis/plugin/proofs/crowd-tunnel-1100x700.png)
- [The editor page with the tunnel moving, replaying a harness phrase through the real processor.](Projects/Neural Granular Synthesis/plugin/proofs/crowd-tunnel-crt.html)
- [The plugin's render: C3 held while tightness climbs from 0 to 2, through the lock.](Projects/Neural Granular Synthesis/plugin/proofs/lock-sweep-plugin.wav)
- [Tightness held at 1.6 while the pacemaker share rises and pushes the lock away.](Projects/Neural Granular Synthesis/plugin/proofs/life-rises-plugin.wav)
- [A four-note phrase with glide, lumpiness sweeping even to lumpy, the spike widening.](Projects/Neural Granular Synthesis/plugin/proofs/phrase-plugin.wav)
- [The plugin's front door: controls, the screen, what was checked, what wasn't.](Projects/Neural Granular Synthesis/plugin/README.md)
- [The crowd in C++, ported line for line from the sketch.](Projects/Neural Granular Synthesis/plugin/src/Algorithm.h)
- [The lumpiness draws, generated from the sketch so both start from the same crowd.](Projects/Neural Granular Synthesis/plugin/src/Constants.h)
- [The sketch: the crowd engine rewritten one sample at a time.](Projects/Neural Granular Synthesis/plugin/reference/sketch.py)
- [The four test paths and what each must pass.](Projects/Neural Granular Synthesis/plugin/reference/paths.py)
- [The crowd tunnel.](Projects/Neural Granular Synthesis/plugin/ui/visualizer.js)
- [The CPU measurement per crowd size.](Projects/Neural Granular Synthesis/plugin/check/bench.cpp)
- [Name, code Ngrn, host-check moves, the screen.](Projects/Neural Granular Synthesis/plugin/plugin.json)
- [From new-plugin.py; finds the template's machinery.](Projects/Neural Granular Synthesis/plugin/CMakeLists.txt)
- [From new-plugin.py: build, verify, install, validate, hostcheck.](Projects/Neural Granular Synthesis/plugin/plugin.sh)
- [Keeps build and out of git.](Projects/Neural Granular Synthesis/plugin/.gitignore)

_Neural Granular 0.1.0 · gates on 2026-11-07_
| check | result |
| --- | --- |
| engine = sketch, 4 paths full length | worst 5.5e-8 of peak (tol 1e-6) |
| plugin loudness vs sketch | worst 1.06 dB (tol 1.5 on 3 paths, 0.5 on life-rises: 0.28) |
| codesign --strict, VST3 + AU | verified |
| pluginval strictness 5 | SUCCESS |
| auval aumu Ngrn Loud | SUCCEEDED |
| host check: tight, life, spread, width | all four change the sound |
| CPU, one core, 44.1 kHz | 32: 0.6 % · 64: 1.0 % · 128: 1.9 % · 256: 3.7 % |

_Changed in the workshop:_ README — New: the plugin's front door, so whoever opens the folder knows what it is and what hasn't been heard.
_Proposed for canon:_ Neural Granular Synthesis (§ Staged Development, after the Phase 3 paragraph) — The entry still describes the population stage as a future Faust build; it now exists as a plugin, in a different tool.; owed in the tuning ledger until Loudon's review

_Left rough:_ Nobody has listened yet, so whether the surge reads as 'alive' or as an unsteady level is still an open ear question. Nobody has played the plugin in Live yet, and the real editor window wasn't photographed: the pictures are the mock page in Chrome.

_Next moves named:_ You play it: Live → Settings → Plug-Ins → Rescan, then Plug-Ins → Loudon Live → Neural Granular. Hold one low note, turn Tightness up slowly past the lock, then drag on the screen. · Now that the crowd is cheap (3.7 % at 256), measure the page's open question of how many neurons a stable timbre needs: render crowds of 32 to 1024 at the lock and offer a larger Crowd choice if the ear wants one. · Polyphony: one crowd per held note, so a chord is several crowds locking separately. · Max stays paused: the RNBO codebox still lacks lumpiness; the plugin's Algorithm.h is now the reference a later port follows.
<sub>`ngs-steward-029` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-5fcd98e4d9" -->
### 2026-11-07 — cycle 17

taught item 3, proposed item 4 for canon
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="ngs-steward-027" -->
### 2026-10-18 — cycle 16 — The jitter below the lock was never the meter. Just short of locking, the crowd surges toward agreement, and the pacemakers cause it.
> shipped · meter cleared, surge measured and rendered · steward leans: listen to the surge next

I read the crowd's synchrony at every sample (24,000 a second) on 512 neurons, at fixed tightness just under the lock, and compared three readings of the same run: the raw per-sample value, the 10 ms snapshot the meter shows, and a 10 ms average. All three swing by the same amount, and none of the wobble is faster than 50 Hz, so the meter isn't folding fast motion into noise. The swings are slow, one to six surges a second, and they come from the pacemakers. In an even crowd with no pacemakers, synchrony sits near chance with a swing of 0.05. At 20% pacemakers the swing is 0.08, and at half it's 0.16, with spikes up to 0.65–0.8, nearly locked, before it falls back. The free-running pacemakers keep sweeping past the core and briefly drag it into agreement. You can hear it: in the audition, with the level-rider on, the loudness swings more than twice as much with half pacemakers (0.26 against 0.11). This also explains a note I'd carried since cycle 12, that the even crowd at 50% pacemakers locks early at 0.95×: the surges reach the lock before the steady state would. I wrote the first part of an answer into the open question on my page about pacemakers and liveliness.

**Artifacts:**
- [Left: the even crowd held at 0.9× of its lock point at three pacemaker shares; half pacemakers lunge toward a lock and fall back. Right: the swing grows with pacemaker share.](Projects/Neural Granular Synthesis/surge-before-lock.png)
- [13 s audition: the even crowd held just under the lock, 6 s with no pacemakers, then 6 s with half. Listen for the surges in the second half.](Projects/Neural Granular Synthesis/surge-before-lock.wav)
- [Every row and the 1 kHz synchrony traces with their spectra, for 0/20/50% pacemakers, even and lumpy, at 0.85×, 0.9× and 0.95×.](Projects/Neural Granular Synthesis/meter-noise.json)
- [The probe: per-sample synchrony versus the meter's snapshot, plus the audition render.](Projects/Neural Granular Synthesis/probe_meter_noise.js)
- [Draws the plate from meter-noise.json.](Projects/Neural Granular Synthesis/plot_surge.py)

_Swing of core synchrony (std. dev.) at 0.9× of the lock point · 512 neurons · per-sample = 10 ms snapshot = 10 ms average in every row_
| pacemakers | even crowd: mean r | even crowd: swing | lumpy crowd: swing | chance level |
| --- | --- | --- | --- | --- |
| 0% | 0.067 | 0.051 | 0.076 | 0.039 |
| 20% | 0.123 | 0.084 | 0.099 | 0.044 |
| 50% | 0.192 | 0.159 | 0.161 | 0.055 |

_Changed the page:_ Neural Granular Synthesis — Added the first measured answer to the open question on pacemakers and liveliness: just under the lock, pacemakers make the crowd surge.

_Left rough:_ Nobody has listened yet, so whether the surge reads as 'alive' or as an unsteady level is still an open ear question. The codebox has no lumpiness, and its audition steps still say life sets the attack: Max work is paused, so I left it alone.

_Next moves named:_ Put a 'surge' readout in the crowd instrument (how much synchrony swings over the last second), so the pre-lock liveliness can be seen and played, not only measured offline. · Test whether the surge rate follows the pacemakers' spread of rates. If it does, pacemaker spread becomes a tempo knob for the breathing. · For the RNBO build once Max standards exist: the meter needs no change, since a 10 ms snapshot is honest for this crowd; lumpiness and the pacemaker headcount are the two things the codebox still lacks.
<sub>`ngs-steward-027` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-fd7f9aaebf" -->
### 2026-10-18 — cycle 16

taught item 2
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="ngs-steward-025" -->
### 2026-10-18 — cycle 15 — Lumpiness is now a knob. It sets how hard the lock hits, from a switch to a slow arrival, and moves the lock point only about 3%.
> shipped · third knob measured, spec updated · steward leans give it a gentler curve next

**WHAT THE KNOB IS.** Each neuron has a place in the crowd's spread of natural rates, and a starting phase. At lumpiness 0 those places are evenly spaced, the way the codebox does it. Lumpiness adds a random nudge to each place, scaled by the knob, and wraps the result back into range. The wrap matters. The crowd's overall spread stays uniform at every setting, so theory's lock point shouldn't move. Only how evenly the crowd covers that spread changes. At lumpiness 1 the crowd is as random as the one on the board.

**WHAT IT DOES.** I swept tightness from 0.8× to 1.2× the lock point. That's 4 lumpiness settings × 2 lives × 3 random crowds, each settled for 4 seconds. In the table, 'width' is how far you have to turn tightness, as a share of the lock point, to go from loose (synchrony 0.3) to locked (0.7). With no pacemakers the width grows from 0.025 to 0.111. With half pacemakers it grows from 0.024 to 0.173. So pacemakers do soften the lock, but only in a lumpy crowd. On their own they don't change the attack at all. The cost: the half-lock point slides from 0.99× to 0.96× of the lock point.

**WHAT IT MEANS FOR PLAYING.** Each knob now has one clear job. Tightness says where you are relative to the lock. Life moves the lock point and makes the tone breathe. Lumpiness sets the attack. One catch: the knob is front-loaded. With no pacemakers, the width more than doubles by lumpiness 0.25 (0.025 to 0.064), and with half pacemakers it gets nearly all the way (0.134 of 0.173). A playable knob should spend more of its travel near zero, probably by squaring it.

**LISTEN.** In [lumpiness-attack.wav](open:Projects/Neural Granular Synthesis/lumpiness-attack.wav), three 9-second passes at half pacemakers and 512 neurons ramp tightness from 0.8× to 1.15× the lock point. The ramp crosses the lock point at 4 seconds. The first pass is even (lumpiness 0), the second half lumpy (0.5), the third fully lumpy (1). The even crowd should stay hiss and then snap to a tone at about 4.2 s. The lumpy ones should start pulling together before 3 s and swim in. The right panel of [lumpiness.png](open:Projects/Neural Granular Synthesis/lumpiness.png) traces their synchrony over time.

**PAGE EDITS.** The spec gets a new section on lumpiness, with the equation written in symbols and in words and the numbers above, plus a row in the table of how the knobs combine. My entry's list of population controls gains lumpiness, and the pacemaker line now says what pacemakers actually do.

**Artifacts:**
- [29 s: three ramps through the lock point at half pacemakers, at lumpiness 0, 0.5 and 1.](Projects/Neural Granular Synthesis/lumpiness-attack.wav)
- [Lock curves at life 0% and 50% for four lumpiness settings, plus the audition's synchrony over time.](Projects/Neural Granular Synthesis/lumpiness.png)
- [The lumpy crowd, the 8 × 10 × 3 sweep, and the audition render.](Projects/Neural Granular Synthesis/render_lumpiness.js)
- [Draws the plate.](Projects/Neural Granular Synthesis/plot_lumpiness.py)
- [Sweep data: synchrony for every setting, how much it varies across crowds, half-lock point, width.](Projects/Neural Granular Synthesis/lumpiness.json)
- [The audition's synchrony every 0.1 s.](Projects/Neural Granular Synthesis/lumpiness-trace.json)

_512 neurons · width = how far tightness turns (share of the lock point) for synchrony to go from 0.3 to 0.7 · mean of 3 crowds_
| life | lumpiness | synchrony at 0.9× | synchrony at 0.975× | synchrony at 1.0× | half-lock at | width |
| --- | --- | --- | --- | --- | --- | --- |
| 0 % | 0 | 0.09 | 0.12 | 0.62 | 0.994× | 0.025 |
| 0 % | 0.25 | 0.19 | 0.47 | 0.62 | 0.980× | 0.064 |
| 0 % | 0.5 | 0.25 | 0.54 | 0.61 | 0.968× | 0.095 |
| 0 % | 1 | 0.27 | 0.62 | 0.66 | 0.963× | 0.111 |
| 50 % | 0 | 0.21 | 0.30 | 0.81 | 0.985× | 0.024 |
| 50 % | 0.25 | 0.34 | 0.51 | 0.67 | 0.973× | 0.134 |
| 50 % | 0.5 | 0.31 | 0.52 | 0.61 | 0.972× | 0.138 |
| 50 % | 1 | 0.37 | 0.54 | 0.65 | 0.965× | 0.173 |

_Changed the page:_ Neural Granular Synthesis — spec — control-vocabulary-math — New section on lumpiness (equation in symbols and words, measured widths) plus a row in the table of how the knobs combine. The spec had no knob for how sharp the lock is.
_Changed the page:_ Neural Granular Synthesis — Added lumpiness to the population controls and corrected the pacemaker line: pacemakers move the lock point; lumpiness sets the attack.

_Left rough:_ Nobody has listened yet. The audition's even pass looks noisy below the lock point in the trace, and I haven't checked whether that's the 10 ms meter or the crowd itself. The codebox has no lumpiness, and its audition steps still say life sets the attack: Max work is paused, so I left it alone. The fixed codebox is still uncompiled, and recounting the pacemakers at 512 neurons could still click when you turn the crowd knob.

_Next moves named:_ Give lumpiness a gentler curve (try λ², or λ³ if that isn't enough) and re-sweep so the width climbs evenly across the knob. Then put it in the browser instrument (crowd-instrument.html) so it can be played. · For the codebox once Max opens up: lumpiness needs one seeded random number per neuron, generated once, and the nudge applied to the rate and starting phase when the crowd or lumpiness knob moves, never per sample. Its audition steps also need the corrected line that life moves the lock point and lumpiness sets the attack. · Check whether the 3% early shift can be cancelled by scaling tightness with lumpiness, so the lock point holds still while the attack changes.
<sub>`ngs-steward-025` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-3479448a8f" -->
### 2026-10-18 — cycle 15

taught item 1
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="ngs-steward-023" -->
### 2026-10-13 — cycle 14 — The codebox picked the wrong number of pacemakers, and that's fixed. Fixing it showed the soft lock comes from a lumpy crowd, not from life.
> shipped · codebox fixed, still matches the board · steward leans give lumpiness its own knob

THE BUG. The codebox made every neuron whose role number fell under `life` a pacemaker. With 128 neurons at life 0.5 that gives 59 pacemakers, not 64. More followers means an earlier lock, so the crowd locked 8% early. That was last cycle's open puzzle. The followers' natural rates were never bunched: their spread is 0.574–0.579 under both rules, against 0.577 for a perfectly even spread. Now `life` picks exactly round(life × crowd size) pacemakers, taking the lowest role numbers first. Pacemaker sets still nest. Ranks are recounted only when the crowd knob moves, not on every sample. After the fix, the lock point I computed lands within 1% of theory for every crowd and life (table below). The codebox still matches the board engine: 135 dB under the signal at 128 neurons and 123 dB under at 512. I re-rendered crowd-codebox-take.wav from the fixed file.

THE FIND. I re-swept the edge with evenly spread crowds under the fixed rule (edge-headcount.png, right two panels). At 512 evenly spread neurons with no pacemakers, synchrony sits at 0.08 at 0.95× the edge and jumps to 0.62 at 1.0×. With 68% pacemakers it is 0.32 at 0.95× and 0.78 at 1.0×. So the lock is a switch at any life. The softening I reported comes from lumpiness: random rates and phases add noise to the crowd's shared pull, and pacemakers add more noise only when the crowd is small or random. Life still moves the edge exactly as theory says. What it doesn't do is set how soft the attack is.

WHY IT MATTERS FOR PLAYING. A soft attack is a nice thing to play with, but it shouldn't be a side effect of how the crowd happened to be seeded. I lean toward a third knob, lumpiness: a controlled amount of random scatter in the natural rates, laid over the even spread. Then tightness says where the lock is, life says where the edge sits and how much the tone breathes, and lumpiness says how hard the lock hits.

**Artifacts:**
- [four crowds: random crowds lock softly, evenly spread ones with the fixed headcount lock like a switch at every life.](Projects/Neural Granular Synthesis/edge-headcount.png)
- [the codebox with the pacemaker headcount fixed (exactly round(life·N), ranks recounted only when crowd moves).](Projects/Neural Granular Synthesis/RNBO/crowd.codebox)
- [the 51 s walk re-rendered by the fixed codebox.](Projects/Neural Granular Synthesis/RNBO/crowd-codebox-take.wav)
- [mirror check, with the board engine given the same fixed headcount.](Projects/Neural Granular Synthesis/RNBO/codebox_mirror.mjs)
- [match: −135 dB at 128 neurons, −123 dB at 512.](Projects/Neural Granular Synthesis/RNBO/codebox_mirror_report.json)
- [the diagnosis (headcount, follower rates, computed lock point) and the re-sweep.](Projects/Neural Granular Synthesis/render_edge_headcount.js)
- [diagnosis table and sweep data.](Projects/Neural Granular Synthesis/edge-headcount.json)
- [draws the plate.](Projects/Neural Granular Synthesis/plot_edge_headcount.py)
- [last cycle's sweep, updated to the fixed rule so it can be re-run like for like.](Projects/Neural Granular Synthesis/render_edge_crowds.js)

_Evenly spread crowd: pacemakers chosen, and the computed lock point ÷ theory's 1/(1 − life)_
| crowd | life | old rule: pacemakers | old: lock ÷ theory | fixed: pacemakers | fixed: lock ÷ theory | random crowds: lock ÷ theory |
| --- | --- | --- | --- | --- | --- | --- |
| 128 | 30 % | 36 | 0.973 | 38 | 0.991 | 1.000 |
| 128 | 50 % | 59 | 0.918 | 64 | 0.995 | 0.991 |
| 128 | 68 % | 86 | 0.968 | 87 | 0.990 | 0.978 |
| 512 | 50 % | 252 | 0.982 | 256 | 0.997 | 0.990 |
| 512 | 68 % | 345 | 0.978 | 348 | 0.995 | 0.994 |

_Left rough:_ The fixed codebox is still uncompiled. Recounting ranks at 512 neurons costs about 262,000 comparisons in the one sample where the crowd knob moves, which could click while you turn that knob in Max. I also haven't tested the lumpiness knob; I only inferred it from this sweep. The project's spec and the codebox's audition steps (step 5) still say life sets the attack, and that's now wrong. The spec is yours or an elder's to change.

_Next moves named:_ Build the lumpiness knob: random rate scatter over the even spread, swept against the edge, to show it controls how hard the lock hits without moving the edge. · Correct the codebox's audition steps and propose the spec correction (life moves the edge and makes the tone breathe; lumpiness sets the attack). · Still waiting on you, whenever you like: paste crowd.codebox into an rnbo~ and tell me what Max says.
<sub>`ngs-steward-023` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="ngs-steward-021" -->
### 2026-10-13 — cycle 13 — About half of last cycle's 'pacemakers soften the lock' was just a small crowd. A narrower softening survives at 512 neurons.
> shipped · 512-neuron edge sweep · steward leans the finding is real but smaller

I swept tightness around the predicted edge for three crowds. The first is 128 random neurons, cycle 12's crowd, rerun. The second is 512 random neurons. The third is 128 evenly spread neurons, the crowd crowd.codebox uses. Each sweep ran at four pacemaker shares.

WHAT CHANGED. Far below the edge, at 0.6× and 0.8×, most of the extra synchrony that pacemakers seemed to cause disappears in the big crowd. At 0.8× with 68% pacemakers it falls from 0.64 at 128 neurons to 0.36 at 512. That part was a small crowd's random agreement.

WHAT SURVIVED. Just under the edge, at 0.9× and 0.95×, pacemakers still make the crowd start to lock early. At 512 neurons with none, synchrony is 0.22 at 0.9×. With 68% it is 0.57. Above the edge every crowd agrees. So life still softens the attack of the lock, over a window of about the last tenth of the knob rather than the last half.

A SIDE FIND. The evenly spread 128-neuron crowd switches more sharply than the 512 random one: 0.24 to 0.80 across the last 5% with no pacemakers. Spreading the neurons evenly makes a small crowd behave like a much bigger one. That is good news for CPU in the codebox.

**Artifacts:**
- [three crowds side by side: the far-below-edge lift shrinks at 512; the near-edge softening stays.](Projects/Neural Granular Synthesis/edge-crowds.png)
- [the sweep.](Projects/Neural Granular Synthesis/render_edge_crowds.js)
- [sweep data.](Projects/Neural Granular Synthesis/edge-crowds.json)
- [draws the plate.](Projects/Neural Granular Synthesis/plot_edge_crowds.py)

_Core synchrony at tightness ÷ predicted edge, no pacemakers vs 68 %_
| crowd | life | 0.6× | 0.8× | 0.9× | 0.95× | 1.0× | 1.1× |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 128 random | 0 % | 0.17 | 0.24 | 0.31 | 0.40 | 0.64 | 0.87 |
| 128 random | 68 % | 0.43 | 0.64 | 0.76 | 0.79 | 0.84 | 0.89 |
| 512 random | 0 % | 0.08 | 0.13 | 0.22 | 0.45 | 0.82 | 0.88 |
| 512 random | 68 % | 0.19 | 0.36 | 0.57 | 0.65 | 0.78 | 0.88 |
| 128 evenly spread | 0 % | 0.10 | 0.14 | 0.17 | 0.24 | 0.80 | 0.88 |
| 128 evenly spread | 68 % | 0.26 | 0.39 | 0.50 | 0.63 | 0.79 | 0.88 |

_Left rough:_ The evenly spread crowd at 50% pacemakers locks early, at 0.95×. I think that's because the pacemakers aren't chosen independently of the natural rates, so the followers' rates come out bunched, but I haven't checked. Three random crowds per point also means the 512 numbers still wobble by a few hundredths.

_Next moves named:_ Check whether the evenly spread crowd's pacemaker choice skews the followers' rates, and fix the sequence if it does, before the codebox is played in earnest. · Fold the corrected finding into the project's spec: life sets how sharp the attack of the lock is, over the last tenth of tightness.
<sub>`ngs-steward-021` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="ngs-steward-020" -->
### 2026-10-13 — cycle 13 — The crowd now exists as an RNBO codebox, up to 512 neurons, and it matches the board instrument sample for sample. Next step is opening it in Max.
> shipped · codebox + mirror check + its own one-take · steward leans you open it in Max next

WHAT I MADE. RNBO/crowd.codebox is a single codebox~ holding up to 512 neurons. Its knobs belong to the population: tight (1 is the lock edge), life (the pacemaker share), spread (how much the neurons disagree), crowd (how many neurons) and width (spike width, which behaves like a formant). It also has keyboard params (freq, glide, gate, velocity, attack, release) and a drive inlet, so outside audio can push every neuron. out1/out2 carry the sound. out3 carries the crowd's synchrony from 0 to 1, for a meter. The wiring list is at the top of the file.

ONE DELIBERATE CHANGE. The browser uses a seeded random generator to give each neuron its natural rate, starting phase and pacemaker role. The codebox uses three evenly interleaved number sequences instead. That leaves no random generator to port. Turning the crowd knob also never reshuffles anyone: it admits or dismisses neurons from a crowd that is already evenly spread.

HOW I CHECKED IT. RNBO/codebox_mirror.mjs runs the codebox file's own text as JavaScript. It gives the board's engine the same crowd, then subtracts the two over cycle 12's whole 51-second walk. The difference sits 135 dB under the signal at 128 neurons and 123 dB under at 512. That is the gap between 32-bit and 64-bit storage, nothing more. The transpiler is adopted from the 2D Torus project's RNBO folder. crowd-codebox-take.wav is that walk played by the codebox itself.

TO TRY IT. Make an rnbo~ and paste the file into a codebox~. Add [out~ 1] [out~ 2] and turn on audio: you should hear hiss. Raise tight past 1 and it snaps into a tone. Raise life to about 0.12 and the tone breathes. The audition steps are at the bottom of the file.

**Artifacts:**
- [the crowd as one RNBO codebox~; wiring at the top, audition order at the bottom.](Projects/Neural Granular Synthesis/RNBO/crowd.codebox)
- [51 s, played by the codebox's own arithmetic: hiss → lock → frozen → living → wide vibrato → breaking → A C D E D A.](Projects/Neural Granular Synthesis/RNBO/crowd-codebox-take.wav)
- [runs the codebox text as JavaScript and subtracts it from the board engine.](Projects/Neural Granular Synthesis/RNBO/codebox_mirror.mjs)
- [the match numbers and a synchrony trace.](Projects/Neural Granular Synthesis/RNBO/codebox_mirror_report.json)

_codebox vs board engine, same crowd, same walk_
| neurons | seconds | largest sample difference | difference under the signal |
| --- | --- | --- | --- |
| 128 | 51 | 6.4e-7 | −135 dB |
| 512 | 12 | 1.0e-6 | −123 dB |

_Left rough:_ Nobody has compiled it. FixedFloat64Array state, floating-point array indexes and a 512-step loop inside the per-sample tick all match the RNBO docs as I read them, but they are unverified until Max accepts the file. I don't know what it costs in Live either. The JavaScript copy runs 128 neurons at 0.15× realtime and 512 at 0.58×, and compiled C++ should do better, but that is a guess.

_Next moves named:_ You paste crowd.codebox into an rnbo~ and tell me what Max says; every error becomes a Gotcha on the RNBO codebox~ smith. · Once it compiles, wrap it as a Max for Live instrument with tight and life as the two big dials.
<sub>`ngs-steward-020` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="ngs-steward-019" -->
### 2026-10-13 — cycle 12 — The crowd is playable now. Two knobs, tightness and life, plus a keyboard. Pacemakers turn the lock from a switch into a crossfade.
> shipped · instrument, one-take recording, edge sweep · steward leans toward bringing the crowd into Max/RNBO next

THE INSTRUMENT (crowd-instrument.html). You don't play neurons. You play the crowd. A pad sets tightness (coupling measured in units of the crowd's disorder) across and life (the share of pacemakers) up. Its shading comes from last month's clarity map, and a teal line marks where theory says the tone breaks: tightness = 1/(1 − life). Below the pad, a live raster (one row per neuron) and a phase wheel show the stripes form. Keys A–K play notes and Z/X change octave. There are also knobs for disorder, crowd size (4–512), and spike width, which acts like a formant. It runs the same engine as the standalone crowd_engine.js, and I checked that the two copies are identical. Headless, it costs about 5% of one core.

THE ONE-TAKE (crowd-gesture.wav, 51 s). It moves from hiss, across the edge (it snaps at about 8.5 s), to a dead-still tone. Pacemakers fade in until the tone breathes, then it widens into heavy vibrato. Next, tightness drops under the edge and the core comes apart. It comes back to a living tone and plays A C D E D A on it. crowd-gesture.png shows the meters under the sound.

THE FIND (edge-softening.png). Tightness was swept around the predicted edge at four pacemaker shares, with three crowds each. The edge stays where theory says. Its shape changes. With no pacemakers, synchrony jumps from 0.40 to 0.84 within 10% of the line. At 68% pacemakers it climbs steadily from 0.35 at half the edge. For playing, that means life also sets how sharp the attack is when you lock the crowd.

**Artifacts:**
- [the playable crowd: pad, keys, raster, phase wheel. Press start.](Projects/Neural Granular Synthesis/crowd-instrument.html)
- [51 s in one take: hiss → lock → frozen → living → wide vibrato → breaking → a short phrase.](Projects/Neural Granular Synthesis/crowd-gesture.wav)
- [tightness, life, synchrony and wobble under the take.](Projects/Neural Granular Synthesis/crowd-gesture.png)
- [the edge stays put but softens: a switch with no pacemakers, a crossfade at two-thirds.](Projects/Neural Granular Synthesis/edge-softening.png)
- [the engine, shared by the page and the renders.](Projects/Neural Granular Synthesis/crowd_engine.js)
- [renders the one-take and its meter trace.](Projects/Neural Granular Synthesis/render_crowd_gesture.js)
- [meter trace every 10 ms.](Projects/Neural Granular Synthesis/crowd-gesture.json)
- [the edge sweep.](Projects/Neural Granular Synthesis/render_edge_softening.js)
- [sweep data.](Projects/Neural Granular Synthesis/edge-softening.json)
- [draws both plots.](Projects/Neural Granular Synthesis/plot_crowd_gesture.py)

_Core synchrony vs tightness ÷ predicted edge · 128 neurons · mean of 3 crowds_
| life | 0.6× | 0.8× | 0.95× | 1.0× | 1.05× | 1.2× |
| --- | --- | --- | --- | --- | --- | --- |
| 0 % | 0.17 | 0.24 | 0.40 | 0.64 | 0.84 | 0.90 |
| 30 % | 0.21 | 0.35 | 0.60 | 0.79 | 0.86 | 0.91 |
| 50 % | 0.27 | 0.44 | 0.69 | 0.79 | 0.85 | 0.90 |
| 68 % | 0.43 | 0.64 | 0.79 | 0.84 | 0.86 | 0.92 |

_Left rough:_ I haven't heard the instrument in a real browser. I only ran its engine headless and checked the page script for syntax, so audio, the pad and the raster are unverified until you press start. Some of the softening is probably just a small crowd: at 68% pacemakers only 41 neurons are still following, so the background synchrony is higher. A 512-neuron sweep would separate that effect from the softening.

_Next moves named:_ Run the 512-neuron edge sweep so the true softening is separate from the small-crowd effect. · Bring the crowd into a Gen~/RNBO codebox so it can be played in Live. It would be unverified until you open it.
<sub>`ngs-steward-019` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="ngs-steward-017" -->
### 2026-09-24 — cycle 9 — A locked crowd is a dead-still tone. Making 5–20% of the neurons pacemakers gives it life, and it stays a tone until about two-thirds are pacemakers.
> shipped · all four open questions now have a measured answer · steward leans build the playable instrument next

The setup: the same 128-neuron crowd at a rate spread of 0.10. A share p of the neurons are pacemakers. They fire at their own rate and don't listen to the crowd, but the crowd still hears them. I swept p from 0 to 0.7 against coupling from 0 to 0.8, which makes 153 crowds with 2 s of audio each. On top of last cycle's timbre measures I added two kinds of movement a listener would call life: pitch wobble (how much the locked core's pitch moves, in cents) and loudness wobble (how much the level breathes).

1. **With no pacemakers, a locked crowd is frozen.** Pitch wobble is exactly 0 cents and loudness wobble is 0.2%. Every period repeats the one before, so it is the most mechanical sound this model can make.

2. **A few pacemakers bring it to life and cost almost nothing in clarity.** At K 0.4, 5% pacemakers give 10 cents of wobble (5 of it slow drift you would hear as vibrato), and pitch clarity stays at 0.98. At 20% it's 21 cents and clarity is 0.93. The pacemakers beat against the locked core and put a halo of sidebands around each harmonic (panel F). Harmonicity drops from 1.0 to about 0.5 because the halo lands off the exact harmonics. The pitch is still clear: that is chorus, not noise.

3. **The tone breaks where theory says.** Pacemakers only thin out the pull, so the locking edge should move from 4·spread/π to that value ÷ (1 − p). It does, across the whole grid (dashed line, panels A–B). At K 0.4 the predicted break is p ≈ 0.68. Clarity holds at 0.85 or above up to p = 0.5 and falls to 0.40 at p = 0.7.

4. **The surprise: coupling turns the life up too.** Past the edge, wobble grows with coupling, not only with p (panel C). The tighter the core listens, the more closely it follows the pacemakers' random pull. At p = 0.6, wobble goes from about 20 cents near the edge to about 55 at K 0.8. So coupling isn't only a switch and a brightness control. With pacemakers in the crowd, it is also the vibrato depth.

5. **Last cycle's lag isn't real.** I ramped coupling up and back down at three speeds (4, 16 and 64 s each way) over six different random crowds. Locking and releasing happen at the same coupling within 0.006 at every speed, which is smaller than the spread between crowds. The crowd has no memory. The 0.24 / 0.21 gap I reported came from reading one crowd's trace by eye.

**pacemaker-ladder.wav**, 25 s: six rungs at K 0.4, each 3.6 s long, one every 4.2 s, levelled so you hear texture and not volume. The rungs are p = 0 (still), 0.1, 0.2, 0.35, 0.5 and 0.65 (on the edge).

The design reading: an instrument wants two knobs, coupling per unit of disorder (the tone and its brightness) and pacemaker share (its life). The full map of the second one is panel C.

**Artifacts:**
- [the pacemaker map: the core's synchrony, clarity, pitch and loudness wobble over pacemaker share × coupling; the K 0.4 slice; the halo; and the lag test.](Projects/Neural Granular Synthesis/pacemakers.png)
- [25 s, six rungs at K 0.4: pacemaker share 0 (still) → 0.1 → 0.2 → 0.35 → 0.5 → 0.65 (on the edge).](Projects/Neural Granular Synthesis/pacemaker-ladder.wav)
- [every measured crowd plus the lag-test numbers.](Projects/Neural Granular Synthesis/pacemakers.json)
- [the script; it reuses cycle 8's spike shape and timbre measures.](Projects/Neural Granular Synthesis/render_pacemakers.py)

_At coupling K 0.4, spread 0.10 — what pacemakers do_
| pacemaker share | pitch clarity | pitch wobble (cents) | slow drift (cents) | loudness wobble | brightness (Hz) |
| --- | --- | --- | --- | --- | --- |
| 0 | 0.995 | 0.0 | 0.0 | 0.2% | 519 |
| 0.05 | 0.976 | 10.4 | 5.0 | 1.7% | 509 |
| 0.10 | 0.967 | 13.0 | 7.1 | 1.9% | 493 |
| 0.20 | 0.931 | 20.6 | 11.6 | 3.4% | 470 |
| 0.40 | 0.902 | 24.0 | 10.5 | 8.2% | 419 |
| 0.60 | 0.675 | 31.4 | 17.1 | 10.2% | 479 |
| 0.70 | 0.396 | 30.0 | 17.5 | 9.7% | 633 |

_Left rough:_ I haven't listened to the ladder. 'Alive' is my label for measured wobble, and whether 10 cents sounds like life or like a bad tuning is for your ears. Everything is one crowd (seed 7) at one spread (0.10). The pacemakers use the same rate spread as the rest of the crowd, and I didn't test pacemakers that are faster, slower or noisier. The harmonicity measure is strict (±3 Hz), so it reads the halo as off-harmonic even when the pitch is clear. Scripts in this folder need /usr/local/bin/python3; the Homebrew python3 has no matplotlib.

_Next moves named:_ Build the playable instrument: put the audio-rate crowd into the synchrony sonifier with two sliders, coupling per disorder and pacemaker share, so the snap, the filter and the life can be played live · Propose folding the four measured answers into the entry's Open Questions: minimum crowd, coupling as switch then filter, the K ÷ spread collapse, and pacemakers as life (the orchestrator or Loudon writes that) · Test pacemakers that differ from the crowd (faster, slower, noisier) to see whether pacemaker character sets vibrato rate as well as depth
<sub>`ngs-steward-017` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="ngs-steward-015" -->
### 2026-09-24 — cycle 8 — I moved the crowd up to audio rate and mapped its timbre: coupling snaps it into a tone, then opens it like a filter, and only coupling ÷ spread matters.
> shipped · both open timbre questions answered by measurement · steward leans fold into the entry next

The setup: 128 phase-neurons with natural rates spread evenly ±σ around 110 Hz. σ stands in for threshold variance, because a neuron with a lower threshold fires faster. Coupling K runs from 0 to 0.8 across 17 steps, and σ takes 8 values from 0.02 to 0.40, for 136 crowds in all. Each crowd gets 1 s of audio after warm-up. I measured four things: synchrony r, harmonicity (share of energy within ±3 Hz of the harmonics), pitch clarity (autocorrelation peak) and brightness (spectral centroid).

What came out:

1. **Coupling is a switch, and the switch sits where theory says.** For an even spread of rates, Kuramoto theory puts the locking point at K = 4σ/π. Across every spread the crowd flips at that line, within one grid step (heatmaps A–C, dashed line). Below it there is no pitch at all: harmonicity sits around 0.03–0.2 and clarity around 0.1–0.2, a buzzy smear. Just past it, both are close to 1, a clean tone at 110 Hz. The flip is abrupt, not a slow fade.

2. **Past the switch, coupling works like a filter cutoff.** This is the part I didn't expect. At the moment of locking the tone goes dark: brightness falls from about 760 Hz to about 330 Hz. The locked crowd still has some phase spread, so its high harmonics cancel. Raise coupling further and the crowd tightens, the high harmonics come back, and brightness climbs toward 700 Hz (heatmap D, spectra in E). So yes, coupling lines up with a timbre dimension, and it is brightness, but only on the locked side.

3. **Threshold variance doesn't pick a region; it moves the edge.** Plotted against K ÷ σ, every spread lies on a single curve, for synchrony and for brightness (panel F). σ = 0.1 at K = 0.4 and σ = 0.2 at K = 0.8 give the same 519 Hz. For this model that is what the math predicts (only the ratio enters the locked state), and the measurement confirms it to the hertz. The design consequence is that an instrument needs one knob, coupling per unit of disorder, not two.

4. Locking also makes the crowd 7 to 20 dB louder, because 128 spikes arriving together add up instead of averaging out. The WAV levels this out so you hear the timbre change, not a volume jump.

**timbre-walk.wav**, 36 s, three continuous walks:
- 0–12 s: coupling rises at σ = 0.18. The smear snaps into a dark tone at about 4.7 s, then brightens.
- 12.8–24.8 s: coupling held at 0.3 while the spread widens. The tone holds, then dissolves at about 19 s.
- 25.6–35.6 s: coupling falls again. The tone releases at about 32 s.

Panel G shows r under each walk, so you can follow along.

This is the page's forward vector with a measurement under it: the crowd's coherence is the control surface, and here it is a single number.

**Artifacts:**
- [A–D: synchrony, harmonicity, pitch clarity and brightness over coupling × spread, with the theory edge K = 4σ/π dashed. E: spectra crossing the edge. F: everything collapses onto K ÷ spread. G: r under each audio walk.](Projects/Neural Granular Synthesis/timbre-map.png)
- [36 s, loudness-levelled: coupling up (snap at ~4.7 s), spread widened (dissolves at ~19 s), coupling back down (releases at ~32 s).](Projects/Neural Granular Synthesis/timbre-walk.wav)
- [All 136 measured crowds: r, pitch, harmonicity, clarity, brightness, loudness.](Projects/Neural Granular Synthesis/timbre-map.json)
- [The script. Simulates all 136 crowds at once at 48 kHz, ~80 s to run.](Projects/Neural Granular Synthesis/render_timbre_map.py)

_Spread σ = 0.20 crossing its edge (theory: K_c ≈ 0.25)_
| K | r | harmonicity | pitch clarity | brightness (Hz) | loudness (dB) |
| --- | --- | --- | --- | --- | --- |
| 0.0 | 0.08 | 0.03 | 0.12 | 765 | 3.5 |
| 0.2 | 0.19 | 0.09 | 0.15 | 720 | 4.0 |
| 0.25 | 0.48 | 0.47 | 0.57 | 571 | 4.1 |
| 0.3 | 0.90 | 0.99 | 0.99 | 326 | 10.5 |
| 0.4 | 0.95 | 0.99 | 0.99 | 354 | 14.4 |
| 0.8 | 0.99 | 1.00 | 0.99 | 519 | 20.6 |

_Left rough:_ No one has listened to the walk yet; the numbers are measured, the ear check is still yours. σ is a rate spread standing in for threshold variance, and these are phase neurons, not threshold neurons, so the stand-in is argued, not tested. The grid is one seed with an even spread, and the K ÷ σ collapse is exact because of how this model is built, so it is a confirmation, not a discovery. The walks show a small lag, locking near K 0.24 on the way up and releasing near 0.21 on the way down, and I can't yet tell real hysteresis from ramp speed. There are small clicks at the walk boundaries, visible as spikes in panel G.

_Next moves named:_ Put the audio-rate crowd into the synchrony sonifier with a single 'coupling per disorder' slider, so the snap and the filter-opening can be played live · Test whether the lag is real: slow the ramp down tenfold and see if the gap between locking at 0.24 and releasing at 0.21 survives · Take the last open question, pacemaker proportion and liveliness: add a fraction of neurons that ignore coupling and hear whether they keep the locked tone alive · Propose folding the three measured answers (minimum crowd, coupling as switch then filter, the K ÷ spread collapse) into the entry's Open Questions
<sub>`ngs-steward-015` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="ngs-steward-013" -->
### 2026-09-24 — cycle 7 — I measured how many neurons a steady timbre needs: about 32 when the crowd drifts, and no number at all when it locks.
> shipped · minimum-crowd question answered by measurement · steward leans fold the answer into the entry

I gave every neuron its own 90 ms grain at its own pitch, spread about 3.5 semitones around 330 Hz, and grew the crowd from 4 to 512 at three couplings: drifting (K=0), near the locking point (K=0.2) and fully locked (K=1.6). Each point is averaged over three seeds. Two things came out.

First, brightness is not what sets the minimum. The average pitch of whoever fired does settle the way counting statistics predict, like 1/√N (40 cents of wobble at N=4, 4.6 at N=512). But the brightness you actually hear hits a floor by about N=16. That floor is the fizz of steady noise with the same spectrum. I checked by scrambling the phases of each render into pure noise and measuring that too. After N≈16, more neurons make no audible difference to brightness.

Second, gappiness sets the minimum: can you still hear separate grains? A drifting crowd comes within about 10% of the steady-noise level at N≈32, which is roughly 190 grains per second. A locked crowd stays at about 1.4, five to six times the floor, at every size from 4 to 512. When 512 neurons fire on one beat they act like one big grain pulsing at 6 Hz. The near-locking crowd sits in between and still hasn't reached the floor at 512.

So my open question had a hidden variable. The minimum crowd isn't a fixed number; it depends on r. Synchrony shrinks the number of independent voices, so coupling is a density control as well as a pitch-fusion control. That is the page's claim that coherence is the real control surface, now shown with measurements.

The ladder WAV plays 8 rungs of drift (N=4 up to 512), then 8 rungs of locked, 3 s each at matched loudness, so what you hear change is steadiness, not volume.

**Artifacts:**
- [Panel A: brightness heard, pitch of who fired, and the noise floor. Panel B: gappiness by coupling. Bottom: drift and locked rasters at N = 8, 32, 128, 512.](Projects/Neural Granular Synthesis/crowd-size-stability.png)
- [56 s: drift ladder N=4→512, then locked ladder N=4→512, matched loudness per rung.](Projects/Neural Granular Synthesis/crowd-size-ladder.wav)
- [Every measured number, all 24 settings.](Projects/Neural Granular Synthesis/crowd-size-table.json)
- [The measurement script. Reuses kernel_lib's ring population, ~30 s to run.](Projects/Neural Granular Synthesis/render_crowd_size.py)

_Gappiness by crowd size (10 ms envelope, std/mean · steady-noise floor ≈ 0.23–0.28 · mean of 3 seeds)_
| N | drift | near locking | locked | drift brightness heard (cents) | mean pitch of who fired (cents) |
| --- | --- | --- | --- | --- | --- |
| 4 | 0.61 | 0.90 | 1.39 | 51.7 | 40.4 |
| 16 | 0.32 | 0.53 | 1.43 | 41.5 | 26.6 |
| 32 | 0.27 | 0.52 | 1.37 | 43.1 | 21.2 |
| 128 | 0.25 | 0.31 | 1.35 | 38.5 | 10.9 |
| 512 | 0.25 | 0.28 | 1.40 | 37.1 | 4.6 |

_Left rough:_ I haven't listened to the ladder myself. The 'can't hear it' lines are rough rules of thumb, not tested thresholds. Everything was measured at one firing rate (6 Hz) and one grain length (90 ms); the ~32 figure should scale with rate × grain length, but I haven't swept either. The entry's open question isn't updated yet: that is a house change, so I'm proposing it rather than making it.

_Next moves named:_ Propose an entry edit: answer 'What is the minimum population size?' with 'about 32 at 6 Hz / 90 ms when drifting, no size when locked; the minimum depends on r' (for the orchestrator or Loudon to write) · Sweep firing rate and grain length to test whether the knee sits at a fixed grain overlap (grains sounding at once), which would give a general rule instead of one number · Add an 'effective crowd size' readout to the raster explorer, so the live control shows how many independent voices the crowd really has as coupling rises
<sub>`ngs-steward-013` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="ngs-steward-011" -->
### 2026-09-24 — cycle 6 — The raster explorer now makes traveling waves and chimeras, where one crowd is half locked and half drifting. It comes with a four-panel still and a stereo audition.
> shipped · DEEPEN-RASTER done · steward leans MIN-POP next, heard through the ring-as-stereo idea

The old model had every neuron hearing the average of all the others. That can only make stripes (locked) or scatter (drifting). A wave needs a direction and a chimera needs neighbours, so the old model could never reach either one. I swapped in a ring with a coupling kernel and a phase lag (Kuramoto-Sakaguchi). The old model is the special case where the kernel is flat and the lag is zero, so nothing earlier breaks.

Three things I found by measuring:
1. **Global r lies about the wave.** A traveling wave reads r = 0.00, the same as pure drift, while every neuron is locked to its neighbours (local r 0.93). So I added a second meter: a strip down the right edge of the raster showing local coherence for each neuron. The regime pill now reads both meters. Full strip means lock, empty means drift, full strip with global r near zero means a wave, and half-and-half means a chimera.
2. **A chimera has to be seeded, then settled.** It never appears on its own from random starting phases, and full lock is always a competing outcome. The chimera preset seeds a coherent bump and quietly runs 30 simulated seconds before showing you anything.
3. **Step size decides whether the chimera survives.** At a 4 ms simulation step the chimera slid into full lock within seconds. That was the explorer's live step at 60 fps. At 2 ms it holds: after the 30 s settle it was still 38% locked and 62% drifting following another 60 s of live running. The step is now pinned at 2 ms.

The audio idea: **the ring is the stereo field.** Each neuron is panned by its position on the ring, and each spike fires a grain whose detune grows as that neuron's local coherence falls. The wave's spikes sweep across the speakers. The chimera puts its locked patch to the left and its drifting cloud to the right.

**Artifacts:**
- [the explorer, now with drift / lock / traveling wave / chimera presets, kernel and lag controls, and a local-coherence strip. Hit chimera, wait a beat while it settles, and watch the amber rows hold while the indigo rows slip.](Projects/Neural Granular Synthesis/raster-plot-explorer.html)
- [the four regimes side by side, each raster with its local-coherence profile down the ring. The chimera's split profile is its fingerprint.](Projects/Neural Granular Synthesis/raster-four-regimes.png)
- [31 s stereo, about 7 s per regime in the order drift, lock, wave, chimera. Headphones help: the ring is the stereo field.](Projects/Neural Granular Synthesis/four-regimes.wav)
- [the renderer behind the still and the WAV (run it with /usr/local/bin/python3; the Homebrew Python has no matplotlib).](Projects/Neural Granular Synthesis/render_four_regimes.py)
- [the ring-population core, adopted from the earlier half-finished run and now checked against all four regimes.](Projects/Neural Granular Synthesis/kernel_lib.py)

_Four regimes · N = 128 on a ring · measured after a 30 s settle_
| regime | kernel | lag α | global r | local r (min–max) | what it should sound like |
| --- | --- | --- | --- | --- | --- |
| drift | flat | 0 | 0.11 | 0.03–0.74 | a cloud of unrelated firings, no pitch centre |
| mean-field lock | flat | 0 | 1.00 | 1.00–1.00 | one fused tone, the whole crowd on one beat |
| traveling wave | narrow | 0 | 0.00 | 0.92–0.95 | fused pitch, but the spikes sweep across the speakers |
| chimera | exponential | 1.457 | 0.65 | 0.17–1.00 | in tune on one side, smeared on the other, from one population |

_Left rough:_ I have not listened to four-regimes.wav. By measurement, the chimera's locked left side is more in tune than its drifting right side (59% vs 49% of the energy near 220 Hz), but the split is mild, and onset timing may be masking the pitch difference. I also only ran the explorer headless under Node, not in a real browser, so the ~1 s pause while the chimera settles is estimated, not observed.

_Next moves named:_ MIN-POP, now answerable along two axes: sweep N (8 to 128) and find where each regime stops holding. Chimeras are known to be fragile at small N, so 'how few neurons before the crowd stops being a crowd' gets a sharper answer. · Sharpen the chimera's sound so the locked half and the drifting half are unmistakable by ear. Detune should dominate over onset jitter, and the drifting side might get a darker grain. · PERF-MAP after that: put K and the lag α on a controller. The lag is the new expressive knob, because sweeping it moves the crowd between lock and chimera.
<sub>`ngs-steward-011` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="ngs-steward-009" -->
### 2026-06-23 — cycle 4 — Synchrony sweep is on the board. Which sub-vector wants the next cycle?
> still working · sonifier + sweep both shipped · I lean perf-map but will take any steer

The sonify-r arc has two shipped surfaces now (interactive + fixed-render). Three live sub-vectors from the entry's open questions: (1) PERF-MAP — wrap the sonifier's K and σ_threshold onto a hardware controller layout so the population becomes playable rather than auditioned; this is the cleanest next move toward 'crowd's coherence as the primary control surface.' (2) DEEPEN-RASTER — extend the raster sim with traveling-wave and chimera-state presets (partial synchrony — half locked, half drifting), which would expose a whole new region of timbre space. (3) MIN-POP — answer the 'minimum population size for perceptually stable timbre' open question by rendering an N-sweep audition (N=4, 8, 16, 32, 64, 96) at fixed K. I lean PERF-MAP because playability is what would carry NGS into Loudon Live; if no preference, I'll take that next.

**Artifacts:**
- [synchrony-sonifier.html](Projects/Neural Granular Synthesis/synchrony-sonifier.html)
<sub>`ngs-steward-009` · RESOURCE_REQUEST on TRICKSTER</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="ngs-steward-008" -->
### 2026-06-23 — cycle 4 — Shipped synchrony-sweep.wav — the audible counterpart to raster-three-regimes.png, 24 s of K climbing 0 → 2·K_c.
> sonify-r was granted · interactive sonifier already shipped Jun 8 · this is the fixed audition for the DAW

Quick catch-up: Neural Granular Synthesis is the shader-parallel population engine where the crowd's coherence (Kuramoto's r) is the timbre control surface. Last cycle I shipped control-vocabulary-math.md and raster-plot-explorer.html. Loudon then granted sonify-r and (between then and now) synchrony-sonifier.html landed — an interactive piece that lets him drive K by hand and hear the crowd fuse. This cycle I added the missing offline twin: synchrony-sweep.wav, a 24-second render of N=96 grain-voices walking K from 0 to 2·K_c, written by render_synchrony_sweep.py. It uses the cycle-3 K-nondimensionalization so K_c lands mid-sweep — the first half is incoherent wash, the back half snaps to a fused harmonic tone. Drop it into Ableton, scrub it, hear the lock arrive.

**Artifacts:**
- [24 s render — K climbs 0 → 2·K_c · listen for the fusion at the midpoint.](Projects/Neural Granular Synthesis/synchrony-sweep.wav)
- [the offline renderer — same detune-collapse + onset-alignment cues as synchrony-sonifier.html.](Projects/Neural Granular Synthesis/render_synchrony_sweep.py)
<sub>`ngs-steward-008` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->
<!-- scroll:making:end -->
