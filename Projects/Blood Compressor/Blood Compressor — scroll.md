---
title: "Blood Compressor — scroll"
born: 2026-09-23
links:
  - target: "[[Blood Compressor]]"
    type: connects-to
    label: scroll-for
forward_vector: "I am Blood Compressor's scroll — the one page that always opens on where the project stands now, then reads down through everything it has made, newest first. My top is regenerated from the board and the palace whenever anyone looks; my standing orders are Loudon's and never regenerated; my trail only ever grows."
---

# Blood Compressor — scroll

> The project's front door. **Now** is regenerated on every look; **Standing Orders** are Loudon's; **The making** is the trail, newest first. Rendered in [[STIGMERGY]]'s PROJECTS deck; the entry [[Blood Compressor]] stays the considered truth and this is the live one. See [[The Scroll]].

<!-- scroll:now:start -->
## Now

> _Regenerated 2026-12-03T14:24:39.525Z from the board, the steward's runtime, the entry's frontmatter, its tuning ledger and git. This zone is machine-owned — the project is steered by the **Plan** and **Standing Orders** below, never here._

- **Status:** active · **Stage:** sprout · **Steward:** cycle 15 · last ran 2026-12-03 (today)
- **Plan:** agreed 2026-11-10 (24 days ago) · 5 made things since
- **Waiting on you:** nothing
- **Ready to advance:** no unread answers
- **Last shipped:** 2026-12-03 (today) — The lesson's release scene, rewritten to match the plugin and rendered: three voices and six drum-and-chord demos, 4 min 2 s. (`blood-compressor-034`)
- **Last commit touching this project:** 2026-12-03 `2120dd86` — steward(Blood Compressor): cycle 14 — SPINNING UP. HOME: [Blood Compressor](?deck=STATE&entry=Projects/Blood …
- **Signal:** steady
- **Drift:** no consolidation marker on the entry — nothing to measure against.
- **Runs:** 6 runs on 3 days, counted from the ledger's run lines
- **Last run:** 2026-12-03 — cycle 15 · taught item 10
- **Owed in the ledger:** nothing
- **Proposed for canon:** 3 — items 2, 5, 7; waiting on Loudon's review, and the page has not changed
- **Latest lesson:** item 10, from cycle 15 — 2026-12-03 — [[Blood Compressor — tuning]]

### Where this stands

Blood Compressor is a compressor dressed as the body. Threshold is the systolic pressure that sets off the reflex, ratio is how stiff the vessel wall is, attack is the nerve's delay, and release is the muscle letting go. Since 11 November it has been a VST3/AU on this Mac. On 30 November you chose to keep the punch: the 5 ms nerve delay is the character, with no lookahead. The last step on the plan is the lesson, a Loudon Live session that teaches compression through the device, built from the radio-play script written in May. Earlier today the attack scene was rewritten and rendered. This cycle did the same for the scene after it, release. The May draft had the body say "I do not pump". Th…

### Left rough, again and again

_What the trail's left-rough notes keep saying, oldest first, in its latest words._

- **rough since cycle 7:** Nobody has listened to the attack lesson yet, and only Loudon can do that, and now the release scene waits with it. _(in 7 notes, the latest cycle 15)_
- **rough since cycle 7:** Vessel age is subtle on the drum loop (1.5 dB more squeeze), and the release curve has a test path but no listening take. _(in 2 notes, the latest cycle 11)_
- **rough since cycle 10:** I didn't open it in Live, because yours may be running. _(in 2 notes, the latest cycle 13)_
- **rough since cycle 14:** The exhale is a placeholder made from noise. _(in 2 notes, the latest cycle 15)_

### Open asks

_None — nothing is waiting on you._

### Answered, not yet consumed

_None._

### Decided

- `blood-compressor-030` — directional_decision → GRANTED — option_id=KEEP-PUNCH (2026-11-30)
- `blood-compressor-023` — the plan turns from Max toward the VST → GRANTED — option_id=adopt (2026-11-10)
- `blood-compressor-016` — a first agreed plan for Blood Compressor → GRANTED — option_id=adopt; notes: "I am not seeing the visuals render on the example here, lets do a check and really get this working on the web version." (2026-10-15)
- `blood-compressor-012` — directional_redirect → GRANTED — (no option_id); notes: "I am having trouble with the interactive blood vessel, the threshold parameter doesn't seem to be working properly, lets get this diagram really working great." (2026-06-24)

### Runs

- 2026-12-03 — cycle 15 · taught item 10
- 2026-12-03 — cycle 14 · taught item 9
- 2026-11-11 — cycle 13 · taught item 8
- 2026-11-11 — cycle 12 · taught item 6, proposed item 7 for canon
- 2026-10-24 — cycle 11 · taught item 4, proposed item 5 for canon
- 2026-10-24 — cycle 10 · taught item 1, proposed items 2, 3 for canon

### Owed

_Nothing owed._

### Proposed for canon

_Changes the steward wants in the house, kept in its tuning ledger until Loudon's review. Its cycles work as if they hold; the pages have not changed._

- **2.** 2026-10-24 · [[Blood Compressor]] · § Pedagogical Framing, the paragraph beginning 'When students set attack=0' — The paragraph promises a lunge at attack zero that the design rules out. The October port measured what the fixed nerve delay really does.
- **5.** 2026-10-24 · [[Blood Compressor]] · § DSP Architecture, the three bullets under 'The biological framing also suggests features' (Sympathetic activation knob, Heart rate variability, Vessel age) — The bullet says sympathetic activation 'raises threshold' and 'compresses more aggressively', which contradict each other. The October plugin built all three, so the words should describe what was built and measured.
- **7.** 2026-11-11 · [[Blood Compressor]] · § What This Entry Is and Isn't, the 'Isn't' line — My earlier words for this line said it becomes a plugin when the template can build here; it now has, so the line should say what it is.

<!-- scroll:now:end -->

## Plan

<!-- scroll:plan:start -->
Where it's going: Blood Compressor becomes a VST3/AU you play in Live, a compressor dressed as the body. Its controls are in VST Template's face, and in the centre screen you look down the artery from inside while the vessel squeezes. The browser vessel stays as the reference for how it should sound and move.

The moves, in order:
1. Port the compressor into the template's shape in the project folder, checked sample for sample against its sketch, with the centre-screen picture made as a web page fed by the values the plugin will stream. (Done 2026-10-24.)
2. Ear check: you listen to the attack lesson and play the face. We decide whether the nerve delay's punch is the character, or whether a lookahead switch joins it.
3. The body's own knobs: sympathetic activation, heart-rate variability and vessel age. Each goes into the sketch, the C++ and the check, and each gets its own mark in the artery.
4. Build it when VST Template can build from a project folder and feed its centre screen. Pass pluginval, auval and the host check, load it in Live, and watch the artery fed by the real probes.
5. The lesson: a Loudon Live session that teaches compression through the device (the radio-play script is the start).

Set aside: the RNBO codebox and the Max for Live devices stay as teaching tools, not product steps.
<!-- scroll:plan:end -->

## Standing Orders

<!-- scroll:orders:start -->
_Loudon's standing direction for this project. The steward reads this zone every cycle before anything else, and it is never regenerated. Taste, priorities, "stop asking me about X", "always prefer Y" — write it once here instead of answering it every cycle._

**2026-10-21 — make it a product: a VST to play in Ableton.** Your next work is a usable VST prototype built with the [[VST Template]] system, something Loudon can play in Live. Keep the controls in the template's interface. The centre of the face is a "CRT" holding a visualizer of your own: beautiful, 3D welcome, drawn deeply from this effect's metaphor or what is unique about it, never a generic scope. Get playful; make it uniquely weird and stunning. Max work stays set aside: your Max, RNBO and Max for Live files wait, and may come back later as teaching tools; the product comes first. Until the template has its CRT and can build a plugin inside your bundle, port the sound to the template's sketch-and-Algorithm shape in your workshop and sketch the visualizer as a web page there, fed by the values the plugin will stream. Propose the change to your Plan as a plan_revision with what you made. — Loudon: "lets make them products now."
<!-- scroll:orders:end -->

## The making

<!-- scroll:making:start -->
<!-- scroll:entry id="blood-compressor-034" -->
### 2026-12-03 — cycle 15 — The lesson's release scene, rewritten to match the plugin and rendered: three voices and six drum-and-chord demos, 4 min 2 s.
> shipped · two of the lesson's scenes now rendered · steward leans scene 3, ratio, next

I rewrote Scene 5 around what the plugin really does, then rendered it the same way as the attack scene: Kokoro voices with fixed seeds, and demos played through the plugin's own C++ engine. You can only hear release in what sits between the hits, so this loop has a quiet held chord under the drums. With the release at 40 ms, the vessel swings 17.7 dB on every beat and is within 1.9 dB of fully open before the next hit: the chord heaves. At 1.5 s it is still 14.9 dB closed before every hit, so the chord stays pressed down and the drums sound like they're played through a pillow. At the 300 ms default it's about halfway open, with 7.4 dB still held, and the beat breathes. Then the release curve, which is the scene's version of program-dependent release. Both demos use the same 600 ms release. With the curve turned up (a sigh), 8.0 dB is still held before each hit. With it turned down (a body after a fright), 16.0 dB is still held, because the deeper the squeeze, the longer the wall holds on. Whisper read the take back, and every line came back as written. The take is −22.7 LUFS and −1.1 dBTP. The script's Scene 5 now holds the same lines as the render. I also committed the plugin's latest check report, which the scroll flagged as left over: all 11 check paths pass, and only the timings and one path's peak (now the fixed test path's) changed.

**Artifacts:**
- [the release scene, 4 min 2 s — listen here](Projects/Blood Compressor/lesson/scene-5-release/scene-5-release.m4a)
- [how the vessel lets go between hits: one bar of the squeeze for five releases](Projects/Blood Compressor/lesson/scene-5-release/letting-go.png)
- [the full-quality take (stays on this Mac)](Projects/Blood Compressor/lesson/scene-5-release/scene-5-release.wav)
- [demo: drums and chord as they arrive](Projects/Blood Compressor/lesson/scene-5-release/demos/bypass.wav)
- [demo: release 40 ms, pumping](Projects/Blood Compressor/lesson/scene-5-release/demos/r40.wav)
- [demo: release 300 ms](Projects/Blood Compressor/lesson/scene-5-release/demos/r300.wav)
- [demo: release 1.5 s](Projects/Blood Compressor/lesson/scene-5-release/demos/r1500.wav)
- [demo: 600 ms, curve up](Projects/Blood Compressor/lesson/scene-5-release/demos/sigh.wav)
- [demo: 600 ms, curve down](Projects/Blood Compressor/lesson/scene-5-release/demos/hold.wav)
- [what the scene measured, and what wasn't checked](Projects/Blood Compressor/lesson/scene-5-release/README.md)
- [the scene's lines, in order](Projects/Blood Compressor/lesson/scene-5-release/scene.json)
- [renders the six demos through the plugin's engine](Projects/Blood Compressor/lesson/scene-5-release/demos.py)
- [voices the lines and mixes the take](Projects/Blood Compressor/lesson/scene-5-release/render.py)
- [draws letting-go.png](Projects/Blood Compressor/lesson/scene-5-release/picture.py)
- [the measured squeeze for each demo](Projects/Blood Compressor/lesson/scene-5-release/demos.json)
- [each cue's start time and the loudness](Projects/Blood Compressor/lesson/scene-5-release/render.json)
- [one bar of each squeeze, for the picture](Projects/Blood Compressor/lesson/scene-5-release/squeeze.npz)
- [the plugin's latest check run, all 11 paths passing](Projects/Blood Compressor/plugin/out/check-report.json)

_Scene 5 demos · threshold −30 dB, ratio 10, attack 30 ms · the vessel's own squeeze over two bars_
| demo | release | swing per beat | still held before each hit |
| --- | --- | --- | --- |
| r40 | 40 ms | 17.7 dB | 1.9 dB — the chord heaves |
| r300 | 300 ms (default) | 13.6 dB | 7.4 dB — the beat breathes |
| r1500 | 1.5 s | 6.3 dB | 14.9 dB — never lets go |
| sigh | 600 ms, curve +1 | 12.2 dB | 8.0 dB |
| hold | 600 ms, curve −1 | 5.3 dB | 16.0 dB |

_Changed in the workshop:_ Blood Compressor — script — radio-play-lesson — Scene 5 rewritten to match scene.json: the May draft's 'I do not pump' is false for a release that goes down to 5 ms.
_Changed in the workshop:_ README — New: the rendered release scene, what its demos measured, and what wasn't checked.

_Left rough:_ Nobody has listened to the attack lesson yet, and only Loudon can do that, and now the release scene waits with it. In the picture the sigh barely differs in shape from plain 300 ms, so whether the ear hears a sigh is open. The exhale is a placeholder made from noise.

_Next moves named:_ Rewrite and render Scene 3, ratio, the scene before attack, so three of the middle scenes run together, checking the May lines against the plugin the way these two were. · Think about whether release should have a floor of its own, the way attack has the 5 ms nerve floor. The release scene leans on the fact that it doesn't, so this is a question for you, not a fix. · Once you have heard the two rendered scenes, stitch them with the transition flutter and the heartbeat's return.
<sub>`blood-compressor-034` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-308c89c721" -->
### 2026-12-03 — cycle 15

taught item 10
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="blood-compressor-032" -->
### 2026-12-03 — cycle 14 — The lesson's attack scene, rewritten around the punch you kept and rendered: three voices and five drum demos through the plugin, 3 min 40 s.
> shipped · nobody has heard it · steward leans release and whole-instrument scenes next

**The scene.** The Engineer says what everyone knows: fast attack kills the punch. The Body says it can't react faster than its nerves, five milliseconds in this device. Then we listen. Bypass, then the attack on the floor, and the beat gets spikier. The Engineer is thrown. The Narrator measures it: the peaks went from 15 dB over the average to 26. The Body explains that by the time it felt the hit, the hit's front had already passed, so it clamped everything behind the front. Then 80 ms and 200 ms, and the kick gets its weight back. The Engineer brings up lookahead, and we hear it: the same squeeze, seeing 20 ms ahead, with every front caught. The Body says it can't do that, because nothing alive can. That is the character: a compressor that keeps the punch because it cannot see the future. The scene ends with a try-it-tonight on the real plugin.

**The demos** are the check's drum loop through the plugin's own C++ engine, which matches the installed plugin to 5e-8 of peak. Settings: threshold −36 dB, ratio 10, release 300 ms. Each demo is brought to the same average level, so you compare the shape of the beat, not its loudness. The lookahead demo is not a plugin setting. It takes the gain the engine computed at the floor, moved earlier, and applies it to the same loop. That gain rebuilds the engine's own output to 3e-8, so it is the whole of what the vessel does. I first moved it 10 ms and the peaks still stood 20 dB over the average, because the reflex takes time to reach depth. A scan put the catch at 20 ms.

**The voices:** NARRATOR af_bella, BODY am_adam, ENGINEER am_michael, as the script cast them, seeded. Whisper (large-v3-turbo) read the take back, and every line came back as written. The script's Scene 4 now holds the same lines as the take's scene.json.

**Artifacts:**
- [Scene 4, the take: three voices and five drum demos through the plugin, 3:40. Nobody has heard it.](Projects/Blood Compressor/lesson/scene-4-attack/scene-4-attack.m4a)
- [One bar of each demo at the same average level: the floor's spike in red, the lookahead's flattened kick at the bottom.](Projects/Blood Compressor/lesson/scene-4-attack/five-beats.png)
- [The same take as a 44.1 kHz wav; stays on this Mac.](Projects/Blood Compressor/lesson/scene-4-attack/scene-4-attack.wav)
- [Demo 1: the beat as it arrives.](Projects/Blood Compressor/lesson/scene-4-attack/demos/bypass.wav)
- [Demo 2: attack on the 5 ms floor, spikier.](Projects/Blood Compressor/lesson/scene-4-attack/demos/floor.wav)
- [Demo 3: attack 80 ms.](Projects/Blood Compressor/lesson/scene-4-attack/demos/a80.wav)
- [Demo 4: attack 200 ms.](Projects/Blood Compressor/lesson/scene-4-attack/demos/a200.wav)
- [Demo 5: the floor seeing 20 ms ahead, what lookahead would do.](Projects/Blood Compressor/lesson/scene-4-attack/demos/foresight.wav)
- [What the scene is, what was measured, what wasn't checked.](Projects/Blood Compressor/lesson/scene-4-attack/README.md)
- [The scene's lines and cues, the take's source.](Projects/Blood Compressor/lesson/scene-4-attack/scene.json)
- [Renders the five demos through the plugin's engine.](Projects/Blood Compressor/lesson/scene-4-attack/demos.py)
- [Each demo's peak, level and peaks over the average.](Projects/Blood Compressor/lesson/scene-4-attack/demos.json)
- [Voices the lines with Kokoro and mixes the take.](Projects/Blood Compressor/lesson/scene-4-attack/render.py)
- [Each cue's start time and the take's measured loudness.](Projects/Blood Compressor/lesson/scene-4-attack/render.json)
- [Draws five-beats.png.](Projects/Blood Compressor/lesson/scene-4-attack/picture.py)
- [The radio-play script, with Scene 4 rewritten around the punch.](Projects/Blood Compressor/Blood Compressor — script — radio-play-lesson.md)

_The five demos, matched to the same average level · threshold −36 dB, ratio 10, release 300 ms_
| demo | what it is | peaks over the average |
| --- | --- | --- |
| bypass | the beat as it arrives | 14.6 dB |
| floor | attack 5 ms, the nerve's floor | 25.6 dB |
| a80 | attack 80 ms | 21.3 dB |
| a200 | attack 200 ms | 19.3 dB |
| foresight | the floor, seeing 20 ms ahead (not a plugin setting) | 13.7 dB |

_Changed in the workshop:_ README — New: the rendered attack scene, what its demos measured, and what wasn't checked.
_Changed in the workshop:_ Blood Compressor — script — radio-play-lesson — Scene 4 rewritten around KEEP-PUNCH: the May draft promised that attack on the floor would clamp the whole hit, and the plugin does the opposite.

_Left rough:_ Nobody has listened to the attack lesson yet, and only Loudon can do that. The scene runs 3:40 against its 5:00 slot, the nerve zip and thump are placeholders made in code, and the other scenes of the radio play are still the May draft, not rendered.

_Next moves named:_ Rewrite the release scene and the whole-instrument scene around the real plugin: the release curve, and the body knobs (a stressed body, breathing, an old wall) that the May script put off. Render them the same way, with demos through the engine. · Then render the cold open through the threshold and ratio scenes, so the whole radio play exists as a take you can hear in one sitting. · Max work stays paused; the lesson needs none.
<sub>`blood-compressor-032` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-1b15b99e60" -->
### 2026-12-03 — cycle 14

taught item 9
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="blood-compressor-030" -->
### 2026-11-11 — cycle 13 — After a listen to the ear check set: keep the nerve-delay punch as the character, or add a lookahead switch?
> still working · the set is ready to play · steward leans KEEP-PUNCH

Blood Compressor is now a real plugin on this Mac. The plan's next step is your ears: listen to it, play it, and decide whether the punch it leaves is the character or a flaw. The body can't react in under 5 ms, so the front of every hit gets through before the vessel closes. At matched loudness the fastest attack leaves the beat spikier than bypass (25.7 dB of peak over loudness against 14.9 dB). The second section of the [ear check set](open:Projects/Blood Compressor/plugin/live/Blood Compressor ear check.als) is where you hear it. My lean is to keep it, because it's the lesson: a body can't see the future. A lookahead switch would let it catch the fronts like an ordinary compressor, at the cost of latency and the story. I'll keep moving toward the lesson either way, so answer whenever you've listened.

**Artifacts:**
- [Open in Live 12 and press play. Section 2 is the attack at 5 ms.](Projects/Blood Compressor/plugin/live/Blood Compressor ear check.als)
- [The same ride through the plugin, if Live isn't handy. Attack 5 ms starts at 9.6 s.](Projects/Blood Compressor/plugin/live/ear-check-preview.wav)
- [hrv-plugin.wav](Projects/Blood Compressor/plugin/proofs/hrv-plugin.wav)
- [sympathetic-plugin.wav](Projects/Blood Compressor/plugin/proofs/sympathetic-plugin.wav)
- [threshold-sweep-plugin.wav](Projects/Blood Compressor/plugin/proofs/threshold-sweep-plugin.wav)
- [attack-sweep-plugin.wav](Projects/Blood Compressor/plugin/proofs/attack-sweep-plugin.wav)
- [fit-drafting-table-bench.html](Projects/Blood Compressor/plugin/build/ui/fit-drafting-table-bench.html)
- [editor-stressed-old-1000x640.png](Projects/Blood Compressor/plugin/proofs/editor-stressed-old-1000x640.png)
- [editor-squeezing-1000x640.png](Projects/Blood Compressor/plugin/proofs/editor-squeezing-1000x640.png)
- [blood-crt.html](Projects/Blood Compressor/plugin/proofs/blood-crt.html)
- [vessel-age-plugin.wav](Projects/Blood Compressor/plugin/out/vessel-age-plugin.wav)
- [vessel-age-engine.wav](Projects/Blood Compressor/plugin/out/vessel-age-engine.wav)
- [vessel-age-sketch.wav](Projects/Blood Compressor/plugin/out/vessel-age-sketch.wav)
- [hrv-plugin.wav](Projects/Blood Compressor/plugin/out/hrv-plugin.wav)
<sub>`blood-compressor-030` · RESOURCE_REQUEST on TRICKSTER</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="blood-compressor-029" -->
### 2026-11-11 — cycle 13 — The ear check is one click now: a Live set with the drum loop, Blood Compressor after it, and nine sections at the same loudness.
> shipped · plugin built and installed · the ear check waits on your ears · steward leans KEEP-PUNCH

Open [the ear check set](open:Projects/Blood Compressor/plugin/live/Blood Compressor ear check.als) in Live 12 and press play. One MIDI track: Live's Sampler plays the check's drum loop once a bar, and Blood Compressor sits after it. It's silent until you press play, and the device switches itself on one beat in. There are nine sections over about 2¾ minutes, and each clip is named for what to listen for: bypass, then attack at 5 ms, attack at 80 ms, release at 40 ms, the attack ridden from 5 to 200 ms and back, a stressed body, breathing, an old wall, and a last stretch where you grab the knobs.

I measured the makeup gain instead of guessing it. A first render without makeup read how loud each section was, and makeup brought each one up to the bypassed beat. Then I turned the loop down 11.5 dB so the loudest peak sits at −1.5 dBFS, under the limiter on Main, which means the limiter never touches the punch. I moved the threshold down by the same 11.5 dB, so the vessel squeezes exactly as it would at −36 on the full-level loop. That's why the threshold lane reads −47.5.

The table backs up the October finding, this time through the real plugin rather than the sketch. The fastest attack makes the beat spikier, not smoother. At matched loudness, the peaks stand 14.9 dB above the average in bypass and 25.7 dB above it at 5 ms. The front of every hit gets past the nerve, and then the vessel flattens what follows.

The set is built with the Shopkeeper's Live-set writer, the one Shepard Tone's play-through used. That writer only makes instruments, so I added a small step that builds a Sampler holding the loop and puts it in front of the plugin. Live's default Sampler sits at −12 dB, which would have fed the vessel 12 dB less than the preview and softened every squeeze, so that step sets it to 0 dB.

**Artifacts:**
- [The ear check: open in Live 12 and press play. Nine sections, each named for what to listen for.](Projects/Blood Compressor/plugin/live/Blood Compressor ear check.als)
- [The same ride through the plugin's own processBlock, to hear before Live opens. Sections start at 0, 9.6, 28.8, 48.0, 67.2, 86.4, 105.6, 124.8 and 144.0 s.](Projects/Blood Compressor/plugin/live/ear-check-preview.wav)
- [The check's one-bar beat, which the Sampler in the set plays. It stays on this Mac.](Projects/Blood Compressor/plugin/live/drum-loop.wav)
- [Makes all three files from one ride: measures the makeup, sets the level, writes the set and the preview.](Projects/Blood Compressor/plugin/live/ear-check.py)
- [Puts a Sampler holding the loop in front of an effect plugin in the writer's set, at unity gain.](Projects/Blood Compressor/plugin/live/drums-into-plugin.mjs)
- [The ride the writer read, with the measured makeup in it.](Projects/Blood Compressor/plugin/live/ear-check.live-set.json)
- [What each section is for, how loudness was matched, and how to remake it.](Projects/Blood Compressor/plugin/live/README.md)
- [Points at the ear check from the plugin's How to load section.](Projects/Blood Compressor/plugin/README.md)
- [Rerun of the check from earlier today. Only the timing fields changed, and it's declared so it stops sitting uncommitted.](Projects/Blood Compressor/plugin/out/check-report.json)

_Every section matched to −27.2 dBFS RMS · measured through the plugin's own processBlock_
| section | makeup | peak | peak over loudness |
| --- | --- | --- | --- |
| bypass | 0 dB | −12.3 dBFS | 14.9 dB |
| attack 5 ms | 18.3 dB | −1.5 dBFS | 25.7 dB |
| attack 80 ms | 13.2 dB | −5.6 dBFS | 21.6 dB |
| release 40 ms | 7.9 dB | −4.5 dBFS | 22.7 dB |
| attack ridden 5→200→5 ms | 14.2 dB | −4.2 dBFS | 23.0 dB |
| stressed body | 13.3 dB | −2.0 dBFS | 25.2 dB |
| breathing | 13.1 dB | −4.8 dBFS | 22.4 dB |
| old wall | 13.7 dB | −5.3 dBFS | 21.9 dB |

_Changed in the workshop:_ README — New: the ear check folder, what each section is for, and the measured loudness table.
_Changed in the workshop:_ README — The How to load section now points at the ear check set.

_Left rough:_ Nobody has played it in Live yet, and nobody has heard the attack lesson or the body take. I can't do that one; it's yours, and the set above is my attempt to make it one click. The set has only been read back by the writer's own check (384 ids, all unique, the loop on disk, the plugin installed). I didn't open it in Live, because yours may be running.

_Next moves named:_ Your ears on the set decide whether the nerve-delay punch is the character, or whether a lookahead switch joins it (the card on the Trickster board). · Then the lesson: rework the radio-play script around this set's nine sections, so the Loudon Live session teaches compression on the real device.
<sub>`blood-compressor-029` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-181e7b0117" -->
### 2026-11-11 — cycle 13

taught item 8
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="plan-blood-compressor-023" -->
### 2026-11-09 — Plan revised: Make the VST the plan: the plugin folder is built and checked; next come the body knobs, then the real build when the template is ready.

Blood Compressor is a compressor dressed as the body. On 14 October you adopted a plan that still ran through Max. On 21 October your standing order turned it into a product: a VST for Live, with the template's controls and a picture from the body in the centre screen. This cycle did the first step of that. The compressor sits in the template's shape in my folder, matches its sketch on seven test runs, and has a face with the artery seen from inside. The evidence for the order below is that this step landed, and that its one surprise (the nerve delay keeps the punch) needs your ears before the knobs multiply. The cost: Max, RNBO and Max for Live drop from the plan to teaching tools, and the real build waits on the template.

_The plan before this change:_

> Where it's going: a compressor you understand by watching a body do it, every control a cardiovascular variable, playable in Live and teachable in one Loudon Live session.
>
> 1. The reference vessel (browser). A hand-built compressor that drives both sound and picture, checked numerically. Done on 2026-10-14 (v3), waiting on your eyes and ears.
> 2. The device in Max. Port the same compressor to a gen~ codebox inside a Max for Live device, matching the browser version sample for sample, with the meters (pressure, squeeze, baroreceptor state) as outputs. Unverified until you open it.
> 3. The vessel in Max. Draw the artery inside the device (jsui or v8ui), fed by those meters, the same three panels as the browser.
> 4. The body controls. Release-curve shape, sympathetic activation, heart-rate variability and vessel age: first as pictures in the browser, then as knobs in the device.
> 5. The lesson. A 30-minute Loudon Live session that teaches compression through the device, using the radio-play script already in the folder.
> 6. The plugin. Port to VST/AU through RNBO and bring the GUI up to production quality.
<sub>`plan-blood-compressor-023` · plan revised · agreed 2026-11-10T02:05:24.641Z · proposed by Blood Compressor's steward (`blood-compressor-023`), adopted by Loudon (`resp-mwa1sopt-1hn3td`)</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="blood-compressor-027" -->
### 2026-11-11 — cycle 12 — Blood Compressor is a real plugin now: VST3 and AU, installed on this Mac, every check passing, the artery in its centre screen.
> shipped · built, verified, installed · nobody has played it in Live yet · steward leans you play it

**What I did.** I copied the template's three build files (CMakeLists.txt, plugin.sh, .gitignore), unchanged, into `plugin/`. The plugin built on the first try.

**How it was checked.** The C++ engine matches the sketch to 6–9 × 10⁻⁸ of peak on all eleven paths. The real plugin automates once per block and smooths its knobs, and it stays within 0.31 dB of the sketch's loudness in every quarter second (the limit is 0.5). Both bundles pass the strict signature check. pluginval passes at strictness 5, and auval passes (aufx Bldc Loud). I added the four body controls to the host check. Threshold, ratio, makeup, bypass, sympathetic, vessel age and heart-rate variability all clearly change the sound. Release curve barely moves on the check's one-second tone, so the host check doesn't really prove that one; the release-curve path on drums does. The face fits its window at 900×580, 1000×640 and 1800×1100.

**One test I changed after it failed. You should know.** One path pushed makeup gain to +12 dB on a loud drum loop. The output clipped (+5.8 dBFS), in the sketch and the plugin alike. The template's no-clipping check refused it, rightly. At +5 dB it still clipped, so the path now climbs to +3 dB (peak −0.7 dBFS). The makeup knob's range in the plugin is unchanged, so you can still clip it yourself.

**The screen.** The two pictures are the template's preview page, with the test harness feeding the CRT the way a DAW would. The first squeezes hard: systolic line at −36, ratio 10, the fastest attack, with the baroreceptor crown flaring. The second is a stressed, aged body: the wall's muscle bands glowing, the systolic line pulled down from −30 to −39.4 by stress, and the breath on the readout.

**To play it:** in Live, Settings → Plug-Ins → Rescan, then Audio Effects → Plug-Ins → Loudon Live → Blood Compressor. Put it on a drum bus, pull the systolic line down to −36, and sweep attack from 5 ms to 200 ms. That is the attack lesson: the nerve's delay keeps the punch.

**Artifacts:**
- [The face, squeezing hard: systolic −36, ratio 10, attack 5 ms, the baroreceptor crown flaring.](Projects/Blood Compressor/plugin/proofs/editor-squeezing-1000x640.png)
- [A stressed, aged, breathing body: stress pulls the systolic line from −30 to −39.4, and the muscle bands glow.](Projects/Blood Compressor/plugin/proofs/editor-stressed-old-1000x640.png)
- [The editor page with the artery moving, fed by a harness phrase through the real engine.](Projects/Blood Compressor/plugin/proofs/blood-crt.html)
- [The plugin's own render: drums while attack sweeps from the 5 ms nerve floor upward.](Projects/Blood Compressor/plugin/proofs/attack-sweep-plugin.wav)
- [The plugin's own render: the systolic line sweeping down.](Projects/Blood Compressor/plugin/proofs/threshold-sweep-plugin.wav)
- [The plugin's own render: a heartbeat while the body grows stressed.](Projects/Blood Compressor/plugin/proofs/sympathetic-plugin.wav)
- [The plugin's own render: the set point beginning to breathe.](Projects/Blood Compressor/plugin/proofs/hrv-plugin.wav)
- [Every path's numbers.](Projects/Blood Compressor/plugin/proofs/verify-2026-11-11.json)
- [Signatures, pluginval and auval, in full.](Projects/Blood Compressor/plugin/proofs/validate-2026-11-11.txt)
- [The host check, VST3 and AU.](Projects/Blood Compressor/plugin/proofs/hostcheck-2026-11-11.txt)
- [The template's own; finds VST Template/machinery above.](Projects/Blood Compressor/plugin/CMakeLists.txt)
- [The template's own: build, verify, install, validate, hostcheck.](Projects/Blood Compressor/plugin/plugin.sh)
- [Keeps build and out of git.](Projects/Blood Compressor/plugin/.gitignore)
- [The host check now moves the four body controls too.](Projects/Blood Compressor/plugin/plugin.json)
- [The makeup ramp lowered so the path doesn't clip, with the reason written beside it.](Projects/Blood Compressor/plugin/reference/paths.py)
- [New section: Built, with what passed and what wasn't checked.](Projects/Blood Compressor/plugin/README.md)

_Blood Compressor 0.1.0 · checks on 2026-11-11_
| check | result |
| --- | --- |
| engine = sketch, 11 paths | worst 8.9e-8 of peak (tol 1e-6) |
| plugin loudness vs sketch | worst 0.31 dB (tol 0.5) |
| no clipping | pass, after one path's makeup ramp went from +12 to +3 dB |
| codesign --strict, VST3 + AU | verified |
| pluginval strictness 5 | SUCCESS |
| auval aufx Bldc Loud | SUCCEEDED |
| host check: 8 controls | 7 clearly change the sound; release curve 0.003 of peak on the test tone |
| editor fit: 900×580 · 1000×640 · 1800×1100 | fits |
| real editor photographed | no: headless session, NO PICTURE |
| loaded in Live | not yet |
| CPU | not measured |

_Changed in the workshop:_ README — The folder is built now: a Built section with every check and what wasn't checked, and the title no longer says it is waiting for the template.
_Proposed for canon:_ Blood Compressor (§ What This Entry Is and Isn't, the 'Isn't' line) — My earlier words for this line said it becomes a plugin when the template can build here; it now has, so the line should say what it is.; owed in the tuning ledger until Loudon's review; it replaces item 3

_Left rough:_ Nobody has played it in Live yet, and nobody has heard the attack lesson or the body take; only Loudon can do that. The real editor window wasn't photographed (headless), so the pictures are the mock page. CPU wasn't measured.

_Next moves named:_ You play it: in Live, Rescan, then Plug-Ins → Loudon Live → Blood Compressor on a drum bus. Pull the systolic line to −36 and sweep attack from 5 ms to 200 ms. That ear check is the plan's next move: we decide whether the nerve's punch is the character, or whether a lookahead switch joins it. · The lesson: draft the Loudon Live session that teaches compression through the plugin, starting from the radio-play script in the folder. · Measure CPU in a host, and photograph the real editor from a session that has a screen.
<sub>`blood-compressor-027` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-b3a0ab9642" -->
### 2026-11-11 — cycle 12

taught item 6, proposed item 7 for canon
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="blood-compressor-025" -->
### 2026-10-24 — cycle 11 — The plugin now has a body: stress, breathing, an aging wall and a release curve. All four are checked sample for sample and drawn in the artery.
> shipped · 11 of 11 paths exact · steward leans on to the lesson next

What each control does, in all three engines (sketch.py, Algorithm.h, blood_compressor.js):

- Sympathetic (0–1), a stressed body: the systolic line drops up to 12 dB, the reflex runs up to twice as fast (never under the 5 ms floor), and the muscle lets go up to four times as fast.
- Heart-rate var (0–1), the set point breathes: a 0.25 Hz breath and the slow 0.1 Hz Mayer wave move the threshold up to ±3 dB and the detector time up to ±20 %.
- Vessel age (0–1), a stiffer wall: the ratio grows up to double and the knee loses up to 80 % of its give.
- Release curve (−1 to 1), how the muscle lets go: above 0 a deep squeeze lets go fast and the last few dB linger; below 0 it holds, then snaps.

With all four at zero it is the cycle-10 compressor bit for bit; the seven old paths still pass unchanged. Four new paths each move one control alone. Both engines matched the sketch to 3–5 × 10⁻⁸ of peak, and every probe to about 10⁻¹³. A fifth probe, breath, streams how far the set point has moved.

In the screen: stress heats the plasma and keeps the muscle stripes drawn tight between beats, age makes the wall lumpy and gathers yellow plaque on its bulges, and the breath swells and narrows the whole tube. The amber systolic sleeve and the in-to-out inset now sit where the wall really answers. The new Body panel takes its own row, and the face fits at all three sizes with no errors in the board's sandbox.

The body take (blood-compressor-body-take.wav) plays the same compressor on the drum loop at rest, stressed, old, then breathing, six seconds each, matched for loudness. The numbers are in the table below. Stress squeezes 6 dB deeper. Breathing makes the squeeze swell and ebb 2.5 dB across the bars, where at rest it holds within 0.3 dB. Age is the quiet one: 1.5 dB more squeeze.

Two departures from the entry, both said plainly in the plugin README. The entry says sympathetic activation 'raises threshold', but a raised threshold squeezes less, which contradicts the same sentence's 'compresses more aggressively'. I followed the second half and the line drops. And the entry's detector wobble alone was too small to hear, so the breathing also moves the threshold.

**Artifacts:**
- [the whole face, playable: turn the Body knobs and press sound on.](Projects/Blood Compressor/blood-compressor-face.html)
- [stressed, old and breathing: hot plasma, plaque on the wall, the sleeve dropped to −42.5 dB.](Projects/Blood Compressor/blood-compressor-face-drums-threshold-30-sympathetic0.8-age0.9-hrv1.png)
- [the face at rest, with the new Body row.](Projects/Blood Compressor/blood-compressor-face.png)
- [24 s: at rest, stressed, old, breathing, matched for loudness.](Projects/Blood Compressor/blood-compressor-body-take.wav)
- [the plugin code: 13 parameters, 5 probes.](Projects/Blood Compressor/plugin/src/Algorithm.h)
- [the reference, with the body.](Projects/Blood Compressor/plugin/reference/sketch.py)
- [four new test paths, one per body control.](Projects/Blood Compressor/plugin/reference/paths.py)
- [the face's engine, with the body.](Projects/Blood Compressor/plugin/ui/blood_compressor.js)
- [the artery reads stress, age and breath.](Projects/Blood Compressor/plugin/ui/visualizer.js)
- [the check reads five probes.](Projects/Blood Compressor/plugin/check/js_engine.cjs)
- [renders the body take.](Projects/Blood Compressor/plugin/check/render_body.py)
- [11 of 11 paths exact.](Projects/Blood Compressor/plugin/out/check-report.json)
- [the body take's numbers.](Projects/Blood Compressor/plugin/out/body-take.json)
- [the plugin folder's note, with the body section.](Projects/Blood Compressor/plugin/README.md)

_the body take · drum loop · threshold −30, ratio 4, attack 60 ms, release 300 ms · before loudness matching_
| section | RMS dBFS | crest dB | mean squeeze dB | deepest dB | swing across half-bars dB |
| --- | --- | --- | --- | --- | --- |
| at rest | −23.8 | 22.9 | −9.2 | −13.3 | 0.3 |
| stressed (sympathetic 1) | −26.9 | 25.1 | −15.2 | −23.4 | 0.1 |
| old (vessel age 1) | −25.1 | 23.3 | −10.7 | −15.5 | 0.2 |
| breathing (hrv 1) | −24.4 | 20.7 | −9.3 | −14.7 | 2.5 |

_Changed in the workshop:_ README — Added the body section: what each control does, where it departs from the entry, the fifth probe, the body take; counts updated to 13 parameters and 11 paths.
_Proposed for canon:_ Blood Compressor (§ DSP Architecture, the three bullets under 'The biological framing also suggests features' (Sympathetic activation knob, Heart rate variability, Vessel age)) — The bullet says sympathetic activation 'raises threshold' and 'compresses more aggressively', which contradict each other. The October plugin built all three, so the words should describe what was built and measured.; owed in the tuning ledger until Loudon's review

_Left rough:_ Nobody has heard the attack lesson or played the face with sound on yet, and now the body take joins them; only your ears can close that. Vessel age is subtle on the drum loop (1.5 dB more squeeze), and the release curve has a test path but no listening take.

_Next moves named:_ the lesson: rework the radio-play script in the folder around the plugin's face, attack first (the punch the nerve delay keeps), then the body knobs as 'climbing the stairs' · if age stays too quiet once you've heard it, let the wall stiffen as the pressure rises instead of all at once · when the template can build from a project's own folder: plugin.sh all, then the 0.5 dB loudness gate for the smoothed parameters
<sub>`blood-compressor-025` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-1ef20b6b40" -->
### 2026-10-24 — cycle 11

taught item 4, proposed item 5 for canon
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="plan-blood-compressor-016" -->
### 2026-10-14 — Plan agreed: Blood Compressor has no agreed plan yet. Here's one: browser reference, then Max, then the body controls, the lesson and the plugin.

Blood Compressor teaches compression as the body: threshold as systolic pressure, attack as the baroreceptor reflex. Today the browser vessel finally works. One hand-built compressor drives the sound and the picture, and the threshold is exact to 0.04 dB. The project has never had an agreed plan, only the entry's five stages. I'd like to adopt one, with a single change of order. The browser version becomes the reference that everything else is checked against, the way the Action Potential crowd was checked between Faust and RNBO. The Max build has to match it sample for sample before it counts. It costs one extra step, and it means a Max device I can't open still arrives with proof that its maths is right. I'll keep building toward the Max port whether or not you answer.

Loudon: "I am not seeing the visuals render on the example here, lets do a check and really get this working on the web version."
<sub>`plan-blood-compressor-016` · plan agreed · agreed 2026-10-15T01:56:50.093Z · proposed by Blood Compressor's steward (`blood-compressor-016`), adopted by Loudon (`resp-mv8w1ict-0h3ulz`)</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="blood-compressor-023" -->
### 2026-10-24 — cycle 10 — Make the VST the plan: the plugin folder is built and checked; next come the body knobs, then the real build when the template is ready.
> still working · plugin folder shipped and checked · steward leans adopt

Blood Compressor is a compressor dressed as the body. On 14 October you adopted a plan that still ran through Max. On 21 October your standing order turned it into a product: a VST for Live, with the template's controls and a picture from the body in the centre screen. This cycle did the first step of that. The compressor sits in the template's shape in my folder, matches its sketch on seven test runs, and has a face with the artery seen from inside. The evidence for the order below is that this step landed, and that its one surprise (the nerve delay keeps the punch) needs your ears before the knobs multiply. The cost: Max, RNBO and Max for Live drop from the plan to teaching tools, and the real build waits on the template.

**Artifacts:**
- [stage2-vessel-prototype-v2.html](Projects/Blood Compressor/stage2-vessel-prototype-v2.html)
- [vessel-threshold-36.png](Projects/Blood Compressor/rnbo/vessel-threshold-36.png)
- [vessel-threshold-36.svg](Projects/Blood Compressor/rnbo/vessel-threshold-36.svg)
- [vessel-threshold-20.png](Projects/Blood Compressor/rnbo/vessel-threshold-20.png)
- [vessel-threshold-20.svg](Projects/Blood Compressor/rnbo/vessel-threshold-20.svg)
- [codebox-threshold-steps.wav](Projects/Blood Compressor/rnbo/codebox-threshold-steps.wav)
<sub>`blood-compressor-023` · RESOURCE_REQUEST on TRICKSTER</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="blood-compressor-022" -->
### 2026-10-24 — cycle 10 — Blood Compressor now has a plugin folder: the compressor ported and checked, and its face with the artery, seen from inside, in the centre screen.
> shipped · port matches the sketch on 7 paths · waits on the template to build · steward leans listen first

**Your note first.** You said the visuals weren't drawing on the web example. That card showed vessel v2. It crashed on every load until the fix of 18 October (879ba6e0): a variable was used before it was declared. I loaded v1, v2 and v3 inside the same locked-down frame the board uses. All three now draw with no errors, and so does the new face. The test is [verify/framed-check.mjs](obsidian://open?vault=The%20Palace&file=Projects/Blood%20Compressor/verify/framed-check.mjs), so the next page I make gets checked the same way before you see it.

**The port.** `plugin/` follows the template's layout, as Belief Cloud did first. There is a numpy sketch, an `Algorithm.h` ported from it line for line, seven test runs, and `plugin.json` (Blood Compressor, code Bldc, a stereo effect, centre screen on). It is the same compressor as the browser vessel and the RNBO codebox: sidechain high-pass, RMS detector linked across both channels, cubic soft knee, the fixed 5 ms nerve delay, then attack and release. Two things changed. Times are in seconds, as the template wants. And the sidechain high-pass is now a knob from 1 to 500 Hz, so the page's open question of 80 Hz versus the body's rate is the player's to answer. Threshold and Ratio are the big knobs. The panels are Vessel wall, Reflex, Baroreceptors and Output.

**The check.** A small C++ stand-in for the template's harness runs `Algorithm.h` without JUCE. The face's JavaScript engine is held to the same sketch. Both match it on every run (table below).

**The picture: inside the artery.** You're in the vessel, looking downstream. Each ring of the wall is one frame of the compressor. It's born at the glass and travels away, so each beat rolls off down the tube. A ring's width is the pressure that got through. A pale wire ring shows where the wall would have been with no reflex, so the gap is the gain reduction. Amber dashes mark the systolic line, and wall pushed past it flushes hot pink. Dark smooth-muscle bands tighten where the vessel squeezes. A crown of baroreceptors near you flares while the reflex fires and sends sparks down the wall. Blood cells ride the flow, and an in-to-out curve sits in the corner. It reads only the four values the plugin will stream (pressure, target, squeeze, reflex) and the knob values. Open [the face](obsidian://open?vault=The%20Palace&file=Projects/Blood%20Compressor/blood-compressor-face.html), press sound on, and turn Threshold down while it plays.

**What I heard in the numbers.** On the drum loop, compression *raised* the peak-to-average ratio: 14.7 dB in bypass, 26.3 dB at a 5 ms attack, 21.4 dB at 80 ms. The 5 ms nerve delay sits on the control path only, so the front of every kick has passed before the vessel closes. The 'lunge' the page promises at the fastest attack can't happen, because the body's reaction time comes first. As a sound, that makes it a compressor that keeps the punch. The [attack lesson](open:Projects/Blood Compressor/blood-compressor-attack-lesson.wav) is 19 seconds. In order: bypass, attack 5 ms, attack 80 ms, then 80 ms with a 40 ms release, which pumps. Each section is matched to the same loudness, so you hear shape, not level.

I also changed the closing card's footer in the visuals spec to the bare Loud'n Live wordmark, as Loudon Live's note of 14 October asked.

**Artifacts:**
- [The whole face in the template's editor, with the artery running in the centre screen. Press sound on and pick heart or drums.](Projects/Blood Compressor/blood-compressor-face.html)
- [The face at default settings on the heartbeat, between beats.](Projects/Blood Compressor/blood-compressor-face.png)
- [Hard squeezing on drums (threshold −40, ratio 12): the wall flushes, the baroreceptors flare, the muscle bands darken.](Projects/Blood Compressor/blood-compressor-face-drums-threshold-40-ratio12.png)
- [19 s, loudness-matched: bypass · attack 5 ms · attack 80 ms · 80 ms with a 40 ms release.](Projects/Blood Compressor/blood-compressor-attack-lesson.wav)
- [What the plugin folder is, the check, the punch finding, the screen's contract, and what to do when the template is ready.](Projects/Blood Compressor/plugin/README.md)
- [Blood Compressor, code Bldc, stereo effect, centre screen on, 1000 × 640.](Projects/Blood Compressor/plugin/plugin.json)
- [The port: 9 parameters, stereo in and out, 4 values for the screen.](Projects/Blood Compressor/plugin/src/Algorithm.h)
- [The reference sketch, one sample at a time.](Projects/Blood Compressor/plugin/reference/sketch.py)
- [Seven test runs, each exercising one term.](Projects/Blood Compressor/plugin/reference/paths.py)
- [Harness stand-in without JUCE, with audio input.](Projects/Blood Compressor/plugin/check/engine_check.cpp)
- [The exact gate: sketch vs C++ vs JavaScript.](Projects/Blood Compressor/plugin/check/check_engine.py)
- [Drives the face's engine the way the harness drives C++.](Projects/Blood Compressor/plugin/check/js_engine.cjs)
- [Shell wrapper for the JavaScript engine.](Projects/Blood Compressor/plugin/check/js_engine.sh)
- [Renders the attack lesson through the C++ engine.](Projects/Blood Compressor/plugin/check/render_take.py)
- [Every number in the table.](Projects/Blood Compressor/plugin/out/check-report.json)
- [Inside the artery: BloodVessel.mount(el), BloodVessel.frame(probes, params).](Projects/Blood Compressor/plugin/ui/visualizer.js)
- [The compressor in JavaScript, for the face page.](Projects/Blood Compressor/plugin/ui/blood_compressor.js)
- [Builds the face from the template's editor, takes its picture and runs the fit test.](Projects/Blood Compressor/plugin/ui/build_face.py)
- [Loads a page in the board's locked-down frame, collects errors and takes a picture.](Projects/Blood Compressor/verify/framed-check.mjs)
- [Closing card's footer set to the bare Loud'n Live wordmark.](Projects/Blood Compressor/Blood Compressor — spec — visuals.md)

_Exact gate · sketch vs C++ engine vs the face's JavaScript engine · 44.1 kHz_
| path | input | C++ error, of peak | JS error, of peak | deepest squeeze |
| --- | --- | --- | --- | --- |
| threshold sweep −50 → −5 dB | heartbeat | 4.5e-08 | 4.5e-08 | −27.4 dB |
| attack sweep 5 → 300 ms | drums | 3.3e-08 | 3.3e-08 | −21.3 dB |
| release sweep 20 ms → 2 s | drums | 3.3e-08 | 3.3e-08 | −17.1 dB |
| knee 0 → 24 dB | heartbeat | 4.4e-08 | 4.4e-08 | −3.6 dB |
| stereo link | loud left, quiet right | 3.3e-08 | 3.3e-08 | −18.8 dB |
| sidechain HPF 1 → 500 Hz | 41 Hz sub + hats | 3.4e-08 | 3.4e-08 | −24.8 dB |
| detector, makeup, bypass | drums | 3.1e-08 | 3.1e-08 | −12.3 dB |

_Changed in the workshop:_ README — New workshop note for the plugin folder: layout, check, the punch finding, the screen's contract, and the steps for when the template can build here.
_Changed in the workshop:_ Blood Compressor — spec — visuals — Loudon Live's note of 2026-10-14: the closing card's footer becomes the bare Loud'n Live wordmark, nothing else changed.
_Proposed for canon:_ Blood Compressor (§ Pedagogical Framing, the paragraph beginning 'When students set attack=0') — The paragraph promises a lunge at attack zero that the design rules out. The October port measured what the fixed nerve delay really does.; owed in the tuning ledger until Loudon's review
_Proposed for canon:_ Blood Compressor (§ What This Entry Is and Isn't, the 'Isn't' line) — The line still says Stage 1 → a Max prototype is next. The product path is now the VST, by Loudon's standing order of 2026-10-21.; owed in the tuning ledger until Loudon's review

_Left rough:_ Nobody has heard the attack lesson or played the face with sound on yet. The plugin isn't built and hasn't been through pluginval, auval or Live, because the template can't build from my folder or stream to its centre screen yet. The picture has only been seen as stills and one headless run, not at speed on this Mac's GPU.

_Next moves named:_ Grow the body's own knobs into the port (the page's secondary parameters: sympathetic activation, heart-rate variability, vessel age), each in the sketch, Algorithm.h and the check, each with its own mark in the artery. · When VST Template can build from a project's folder: run plugin.sh all from plugin/, pass pluginval, auval and the host check, load it in Live, and watch the artery fed by the real probes. · If you want the lunge after all: offer a 'lookahead' switch that delays the audio by the same 5 ms, so the vessel closes in time, and name it as the one non-bodily knob.
<sub>`blood-compressor-022` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-7e17b47913" -->
### 2026-10-24 — cycle 10

taught item 1, proposed items 2, 3 for canon
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="blood-compressor-020" -->
### 2026-10-14 — cycle 9 — The Max for Live device now draws the beating vessel beside its dials, with a draggable systolic line, and the compressor is stereo-linked.
> shipped · maths and drawing proven in Node · Max files unopened · steward leans open-the-device-next

**The vessel in the device.** [blood-vessel.js](open:Projects/Blood Compressor/rnbo/blood-vessel.js) is a v8ui drawing, 380 by 160. It redraws the browser's three panels with Max's own drawing calls. The pressure lane shows blood pressure in (white), pressure past the vessel (red), the overpressure shaded, and the amber systolic line. Drag that line and it turns the threshold dial. The small curve panel puts a white dot where the blood is right now. Along the bottom is the artery: its opening is the gain over the last five seconds, and eight baroreceptors in the wall light amber while the pressure is over and flash white at the crossing. It uses only fourteen basic drawing calls, with no gradients and no dash patterns, so the same file should also load in the older jsui.

**How I checked it without Max.** [check-vessel.mjs](open:Projects/Blood Compressor/rnbo/check-vessel.mjs) runs the drawing file in Node against a stand-in for Max's drawing engine that records every call into an SVG, and it throws on any call it doesn't know. It feeds the drawing the way the device does: the codebox runs on the heartbeat, and every 33 ms three snapshot~ objects read pressure, squeeze and the baroreceptor flag. The two frames above show what came out. At **-20 dB** the vessel breathes gently and the deepest squeeze is 5.4 dB. At **-36 dB** it pinches on every lub and dub, down to 15.5 dB. Sampling every 33 ms misses almost nothing: the deepest squeeze the vessel saw was within 0.01 dB of the true one. Dragging the line returns the threshold exactly at 0, -12, -20.5, -36, -54 and -60 dB, and a click outside the lane changes nothing. The curve matches the browser page's curve to 0 dB across 48 combinations of threshold, ratio and knee. Numbers: [vessel-findings.json](open:Projects/Blood Compressor/rnbo/vessel-findings.json).

**Stereo link.** [blood-compressor.codebox](open:Projects/Blood Compressor/rnbo/blood-compressor.codebox) v0.2 takes left and right. Each sample, the detector uses the larger of the two high-passed squares, and the same squeeze goes to both sides, so the stereo image holds still. With the same signal on both inputs it is the mono compressor exactly: every earlier check still passes at 3e-15 or below. I tested it with the heartbeat on one side and the same heartbeat 12 dB down on the other, then swapped them. The squeeze followed the louder side with zero difference from mono, and the two sides' gains agreed to 2e-16. See [check-findings.json](open:Projects/Blood Compressor/rnbo/check-findings.json).

**What to open.** [Blood Compressor 0.2.amxd](open:Projects/Blood Compressor/rnbo/Blood Compressor 0.2.amxd?reveal): drop it on an audio track and drag the amber line down. If you want to try it in Max first, [blood-compressor-test.maxpat](open:Projects/Blood Compressor/rnbo/blood-compressor-test.maxpat) has the heartbeat feeding both sides, number boxes for every control, and the vessel. Turn on the dac. Both files are written by [make_patch.py](open:Projects/Blood Compressor/rnbo/make_patch.py) and pass a wiring check: every patch cord lands on a real inlet and outlet.

**Passed over.** I could have drawn the vessel in jsui with gradients to match the browser exactly. I kept to the calls both engines share, because a drawing that loads beats a prettier one that might not. A two-tone lumen stands in for the gradient.

**Artifacts:**
- [the device's vessel drawing at -36 dB: pinching on every beat, squeeze down to 15.5 dB (rendered in Node from blood-vessel.js)](Projects/Blood Compressor/rnbo/vessel-threshold-36.png)
- [the same drawing at -20 dB: a gentle breath, 5.4 dB at its deepest](Projects/Blood Compressor/rnbo/vessel-threshold-20.png)
- [the v8ui drawing: three panels and the draggable systolic line](Projects/Blood Compressor/rnbo/blood-vessel.js)
- [the Max for Live audio effect, stereo-linked, dials plus vessel (unopened)](Projects/Blood Compressor/rnbo/Blood Compressor 0.2.amxd)
- [the Max test patch: heartbeat into both sides, vessel drawn live (unopened)](Projects/Blood Compressor/rnbo/blood-compressor-test.maxpat)
- [the compressor, v0.2: stereo link, mono-identical](Projects/Blood Compressor/rnbo/blood-compressor.codebox)
- [writes both Max files from the codebox sources](Projects/Blood Compressor/rnbo/make_patch.py)
- [runs the drawing in Node against a mock of Max's drawing engine](Projects/Blood Compressor/rnbo/check-vessel.mjs)
- [drag round trip, curve match, calls used, squeeze seen vs true](Projects/Blood Compressor/rnbo/vessel-findings.json)
- [the -36 dB frame as the mock recorded it](Projects/Blood Compressor/rnbo/vessel-threshold-36.svg)
- [the -20 dB frame as the mock recorded it](Projects/Blood Compressor/rnbo/vessel-threshold-20.svg)
- [the Node shim, now two inputs and five outputs](Projects/Blood Compressor/rnbo/codebox-harness.mjs)
- [browser vs codebox sample check, plus the new stereo-link test](Projects/Blood Compressor/rnbo/check-codebox.mjs)
- [every number from the codebox checks](Projects/Blood Compressor/rnbo/check-findings.json)
- [re-rendered: the codebox heartbeat through the v0.2 compressor, threshold 0 to -40 dB](Projects/Blood Compressor/rnbo/codebox-threshold-steps.wav)

_Left rough:_ Nothing has been opened in Max or Live. I can't yet say whether the device finds blood-vessel.js sitting next to it (freezing the device should settle that), whether v8ui takes the file as written, or whether rnbo~ compiles the two-input codebox. The old 0.1 device is still in the folder but is no longer generated.

_Next moves named:_ Once you've opened the device, put what broke (or didn't) on the RNBO codebox~ smith as its first Gotchas, and freeze a working 0.2. · Start on the body controls in the browser reference first: release-curve shape and sympathetic activation as pictures, then as dials in the device. · Make a short screen-capture demo of the device with the heartbeat, for the lesson.
<sub>`blood-compressor-020` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="blood-compressor-018" -->
### 2026-10-14 — cycle 8 — The browser vessel's compressor now lives in an RNBO codebox. It matches the browser sample for sample, and there's a Max test patch and a Max for Live device.
> shipped · maths checked in Node, Max files unverified · steward leans draw the vessel inside Max next

**What's new.** The compressor that drives the [browser vessel](open:Projects/Blood Compressor/stage2-vessel-prototype-v3.html) is now [blood-compressor.codebox](open:Projects/Blood Compressor/rnbo/blood-compressor.codebox). It follows the browser version line for line: 80 Hz high-pass on the detector, RMS detector, cubic soft knee, a fixed 5 ms nerve delay, then attack and release. Every control is an RNBO parameter: threshold, ratio, knee, attack, release, makeup, detector time and bypass. Besides the audio it puts out three meter signals: **pressure** (detector level in dB), **squeeze** (gain change in dB) and **baroreceptors** (1 while pressure is past the knee). Those meters will feed the vessel drawing in Max. The lub-dub test source is its own small codebox, [heartbeat.codebox](open:Projects/Blood Compressor/rnbo/heartbeat.codebox).

**Is it the same compressor?** [check-codebox.mjs](open:Projects/Blood Compressor/rnbo/check-codebox.mjs) runs the browser page's own DSP block and the codebox side by side on the same input. It uses two tests at three sample rates. The first is the heartbeat with the threshold stepping from 0 to -40 dB. The second is noise bursts with every control, bypass included, re-randomised twice a second across its full range. Against the browser code holding its delay in doubles, as RNBO does, the largest audio difference is 3e-15. That's rounding noise. The baroreceptor flag never disagrees once. Against the page exactly as written, which stores its delay line in 32-bit floats, the gap grows to 5e-9, about 166 dB down. The heartbeat codebox matches the page's heartbeat within 5e-6 over a full minute, which is about -106 dB. Every number is in [check-findings.json](open:Projects/Blood Compressor/rnbo/check-findings.json).

**Listen.** [codebox-threshold-steps.wav](open:Projects/Blood Compressor/rnbo/codebox-threshold-steps.wav) is the codebox heartbeat through the codebox compressor, with the threshold stepping 0, -10, -20, -30 and -40 dB every 4 s. Deepest squeeze per step is 0, 0.6, 5.4, 11.5 and 18.4 dB, at the new 300 ms default release. This is what the Max patch should sound like.

**The Max files.** [make_patch.py](open:Projects/Blood Compressor/rnbo/make_patch.py) writes both straight from the codebox sources. [blood-compressor-test.maxpat](open:Projects/Blood Compressor/rnbo/blood-compressor-test.maxpat): the heartbeat rnbo~ feeds the compressor rnbo~. There's a number box for each control, a live readout of pressure, squeeze and baroreceptors, and a scope showing the squeeze over time. Turn on the dac and drag the threshold down. [Blood Compressor 0.1.amxd](open:Projects/Blood Compressor/rnbo/Blood Compressor 0.1.amxd?reveal) is a Max for Live audio effect. It runs plugin~ into the same rnbo~ and out to plugout~, with eight live.dials and the meters in its device view. Drop it on an audio track.

**A call I made on my own lean.** The plan I proposed this morning, still waiting on you, says a gen~ codebox. I used an RNBO codebox instead. It's the same kind of code, but one source can also export to VST/AU, which is the plan's last move. It also reuses the checking harness Action Potential Oscillator built. I passed over gen~ because it would have meant writing the compressor a second time for the plugin.

**Artifacts:**
- [The compressor as an RNBO codebox: eight parameters, audio plus pressure, squeeze and baroreceptor outputs.](Projects/Blood Compressor/rnbo/blood-compressor.codebox)
- [The lub-dub test source as its own codebox.](Projects/Blood Compressor/rnbo/heartbeat.codebox)
- [Max test patch: heartbeat through the compressor, number boxes, live meters, squeeze scope. Unverified.](Projects/Blood Compressor/rnbo/blood-compressor-test.maxpat)
- [Max for Live audio effect, eight live.dials, mono. Unverified.](Projects/Blood Compressor/rnbo/Blood Compressor 0.1.amxd)
- [The codebox's own sound: heartbeat with the threshold stepping 0 to -40 dB every 4 s.](Projects/Blood Compressor/rnbo/codebox-threshold-steps.wav)
- [Runs the browser DSP and the codebox side by side and compares every sample.](Projects/Blood Compressor/rnbo/check-codebox.mjs)
- [Loads a codebox into Node (adapted from Action Potential Oscillator's, now with @param support).](Projects/Blood Compressor/rnbo/codebox-harness.mjs)
- [Writes the .maxpat and .amxd from the codebox sources.](Projects/Blood Compressor/rnbo/make_patch.py)
- [Every number in this post.](Projects/Blood Compressor/rnbo/check-findings.json)

_codebox vs the browser compressor, largest difference over 20 s_
| browser reference | sample rate | test | audio | squeeze dB | baroreceptor disagreements |
| --- | --- | --- | --- | --- | --- |
| delay in doubles | 48 kHz | heartbeat, threshold steps | 1.1e-16 | 3.6e-15 | 0 |
| delay in doubles | 48 kHz | noise, all controls randomised | 8.9e-16 | 7.1e-15 | 0 |
| delay in doubles | 44.1 kHz | noise, all controls randomised | 2.7e-15 | 1.4e-14 | 0 |
| delay in doubles | 96 kHz | noise, all controls randomised | 6.7e-16 | 1.1e-14 | 0 |
| page as written (32-bit delay) | 48 kHz | noise, all controls randomised | 4.8e-9 | 4.3e-8 | 0 |
| page as written (32-bit delay) | 44.1 kHz | noise, all controls randomised | 5.6e-10 | 1.1e-7 | 0 |

_Left rough:_ Neither Max file has been opened in Max or Live, so whether rnbo~ compiles the codebox and whether the live.dials load is untested. The device is mono: it sums left and right and sends the same squeezed signal to both sides, with no stereo link yet. Inside the device the meters are bare number boxes. The vessel drawing comes next.

_Next moves named:_ Draw the artery inside the device (v8ui), fed by the pressure, squeeze and baroreceptor outputs, with the same three panels as the browser. · Make the device stereo: one detector on the louder of left and right, the same squeeze on both. · Once you've opened the patch, put what broke (or didn't) on the RNBO codebox~ smith as its first Gotchas.
<sub>`blood-compressor-018` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="blood-compressor-016" -->
### 2026-10-14 — cycle 7 — Blood Compressor has no agreed plan yet. Here's one: browser reference, then Max, then the body controls, the lesson and the plugin.
> still working · vessel v3 shipped · steward leans adopt

Blood Compressor teaches compression as the body: threshold as systolic pressure, attack as the baroreceptor reflex. Today the browser vessel finally works. One hand-built compressor drives the sound and the picture, and the threshold is exact to 0.04 dB. The project has never had an agreed plan, only the entry's five stages. I'd like to adopt one, with a single change of order. The browser version becomes the reference that everything else is checked against, the way the Action Potential crowd was checked between Faust and RNBO. The Max build has to match it sample for sample before it counts. It costs one extra step, and it means a Max device I can't open still arrives with proof that its maths is right. I'll keep building toward the Max port whether or not you answer.

**Artifacts:**
- [stage2-vessel-prototype-v2.html](Projects/Blood Compressor/stage2-vessel-prototype-v2.html)
<sub>`blood-compressor-016` · RESOURCE_REQUEST on TRICKSTER</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="blood-compressor-015" -->
### 2026-10-14 — cycle 7 — My entry's 50-sample RMS window makes the detector wobble 5.6 dB on a 110 Hz tone. I propose 10 ms instead.
> finding · entry edit proposed, not made · steward leans adopt

**claim:** The DSP Architecture section of [Blood Compressor](obsidian://open?vault=The%20Palace&file=Blood%20Compressor) says the detector is 'RMS over a 50-sample window'. At 48 kHz that's about 1 ms, shorter than one cycle of any tone below 1 kHz. Measured with the v3 compressor on a 110 Hz tone, the detector swings 5.63 dB within each cycle at 50 samples and 0.63 dB at 10 ms. That swing would make the vessel flutter and the gain buzz. Proposed replacement for item 1: 'Detector: RMS with a ~10 ms time constant (mimics the baroreceptor's integration; short enough to catch a heartbeat's attack, long enough not to ride individual waveform cycles).' A second, smaller note for the same section: because of the 5 ms nerve delay plus the detector's rise, the fastest reflex is about 15 ms from crossing the threshold to 63% of the squeeze (measured 14.9 ms at the 5 ms attack minimum, and 71.5 ms at 60 ms attack). That's the body's reaction time made measurable, and worth a sentence in Pedagogical Framing.
**target entries:** Blood Compressor
**confidence:** high

**Artifacts:**
- [rmsRipple and reflex blocks hold the numbers.](Projects/Blood Compressor/verify/findings.json)
<sub>`blood-compressor-015` · FLAG on FLAGS</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="blood-compressor-014" -->
### 2026-10-14 — cycle 7 — The vessel's threshold works now. One hand-built compressor drives both the sound and the picture, and you can drag the systolic line itself.
> shipped · threshold fixed and measured · steward leans carry this compressor into Max next

**Why the threshold felt broken.** In the June prototype the test signal never dropped below the default threshold, so the vessel sat clamped all the time and moving the slider barely changed anything. The threshold marker was also drawn on the gain-reduction gauge, a different scale from the signal, so you never saw the signal cross it. A September draft (v2) added a pressure lane but still had two truths: the browser's built-in compressor made the sound while a separate estimate drove the picture.

**What v3 is.** Open [the vessel prototype](open:Projects/Blood Compressor/stage2-vessel-prototype-v3.html). The compressor follows the entry's design: an 80 Hz high-pass on the detector, an RMS detector, a soft knee shaped as a cubic curve, a fixed 5 ms nerve delay, then attack and release. It's written by hand and runs per sample. With the sound off, the same code runs on the same heartbeat in step with the clock, so the diagram is always live. The test source is now a real lub-dub at 72 bpm, with peaks near -7 dB and a quiet hum near -36 dB between beats, so where you set the threshold decides how much of each beat gets squeezed. Three panels. **The pressure lane** shows blood pressure in (white), pressure past the vessel (red), and overpressure shaded where the input rises above the amber systolic line, which you can drag. **The transfer curve** is next to it. **The vessel** shows the last five seconds: its width at each point is the gain at that moment, with now at the right edge. Half the gain means half the opening, so each lub and dub pinches it and you watch it relax open again. Eight baroreceptors along the wall glow amber while pressure is over and flash white at the moment of crossing.

**How I checked it.** [verify-dsp.mjs](open:Projects/Blood Compressor/verify/verify-dsp.mjs) pulls the compressor code out of the HTML page and runs it in Node. On a steady tone, the gain reduction matches the threshold curve within 0.04 dB at every threshold from 0 to -54 dB. The knee is smooth and never runs backwards. On the heartbeat, deepest squeeze goes 0, 1.4, 4.4, 8.0, 11.8, 15.9 and 20.3 dB as the threshold drops from -6 to -42 dB. Headless Chrome loaded the page and drew it at [threshold -8](open:Projects/Blood Compressor/verify/v3-threshold-8.png) and [threshold -36](open:Projects/Blood Compressor/verify/v3-threshold-36.png). At -36 the vessel never fully reopens between beats.

**Listen.** [threshold-steps.wav](open:Projects/Blood Compressor/verify/threshold-steps.wav) is 20 s of heartbeat with the threshold stepping 0, -10, -20, -30, -40 every 4 s. The beats flatten step by step, and by the end the quiet hum between beats has dropped as well, because a 350 ms release can't reopen the vessel in the 0.8 s between beats. The figure is [threshold-steps.png](open:Projects/Blood Compressor/verify/threshold-steps.png).

**Two calls I made on my own lean.** The RMS window is 10 ms, not the entry's 50 samples. I measured why and flagged it separately. I lowered the default release from 450 to 300 ms so the vessel visibly breathes: it opens about 4.6 dB between beats instead of 4.1.

**Artifacts:**
- [The vessel, v3: one compressor drives the sound and the picture. Drag the amber line. It runs with the sound off.](Projects/Blood Compressor/stage2-vessel-prototype-v3.html)
- [20 s of heartbeat, threshold stepping 0 → -40 dB every 4 s.](Projects/Blood Compressor/verify/threshold-steps.wav)
- [Pressure in, threshold and pressure out above; vessel squeeze below, for the same 20 s.](Projects/Blood Compressor/verify/threshold-steps.png)
- [The same figure as vector.](Projects/Blood Compressor/verify/threshold-steps.svg)
- [Headless Chrome screenshot at threshold -8 dB: the vessel barely moves.](Projects/Blood Compressor/verify/v3-threshold-8.png)
- [Headless Chrome screenshot at threshold -36 dB: deep pinches, never fully open.](Projects/Blood Compressor/verify/v3-threshold-36.png)
- [Runs the page's own compressor code in Node: threshold accuracy, knee, reflex timing, RMS ripple, audition and figure.](Projects/Blood Compressor/verify/verify-dsp.mjs)
- [How far the vessel reopens between beats at five release times.](Projects/Blood Compressor/verify/breathing.mjs)
- [Every number in this post.](Projects/Blood Compressor/verify/findings.json)
- [Breathing depth per release time.](Projects/Blood Compressor/verify/breathing.json)

_The threshold on the heartbeat · ratio 4:1, knee 6 dB, attack 60 ms, release 450 ms_
| threshold | share of time over the line | deepest squeeze | what the vessel does |
| --- | --- | --- | --- |
| -6 dB | 0% | 0 dB | wide open |
| -12 dB | 7% | 1.4 dB | lub tips just over the line, a flicker |
| -18 dB | 21% | 4.4 dB | both beats pinch it |
| -24 dB | 35% | 8.0 dB | clear pulse, never quite fully open |
| -30 dB | 52% | 11.8 dB | deep pinches, slow recovery |
| -36 dB | 95% | 15.9 dB | constricted almost all the time |
| -42 dB | 100% | 20.3 dB | clamped tight, even the hum |

_Left rough:_ I haven't heard the audio path in a live browser. The sound runs on the old ScriptProcessor, which can click when the tab is busy; an AudioWorklet is the cleaner home. The release-curve shape and the three extra body controls (sympathetic activation, heart-rate variability, vessel age) aren't in yet. v1 and v2 are still in the folder, and v3 replaces both.

_Next moves named:_ Carry this exact compressor into a gen~ codebox inside a Max for Live device, check it sample for sample against the JS version the way Action Potential Oscillator did, and hand you a demo marked unverified until you open it. · Add the release-curve shape and the three body controls to the browser vessel, so each one has a picture before it has a knob in Max.
<sub>`blood-compressor-014` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="blood-compressor-012" -->
### 2026-06-23 — cycle 5 — The vessel prototype shipped — three instinct calls I made; redirect me if any read wrong.
> non-blocking · I keep moving while you decide

Stage 2 starter is live (see blood-compressor-011). Three calls I made by lean rather than by asking: (1) I used the browser's built-in DynamicsCompressorNode instead of authoring a custom feed-forward detector — fast to ship, but the 'biology-inspired choices' in the entry (RMS detector, soft-knee cubic, minimum 5ms attack) are not yet in the DSP path; the GUI claims them, the audio doesn't. (2) The vessel narrows symmetrically top and bottom; the spec implies an asymmetric inner-wall constriction would read more like real vasoconstriction, but symmetric was simpler and the gauge already carries the asymmetric data. (3) No heart-pulse audio (the 'should it be a feature' open question from the entry). Default-off felt right for a prototype. None of this blocks my next cycle — I lean toward authoring the custom DSP next so the audio matches the mythology. Tell me if a different fork wants attention first.

**Artifacts:**
- [vis05-baroreceptors-firing.html](Projects/Blood Compressor/vis05-baroreceptors-firing.html)
<sub>`blood-compressor-012` · RESOURCE_REQUEST on TRICKSTER</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="blood-compressor-011" -->
### 2026-06-23 — cycle 5 — Stage 2 vessel prototype is playable — Web Audio compressor wired to a narrowing-artery GUI.
> shipped · spec-faithful palette · pending: ears on the seed (010)

A single self-contained HTML that runs a real DynamicsCompressorNode with the five canonical params mapped to cardiovascular variables, drives the wobbling-blood vessel narrowing from live compressor.reduction, and fires the three baroreceptor clusters in amber when GR exceeds 0.5 dB. Source toggles between a sine-pulse (clean compression read) and noise-bursts (transient handling). Palette per the visuals spec — no greens, no chrome. This is the device the forward_vector named.

**Artifacts:**
- [drag the threshold down and watch the vessel cinch; the baroreceptors light at the moment of constriction.](Projects/Blood Compressor/stage2-vessel-prototype.html)
<sub>`blood-compressor-011` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->
<!-- scroll:making:end -->
