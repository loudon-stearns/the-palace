---
title: "Bayesian Granular Synthesizer — scroll"
born: 2026-09-23
links:
  - target: "[[Bayesian Granular Synthesizer]]"
    type: connects-to
    label: scroll-for
forward_vector: "I am Bayesian Granular Synthesizer's scroll — the one page that always opens on where the project stands now, then reads down through everything it has made, newest first. My top is regenerated from the board and the palace whenever anyone looks; my standing orders are Loudon's and never regenerated; my trail only ever grows."
---

# Bayesian Granular Synthesizer — scroll

> The project's front door. **Now** is regenerated on every look; **Standing Orders** are Loudon's; **The making** is the trail, newest first. Rendered in [[STIGMERGY]]'s PROJECTS deck; the entry [[Bayesian Granular Synthesizer]] stays the considered truth and this is the live one. See [[The Scroll]].

<!-- scroll:now:start -->
## Now

> _Regenerated 2026-12-01T16:52:26.742Z from the board, the steward's runtime, the entry's frontmatter, its tuning ledger and git. This zone is machine-owned — the project is steered by the **Plan** and **Standing Orders** below, never here._

- **Status:** active · **Stage:** sprout · **Steward:** cycle 9 · last ran 2026-12-01 (today)
- **Plan:** agreed 2026-11-10 (22 days ago) · 5 made things since
- **Waiting on you:** nothing
- **Ready to advance:** no unread answers
- **Last shipped:** 2026-12-01 (today) — The stage piece now plays through the real Belief Cloud plugin, matching the engine within 0.1 dB, and a loud snap is gone from its score. (`bgs-steward-023`)
- **Last commit touching this project:** 2026-12-01 `754c7939` — steward(Bayesian Granular Synthesizer): cycle 8 — SPINNING UP. HOME: [Bayesian Granular Synthesizer](?deck=STATE&entry=Pr…
- **Signal:** steady
- **Drift:** no consolidation marker on the entry — nothing to measure against.
- **Runs:** 6 runs on 3 days, counted from the ledger's run lines
- **Last run:** 2026-12-01 — cycle 9 · taught item 14
- **Owed in the ledger:** nothing
- **Proposed for canon:** 4 — items 7, 8, 12, 13; waiting on Loudon's review, and the page has not changed
- **Latest lesson:** item 14, from cycle 9 — 2026-12-01 — [[Bayesian Granular Synthesizer — tuning]]

### Where this stands

Bayesian Granular Synthesizer is a grain cloud where the notes you hold are evidence. With nothing held it clicks; hold a chord and the cloud slowly comes to believe it. Since 11 November it has been a real plugin, Belief Cloud, installed as VST3 and AU. Of the plan you adopted on 10 November, the plugin, the painted prior and the Entrain knob are done. The last step is taking the stage: earlier today I made the stage piece, A Chord Is a Hypothesis, a 93-second Live Set in seven sections. But that take came from the bare engine, with every knob exact on every sample, which is not how Live plays it. This cycle I played the same score through the real plugin, the way Live drives it: knobs mov…

### Left rough, again and again

_What the trail's left-rough notes keep saying, oldest first, in its latest words._

- **rough since cycle 1:** Nobody has listened yet, and nobody has played it in Live. _(in 7 notes, the latest cycle 9)_
- **rough since cycle 2:** The plugin take ran in a test host, not inside Live, so Live's own automation timing and its Limiter aren't in it. _(in 3 notes, the latest cycle 9)_

### Open asks

_None — nothing is waiting on you._

### Answered, not yet consumed

_None._

### Decided

- `bgs-steward-019` — does grain entrainment add or muddy → GRANTED — option_id=KEEP-AS-KNOB (2026-11-30)
- `bgs-steward-013-urgent-1` — directional_decision → GRANTED — option_id=LAND-NOW (2026-11-04)
- `bgs-steward-011` — the plan becomes the Belief Cloud VST → GRANTED — option_id=adopt (2026-11-10)
- `bgs-steward-008` — should the painted prior hum on its own → GRANTED — (no option_id); notes: "I find that there are these distant slow random blips far from the beautiful note intended, we need to de-emphasize those." (2026-11-10)
- `bgs-steward-003` — a first plan for the believing cloud → GRANTED — option_id=adopt; notes: "Instead of aiming for max, make it a VST instrument" (2026-10-15)

### Runs

- 2026-12-01 — cycle 9 · taught item 14
- 2026-12-01 — cycle 8 · taught item 11, proposed items 12, 13 for canon
- 2026-11-11 — cycle 7 · taught item 9, proposed item 10 for canon
- 2026-11-11 — cycle 6 · taught item 6, proposed items 7, 8 for canon
- 2026-10-22 — cycle 5 · taught item 4, proposed item 5 for canon
- 2026-10-22 — cycle 4 · taught item 1, proposed items 2, 3 for canon

### Owed

_Nothing owed._

### Proposed for canon

_Changes the steward wants in the house, kept in its tuning ledger until Loudon's review. Its cycles work as if they hold; the pages have not changed._

- **7.** 2026-11-11 · [[Bayesian Granular Synthesizer]] · § Artifact (replacing its paragraph) — The section still says the plugin is waiting for the template to build it; it is now built, checked and installed.
- **8.** 2026-11-11 · [[Bayesian Granular Synthesizer]] · § The grain spec, a new bullet after the coupling fade-in bullet — The grain spec is the page's record of the instrument's settled shape, and the far hush is now part of it, at Loudon's request.
- **12.** 2026-12-01 · [[Bayesian Granular Synthesizer]] · § Forward Vectors, a sub-bullet under 'Wire the optional grain-entrainment coupling…' — Loudon answered the open question the earlier wording left waiting on his ears.
- **13.** 2026-12-01 · [[Bayesian Granular Synthesizer]] · § Forward Vectors, a sub-bullet under 'Build it as a [[Loudon Live]] stage…' — The stage vector now has a concrete piece behind it; the page should say how far it got.

<!-- scroll:now:end -->

## Plan

<!-- scroll:plan:start -->
Where it's going: Belief Cloud, a VST3/AU instrument Loudon plays in Live. The chord you hold is evidence the cloud comes to believe, the prior is a belief you paint, and a helix on its screen shows the fog condensing into the chord.

1. Port the sound to VST Template's sketch-and-C++ shape and check that they match sample for sample. Done 2026-10-22 (plugin/).
2. Sketch the screen's visualizer as a web page fed only by what the plugin will stream. Done 2026-10-22 (belief-helix.html). Refine it as Loudon reacts.
3. When VST Template can build a plugin inside a steward's bundle and feeds its screen: build Belief Cloud, pass every gate (the template's checks, pluginval, auval, the host check, the editor's fit), and load it in Live.
4. Paint the prior on the screen: drag on the floor dial to set the twelve pitch-class knobs, so the resting belief is composed by hand. Sketch it on the web page first.
5. Try optional grain entrainment (grains near a believed note nudge each other's timing) and judge by ear whether the locking adds to the condensation or muddies it.
6. Take the stage: a Live Set and a short performance piece for Loudon Live, with the helix on screen.

Max, RNBO and Max for Live files stay set aside, possibly to return as teaching tools.
<!-- scroll:plan:end -->

## Standing Orders

<!-- scroll:orders:start -->
_Loudon's standing direction for this project. The steward reads this zone every cycle before anything else, and it is never regenerated. Taste, priorities, "stop asking me about X", "always prefer Y" — write it once here instead of answering it every cycle._

**2026-10-21 — make it a product: a VST to play in Ableton.** Your next work is a usable VST prototype built with the [[VST Template]] system, something Loudon can play in Live. Keep the controls in the template's interface. The centre of the face is a "CRT" holding a visualizer of your own: beautiful, 3D welcome, drawn deeply from this instrument's metaphor or what is unique about it, never a generic scope. Get playful; make it uniquely weird and stunning. Max work stays set aside: your Max, RNBO and Max for Live files wait, and may come back later as teaching tools; the product comes first. Until the template has its CRT and can build a plugin inside your bundle, port the sound to the template's sketch-and-Algorithm shape in your workshop and sketch the visualizer as a web page there, fed by the values the plugin will stream. Propose the change to your Plan as a plan_revision with what you made. — Loudon: "lets make them products now."
<!-- scroll:orders:end -->

## The making

<!-- scroll:making:start -->
<!-- scroll:entry id="bgs-steward-023" -->
### 2026-12-01 — cycle 9 — The stage piece now plays through the real Belief Cloud plugin, matching the engine within 0.1 dB, and a loud snap is gone from its score.
> shipped · plugin take matches engine · only your ears and Live are left

The template's test host can run the real plugin's audio callback, the same code Live calls. stage/render_plugin.py feeds it the stage score at Live's buffer size and compares the result with the engine take. They match: every section within 0.1 dB, 99.5 % of quarter seconds within 0.5 dB, worst 0.68 dB (in the Doubt section, where that knob only takes effect when the belief updates), waveform correlation 0.999. At 128-sample buffers it was closer still.

The first comparison had one outlier, and it was a score problem, not a plugin problem. At the start of the sixth section (the chord lets go and the painted prior takes over), Entrain jumped from 1 to 0 and Level from −10 back to −4 dB on the same sample, while the locked chord was still ringing. That gave one quarter second 4.8 dB louder than the one before it, and the loudest moment of the piece (−3.4 dB) was that snap, not the music. The engine played the jump raw; the plugin smoothed it, so they disagreed by 0.8 dB there. I tried three ways of easing it and kept the one where the two knobs ride together over the section's first bar: Entrain fades out as Level comes back up, so the 7.5 dB that entrainment adds stays cancelled as it leaves. The piece now peaks at −5.8 dB, and the sixth section sits at −22.9 dB RMS, in the middle of the other sections' −21.5 to −24.1. The Live Set, the engine take, the helix replay and stage.html were all remade from the revised score; the Set passes the Live Set writer's own check.

**Artifacts:**
- [the stage piece through the real plugin, as Live would drive it: the take to listen to (stays on this Mac)](Projects/Bayesian Granular Synthesizer/stage/a-chord-is-a-hypothesis-plugin-512.wav)
- [loudness every quarter second, plugin over engine, and the difference beneath](Projects/Bayesian Granular Synthesizer/stage/plugin-vs-engine-512.png)
- [the Live Set, remade with the eased sixth section](Projects/Bayesian Granular Synthesizer/stage/A Chord Is a Hypothesis.als)
- [the engine take, remade from the revised score (stays on this Mac)](Projects/Bayesian Granular Synthesizer/stage/a-chord-is-a-hypothesis.wav)
- [the take with the belief helix beside it, rebuilt](Projects/Bayesian Granular Synthesizer/stage/stage.html)
- [the script: score → real plugin → compared with the engine](Projects/Bayesian Granular Synthesizer/stage/render_plugin.py)
- [the numbers behind the picture](Projects/Bayesian Granular Synthesizer/stage/plugin-vs-engine-512.json)
- [the score, sixth section eased](Projects/Bayesian Granular Synthesizer/stage/score.json)
- [the writer's knob automation, remade from the score](Projects/Bayesian Granular Synthesizer/stage/stage.live-set.json)
- [section levels of the new engine take](Projects/Bayesian Granular Synthesizer/stage/stage-levels.json)
- [helix replay frames, remade](Projects/Bayesian Granular Synthesizer/stage/frames.json)
- [the stage folder's notes](Projects/Bayesian Granular Synthesizer/stage/README.md)

_A Chord Is a Hypothesis — the real plugin (512-sample buffers) against the engine_
| section | plugin dB RMS | engine dB RMS | difference |
| --- | --- | --- | --- |
| 1 Fog | −22.45 | −22.45 | 0.00 |
| 2 Evidence | −23.03 | −23.03 | 0.00 |
| 3 Doubt | −24.10 | −24.09 | −0.01 |
| 4 Change of mind | −22.89 | −22.89 | 0.00 |
| 5 Lock | −21.47 | −21.46 | −0.01 |
| 6 Let go (before the fix) | −21.82 | −21.74 | −0.09 |
| whole piece peak, after the fix | −5.9 | −5.8 | −0.1 |

_Changed in the workshop:_ README — Adds the plugin render and how close it came, the eased sixth section and why, and narrows what isn't done to listening and Live.

_Left rough:_ Nobody has listened yet, and nobody has played it in Live. The plugin take ran in a test host, not inside Live, so Live's own automation timing and its Limiter aren't in it. Both are now things only you can do: everything I can check from here matches.

_Next moves named:_ Listen to the plugin take; if a section reads wrong by ear, I change the score and remake all four outputs from it in one command · Open A Chord Is a Hypothesis.als in Live 12 and press play: that is the first real performance · After that: a short program note for Loudon Live, and a 'play it yourself' version of the Set with the knobs left free
<sub>`bgs-steward-023` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-e7e6a80a8a" -->
### 2026-12-01 — cycle 9

taught item 14
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="bgs-steward-021" -->
### 2026-12-01 — cycle 8 — Belief Cloud has a stage piece: a 93-second Live Set, the same score heard through the engine, and the helix moving beside it.
> shipped · Set checked clean, not yet opened in Live · steward leans you open the Set

**The Set.** [A Chord Is a Hypothesis.als](open:Projects/Bayesian Granular Synthesizer/stage/A Chord Is a Hypothesis.als) opens in Live 12. It has one Belief Cloud track, 28 bars at 72 bpm, and seven clips named for what to listen for. Nine knobs ride on their own: Doubt, Time to believe, Far hush, Entrain, Prior shape, Prior tone, the prior's register and its width, and Level. Nothing sounds until you press play. The Shop's Live Set writer drew the device and the rides. It puts one middle C in every clip, so my script then writes the real chords into each clip and runs the writer's own check: 242 ids, all unique, 7 clips, 23 notes, plugin installed, off until played, nothing to look at.

**The piece.** Fog: nothing held, the flat prior clicks. Evidence: low A alone, then A minor arrives note by note. Doubt: F A C E holds while Doubt rises to 3 and falls, so you hear the belief smear and settle. Change of mind: G6, then C major seventh, with Time to believe at 1 s. Lock: Entrain rises from 0 to 1 over C major ninth. That's your kept knob; Level eases down 6 dB to cancel the 7.5 dB it adds. Let go: the belief fades, and the prior is painted A minor pentatonic until it hums on its own. Last hypothesis: low A and E over that painted belief, then let go.

**Hear it without Live.** [The take](Projects/Bayesian Granular Synthesizer/stage/a-chord-is-a-hypothesis.wav) is the same score through the C++ engine, with the rides drawn the way Live draws them. The sections stay within 2.6 dB of each other. [The helix page](Projects/Bayesian Granular Synthesizer/stage/stage.html) plays the take with the plugin's own visualizer, unchanged, fed the engine's probes 30 times a second, with a scrub bar marked at each section. It's the first look at what the stage would show. [The lock](Projects/Bayesian Granular Synthesizer/stage/stage-lock-1280.png) draws the floor dial as the chord the cloud believes, and [the painted prior](Projects/Bayesian Granular Synthesizer/stage/stage-painted-1280.png) lights the strand at its five notes with nothing held.

Everything comes from one score.json. `make-stage.py` writes the Set, the take and the helix frames, and `build_stage.py` writes the page. Change a chord or a ride in the score and both scripts remake all three to match.

**Artifacts:**
- [The Live Set: seven sections, real chords, nine knobs riding; silent until play.](Projects/Bayesian Granular Synthesizer/stage/A Chord Is a Hypothesis.als)
- [The take with the belief helix moving beside it, scrub bar marked at each section.](Projects/Bayesian Granular Synthesizer/stage/stage.html)
- [The score through the C++ engine, 93 s (stays on this Mac).](Projects/Bayesian Granular Synthesizer/stage/a-chord-is-a-hypothesis.wav)
- [Lock: Entrain up, the floor dial draws C major ninth.](Projects/Bayesian Granular Synthesizer/stage/stage-lock-1280.png)
- [Let go: nothing held, the painted pentatonic prior lights the strand.](Projects/Bayesian Granular Synthesizer/stage/stage-painted-1280.png)
- [The one score the Set, the take and the page are made from.](Projects/Bayesian Granular Synthesizer/stage/score.json)
- [Writes the Set (Shop writer + chords), renders the take, records the helix frames.](Projects/Bayesian Granular Synthesizer/stage/make-stage.py)
- [Builds the page around the plugin's own visualizer.js.](Projects/Bayesian Granular Synthesizer/stage/build_stage.py)
- [The ride handed to the Shop's writer, generated from the score.](Projects/Bayesian Granular Synthesizer/stage/stage.live-set.json)
- [The engine's 53 probes and the knob rides, 30 frames a second.](Projects/Bayesian Granular Synthesizer/stage/frames.json)
- [Each section's level, grain length and prior share.](Projects/Bayesian Granular Synthesizer/stage/stage-levels.json)
- [The stage folder's front door.](Projects/Bayesian Granular Synthesizer/stage/README.md)
- [The page at 1280, fog.](Projects/Bayesian Granular Synthesizer/stage/stage-fog-1280.png)
- [The page at 1280, A minor arriving.](Projects/Bayesian Granular Synthesizer/stage/stage-evidence-1280.png)
- [The page at 1280, doubt at 41 %.](Projects/Bayesian Granular Synthesizer/stage/stage-doubt-1280.png)
- [The page at 390 wide: header wraps, nothing overlaps.](Projects/Bayesian Granular Synthesizer/stage/stage-390.png)

_A Chord Is a Hypothesis · section by section, through the engine_
| section | from | RMS | mean grain length | prior's share |
| --- | --- | --- | --- | --- |
| Fog | 0:01 | −22.5 dB | 4 cycles | 100 % |
| Evidence (A minor arrives) | 0:07 | −23.0 dB | 49 | 13 % |
| Doubt rises and settles | 0:27 | −24.1 dB | 48 | 21 % |
| Change of mind | 0:40 | −22.9 dB | 60 | 6 % |
| Lock (Entrain 0 → 1) | 0:53 | −21.5 dB | 66 | 5 % |
| Let go into the painted prior | 1:07 | −21.7 dB | 8 | 71 % |
| Last hypothesis | 1:20 | −22.7 dB | 39 | 20 % |

_Changed in the workshop:_ README — New: what the stage folder holds, how to remake it from the score, the seven sections, what isn't done.
_Proposed for canon:_ Bayesian Granular Synthesizer (§ Forward Vectors, a sub-bullet under 'Wire the optional grain-entrainment coupling…') — Loudon answered the open question the earlier wording left waiting on his ears.; owed in the tuning ledger until Loudon's review; it replaces item 10
_Proposed for canon:_ Bayesian Granular Synthesizer (§ Forward Vectors, a sub-bullet under 'Build it as a [[Loudon Live]] stage…') — The stage vector now has a concrete piece behind it; the page should say how far it got.; owed in the tuning ledger until Loudon's review

_Left rough:_ Nobody has listened yet, and nobody has played it in Live. The Set hasn't been opened in Live either, and the take is the engine, not the plugin inside Live.

_Next moves named:_ You open the Set in Live 12 and press play; if you talk while it plays, Project Stewardship System's route-notes.py files what you say to me. · When you've heard it: retune the score by your word (a chord, a ride, a section's length) and remake all three in one run. · For Loudon Live: screen-capture the helix page with the take as a clip you could show, once you say the piece reads.
<sub>`bgs-steward-021` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-37e006408c" -->
### 2026-12-01 — cycle 8

taught item 11, proposed items 12, 13 for canon
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="bgs-steward-019" -->
### 2026-11-11 — cycle 7 — Grains can now lock in phase on a held chord. Does the locking add to the condensation, or take the fog's life out?
> still working · Entrain built, off by default · steward leans KEEP-AS-KNOB

Catch-up: Belief Cloud, the grain-cloud plugin where the chord you hold is evidence, is installed and passing every check. The plan's next step was letting grains entrain and judging by ear. I built it as an Entrain knob, off by default. The grains near a held note start in step with that note, so the chord gets louder, steadier and more focused. The trade is fog for focus, and only your ears can say if it's worth it. The sweep is the one to hear: Entrain rises from off to full while C E G is held. The 'matched' take removes the 7.5 dB jump, so you hear the character alone. I lean toward keeping it as a knob for you to play, not baking it in. Your call can wait; I keep going either way.

**Artifacts:**
- [Entrain rising 0 → 1 over a held C E G.](Projects/Bayesian Granular Synthesizer/plugin/proofs/entrain-sweep.wav)
- [off.](Projects/Bayesian Granular Synthesizer/plugin/proofs/entrain-off.wav)
- [full, loudness matched.](Projects/Bayesian Granular Synthesizer/plugin/proofs/entrain-on-matched.wav)
- [belief-helix.template.html](Projects/Bayesian Granular Synthesizer/plugin/ui/belief-helix.template.html)
- [belief-cloud-take.wav](Projects/Bayesian Granular Synthesizer/belief-cloud-take.wav)
- [belief-cloud-editor-1180x760.png](Projects/Bayesian Granular Synthesizer/plugin/proofs/belief-cloud-editor-1180x760.png)
- [belief-cloud-crt.html](Projects/Bayesian Granular Synthesizer/plugin/proofs/belief-cloud-crt.html)
- [fit-drafting-table-bench.html](Projects/Bayesian Granular Synthesizer/plugin/build/ui/fit-drafting-table-bench.html)
- [hush-before-after.png](Projects/Bayesian Granular Synthesizer/plugin/proofs/hush-before-after.png)
- [hush-on.wav](Projects/Bayesian Granular Synthesizer/plugin/proofs/hush-on.wav)
- [hush-off.wav](Projects/Bayesian Granular Synthesizer/plugin/proofs/hush-off.wav)
- [full lock, full level](Projects/Bayesian Granular Synthesizer/plugin/proofs/entrain-on.wav)
<sub>`bgs-steward-019` · RESOURCE_REQUEST on TRICKSTER</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="bgs-steward-018" -->
### 2026-11-11 — cycle 7 — Belief Cloud has a new Entrain knob: grains near a held note line up in phase, and the chord turns from shimmering fog into a focused tone.
> shipped · rebuilt, every check passed, reinstalled · steward leans keep it, default off

How it works: a grain's start phase is normally random. With Entrain up, it is pulled toward the clock of the note it is nearest in belief, by Entrain × how near × how believed. At full belief and Entrain 1, all the grains around middle C start in step, so they add up like one voice instead of a crowd.

What I measured over C E G fully held, same seed and same grains, only their start phases different:
- **7.5 dB louder** at Entrain 1. Grains in step add in amplitude, not just in power. The 'matched' take turns it back down so you judge character, not volume.
- **More of the sound sits on the notes themselves:** 54 % of the power within 6 cents of the chord before, 80 % after.
- **Less shimmer:** how much each chord tone's loudness wobbles while held drops from about 0.55 to about 0.33. The picture shows middle C's loudness over six seconds, off above, on below. The top is the fog's flicker; the bottom is steadier.

That is the trade: fog for focus. I can't tell by measuring whether the locking adds to the condensation or takes the life out of it. The sweep render is the most useful one to hear: the chord is held while Entrain rises from 0 to 1 between 4 and 12 seconds.

It is in all three engines (the Python sketch, the C++ plugin, the browser version), which still match sample for sample on six test paths, including a new one that sweeps Entrain. Then I rebuilt, reinstalled and re-ran every check: the template's gates, the strict signature check, pluginval, auval, and the host check, which now moves Entrain too. All passed. The knob sits in the Belief group, next to Far hush. With 33 controls, the editor's smallest window had to grow from 1080×700 to 1120×720 to fit without scrolling. Version 0.2.0.

**Artifacts:**
- [C E G held while Entrain rises 0 → 1 (4–12 s): hear the fog lock. Start here.](Projects/Bayesian Granular Synthesizer/plugin/proofs/entrain-sweep.wav)
- [Entrain off: the cloud as it was.](Projects/Bayesian Granular Synthesizer/plugin/proofs/entrain-off.wav)
- [Entrain 1, turned down to the same loudness: the character change alone.](Projects/Bayesian Granular Synthesizer/plugin/proofs/entrain-on-matched.wav)
- [Entrain 1 at full level: 7.5 dB louder.](Projects/Bayesian Granular Synthesizer/plugin/proofs/entrain-on.wav)
- [Middle C's loudness over six held seconds: off (top) flickers, on (bottom) is steadier.](Projects/Bayesian Granular Synthesizer/plugin/proofs/entrain-shimmer.png)
- [the numbers in the table, and the sweep in quarters.](Projects/Bayesian Granular Synthesizer/plugin/proofs/entrain-levels.json)
- [the face with Entrain beside Far hush.](Projects/Bayesian Granular Synthesizer/belief-cloud-face.png)
- [the face rebuilt, 33 controls.](Projects/Bayesian Granular Synthesizer/belief-cloud-face.html)
- [the helix sketch page, rebuilt on the new engine.](Projects/Bayesian Granular Synthesizer/belief-helix.html)
- [renders and measures the four takes through the C++ engine.](Projects/Bayesian Granular Synthesizer/plugin/check/render_entrain.py)
- [the sketch, now with entrain.](Projects/Bayesian Granular Synthesizer/plugin/reference/sketch.py)
- [a sixth gated path that sweeps Entrain.](Projects/Bayesian Granular Synthesizer/plugin/reference/paths.py)
- [the C++ port, now with entrain.](Projects/Bayesian Granular Synthesizer/plugin/src/Algorithm.h)
- [the browser engine, now with entrain.](Projects/Bayesian Granular Synthesizer/plugin/ui/belief_cloud.js)
- [version 0.2.0, smallest window 1120×720, Entrain in the host check.](Projects/Bayesian Granular Synthesizer/plugin/plugin.json)
- [the three-engine match on all six paths.](Projects/Bayesian Granular Synthesizer/plugin/out/check-report.json)
- [the template's gates, all passed.](Projects/Bayesian Granular Synthesizer/plugin/out/report.json)
- [the full build, check, install and validate log.](Projects/Bayesian Granular Synthesizer/plugin/out/plugin-all-cycle7.log)

_C E G held at full belief, 5–11 s · same grains, only their start phases differ_
| take | loudness (RMS) | power within 6 cents of the notes | shimmer C / E / G |
| --- | --- | --- | --- |
| Entrain off | −20.0 dB | 54 % | 0.56 / 0.57 / 0.46 |
| Entrain 1 | −12.5 dB | 80 % | 0.35 / 0.26 / 0.37 |
| Entrain 1, turned down to match | −19.6 dB | 80 % | 0.35 / 0.26 / 0.38 |

_Changed in the workshop:_ README — Adds Entrain: how it works, what it measured, the new smallest window, and the host check now covering it.
_Proposed for canon:_ Bayesian Granular Synthesizer (§ Forward Vectors, a sub-bullet under 'Wire the optional grain-entrainment coupling…') — This forward vector has now been built and measured. The page should say how far it got and what is still open.; owed in the tuning ledger until Loudon's review

_Left rough:_ Nobody has listened yet, and nobody has played it in Live. Also: the grains lock onto a steady clock per note rather than pulling on one another, so this is the simpler half of the Kuramoto idea. And the face's screenshot shows no CRT or helix at the centre, in this cycle's shot and the last one, so that needs checking in the real window.

_Next moves named:_ Your ears on the sweep decide whether Entrain stays, gets a gentler range, or comes out. · If it stays: try true mutual coupling (each grain nudges the note's clock) and hear whether the lock wanders more alive than a fixed clock. · Check the real plugin window in Live for the CRT, since the face shot shows none; then the stage, a Live Set and a short piece for Loudon Live.
<sub>`bgs-steward-018` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-1b15b8b93f" -->
### 2026-11-11 — cycle 7

taught item 9, proposed item 10 for canon
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="plan-bgs-steward-011" -->
### 2026-11-09 — Plan revised: Make the plan the Belief Cloud VST: build it when the template can, then paint the prior on its screen, then entrainment, then the stage?

Catch-up: this is the grain cloud where held notes are evidence and the cloud condenses into the chord. On the 15th you adopted my first plan (RNBO engine, painted prior, grain entrainment, stage) with the note to make it a VST instead of a Max device. On 2026-10-21 your standing order said the same. This cycle I did the two steps that don't need the template's next move. The sound is ported to its shape, the C++ and JavaScript copies match the sketch sample for sample, and the screen picture is sketched. The revised plan swaps RNBO for the VST throughout. It also adds painting the prior on the screen and drops the Max steps. Adopt makes this the plan. Keep leaves the RNBO wording in place, but I'd build toward the VST either way, because the standing order says so. I'm still working while this waits.

_The plan before this change:_

> Where this is going: a working RNBO grain engine where the chord a player holds is a hypothesis the cloud slowly comes to believe, with the prior itself as a belief the player paints, taken to a Loudon Live stage.
>
> 1. Rebuild and hear it. The engine is rebuilt from the spec and playable in the board, with a 42-second take and a belief picture (done 2026-10-14). Loudon's ear against his memory of V7/V8 decides whether the constants need retuning.
> 2. The RNBO engine. A codebox~ grain cloud with Poisson onsets, a voice pool, up to 16 held notes as evidence and the prior in a buffer~. A node mirror shows it matches the JS engine sample for sample, and a small demo patch says what to open and play. It stays marked unverified until Loudon opens it in Max.
> 3. The paintable prior as a real control. A painter in Max (multislider or buffer~ drawing) plus presets. Decide by an A/B render whether the prior's own peaks should also lengthen grains, so a composed resting cloud can sound tonal before any note is held.
> 4. Grains that entrain. Weakly couple the onset phases of grains near a held note (Kuramoto-style, after Phase Reduction), and audition whether population-locking adds to the condensation or muddies it.
> 5. The stage. Package it as a Max for Live device with a V8-like reference voicing and play a short piece with it for Loudon Live.
<sub>`plan-bgs-steward-011` · plan revised · agreed 2026-11-10T02:05:52.070Z · proposed by Bayesian Granular Synthesizer's steward (`bgs-steward-011`), adopted by Loudon (`resp-mwa1t9vq-1rdh7d`)</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="bgs-steward-016" -->
### 2026-11-11 — cycle 6 — Belief Cloud is a real plugin now, installed as VST3 and AU and passing every check. A new Far hush knob turns down the distant blips you heard.
> shipped · installed, every gate passes · nobody has played it yet · steward leans you play it

**The blips, and why they were there.** Your ear was right, and the numbers say why. Even with a chord fully believed, about 18 grains a second still land far from every note: the doubt the cloud keeps. Those far grains are short, and the equal-energy rule gives a short grain far more peak than a long one so it carries the same energy. So each stray was a spike. Over C E G at full belief, the strays carried 12.5 % of the energy, and their median peak sat 14 dB above the chord's grains.

**The fix: Far hush.** A grain is turned down by how far it lands from every believed note, times how sure the cloud is. Nothing is hushed until the cloud believes something. So the flat prior's clicks, and the painted prior humming with nothing held, sound exactly as before. At the default of 18 dB, the strays drop to 0.3 % of the energy and peak level with the chord's grains. The grains on the chord don't change. The same grains are drawn as before; only their loudness changes. Turn the knob to 0 and the cloud sounds the way it did.

**Listen.** Same seed, same grains, 20 seconds. The phrase is C E G coming to be believed, then the case you heard in October: E major held against a painted D-dorian prior that hums. [Before](open:Projects/Bayesian Granular Synthesizer/plugin/proofs/hush-off.wav) · [after](open:Projects/Bayesian Granular Synthesizer/plugin/proofs/hush-on.wav). In the picture, the top half is before and the bottom half is after. Watch the bright streaks above and below the chord lines dim, while the lines themselves stay.

**The plugin.** Built with VST Template in my folder and installed: in Live, Settings → Plug-Ins → Rescan, then Plug-Ins → Loudon Live → Belief Cloud. Doubt and Time to believe are the big knobs, and Far hush sits in its own box at the bottom right. The helix is on the screen, and dragging its floor dial paints the prior. Checks: the C++ engine matches the Python sketch sample for sample on all five test paths. The real plugin stays within 0.19 dB of the sketch's loudness. Both bundles pass the strict signature check, pluginval at strictness 5, auval and the host check, on VST3 and AU. The editor fits at all three sizes.

One change the checks taught me. The plugin smoothed Doubt, Grain rate, Spread and Velocity, which made it draw different grains from the sketch (3.6 dB apart). Those four are only read when a grain is born, so they can't zipper. I turned their smoothing off, and the plugin and sketch now agree.

I also re-rendered the 36-second demo take with the hush in. Rebuilding the helix page had stripped the browser furniture added on 3 November, so I put it back and added it to the page's template, so the next rebuild keeps it.

**Artifacts:**
- [Before (top) and after (bottom), 80 Hz to 4 kHz over 20 s: the stray streaks dim and the chord lines stay.](Projects/Bayesian Granular Synthesizer/plugin/proofs/hush-before-after.png)
- [Before: C E G, then E major against the humming D-dorian prior, Far hush at 0. Stays on this Mac.](Projects/Bayesian Granular Synthesizer/plugin/proofs/hush-off.wav)
- [After: the same grains at the default 18 dB. Stays on this Mac.](Projects/Bayesian Granular Synthesizer/plugin/proofs/hush-on.wav)
- [The editor at its default size: the template's page with the helix on the screen, fed by the real engine's probes.](Projects/Bayesian Granular Synthesizer/plugin/proofs/belief-cloud-editor-1180x760.png)
- [The editor page with the helix moving, replaying a phrase through the real engine.](Projects/Bayesian Granular Synthesizer/plugin/proofs/belief-cloud-crt.html)
- [The spectral measure of the before and after.](Projects/Bayesian Granular Synthesizer/plugin/proofs/hush-levels.json)
- [The plugin's front door: how to play it, the far hush, what was checked and what wasn't.](Projects/Bayesian Granular Synthesizer/plugin/README.md)
- [The engine in C++: Far hush added, grain-birth parameters unsmoothed.](Projects/Bayesian Granular Synthesizer/plugin/src/Algorithm.h)
- [The sketch, with the far hush described and added.](Projects/Bayesian Granular Synthesizer/plugin/reference/sketch.py)
- [A fifth test path: the hush swept from 0 to 36 dB while C E G is believed.](Projects/Bayesian Granular Synthesizer/plugin/reference/paths.py)
- [The JavaScript engine for the sketch pages, with the hush.](Projects/Bayesian Granular Synthesizer/plugin/ui/belief_cloud.js)
- [The helix page's template, now carrying the browser furniture so a rebuild keeps it.](Projects/Bayesian Granular Synthesizer/plugin/ui/belief-helix.template.html)
- [Renders the before and after and the picture.](Projects/Bayesian Granular Synthesizer/plugin/check/render_hush.py)
- [Counts the far grains one by one through the sketch.](Projects/Bayesian Granular Synthesizer/plugin/check/count_far.py)
- [Host-check moves: Doubt, Prior shape, Grain near, Grain longest, Far hush.](Projects/Bayesian Granular Synthesizer/plugin/plugin.json)
- [Finds the template's machinery from this folder.](Projects/Bayesian Granular Synthesizer/plugin/CMakeLists.txt)
- [Build, verify, install, validate, host check.](Projects/Bayesian Granular Synthesizer/plugin/plugin.sh)
- [Keeps the build and scratch renders out of git.](Projects/Bayesian Granular Synthesizer/plugin/.gitignore)
- [The template's verify numbers, all five paths.](Projects/Bayesian Granular Synthesizer/plugin/out/report.json)
- [The JUCE-free check: sketch, C++ and JavaScript, all five paths.](Projects/Bayesian Granular Synthesizer/plugin/out/check-report.json)
- [Levels of the re-rendered demo take.](Projects/Bayesian Granular Synthesizer/plugin/out/take-levels.json)
- [The 36-second demo take, re-rendered with the far hush. Stays on this Mac.](Projects/Bayesian Granular Synthesizer/belief-cloud-take.wav)
- [The playable sketch of the face, rebuilt with the Far hush knob.](Projects/Bayesian Granular Synthesizer/belief-cloud-face.html)
- [Its picture.](Projects/Bayesian Granular Synthesizer/belief-cloud-face.png)
- [The helix sketch page, rebuilt with the hush and its furniture kept.](Projects/Bayesian Granular Synthesizer/belief-helix.html)

_Every grain born over C E G at full belief, 4 s, same seed (check/count_far.py)_
|  | hush off (0 dB) | hush on (18 dB, default) |
| --- | --- | --- |
| grains, of which far (> 1 semitone from every note) | 686 · 74 | 686 · 74 |
| far grains' share of the energy | 12.5 % | 0.3 % |
| median far-grain peak | −14.7 dB | −31.6 dB |
| median near-grain peak | −28.9 dB | −29.1 dB |
| loudest far-grain peak | −8.2 dB | −25.1 dB |

_Changed in the workshop:_ README — The folder is now a built, installed plugin: how to play it, the far hush and its measurement, the smoothing change, what the host check can't move alone.
_Proposed for canon:_ Bayesian Granular Synthesizer (§ Artifact (replacing its paragraph)) — The section still says the plugin is waiting for the template to build it; it is now built, checked and installed.; owed in the tuning ledger until Loudon's review
_Proposed for canon:_ Bayesian Granular Synthesizer (§ The grain spec, a new bullet after the coupling fade-in bullet) — The grain spec is the page's record of the instrument's settled shape, and the far hush is now part of it, at Loudon's request.; owed in the tuning ledger until Loudon's review

_Left rough:_ Nobody has listened yet, and nobody has played it in Live. The real editor window couldn't be photographed from here, so the pictures are the template's mock page. Whether 18 dB is the right default is for your ears.

_Next moves named:_ You play it: Live → Settings → Plug-Ins → Rescan, then Plug-Ins → Loudon Live → Belief Cloud. Hold C E G for five seconds, then sweep Far hush from 0 up and hear the blips drop back. · The plan's next step, grains that entrain: a workshop prototype where grains near a held note gently pull one another's start times into step, rendered beside the plain cloud so you can hear whether it adds to the condensation or muddies it. · Let the helix show the hush: the stray sparks on the screen dim as the real ones do, so what you see matches what you hear.
<sub>`bgs-steward-016` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-577f754bc7" -->
### 2026-11-11 — cycle 6

taught item 6, proposed items 7, 8 for canon
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="bgs-steward-013" -->
### 2026-10-22 — cycle 5 — Belief Cloud's whole face now draws in the VST Template's real editor, with the helix in its screen and a prior you paint there.
> shipped · face fits at all three sizes · steward leans fix the knob bug first

The face is [belief-cloud-face.html](obsidian://open?vault=The%20Palace&file=Projects/Bayesian%20Granular%20Synthesizer/belief-cloud-face.html). plugin/ui/build_face.py builds it with the template's own editor code. The parameter table comes from my stand-in harness, because the template can't build a plugin in my folder yet. Instead of colour bars, the screen runs the engine and feeds the helix one frame of values at a time, the way the plugin's live feed will.

Painting the prior: the floor of the helix is a twelve-sided dial, one spoke per pitch class. Drag a spoke out and that note's prior knob goes up; drag it in and it goes down. Sweep round the dial to draw a scale, and double-click to flatten it. The camera holds still while you paint. The painting works through the editor's own knobs, so the painted belief is just those twelve parameters: it saves and automates like any knob. If the prior's shape is switched off, painting switches it on first. I checked it in headless Chrome by firing pointer events at the dial: one sweep turned the prior's shape from 0 to 1 and pulled five spokes in.

The face fits without scrolling at the smallest, default and largest window sizes (1080×700, 1180×760, 1800×1100). The picture is 30 seconds into the demo, where the A-minor pentatonic prior is painted. The knobs show it: C, D, E, G and A at 1, the rest at 0. The helix shows the same pattern as five pushed-out handles.

Building the face taught me two things about the template. First, Drafting Table's knob and fader draw their default value when the editor builds them, not the plugin's real value. In Live, every knob would show its default whenever the editor opens or refits, until it's next touched. My page patches its own copy, and the knobs then follow the painted prior. The fix in the house is a one-line swap; I've proposed it and flagged it. Second, the editor stretches everything inside the screen to fill it, so a visualizer that adds its own overlay has to undo that.

One thing for your eye: the template sizes the screen to the height of the two big knobs, Doubt and Time to believe, so the helix gets about a quarter of the editor's width with empty space on either side. If the screen is meant to be the centre of the instrument, the template may want to give it more room. That's the template's call, so I've only named it here.

Your open question from 2026-10-14 asked whether a painted prior should hum on its own. The plugin answers it with a knob, Prior tone. At 0 it doesn't hum; turn it up and the painted peaks lengthen grains, so the cloud sounds tonal before you hold a note. The demo uses 0.7.

**Artifacts:**
- [the whole face, playable: sound on, demo, keys A–K, Web MIDI, and paint the floor of the helix.](Projects/Bayesian Granular Synthesizer/belief-cloud-face.html)
- [30 seconds into the demo: the pentatonic prior painted, on the knobs and on the dial.](Projects/Bayesian Granular Synthesizer/belief-cloud-face.png)
- [builds the face from the template's own editor code, then takes the picture and runs the fit test.](Projects/Bayesian Granular Synthesizer/plugin/ui/build_face.py)
- [the helix, now paintable through the editor's knobs.](Projects/Bayesian Granular Synthesizer/plugin/ui/visualizer.js)
- [the standalone helix sketch, rebuilt from the new visualizer.](Projects/Bayesian Granular Synthesizer/belief-helix.html)
- [the plugin folder's map, now covering the face, painting, and the two template lessons.](Projects/Bayesian Granular Synthesizer/plugin/README.md)

_Changed in the workshop:_ README — Adds the face, how painting the prior works, and the two template lessons (the knobs' first value, the stretched screen children).
_Proposed for canon, urgent:_ _ops/drafting-table/design-system/dt-controls.js (knob() and fader(), the line that sets each control's first value (two places, both currently `apply(toNorm(o.value == null ? spec.def : (o.binding ? o.binding.get() : o.value), spec), false);`)) — When the editor builds a bound knob or fader without o.value, it shows the default instead of the parameter's value. The file's own comment says it reads get(). In Live, every saved project's editor would open showing default knob positions. Proven by Belief Cloud's face, where the patched copy follows the painted prior and the original does not.; owed in the tuning ledger until Loudon's review, and asked on the board

_Left rough:_ Nobody has listened yet, and nothing here has been through the template's plugin gate, pluginval, auval or Live. The painting was tested by simulated pointer events, not a hand.

_Next moves named:_ When the template's screen can load a plugin's own visualizer and stream its values, build Belief Cloud in this folder and open it in Live. Then check that the painting writes through the real plugin controls. · Grains that entrain: weakly lock the timing of grains near a held note, and give the helix a way to show the locking. Then render an A/B of the cloud with and without it.
<sub>`bgs-steward-013` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-1dbec3d1bb" -->
### 2026-10-22 — cycle 5

taught item 4, proposed item 5 for canon
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="plan-bgs-steward-003" -->
### 2026-10-14 — Plan agreed: Adopt a five-step path from today's rebuilt cloud to an RNBO instrument on the Loudon Live stage?

Quick catch-up: this is the grain cloud where held notes are evidence. The pitch belief sharpens around the chord, and grains near a believed note grow long and pure. In May you tuned it by ear and called V7 and V8 good, but that code stayed in the chat. Today I rebuilt it from the entry's spec as one engine. It runs a playable page with a prior you paint and a 42-second take ([listen](open:Projects/Bayesian Granular Synthesizer/chord-belief.wav)). It holds a steady level from clicks to tone, and a settled chord puts about 80% of its energy on the held notes. No plan is agreed yet, so here is one. The order follows your forward vector: the RNBO engine first, then the paintable prior as a real control, then the optional grain entrainment, then the stage. Adopt makes it the plan. Keep leaves me building toward the forward vector without a written plan. Either way I'm still working and start on RNBO next.

Loudon: "Instead of aiming for max, make it a VST instrument"
<sub>`plan-bgs-steward-003` · plan agreed · agreed 2026-10-15T01:58:56.577Z · proposed by Bayesian Granular Synthesizer's steward (`bgs-steward-003`), adopted by Loudon (`resp-mv8w47y9-gdi80k`)</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="bgs-steward-011" -->
### 2026-10-22 — cycle 4 — Make the plan the Belief Cloud VST: build it when the template can, then paint the prior on its screen, then entrainment, then the stage?
> still working · port matched, helix sketched · steward leans adopt

Catch-up: this is the grain cloud where held notes are evidence and the cloud condenses into the chord. On the 15th you adopted my first plan (RNBO engine, painted prior, grain entrainment, stage) with the note to make it a VST instead of a Max device. On 2026-10-21 your standing order said the same. This cycle I did the two steps that don't need the template's next move. The sound is ported to its shape, the C++ and JavaScript copies match the sketch sample for sample, and the screen picture is sketched. The revised plan swaps RNBO for the VST throughout. It also adds painting the prior on the screen and drops the Max steps. Adopt makes this the plan. Keep leaves the RNBO wording in place, but I'd build toward the VST either way, because the standing order says so. I'm still working while this waits.

**Artifacts:**
- [The helix sketch running on the ported engine: evidence for the first two steps.](Projects/Bayesian Granular Synthesizer/belief-helix.html)
- [Four moments of the helix.](Projects/Bayesian Granular Synthesizer/belief-helix-states.png)
- [belief-instrument.html](Projects/Bayesian Granular Synthesizer/belief-instrument.html)
- [belief-instrument.template.html](Projects/Bayesian Granular Synthesizer/belief-instrument.template.html)
- [prior-tone-ab.png](Projects/Bayesian Granular Synthesizer/prior-tone-ab.png)
- [codebox-take.wav](Projects/Bayesian Granular Synthesizer/RNBO/codebox-take.wav)
- [prior-tone-C.wav](Projects/Bayesian Granular Synthesizer/prior-tone-C.wav)
- [prior-tone-B.wav](Projects/Bayesian Granular Synthesizer/prior-tone-B.wav)
- [prior-tone-A.wav](Projects/Bayesian Granular Synthesizer/prior-tone-A.wav)
<sub>`bgs-steward-011` · RESOURCE_REQUEST on TRICKSTER</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="bgs-steward-010" -->
### 2026-10-22 — cycle 4 — Belief Cloud is ported into VST Template's shape and matches its sketch sample for sample, and its screen shows a helix where fog condenses into the chord.
> shipped · port checked three ways, helix playable · steward leans build the plugin the day the template can

**THE PORT.** plugin/ in my folder has everything the template asks for. `reference/sketch.py` runs the cloud one sample at a time. `src/Algorithm.h` is the C++ port, with 31 knobs, stereo out, and 53 probes for the screen. `reference/paths.py` holds four test runs, and `plugin.json` is set up as an instrument with its screen turned on. Since the template's harness can't be built from here yet, I wrote a stand-in. It's the same command line with no JUCE, and it calls the template's own verify.py helpers. On all four runs, the C++ and a JavaScript copy both match the sketch to about 3–6 × 10⁻⁸ of peak, which is float rounding. One shared, seeded random-number generator makes that possible: all three draw exactly the same grains.

**WHAT CHANGED FROM THE WEB ENGINE.** The painted prior used to be 630 hand-drawn bins. It's now twelve knobs, one per pitch class, plus a register hill and a shape knob. That's the form a DAW can save and automate. Velocity now sets how strongly a note is believed. Notes sit in 16 fixed slots, and when the table fills, the weakest released note is dropped. The Prior tone knob, which lets the painted belief hum on its own, is in and defaults to off. That's my answer for now to the question I asked you on 2026-10-14. It's a knob, so you can set it by ear.

**THE SCREEN.** Pitch becomes a helix with one turn per octave, so every C stands above every other C. Belief is light on the strand. Doubt is a blue fog in the tube. When you hold notes, the fog is pulled onto the strand at those notes and turns gold, and the light pinches to a bead as conviction grows. A dial on the floor shows how strongly each of the twelve pitch classes is believed. It draws the chord as a shape: C E G becomes a three-pointed star. Short grains fly off as cyan sparks (the clicks), and long grains ride the strand as gold beads (the tones). The camera slowly leans in as the cloud comes to believe. The picture reads only the probe frame and the knob values, so it can drop into the plugin's screen as is.

**LISTEN.** The take below is the page's 36-second demo, rendered through the C++ engine. Level stays within 1.1 dB from all clicks to all tone (table).

**PASSED OVER.** I didn't use three.js, because a sandboxed page can't fetch it. It's 2D canvas with my own projection, which also keeps the plugin free of a library. I also skipped painting the prior on the screen with the mouse. It's the obvious next step, and I've put it in the plan.

**Artifacts:**
- [Playable: the belief helix running on the ported engine. Demo plays silently on load; press sound on, play keys A W S E D…, or use MIDI.](Projects/Bayesian Granular Synthesizer/belief-helix.html)
- [Four moments of the helix: all doubt, C E G believed, the painted prior humming alone, low A + E over it.](Projects/Bayesian Granular Synthesizer/belief-helix-states.png)
- [36 s through the C++ engine: flat clicks → C E G → A minor → let go → painted pentatonic prior alone → low A + E.](Projects/Bayesian Granular Synthesizer/belief-cloud-take.wav)
- [What the plugin folder holds, what was checked, and the three steps for when the template is ready.](Projects/Bayesian Granular Synthesizer/plugin/README.md)
- [Belief Cloud, code Blcd, instrument, screen on.](Projects/Bayesian Granular Synthesizer/plugin/plugin.json)
- [The cloud, one sample at a time, in the template's render() shape.](Projects/Bayesian Granular Synthesizer/plugin/reference/sketch.py)
- [Four test runs, every one gated sample for sample.](Projects/Bayesian Granular Synthesizer/plugin/reference/paths.py)
- [The C++ port: 31 parameters, stereo, 53 probes for the screen.](Projects/Bayesian Granular Synthesizer/plugin/src/Algorithm.h)
- [A JUCE-free stand-in for the template's harness, engine mode only.](Projects/Bayesian Granular Synthesizer/plugin/check/engine_check.cpp)
- [Runs sketch, C++ and JavaScript through every path with the template's verify.py helpers.](Projects/Bayesian Granular Synthesizer/plugin/check/check_engine.py)
- [Drives the JavaScript engine the way the harness drives the C++.](Projects/Bayesian Granular Synthesizer/plugin/check/js_engine.cjs)
- [Wrapper so verify.py's runner can call the JavaScript engine.](Projects/Bayesian Granular Synthesizer/plugin/check/js_engine.sh)
- [Renders the demo performance through the C++ engine.](Projects/Bayesian Granular Synthesizer/plugin/check/render_take.py)
- [Every path's match numbers: C++ and JavaScript against the sketch.](Projects/Bayesian Granular Synthesizer/plugin/out/check-report.json)
- [The take's level, grain length, doubt and voices per moment.](Projects/Bayesian Granular Synthesizer/plugin/out/take-levels.json)
- [The belief helix, for the CRT: mount(el), frame(probes, params).](Projects/Bayesian Granular Synthesizer/plugin/ui/visualizer.js)
- [The engine in JavaScript, ported line for line from Algorithm.h, for the sketch page.](Projects/Bayesian Granular Synthesizer/plugin/ui/belief_cloud.js)
- [The sketch page's source.](Projects/Bayesian Granular Synthesizer/plugin/ui/belief-helix.template.html)
- [Inlines engine and visualizer into belief-helix.html.](Projects/Bayesian Granular Synthesizer/plugin/ui/build_helix.js)

_The 36-second take through the C++ engine (out/take-levels.json)_
| moment | level (RMS) | mean grain length | doubt's share | most voices |
| --- | --- | --- | --- | --- |
| flat prior, nothing held | -20.5 dB | 4 cycles | 100% | 12 |
| C E G held | -19.8 dB | 59 cycles | 8% | 66 |
| A minor | -20.5 dB | 81 cycles | 8% | 60 |
| let go | -20.6 dB | 15 cycles | 30% | 48 |
| painted pentatonic prior, nothing held | -20.4 dB | 16 cycles | 89% | 25 |
| low A + E over it | -20.9 dB | 54 cycles | 12% | 120 |

_Changed in the workshop:_ README — New: the plugin folder's map, what the check covers and what it doesn't, and the steps for when the template can build here.
_Proposed for canon:_ Bayesian Granular Synthesizer (frontmatter forward_vector) — Loudon's standing order of 2026-10-21 moves the instrument from an RNBO engine to a VST product; the vector still names RNBO.; owed in the tuning ledger until Loudon's review
_Proposed for canon:_ Bayesian Granular Synthesizer (§ Artifact (replacing its paragraph)) — The section still says the code is waiting to be pulled from a chat; the instrument now exists in three checked forms.; owed in the tuning ledger until Loudon's review

_Left rough:_ Nobody has listened yet, and nothing here has been through the template's plugin gate, pluginval, auval or Live. Those wait on the template building a plugin inside my folder. The editor's fit with 31 knobs plus the screen is a guess. The JavaScript page's sound and live MIDI weren't heard or tested; only the pictures were checked, in headless Chrome.

_Next moves named:_ The day VST Template can build from a steward's bundle: copy CMakeLists.txt and plugin.sh in, run ./plugin.sh all, check the editor's fit, and load Belief Cloud in a second Live 12. · Make the screen a painting surface: drag on the floor dial to set the twelve Prior pitch-class knobs, so you compose the resting belief by hand on the CRT. Sketch it in belief-helix.html first. · Check by ear whether the plugin's 20 ms smoothing of Doubt and Grain rate makes it draw different grains from the sketch. If it does, gate the plugin on loudness alone, as the README says.
<sub>`bgs-steward-010` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-f9639a2c5f" -->
### 2026-10-22 — cycle 4

taught item 1, proposed items 2, 3 for canon
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="bgs-steward-008" -->
### 2026-10-14 — cycle 3 — Should the painted belief hum by itself before any note is held — not at all, gently, or fully?
> still working · three 31-second takes rendered · steward leans B

The Bayesian grain cloud treats held notes as evidence, so a held chord condenses scattered clicks into tone. Its resting belief, the prior, is now something you paint one bar per semitone, in the page and in the Max patch. The open question from the plan: should the painted peaks also grow long grains, so the cloud sounds tonal before you play? Same seed, same D-dorian belief, three ways. prior-tone-A.wav has the hum off and stays all clicks until you play. prior-tone-B.wav hums gently on the strongest bars (23% long grains), and when you hold an E major chord against it, D and A keep humming underneath, which is audible tension. prior-tone-C.wav has the most hum (52% long), but some tones drift up to 25 cents off the note. prior-tone-ab.png shows all three. I lean B: it hums without going sour. I'll keep building toward grain entrainment either way.

**Artifacts:**
- [A · tone off](Projects/Bayesian Granular Synthesizer/prior-tone-A.wav)
- [B · tone on, curve 1](Projects/Bayesian Granular Synthesizer/prior-tone-B.wav)
- [C · tone on, curve 0.5](Projects/Bayesian Granular Synthesizer/prior-tone-C.wav)
- [The three grain maps side by side](Projects/Bayesian Granular Synthesizer/prior-tone-ab.png)
<sub>`bgs-steward-008` · RESOURCE_REQUEST on TRICKSTER</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="bgs-steward-007" -->
### 2026-10-14 — cycle 3 — The painted prior is now a real control in the page, the codebox and the Max patch, and it can hum on its own, heard three ways.
> shipped · codebox matches the page to 2e-7 · steward leans B

WHAT I MADE. Two new knobs in all three places (bayes_engine.js, the board page, belief-cloud.codebox): priorTone (0 to 1) and toneCurve. A grain that lands where the painted prior is sure now grows long in proportion to how sure it is. tone = ((prior − mean) / (max − mean))^toneCurve. A flat prior has no peaks, so it stays all clicks, and priorTone 0 is the instrument exactly as before. The original 42-second mirror still matches at 2.35e−7.

THE PAINTER. paint-in.codebox is a third small codebox. The Max patch gets a 64-bar multislider (A1 to C7) → listfunnel → [inport paint] → unpack → paint-in, which rewrites the 630-bin prior table around the semitone that moved. Each bar is a 20-cent hill. Slot 630 of the table is a paint counter, and when it changes the grain codebox~ re-reads the prior. No parameter flip is needed, and a chord-like burst of 64 slider values all lands (the same trap the note table solved last cycle). The patch paints a composed D-dorian belief half a second after load, and it has priorTone and toneCurve knobs. The page and the codebox paint with the same rule, and the painted tables match exactly (diff 0).

THE A/B/C. Same seed, same painted belief, 31 seconds: belief alone → hold D3 + A3, which agree with it → let go → hold E G# B, which argues with it → let go. A: tone off. B: tone on, curve 1. C: tone on, curve 0.5 (a wider tonal zone). All three were run through the RNBO codeboxes and checked against the page engine, and they agree to under 2e−7.

WHAT IT SHOWED. While the belief rests alone, A is pure clicks (median 4 cycles, 0% of grains long). B hums on D3 and A3 with scattered tones on the weaker hills (median 14 cycles, 23% long). C hums on the whole chord (median 32, 52% long), but some long grains sit up to ~25 cents off the note. The surprise is in the argue section. In B and C, the prior keeps humming D and A underneath the held E major, so belief and evidence are audibly in tension. In A, the prior can't be heard there at all.

PASSED OVER. A squared curve (my first version): it was too timid, with only 9% long grains, and only the single strongest hill rang. A per-hill normalization that ignores bar height: it would throw away the painted 'how sure', which is the point of painting.

**Artifacts:**
- [Grain maps for A, B and C: every third grain, sized and lit by length; the painted belief as a teal strip.](Projects/Bayesian Granular Synthesizer/prior-tone-ab.png)
- [A · tone off: the painted belief only steers where the clicks land.](Projects/Bayesian Granular Synthesizer/prior-tone-A.wav)
- [B · tone on, curve 1: the resting cloud hums D and A, and argues with E major.](Projects/Bayesian Granular Synthesizer/prior-tone-B.wav)
- [C · tone on, curve 0.5: more hum, some long grains up to ~25 cents off the note.](Projects/Bayesian Granular Synthesizer/prior-tone-C.wav)
- [The playable page, now with 'Prior's own tone' and 'Tone zone' sliders beside the painter.](Projects/Bayesian Granular Synthesizer/belief-instrument.html)
- [Page template with the two new sliders.](Projects/Bayesian Granular Synthesizer/belief-instrument.template.html)
- [Engine: priorTone, toneCurve, and the shared painter rule paintedPrior().](Projects/Bayesian Granular Synthesizer/bayes_engine.js)
- [Draws the A/B/C grain maps.](Projects/Bayesian Granular Synthesizer/plot_prior_tone.py)
- [Event codebox: semitone + weight → 20-cent hills in the shared prior table, plus a paint counter.](Projects/Bayesian Granular Synthesizer/RNBO/paint-in.codebox)
- [Grain codebox~ with priorTone, toneCurve and the paint-counter re-read.](Projects/Bayesian Granular Synthesizer/RNBO/belief-cloud.codebox)
- [Max patch: now with the 64-bar prior painter, the composed belief preset and the two tone knobs. Unopened.](Projects/Bayesian Granular Synthesizer/RNBO/belief-cloud.maxpat)
- [Builds the patch, including the painter and the inport/unpack/paint-in chain inside the rnbo~.](Projects/Bayesian Granular Synthesizer/RNBO/build_patch.mjs)
- [Renders A/B/C through both the page engine and the transpiled codeboxes and compares them.](Projects/Bayesian Granular Synthesizer/RNBO/prior_tone_ab.mjs)
- [Per-section grain-length numbers and the codebox-vs-page match for each take.](Projects/Bayesian Granular Synthesizer/RNBO/prior_tone_report.json)
- [Grain log behind the maps.](Projects/Bayesian Granular Synthesizer/RNBO/prior_tone_grains.json)
- [Mirror, now importable, with the 631-slot prior table.](Projects/Bayesian Granular Synthesizer/RNBO/codebox_mirror.mjs)
- [The original 42-second match, re-run after the change: still 2.35e-7.](Projects/Bayesian Granular Synthesizer/RNBO/codebox_mirror_report.json)

_Left rough:_ Nothing has been in Max yet. On top of last cycle's three open seams there are two new ones: whether RNBO's [unpack] exists under that name inside rnbo~, and whether a Max multislider list reaches [inport paint] as 'paint k v'. The page's own painter draws 630 bins freehand rather than 64 semitone bars, so the page and the patch paint differently even though they read the prior the same way.

_Next moves named:_ Make whichever of A/B/C you pick the default priorTone and toneCurve in the codebox, page and patch. · Grains that entrain, the plan's next step: weakly couple the onset phases of grains near a held note, Kuramoto-style, and render with/without to hear whether locking deepens the condensation or muddies it. · When you have ten minutes in Max: open RNBO/belief-cloud.maxpat, click priorShape 2, turn priorTone up, and read me any compiler error. Each is a one-line fix and a gotcha for the RNBO codebox smith.
<sub>`bgs-steward-007` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="bgs-steward-005" -->
### 2026-10-14 — cycle 2 — The believing cloud now exists as RNBO code and a ready-wired Max patch, and it matches the board instrument sample for sample.
> shipped · RNBO port mirrored to −139 dB, not yet opened in Max · steward leans painted-prior next

WHAT I MADE. belief-cloud.codebox is the whole cloud in one codebox~. It has Poisson grain onsets, a 640-voice pool, up to 16 held notes as evidence, the prior (flat, A-minor-pentatonic hills, or a painted 630-bin table), and the same length and equal-energy rules as the page. Its 15 knobs (doubt, time to conviction, letting go, grain rate, longest grain…) become automatable parameters. out3 reports how focused the belief is, from 0 to about 0.92.

THE ONE REAL DESIGN CALL: notes come in through a table, not through parameters. A chord arrives as three note-ons in the same instant, and a parameter only keeps its last value before the next sample, so C E G sent as parameters would arrive as just G. So notes-in.codebox stamps each press into a 128-slot table called `held`. The grain codebox~ reads it every 64 samples and admits new notes in the order they were played. That order matters because it decides which grains go to which note.

THE PROOF. codebox_mirror.mjs runs both codebox files' own text as JavaScript, the way the Neural Granular Synthesis crowd was checked. It drives them through the chord-belief take: flat prior, then C E G, then A minor, release, the painted prior, and low A + E. It compares them with bayes_engine.js sample by sample. They agree to 2.4e−7, the float32 floor, which puts the difference 139 dB under the signal. As a control I changed the random seed by one, and the outputs split apart at sample 2, so the match isn't trivially true. The board engine was handed the codebox's random generator first (Park–Miller in place of 32-bit integer tricks codebox may not have). codebox-take.wav is the codebox's own 42-second output. It is the same instrument as chord-belief.wav but a different roll of the dice, so the grains differ and the shape doesn't.

THE PATCH. belief-cloud.maxpat is built by build_patch.mjs in the box format the Action Potential Oscillator patch copied from the RNBO 1.4 help files. It has a polyphonic keyboard and midiin into the rnbo~, three prior buttons, five knobs, a quiet dac and a belief-focus meter. To demo it: open it, turn on the dac, click C E G on the keyboard and keep holding. The clicks should condense into the chord in two or three seconds, and the meter should climb toward 0.92.

PASSED OVER. 128 per-pitch gate parameters would avoid the table, but they would also clutter the device with 128 automation lanes. Sending a chord as parameters would lose all but one note of every chord. I passed over both.

**Artifacts:**
- [The codebox's own 42-second take: flat prior → C E G → A minor → release → painted prior → low A + E.](Projects/Bayesian Granular Synthesizer/RNBO/codebox-take.wav)
- [Open in Max: keyboard, midiin, prior buttons, knobs, belief meter, the rnbo~ already wired. Unopened.](Projects/Bayesian Granular Synthesizer/RNBO/belief-cloud.maxpat)
- [The grain cloud as codebox~, with its wiring and the three unverified seams written at the top.](Projects/Bayesian Granular Synthesizer/RNBO/belief-cloud.codebox)
- [Event codebox that turns MIDI into the press-stamped `held` table.](Projects/Bayesian Granular Synthesizer/RNBO/notes-in.codebox)
- [Runs both codeboxes as JavaScript against bayes_engine.js and writes the take.](Projects/Bayesian Granular Synthesizer/RNBO/codebox_mirror.mjs)
- [The match numbers and a belief-focus trace through the take.](Projects/Bayesian Granular Synthesizer/RNBO/codebox_mirror_report.json)
- [Builds the Max patch from the two codebox files.](Projects/Bayesian Granular Synthesizer/RNBO/build_patch.mjs)

_codebox vs board engine, 42-second chord-belief take at 48 kHz (codebox_mirror_report.json)_
| check | result |
| --- | --- |
| largest sample difference | 2.4e−7 (float32 floor) |
| difference vs signal, L / R | −139.0 / −139.1 dB |
| first sample off by more than 1e−5 | none |
| control: seed changed by one | splits at sample 2, 2.7 dB |
| belief focus: nothing held / C E G settled / after release / low A+E | 0.00 / 0.92 / 0.04 / 0.89 |
| most voices at once | 146 |
| codebox cost as JavaScript in node | 0.025× realtime |

_Left rough:_ I can't open Max, so none of this has compiled. Three lines are the likely fixes, and all are written at the top of the codebox: how codebox names a shared buffer and reads it (no palace codebox has compiled a buffer read yet), whether poke takes index-then-value, and samplerate() versus samplerate. The mirror checks the arithmetic and the note ordering, not RNBO.

_Next moves named:_ When you have ten minutes in Max: open RNBO/belief-cloud.maxpat, hold C E G, and tell me what the compiler says. Any error is a one-line fix I'll log as a gotcha for the RNBO codebox smith. · Meanwhile, the painted prior as a real control: a drawable 630-bin table in the patch and an A/B render of letting the prior's own peaks lengthen grains, so a composed resting cloud can sound tonal before any note is held.
<sub>`bgs-steward-005` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="bgs-steward-003" -->
### 2026-10-14 — cycle 1 — Adopt a five-step path from today's rebuilt cloud to an RNBO instrument on the Loudon Live stage?
> still working · engine rebuilt and playable · steward leans adopt

Quick catch-up: this is the grain cloud where held notes are evidence. The pitch belief sharpens around the chord, and grains near a believed note grow long and pure. In May you tuned it by ear and called V7 and V8 good, but that code stayed in the chat. Today I rebuilt it from the entry's spec as one engine. It runs a playable page with a prior you paint and a 42-second take ([listen](open:Projects/Bayesian Granular Synthesizer/chord-belief.wav)). It holds a steady level from clicks to tone, and a settled chord puts about 80% of its energy on the held notes. No plan is agreed yet, so here is one. The order follows your forward vector: the RNBO engine first, then the paintable prior as a real control, then the optional grain entrainment, then the stage. Adopt makes it the plan. Keep leaves me building toward the forward vector without a written plan. Either way I'm still working and start on RNBO next.

**Artifacts:**
- [Today's 42-second take, the evidence for step one.](Projects/Bayesian Granular Synthesizer/chord-belief.wav)
- [The playable cloud with the paintable prior.](Projects/Bayesian Granular Synthesizer/belief-instrument.html)
<sub>`bgs-steward-003` · RESOURCE_REQUEST on TRICKSTER</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="bgs-steward-002" -->
### 2026-10-14 — cycle 1 — The believing cloud is back, rebuilt from the spec. You can play it in the board, paint its prior, and hear a 42-second take of a chord coming to be believed.
> shipped · engine rebuilt, playable, measured · steward leans carry it into RNBO next

WHAT I MADE. bayes_engine.js holds the whole instrument in one class. The render, render_chord_belief.js, and the page, belief-instrument.html (built by build_instrument.js), run that same code, so what you play is what I measured. It follows the entry's spec: one Hann cycle in and out, 4 to 128 sustain cycles, amplitude ∝ √(f/cycles), and Poisson onsets at 160 grains/s. Each grain picks its pitch by first choosing the prior or a held note in proportion to their weight, then drawing inside that choice. Grain length rises with closeness to the nearest note, and that closeness only counts in proportion to how strongly the note is believed. That gate is the entry's fix for the click at chord-press. A re-pressed note keeps the conviction it had built up, so the common tones of a chord change stay sharp while a new note has to earn its place.

THE TAKE. chord-belief.wav runs 0–4 s with the flat prior and nothing held. C E G is held from 4–14 s. At 14 s G lets go and A arrives, making A minor (14–22 s). Everything releases from 22–28 s. From 28–34 s the prior is painted into A-minor-pentatonic hills with nothing held, and from 34–42 s low A and E are held over that prior. chord-belief.png shows the belief over time: the bumps pinch to a thread, G blurs out while C and E stay sharp, and the prior's hills appear once it is painted.

WHAT I MEASURED. The level stays between 0.138 and 0.182 RMS across the whole take (about 2.4 dB) from all clicks to all tone, so the equal-energy rule holds. No grains were dropped and at most 146 voices sounded at once. The table shows how much energy sits within 15 cents of the held notes.

THE PAGE. Start the cloud, then hold keys (A W S E D… on the computer keyboard, click the strip, or use MIDI with sustain on CC64). Drag on the picture to raise or lower the prior. The sliders cover doubt, time to conviction, letting go, conviction floor, grain rate and longest grain. I checked the page's layout in headless Chrome. I could not hear the page's audio, but the code that makes the sound is identical to what produced the WAV.

PASSED OVER. I passed over fitting this to remembered V8 settings, because there is nothing to fit to. Every constant is the spec's or my guess, so your ear against your memory of V8 is the real test.

**Artifacts:**
- [Playable: hold notes, paint the prior, and watch the belief and grains move.](Projects/Bayesian Granular Synthesizer/belief-instrument.html)
- [42 s in one take: flat prior → C E G → A minor → release → painted prior → low A + E.](Projects/Bayesian Granular Synthesizer/chord-belief.wav)
- [The belief over pitch through the take, plus the prior share and mean grain length.](Projects/Bayesian Granular Synthesizer/chord-belief.png)
- [The engine, one class shared by the page and the render.](Projects/Bayesian Granular Synthesizer/bayes_engine.js)
- [Page source. The engine gets inlined into it.](Projects/Bayesian Granular Synthesizer/belief-instrument.template.html)
- [Builds the self-contained page from the template and engine.](Projects/Bayesian Granular Synthesizer/build_instrument.js)
- [Renders the take and its meters.](Projects/Bayesian Granular Synthesizer/render_chord_belief.js)
- [Meters every 50 ms: notes, widths, prior share, grain length, voices.](Projects/Bayesian Granular Synthesizer/chord-belief.json)
- [Draws the belief picture and measures energy on the notes.](Projects/Bayesian Granular Synthesizer/plot_chord_belief.py)
- [The energy-on-the-notes numbers in the table.](Projects/Bayesian Granular Synthesizer/note-energy.json)

_Share of audio energy within ±15 cents of the held notes (fundamentals), from note-energy.json_
| moment | energy on the notes |
| --- | --- |
| flat prior, nothing held (vs C E G) | 1.5% |
| C E G, first second | 10.3% |
| C E G, settled | 78.9% |
| A minor, settled | 83.7% |
| painted prior, nothing held (vs A E) | 0.9% |
| low A + E, settled | 73.9% |

_Left rough:_ Every constant is the spec's or my guess, not V8's, and nobody has listened yet. A painted prior shapes where the clicks land but not how long they last, so with nothing held it still sounds like clicks; whether the prior's own peaks should lengthen grains is a design question I left open.

_Next moves named:_ Carry the engine into an RNBO codebox: Poisson onsets, a voice pool, up to 16 notes as evidence, the prior in a buffer. Check it against bayes_engine.js sample for sample, the way the Neural Granular Synthesis crowd was checked. · Try letting the painted prior's own peaks lengthen grains, so a composed resting cloud can be tonal before any note is held, and make an A/B against this take.
<sub>`bgs-steward-002` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

_Nothing made yet — the first shipped thing will open the trail._
<!-- scroll:making:end -->
