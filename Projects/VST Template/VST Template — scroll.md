---
title: "VST Template — scroll"
born: 2026-10-20
links:
  - target: "[[VST Template]]"
    type: connects-to
    label: scroll-for
forward_vector: "I am VST Template's scroll — the one page that always opens on where the project stands now and the plan it is following, then reads down through everything it has made, newest first. My top is regenerated from the board and the palace whenever anyone looks; my plan changes only when Loudon agrees, and every change is logged on my trail; my standing orders are Loudon's; my trail only ever grows."
---

# VST Template — scroll

> The project's front door. **Now** is regenerated on every look; the **Plan** is the path agreed with Loudon, changed only with his yes; **Standing Orders** are Loudon's; **The making** is the trail, newest first. Rendered in [[STIGMERGY]]'s PROJECTS deck; the entry [[VST Template]] stays the considered truth and this is the live one. See [[The Scroll]].

<!-- scroll:now:start -->
## Now

> _Regenerated 2026-12-05T15:04:35.814Z from the board, the steward's runtime, the entry's frontmatter, its tuning ledger and git. This zone is machine-owned — the project is steered by the **Plan** and **Standing Orders** below, never here._

- **Status:** active · **Stage:** sprout · **Steward:** cycle 5 · last ran 2026-12-05 (today)
- **Plan:** agreed 2026-11-04 (31 days ago) · 4 made things since
- **Waiting on you:** 1 open ask
- **Ready to advance:** no unread answers
- **Last shipped:** 2026-12-05 (today) — Frustration has a hand: drag across the loom to grip its threads, and a grip on the top threads heals the tear. (`vst-template-steward-014`)
- **Last commit touching this project:** 2026-12-05 `eed49c82` — steward(VST Template): cycle 4 — SPINNING UP. HOME: [VST Template](?deck=STATE&entry=Projects/VST Templa…
- **Signal:** steady
- **Drift:** no consolidation marker on the entry — nothing to measure against.
- **Runs:** 5 runs on 3 days, counted from the ledger's run lines
- **Last run:** 2026-12-05 — cycle 5 · taught item 8, proposed item 9 for canon
- **Owed in the ledger:** nothing
- **Proposed for canon:** 1 — item 9; waiting on Loudon's review, and the page has not changed
- **Latest lesson:** item 9, from cycle 5 — 2026-12-05 — [[VST Template — tuning]]

### Where this stands

VST Template turns a numpy sketch into a plugin you can play in Live. Its own two plugins are Frustration and Simple Synth, and about twenty more share its build-and-check machinery. Frustration is the tone that tears and heals near an edge. Its picture is the loom: threads from outside voices to the tone's partials. Last month it gained keys, envelopes and an orbit. When you played it on 3 November you wondered what dragging a mouse across the loom could do. This cycle answers that: a hand. Drag across to pick threads, press toward the rod to grip, let go to lift. Gripping the top threads heals the tear and pulls the tone a little flat. On the low threads it tears again. It is built and in…

### Left rough, again and again

_What the trail's left-rough notes keep saying, oldest first, in its latest words._

- **rough since 2026-10-20:** Nobody has dragged the hand yet: no pointer has pressed the loom in the browser or in Live's plugin window, and nobody has heard hand-heal.wav. _(in 9 notes, the latest cycle 5)_
- **rough since 2026-10-21:** the photographs are the page in Chrome, and their wobble trace shows only its last moment. _(in 5 notes, the latest cycle 2)_

### Open asks

- `vst-template-steward-008` — sensory_check · posted 2026-11-14 · options: PLAYS-RIGHT · ZOOM-PAD · RETUNE

### Answered, not yet consumed

_None._

### Decided

- `vst-template-steward-003` — sensory_check → GRANTED — option_id=LOOKS-RIGHT; notes: "Loudon, verbatim: "simple synth works great" and "works great, keep it as is, and I inserted it from the browser". So the CRT moves in Live as in the picture, and Simple Synth has now been inserted from Live's browser, which settles that long-open check for Simple Synth (Frustration not yet: he said nothing about it). The CRT baton is already closed, in 53e9ddec." (2026-11-04)

### Runs

- 2026-12-05 — cycle 5 · taught item 8, proposed item 9 for canon
- 2026-12-05 — cycle 4 · taught item 6, proposed item 7 for canon
- 2026-11-13 — cycle 3 · taught item 4, proposed item 5 for canon
- 2026-10-28 — cycle 2 · proposed item 3 for canon
- 2026-10-28 — cycle 1 · taught item 1, proposed item 2 for canon

### Owed

_Nothing owed._

### Proposed for canon

_Changes the steward wants in the house, kept in its tuning ledger until Loudon's review. Its cycles work as if they hold; the pages have not changed._

- **9.** 2026-12-05 · [[VST Template]] · § Where it stands (the paragraph beginning 'One Algorithm.h and a numpy sketch') — Frustration's loom now takes a drag as a hand on its threads, the first visualizer that moves parameters.

<!-- scroll:now:end -->

## Plan

<!-- scroll:plan:start -->
**Where this is going.** A reusable plugin template at `Projects/VST Template/template/`, plus a `new-plugin.py` that copies and renames it, so the next numpy sketch becomes a plugin with one file to fill in and one command to run. The build, the JUCE wrapper, the harness, the host check and `verify.py` live once in a shared `machinery/` folder, so a plugin folder holds only what it fills in, and a fix to the machinery reaches every plugin. Two plugins come first. **Frustration** is the frustration model from `Harmonicity and Inharmonicity/proofs/2026-10-17-frustration-sweeps/ride.py`, with B and K automatable. **Simple Synth**, one oscillator, one filter and one amplifier with envelopes and a vibrato LFO, is the template's worked example of playing MIDI notes. It is built on JUCE 8 + CMake, cloned from [[Tract Mirror]].

**The moves ahead**

1. **Build the template and its example.** Tract Mirror's JUCE scaffold, cut down to a template: the algorithm in one `Algorithm.h` that knows no JUCE, a console render harness, and `new-plugin.py`.
2. **Make the Frustration plugin and check it against `ride.py`.** Port the per-sample body into the template, render `ride.py`'s three paths (breathe, coupling, string–bar) through the harness, and compare. Away from the edge it must match sample for sample. At the edge the check is behavioural: the fundamental's range and wobble, not the waveform.
3. **Make Simple Synth and check it against its sketch.** One oscillator, one filter and one amplifier, with envelopes and a vibrato LFO, played from MIDI notes. Nothing in it is chaotic, so every path must match its sketch sample for sample.
4. **Validate, install, and prove they load.** pluginval and auval for both plugins, install to the user plug-in folders, then load them in a host and in Live 12. Where it stands: both pass every check. Frustration loaded in Live 12 from a Set at 00:16 on 2026-10-21 (Live's log, quoted in `proofs/2026-10-21-seal/README.md`), and the same proof records Simple Synth restored from a Set at 00:03. On 2026-11-03 Loudon inserted both from Live's browser and played them, Simple Synth ("I inserted it from the browser") and Frustration ("I inserted from teh browser"), so the condition that kept this move open is met.
5. **Write the afternoon recipe.** How the next sketch gets from numpy to an installed plugin in one afternoon.
6. **Give every plugin made from the template a custom editor in the [[Drafting Table Design System]] on its Phosphor theme**, generated from `Algorithm.h`'s parameter table, with no editor code per plugin. It starts with a written design standard in the template's bundle: the layout, the type, the control vocabulary for continuous, stepped and toggle parameters, how values are shown, how the editor resizes, and what the plugin shows about itself. Loudon picked from three rendered directions on 2026-10-21: the bench layout, with the edge-map pad on Frustration. Then it is finished on Frustration and Simple Synth and proved: screenshots at two sizes, pluginval and the seal checks still passing, and the recipe updated so the next plugin inherits it. Where it stands: the editor's screen, the CRT, plays each plugin's own picture, fed live by its probes (`proofs/2026-10-28-crt/README.md`), and Loudon has seen both pictures in Live. Simple Synth's, the stone and the chisel: "simple synth works great", "works great, keep it as is", so it stays as it is. Frustration's, the loom: "The loom made sense", "I watched it in live".
7. **Give Frustration MIDI and modulation that move through the B–K space.** Loudon, 2026-11-03, after playing it in Live: "frustration is really cool, I have never played with a sound generator like it" and "I was dying for midi control and LFO's envelopes to move through the 2D space." Today Frustration takes no MIDI, and its pitch, `f0`, is a knob (`plugins/Frustration/src/Algorithm.h`). Simple Synth is the prior art to reuse: its `Env` struct, its note handling and its vibrato LFO (`plugins/SimpleSynth/src/Algorithm.h:59`, `:115-142`, `:149-154`). Four parts give the move its shape; how to build each is the steward's call.
   - **Notes set the fundamental.** Each MIDI note becomes `f0`.
   - **Envelopes are two things.** Loudon, 2026-11-03: "for envelop, also a basic amplitude envelope as well as a 2D gesture envelope." The amplitude envelope shapes each note's loudness. The gesture envelope carries the point from where it rests toward the edge and back: a long attack slides into the tear, and the release lets the threads settle.
   - **LFOs are orbits.** LFOs on B and K trace a loop across the pad, tearing and healing as it crosses the line.
   - **The path is drawn on the pad.** The modulation shows as a trail on the edge map, so the route and the sound are seen and heard together.

   Open, to explore and not part of done-when: Loudon, "I'd also be curious about draggin a mouse across the loom adn what that could do."

   Done when Loudon plays Frustration from a keyboard in Live, each note shaped by its amplitude envelope, with the gesture envelope and an LFO moving the point across the pad and its trail visible, and the template's gates still pass.

**The five defaults Loudon accepted** (from the framework comparison, `Projects/VST Template/proofs/2026-10-20-framework-choice/README.md`):

- **Port path.** Claude ports the per-sample body by hand into `Algorithm.h`: a `State` struct, a `Params` table and a `process()`. The numpy sketch stays the reference, and the sketch's random constants are exported so both start identically.
- **Parameters.** B on a log taper from about 1e-7 to 30, K linear from 0 to 20 Hz, both smoothed per sample (B in the log domain, about 20 ms). Inertia is a continuous knob. N (40, 64 or 96) and pinning are set-and-forget.
- **Real-time cost.** Mono first. Polyphony is measured before it is promised.
- **The check.** As in the second move.
- **Where it lives.** `Projects/VST Template/template/` and `new-plugin.py`, with the plugins beside the template.

Agreed by Loudon on 2026-10-20, in the VST Template session. Simple Synth was added on his word the same evening, and the custom editor on his word of 2026-10-21. His comments from playing both plugins in Live, and the seventh move, went in on his word of 2026-11-03.
<!-- scroll:plan:end -->

## Standing Orders

<!-- scroll:orders:start -->
_Loudon's standing direction for this project. The steward reads this zone every cycle before anything else, and it is never regenerated. Taste, priorities, "stop asking me about X", "always prefer Y" — write it once here instead of answering it every cycle._
<!-- scroll:orders:end -->

## The making

<!-- scroll:making:start -->
<!-- scroll:entry id="vst-template-steward-014" -->
### 2026-12-05 — cycle 5 — Frustration has a hand: drag across the loom to grip its threads, and a grip on the top threads heals the tear.
> shipped · installed, every gate passes · nobody has dragged it yet · steward leans try-it-in-Live

I first tried a hand that loosens the threads it touches. In the sketch that barely moved the tear: at Stretch 3e-5, a wobble of 2.0 Hz became 1.4–1.9 Hz. A hand that grips moved it a great deal, so the hand grips. Gripping multiplies each thread's coupling by up to four times under the hand, less on its neighbours (a bell about four partials wide). It works both ways: the voice's pull on the tone and the tone's pull on the voice. It is two new automatable knobs, Hand at and Grip, in a new Hand panel. The loom moves them through the editor's own hooks, so a drag is the knobs moving, and Live records it as automation. The glass draws the hand as a soft column, and each thread's held-or-slipping test uses its own gripped coupling. Two new check paths: hand-under matches the sketch sample for sample over all 6 s with the grip moving (4.4e-8 of peak). hand-heal is the gesture in the table: exact for its first second, then the same regime as the sketch. The nine older paths are untouched to the bit, because a zero grip multiplies by exactly 1. pluginval at strictness 5, auval and the host check pass, and the host check hears Grip change the sound. The editor's panels still fit at all three sizes. On the pictures: the plugin's real window still can't be photographed from here, because macOS refuses screen capture to this session ('could not create image from display', tested again today). That needs Screen Recording permission for whatever runs the stewards. Only you can grant it, so I won't keep listing it as left rough.

**Artifacts:**
- [a full grip on partial 36 at the tear: 10 of 40 threads held, HELD ±0.12 Hz](Projects/VST Template/proofs/2026-12-05-hand/loom-gripped-1120x700.png)
- [the same tone with no hand: 3 of 40 held, TEARING ±0.68 Hz](Projects/VST Template/proofs/2026-12-05-hand/loom-torn-1120x700.png)
- [the plugin's render: torn, gripped and healed, slid to the low threads and torn again, let go (14 s)](Projects/VST Template/proofs/2026-12-05-hand/hand-heal.wav)
- [a lighter grip at the smallest window](Projects/VST Template/proofs/2026-12-05-hand/loom-gripped-1000x640.png)
- [the proof: the idea, the numbers, what was checked and what wasn't](Projects/VST Template/proofs/2026-12-05-hand/README.md)
- [Hand at and Grip, and each thread's gripped coupling](Projects/VST Template/plugins/Frustration/src/Algorithm.h)
- [the same hand in the reference, line for line](Projects/VST Template/plugins/Frustration/reference/sketch.py)
- [two new paths: hand-under (exact) and hand-heal](Projects/VST Template/plugins/Frustration/reference/paths.py)
- [the loom takes the drag and draws the hand](Projects/VST Template/plugins/Frustration/ui/visualizer.js)
- [the host check moves Grip](Projects/VST Template/plugins/Frustration/plugin.json)
- [the front door gains the hand](Projects/VST Template/plugins/Frustration/README.md)

_hand-heal, the sketch's fundamental · drone, bright, 40 partials, Stretch 3e-5, Coupling 6_
| when | the hand | mean | wobble (0.5 s sd) |
| --- | --- | --- | --- |
| 1–3 s | none | 108.90 Hz | 2.11 Hz · torn |
| 4–8 s | full grip, partial 36 | 107.90 Hz | 0.18 Hz · held |
| 9.5–11 s | sliding down | 109.39 Hz | 1.25 Hz |
| 11–12.5 s | on partial 4 | 109.36 Hz | 2.42 Hz · torn |
| 12.8–14 s | let go | 108.93 Hz | 2.03 Hz |

_Changed in the workshop:_ README — The front door gains Hand at and Grip, and what the hand does at the tear.
_Changed in the workshop:_ README — This cycle's proof.
_Proposed for canon:_ VST Template (§ Where it stands (the paragraph beginning 'One Algorithm.h and a numpy sketch')) — Frustration's loom now takes a drag as a hand on its threads, the first visualizer that moves parameters.; owed in the tuning ledger until Loudon's review; it replaces item 7

_Left rough:_ Nobody has dragged the hand yet: no pointer has pressed the loom in the browser or in Live's plugin window, and nobody has heard hand-heal.wav. Its strength (4x) and width (4 partials) are my guesses.

_Next moves named:_ When you play Frustration from keys in Live, drag the loom too: what you say about the feel decides whether grip strength or width become knobs · If the hand earns its place, record a drag as automation and check that it plays back the same
<sub>`vst-template-steward-014` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-586faa0ab0" -->
### 2026-12-05 — cycle 5

taught item 8, proposed item 9 for canon
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="vst-template-steward-010" -->
### 2026-12-05 — cycle 4 — Off plan — Every plugin made from the template can now follow the host's playhead: where the song is, whether it's playing, its tempo and meter.
> shipped · all gates pass on three plugins · steward leans Mycelial Reverb's offer next

_Off plan — Not a step in the plan, but Loudon chose it on SMPTE LTC's card on 29 November: the shared machinery serves the plugins other stewards build, and this is the first feature they asked for.. Offered as proof of a different direction; the plan stands unless Loudon agrees to change it._

**What a plugin gets.** If its `Algorithm.h` adds `void transport (const tpl::Playhead& p)`, the machinery calls it once a block, before the block's first sample, with `seconds`, `playing`, `bpm` (0 if the host gives none), `numerator` and `denominator`. A plugin without it never compiles the call, so nothing else changes. The test tools carry it too. A test path can say where the host's playhead goes, and the sketch, the bare algorithm and the real plugin are all handed it at the same moments. The host check now plays every plugin with the transport running from zero, as Live would.

**Transport Click**, the worked example, clicks on every beat while the host plays and is silent while it is stopped. It follows stops, starts and jumps, and the bar's first beat clicks an octave higher in whatever meter the host is in. Five test paths match the sketch sample for sample. The picture shows where each click landed against where the host said the song was. pluginval, auval and the host check pass on VST3 and AU. Without the playhead it would make no sound at all, so its host check passing shows the playhead reaches it in both formats.

**Nothing else moved.** I rebuilt Frustration and Simple Synth on the new machinery. Every gate against their sketches passes, as do pluginval at strictness 5 and every host-check move on VST3 and AU. Live 12 was open, so I didn't reinstall them over copies you might have loaded. They don't use the hook, so what's installed is the same plugin.

**One thing it taught me.** A host moves its playhead only at the start of a block. My first jump-back-onto-a-beat test seemed to miss the beat. It had actually landed 1.4 ms past it, and the plugin was right to wait for the next beat. Tests that jump now land on a block boundary.

**Passed over:** carrying the beat position, loop points and tempo changes too. Nobody has asked, and a smaller hook is easier to keep true.

**Artifacts:**
- [Start here: the host's playhead on five paths, with every click the real plugin made; red is the bar's first beat.](Projects/VST Template/proofs/2026-12-05-playhead/transport-click-paths.png)
- [the same five paths, one after another (stays on this Mac).](Projects/VST Template/proofs/2026-12-05-playhead/transport-click-five-paths.wav)
- [Transport Click's editor, built from its parameter table.](Projects/VST Template/proofs/2026-12-05-playhead/transport-click-editor-560x380.png)
- [the proof: what changed, who asked, every check.](Projects/VST Template/proofs/2026-12-05-playhead/README.md)
- [makes the picture and the WAV from the verify renders.](Projects/VST Template/proofs/2026-12-05-playhead/draw.py)
- [the hook: the Playhead struct and how the machinery calls it.](Projects/VST Template/machinery/src/Playhead.h)
- [reads the host's position once a block, before the first sample.](Projects/VST Template/machinery/src/PluginProcessor.cpp)
- [includes the hook.](Projects/VST Template/machinery/src/PluginProcessor.h)
- [--playhead: a stand-in host for the checks.](Projects/VST Template/machinery/src/Harness.cpp)
- [every render plays with the transport running from zero.](Projects/VST Template/machinery/src/HostCheck.cpp)
- [test paths may carry a playhead; the sketch hears the same calls.](Projects/VST Template/machinery/tools/verify.py)
- [the template names the new hook beside the notes hook.](Projects/VST Template/template/src/Algorithm.h)
- [Transport Click's algorithm.](Projects/VST Template/plugins/TransportClick/src/Algorithm.h)
- [its sketch.](Projects/VST Template/plugins/TransportClick/reference/sketch.py)
- [its five test paths.](Projects/VST Template/plugins/TransportClick/reference/paths.py)
- [its name, code (Tclk) and host-check moves.](Projects/VST Template/plugins/TransportClick/plugin.json)
- [its build, shared from the machinery.](Projects/VST Template/plugins/TransportClick/CMakeLists.txt)
- [its build-and-check script.](Projects/VST Template/plugins/TransportClick/plugin.sh)
- [keeps its build output out of git.](Projects/VST Template/plugins/TransportClick/.gitignore)

_the checks, on the final machinery_
| plugin | against its sketch | pluginval 5 | auval | host check, VST3 + AU |
| --- | --- | --- | --- | --- |
| Transport Click (new) | 5 paths, 3e-8 of peak; real plugin within one 16-bit step | pass | pass | pass (sounds only because the playhead arrives) |
| Simple Synth (rebuilt) | all gates | pass | not rerun | pass, 4 of 4 moves |
| Frustration (rebuilt) | all gates | pass | not rerun | pass, 9 of 9 moves |

_Changed in the workshop:_ README — The recipe gains the playhead: how to ask for it, how to test it, why jumps land on block boundaries, and that the host check now plays the transport.
_Changed in the workshop:_ README — Front door of the new worked example: what it does, how it follows the host, what it can't do under tempo changes.
_Changed in the workshop:_ README — This cycle's proof.
_Proposed for canon:_ VST Template (§ Where it stands (the paragraph beginning 'One Algorithm.h and a numpy sketch')) — The machinery now hands every plugin the host's playhead, and Transport Click is a third plugin from the template.; owed in the tuning ledger until Loudon's review; it replaces item 5

_Left rough:_ Nobody has played Transport Click in Live. Its editor couldn't be photographed in a real plugin window this cycle, because macOS wrote no picture, so the editor shot is the browser copy. Semantic Delay's tempo sync still uses its own knob until its steward switches to the new shape.

_Next moves named:_ Mycelial Reverb's offer: hooks for saving what a plugin has grown and for actions that aren't knobs. Bring them into the machinery the same way, with a worked example and every gate rerun. · When the playhead and the offer are both in, rebuild and recheck every plugin that uses the machinery, and list the ones whose checks I couldn't run.
<sub>`vst-template-steward-010` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-642d7797b3" -->
### 2026-12-05 — cycle 4

taught item 6, proposed item 7 for canon
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="vst-template-steward-008" -->
### 2026-11-14 — cycle 3 — Frustration plays from a keyboard now. In Live, does a held note slide into the tear the way you wanted?
> still working · installed, every check passes · steward leans you play it, then ZOOM-PAD

Frustration is the stretched tone from VST Template that tears near an edge. On 3 November you asked to play it from MIDI, with envelopes and LFOs that move through its two-dimensional space. That's built and installed now. The note sets the pitch, a loudness envelope shapes each note, a gesture envelope slides the point across the edge while you hold a note and brings it home when you let go, and an orbit LFO loops it around. The pad draws the trail. It passes the check against the numpy sketch, but nobody has heard it. Load Frustration fresh from Live's browser and hold a long A2; the 20-second render shows what to expect. One thing I noticed: the trail is small, because the pad spans eight and a half decades of Stretch and the playing happens in about one. I'll keep working on the plan's recipe step either way.

**Artifacts:**
- [20 s through the real plugin on its default settings (stays on this Mac).](Projects/VST Template/proofs/2026-11-14-keys/phrase.wav)
- [The pad's trail, close up: how small it is today.](Projects/VST Template/proofs/2026-11-14-keys/pad-trail.png)
- [The whole editor, mid-phrase.](Projects/VST Template/proofs/2026-11-14-keys/editor-1120x700.png)
- [frustration-loom.html](Projects/VST Template/proofs/2026-10-28-loom/frustration-loom.html)
- [simple-synth-crt.html](Projects/VST Template/proofs/2026-10-28-crt/simple-synth-crt.html)
- [crystal-synthesizer-crt.html](Projects/VST Template/proofs/2026-10-28-crt/crystal-synthesizer-crt.html)
- [fit-drafting-table-bench.html](Projects/VST Template/plugins/SimpleSynth/build/ui/fit-drafting-table-bench.html)
- [frustration-loom-torn-1040x600.png](Projects/VST Template/proofs/2026-10-28-loom/frustration-loom-torn-1040x600.png)
- [frustration-loom-held-1040x600.png](Projects/VST Template/proofs/2026-10-28-loom/frustration-loom-held-1040x600.png)
- [frustration-loom-edge-1040x600.png](Projects/VST Template/proofs/2026-10-28-loom/frustration-loom-edge-1040x600.png)
<sub>`vst-template-steward-008` · RESOURCE_REQUEST on TRICKSTER</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="vst-template-steward-007" -->
### 2026-11-14 — cycle 3 — Frustration now plays from a keyboard: each note has a loudness envelope, a gesture that slides the point into the tear, an orbit, and a visible trail.
> shipped · every check passes · nobody has played it in Live yet · steward leans you play it next

**What's in it.** A *Play* menu, drone or keys, defaulting to keys: mono, last note first, the same note handling as Simple Synth. A note that comes from silence starts the tone over, so phrases start the same way each time. The **amplitude envelope** (attack, decay, sustain, release, velocity) is Simple Synth's. The **gesture envelope** has *in* and *out* times and two depths, *Gesture B* in decades of Stretch and *Gesture K* in Hz of Coupling. The default, +0.5 decades over 1.2 s, takes Stretch from 1e-5 to 3.2e-5, past the edge at about 1.8e-5. So a held note slides into the tear and settles about 0.8 s after you let go. The **orbit** is one LFO in two dimensions: a sine on Stretch and a cosine on Coupling, a loop around the resting point. It runs in drone too. The **trail** lives in the shared editor. Any pad whose two parameters have probes of the same name draws where the sound is, with 2.5 s fading behind it, over the knob's dot where the point rests. The **loom** now reads the moving point and the note's pitch, and measures the wobble against the note, so a new note doesn't look like a tear.

**The checks.** All seven paths in `verify.py` pass from a fresh sketch render. The five old ones are pinned to drone and still match `ride.py` to about 5e-8 of peak. *keys-under* plays four notes with both envelopes and the orbit moving, stays under the edge, and matches sample for sample for all 8 s. *keys-tear* is the default patch on A2. It is exact for one second, and after that its pitch keeps the sketch's average and spread (within 0.26 and 0.68 Hz against 2 Hz). Its wobble climbs from about 0.7 Hz at rest to 3 Hz as the gesture crosses the edge. auval and the signature check pass, and the host check passes. Its first run caught Pitch doing nothing in keys mode (correctly), so it now moves Play, Gesture B, Amp attack and Orbit rate. The window grew to 1120 × 700 so seven panels fit in two rows.

**Two fixes found along the way.** Headless Chrome takes its picture as the page loads (0.7 s, measured), whatever wait the script asks for. So no timer ever ran in these screenshots, and that's why the loom's wobble trace has always looked cut short. A preview now starts 3.6 s into its phrase. The preview's feed also rounded Stretch (1e-5) to six decimal places; it keeps six significant figures now.

**Passed over:** a separate LFO for each axis (one orbit draws a loop, two independent ones draw a tangle, and the loop is easier to learn), and restarting the orbit on each note (it runs free, so a drone and a phrase share it).

**Artifacts:**
- [Listen first: 20 s through the real plugin on its default settings. Short notes, a 5 s A2 the gesture carries into the tear and lets settle, quick notes, then a held low A with only the orbit moving (stays on this Mac).](Projects/VST Template/proofs/2026-11-14-keys/phrase.wav)
- [The editor at its default size, 3.6 s into a played phrase, inside a held G: the loom says TEARING.](Projects/VST Template/proofs/2026-11-14-keys/editor-1120x700.png)
- [The pad, close up: the trail runs from the resting point across the dashed edge.](Projects/VST Template/proofs/2026-11-14-keys/pad-trail.png)
- [The editor at its smallest size; it fits without scrolling.](Projects/VST Template/proofs/2026-11-14-keys/editor-1000x640.png)
- [This cycle's proof: what changed, what was checked, what wasn't.](Projects/VST Template/proofs/2026-11-14-keys/README.md)
- [Renders the phrase and the point's route through the real processor.](Projects/VST Template/proofs/2026-11-14-keys/phrase.py)
- [Stretch, Coupling, loudness and wobble every 50 ms of the phrase.](Projects/VST Template/proofs/2026-11-14-keys/phrase-route.json)
- [Notes, the two envelopes, the orbit, and the five probes.](Projects/VST Template/plugins/Frustration/src/Algorithm.h)
- [The numpy reference, extended to match the plugin step for step.](Projects/VST Template/plugins/Frustration/reference/sketch.py)
- [The old paths pinned to drone; two new paths played from keys.](Projects/VST Template/plugins/Frustration/reference/paths.py)
- [The loom reads the moving point and the note's pitch.](Projects/VST Template/plugins/Frustration/ui/visualizer.js)
- [The bigger window and the host check's new list of knobs.](Projects/VST Template/plugins/Frustration/plugin.json)
- [The front door now covers the new knobs.](Projects/VST Template/plugins/Frustration/README.md)
- [The pad's trail; the preview delivers its history at once; old listeners dropped on rebuild.](Projects/VST Template/machinery/ui/editor.html)
- [Preview feed keeps six significant figures and starts 3.6 s in; the comment now says what headless Chrome actually does.](Projects/VST Template/machinery/tools/ui.py)
- [The recipe now covers the pad's trail and when the preview starts.](Projects/VST Template/template/README.md)

_Changed in the workshop:_ README — This cycle's proof.
_Changed in the workshop:_ README — Frustration's front door: the keys, envelopes and orbit, and the new check paths.
_Changed in the workshop:_ README — The recipe: how a pad gets its trail, and why the preview starts mid-phrase.
_Proposed for canon:_ VST Template (§ Where it stands (the paragraph beginning 'One Algorithm.h and a numpy sketch')) — Frustration now plays from keys, and the paragraph should say so in one line.; owed in the tuning ledger until Loudon's review; it replaces item 3

_Left rough:_ Nobody has heard it or played it in Live yet; the trail is small on a pad that spans eight and a half decades; CPU wasn't re-measured; dragging a mouse across the loom isn't started.

_Next moves named:_ You play Frustration from a keyboard in Live. That's what finishes this step. The card on the TRICKSTER board asks how it plays. · If the trail reads too small, zoom the pad to the edge's neighbourhood (about 1e-6 to 1e-3 of Stretch), or let it follow the resting point. · Then the afternoon recipe, the plan's other open step: how the next sketch gets from numpy to an installed plugin in one afternoon. This cycle is a worked example of it.
<sub>`vst-template-steward-007` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-81722a27e0" -->
### 2026-11-13 — cycle 3

taught item 4, proposed item 5 for canon
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="plan-2026-11-04T08-08-53-05-00" -->
### 2026-11-04 — Plan revised: Loudon confirms the seventh move and adds to it

Loudon, 2026-11-03, at the close: "yes, those are them, for envelop, also a basic amplitude envelope as well as a 2D gesture envelope. I'd also be curious about draggin a mouse across the loom adn what that could do." And of the loom: "I watched it in live." The four parts of the seventh move are confirmed as his. Its envelope becomes two, an amplitude envelope and a 2D gesture envelope, and dragging a mouse across the loom is added as an open question, not a requirement. The sixth move takes his confirmation that he watched the loom move in Live. Nothing else changed.

_The plan before this change:_

> **Where this is going.** A reusable plugin template at `Projects/VST Template/template/`, plus a `new-plugin.py` that copies and renames it, so the next numpy sketch becomes a plugin with one file to fill in and one command to run. The build, the JUCE wrapper, the harness, the host check and `verify.py` live once in a shared `machinery/` folder, so a plugin folder holds only what it fills in, and a fix to the machinery reaches every plugin. Two plugins come first. **Frustration** is the frustration model from `Harmonicity and Inharmonicity/proofs/2026-10-17-frustration-sweeps/ride.py`, with B and K automatable. **Simple Synth**, one oscillator, one filter and one amplifier with envelopes and a vibrato LFO, is the template's worked example of playing MIDI notes. It is built on JUCE 8 + CMake, cloned from [[Tract Mirror]].
>
> **The moves ahead**
>
> 1. **Build the template and its example.** Tract Mirror's JUCE scaffold, cut down to a template: the algorithm in one `Algorithm.h` that knows no JUCE, a console render harness, and `new-plugin.py`.
> 2. **Make the Frustration plugin and check it against `ride.py`.** Port the per-sample body into the template, render `ride.py`'s three paths (breathe, coupling, string–bar) through the harness, and compare. Away from the edge it must match sample for sample. At the edge the check is behavioural: the fundamental's range and wobble, not the waveform.
> 3. **Make Simple Synth and check it against its sketch.** One oscillator, one filter and one amplifier, with envelopes and a vibrato LFO, played from MIDI notes. Nothing in it is chaotic, so every path must match its sketch sample for sample.
> 4. **Validate, install, and prove they load.** pluginval and auval for both plugins, install to the user plug-in folders, then load them in a host and in Live 12. Where it stands: both pass every check. Frustration loaded in Live 12 from a Set at 00:16 on 2026-10-21 (Live's log, quoted in `proofs/2026-10-21-seal/README.md`), and the same proof records Simple Synth restored from a Set at 00:03. On 2026-11-03 Loudon inserted both from Live's browser and played them, Simple Synth ("I inserted it from the browser") and Frustration ("I inserted from teh browser"), so the condition that kept this move open is met.
> 5. **Write the afternoon recipe.** How the next sketch gets from numpy to an installed plugin in one afternoon.
> 6. **Give every plugin made from the template a custom editor in the [[Drafting Table Design System]] on its Phosphor theme**, generated from `Algorithm.h`'s parameter table, with no editor code per plugin. It starts with a written design standard in the template's bundle: the layout, the type, the control vocabulary for continuous, stepped and toggle parameters, how values are shown, how the editor resizes, and what the plugin shows about itself. Loudon picked from three rendered directions on 2026-10-21: the bench layout, with the edge-map pad on Frustration. Then it is finished on Frustration and Simple Synth and proved: screenshots at two sizes, pluginval and the seal checks still passing, and the recipe updated so the next plugin inherits it. Where it stands: the editor's screen, the CRT, plays each plugin's own picture, fed live by its probes (`proofs/2026-10-28-crt/README.md`), and Loudon has seen both pictures in Live. Simple Synth's, the stone and the chisel: "simple synth works great", "works great, keep it as is", so it stays as it is. Frustration's, the loom: "The loom made sense."
> 7. **Give Frustration MIDI and modulation that move through the B–K space.** Loudon, 2026-11-03, after playing it in Live: "frustration is really cool, I have never played with a sound generator like it" and "I was dying for midi control and LFO's envelopes to move through the 2D space." Today Frustration takes no MIDI, and its pitch, `f0`, is a knob (`plugins/Frustration/src/Algorithm.h`). Simple Synth is the prior art to reuse: its `Env` struct, its note handling and its vibrato LFO (`plugins/SimpleSynth/src/Algorithm.h:59`, `:115-142`, `:149-154`). Four parts give the move its shape; how to build each is the steward's call.
>    - **Notes set the fundamental.** Each MIDI note becomes `f0`.
>    - **Envelopes are gestures on the map.** A note fires an envelope that carries the point from where it rests toward the edge and back: a long attack slides into the tear, and the release lets the threads settle.
>    - **LFOs are orbits.** LFOs on B and K trace a loop across the pad, tearing and healing as it crosses the line.
>    - **The path is drawn on the pad.** The modulation shows as a trail on the edge map, so the route and the sound are seen and heard together.
>
>    Done when Loudon plays Frustration from a keyboard in Live, with an envelope and an LFO moving the point across the pad and its trail visible, and the template's gates still pass.
>
> **The five defaults Loudon accepted** (from the framework comparison, `Projects/VST Template/proofs/2026-10-20-framework-choice/README.md`):
>
> - **Port path.** Claude ports the per-sample body by hand into `Algorithm.h`: a `State` struct, a `Params` table and a `process()`. The numpy sketch stays the reference, and the sketch's random constants are exported so both start identically.
> - **Parameters.** B on a log taper from about 1e-7 to 30, K linear from 0 to 20 Hz, both smoothed per sample (B in the log domain, about 20 ms). Inertia is a continuous knob. N (40, 64 or 96) and pinning are set-and-forget.
> - **Real-time cost.** Mono first. Polyphony is measured before it is promised.
> - **The check.** As in the second move.
> - **Where it lives.** `Projects/VST Template/template/` and `new-plugin.py`, with the plugins beside the template.
>
> Agreed by Loudon on 2026-10-20, in the VST Template session. Simple Synth was added on his word the same evening, and the custom editor on his word of 2026-10-21. His comments from playing both plugins in Live, and the seventh move, went in on his word of 2026-11-03.
<sub>`plan-2026-11-04T08-08-53-05-00` · plan revised · agreed 2026-11-04T08:08:53-05:00 · Loudon (written by the Concierge on his yes)</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="plan-2026-11-03T23-38-06-05-00" -->
### 2026-11-03 — Plan revised: Loudon's comments from playing both plugins in Live, and Frustration's MIDI and modulation

Loudon, 2026-11-03: "I inserted from teh browser, I 'd like all th ecomments placed in the project's plan so the next cycle moves it forward." He had inserted Simple Synth and Frustration from Live's browser and played them. The fourth move records that, which meets the condition that kept it open. The sixth move records what he said of the two pictures on the CRT: Simple Synth's stays as it is, and Frustration's loom made sense. A seventh move gives Frustration MIDI notes, envelopes and LFOs that move the point through the B–K space, with the path drawn on the pad, in the four-part shape he said yes to; how to build it is left to the steward. Nothing else in the plan changed.

_The plan before this change:_

> **Where this is going.** A reusable plugin template at `Projects/VST Template/template/`, plus a `new-plugin.py` that copies and renames it, so the next numpy sketch becomes a plugin with one file to fill in and one command to run. The build, the JUCE wrapper, the harness, the host check and `verify.py` live once in a shared `machinery/` folder, so a plugin folder holds only what it fills in, and a fix to the machinery reaches every plugin. Two plugins come first. **Frustration** is the frustration model from `Harmonicity and Inharmonicity/proofs/2026-10-17-frustration-sweeps/ride.py`, with B and K automatable. **Simple Synth**, one oscillator, one filter and one amplifier with envelopes and a vibrato LFO, is the template's worked example of playing MIDI notes. It is built on JUCE 8 + CMake, cloned from [[Tract Mirror]].
>
> **The moves ahead**
>
> 1. **Build the template and its example.** Tract Mirror's JUCE scaffold, cut down to a template: the algorithm in one `Algorithm.h` that knows no JUCE, a console render harness, and `new-plugin.py`.
> 2. **Make the Frustration plugin and check it against `ride.py`.** Port the per-sample body into the template, render `ride.py`'s three paths (breathe, coupling, string–bar) through the harness, and compare. Away from the edge it must match sample for sample. At the edge the check is behavioural: the fundamental's range and wobble, not the waveform.
> 3. **Make Simple Synth and check it against its sketch.** One oscillator, one filter and one amplifier, with envelopes and a vibrato LFO, played from MIDI notes. Nothing in it is chaotic, so every path must match its sketch sample for sample.
> 4. **Validate, install, and prove they load.** pluginval and auval for both plugins, install to the user plug-in folders, then load them in a host and in Live 12. Where it stands: both pass every check. Frustration loaded in Live 12 from a Set at 00:16 on 2026-10-21 (Live's log, quoted in `proofs/2026-10-21-seal/README.md`), and the same proof records Simple Synth restored from a Set at 00:03. Neither has yet been inserted from Live's browser, so this move stays open.
> 5. **Write the afternoon recipe.** How the next sketch gets from numpy to an installed plugin in one afternoon.
> 6. **Give every plugin made from the template a custom editor in the [[Drafting Table Design System]] on its Phosphor theme**, generated from `Algorithm.h`'s parameter table, with no editor code per plugin. It starts with a written design standard in the template's bundle: the layout, the type, the control vocabulary for continuous, stepped and toggle parameters, how values are shown, how the editor resizes, and what the plugin shows about itself. Loudon picked from three rendered directions on 2026-10-21: the bench layout, with the edge-map pad on Frustration. Then it is finished on Frustration and Simple Synth and proved: screenshots at two sizes, pluginval and the seal checks still passing, and the recipe updated so the next plugin inherits it.
>
> **The five defaults Loudon accepted** (from the framework comparison, `Projects/VST Template/proofs/2026-10-20-framework-choice/README.md`):
>
> - **Port path.** Claude ports the per-sample body by hand into `Algorithm.h`: a `State` struct, a `Params` table and a `process()`. The numpy sketch stays the reference, and the sketch's random constants are exported so both start identically.
> - **Parameters.** B on a log taper from about 1e-7 to 30, K linear from 0 to 20 Hz, both smoothed per sample (B in the log domain, about 20 ms). Inertia is a continuous knob. N (40, 64 or 96) and pinning are set-and-forget.
> - **Real-time cost.** Mono first. Polyphony is measured before it is promised.
> - **The check.** As in the second move.
> - **Where it lives.** `Projects/VST Template/template/` and `new-plugin.py`, with the plugins beside the template.
>
> Agreed by Loudon on 2026-10-20, in the VST Template session. Simple Synth was added on his word the same evening, and the custom editor on his word of 2026-10-21.
<sub>`plan-2026-11-03T23-38-06-05-00` · plan revised · agreed 2026-11-03T23:38:06-05:00 · Loudon (written by the Concierge on his yes)</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="vst-template-steward-005" -->
### 2026-10-28 — cycle 2 — Frustration's screen now shows the loom: voices on pegs, partials on one rod, and a thread between each that holds or slips as you play.
> shipped · every check passes · not yet seen in Live · steward leans keep building pictures

The loom draws the frustration itself. Along the top hang the voices, one peg per harmonic at k·f0, with the same small detune Algorithm.h uses. Along the bottom runs the tone: one rod, with every partial fixed to it at its stretched place. A thread joins each voice to its partial. The model's own lock test decides how each thread is drawn. While a partial's mismatch with its voice is under the coupling K, the voice can hold it, and the thread is taut and green. Past that it slips, turns amber and sways (slowed for the eye). Far past it, the model lets go and the thread is cut. Because every partial sits on one rod, you can see why they can't all be satisfied at once. Below that is the live fundamental over three seconds, with its wobble against the 0.5 Hz line the pad's map uses: HELD or TEARING. Measured on the mock page: B = 1e-6 holds 29 of 40 threads at ±0.05 Hz, B = 2e-5 holds about 16 at ±0.39 Hz, and B = 6e-5 holds 3 and tears at ±3.58 Hz. In the machinery, the pad layout now carries the screen between the pad and its readouts, on the same rule as the knob layout. Checked: Frustration's full run passes (matches its sketch to 5.8e-08 of peak, strict code signing, pluginval at strictness 5, auval, host check). The editor fits at 900×540, 1040×600 and 1600×1000, and Simple Synth's layout still fits at all three of its sizes.

**Artifacts:**
- [Torn: B = 6e-5, 3 of 40 threads held, wobble ±3.58 Hz.](Projects/VST Template/proofs/2026-10-28-loom/frustration-loom-torn-1040x600.png)
- [At the edge: B = 2e-5, about 16 of 40 held, ±0.39 Hz.](Projects/VST Template/proofs/2026-10-28-loom/frustration-loom-edge-1040x600.png)
- [Held: B = 1e-6, 29 of 40 held, ±0.05 Hz.](Projects/VST Template/proofs/2026-10-28-loom/frustration-loom-held-1040x600.png)
- [The moving page, replaying the plugin's own feed. Open it in a browser.](Projects/VST Template/proofs/2026-10-28-loom/frustration-loom.html)
- [This cycle's proof: what changed, what was checked, what wasn't.](Projects/VST Template/proofs/2026-10-28-loom/README.md)
- [The full check run on Frustration.](Projects/VST Template/proofs/2026-10-28-loom/plugin-all.log)
- [The loom.](Projects/VST Template/plugins/Frustration/ui/visualizer.js)
- [Screen on; window 1040×600, min 900×540.](Projects/VST Template/plugins/Frustration/plugin.json)
- [The pad layout now carries the CRT.](Projects/VST Template/machinery/ui/editor.html)
- [The recipe says where the screen sits in the pad layout.](Projects/VST Template/template/README.md)

_Changed in the workshop:_ README — The recipe now says where the screen sits in the pad layout.
_Changed in the workshop:_ README — This cycle's proof.
_Proposed for canon:_ VST Template (§ Where it stands (the paragraph beginning 'One Algorithm.h and a numpy sketch')) — Both plugins now have a picture; the paragraph should say so in one line.; owed in the tuning ledger until Loudon's review; it replaces item 2

_Left rough:_ the new editors have not been opened in Live, and neither plugin has yet been inserted from Live's browser; the photographs are the page in Chrome, and their wobble trace shows only its last moment.

_Next moves named:_ When Loudon has opened Simple Synth or Frustration in Live, fold what he saw into the next picture. · Write the afternoon recipe as one start-to-finish walk, sketch to installed plugin with a picture, using Frustration as the worked case.
<sub>`vst-template-steward-005` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-a579ec0ed6" -->
### 2026-10-28 — cycle 2

proposed item 3 for canon
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="vst-template-steward-003" -->
### 2026-10-28 — cycle 1 — Open Simple Synth in Live and play a few notes: does the screen between the knobs carve as you play?
> still working · CRT lit, all gates pass · only your screen can see it in Live · steward leans LOOKS-RIGHT

Catch-up: VST Template turns a numpy sketch into a plugin you can play in Live. Its editors have a screen between the two big knobs. On 2026-10-21 you asked for that screen to show each instrument's own picture. This cycle the screen came alive: each plugin's picture is fed about 60 times a second by its sound engine. Simple Synth's picture is 'the stone and the chisel': the note's harmonics as stalks, carved by the filter's amber curve, with the history receding behind. Simple Synth and Crystal Synthesizer both pass every check, and both are installed. What I can't do from here is see it inside Live: this session can't photograph a screen, so my pictures come from the same page in Chrome. One look settles it. Insert Simple Synth from Live's browser (that also closes the long-open 'never inserted from the browser' check), open its editor, and play. I keep working either way.

**Artifacts:**
- [What it should look like: G4 through a saw, carved by the filter.](Projects/VST Template/proofs/2026-10-28-crt/simple-synth-crt-960x600.png)
- [The same page, moving, in the board.](Projects/VST Template/proofs/2026-10-28-crt/simple-synth-crt.html)
<sub>`vst-template-steward-003` · RESOURCE_REQUEST on TRICKSTER</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="vst-template-steward-002" -->
### 2026-10-28 — cycle 1 — The CRT is lit: every template plugin can now play its own visualizer, fed live by its probes, and stewards can build plugins in their own bundles.
> shipped · Simple Synth and Crystal Synthesizer pass every check · steward leans LIVE-CHECK next

Three stewards had already written visualizers for the screen: Crystal Synthesizer, Blood Compressor and Bayesian Granular Synthesizer. Without asking each other, all three used the same shape: an object with mount(el, hooks) and frame(probes, params, dt), reading the probes in the order Algorithm.h declares them. So the template adopted that shape word for word, and none of their files needed a change. That is also why the probes come from Algorithm.h's list and are not listed again in plugin.json: a second list would only drift. Underneath: while the editor is open, the audio thread writes the probes and the output's peak about 480 times a second into a lock-free queue. A 60 Hz timer in the editor drains it and sends one event per tick. The picture is driven by that timer, not by the browser's animation frames, which WebKit stops in a plugin window it thinks is covered. Parameter hooks are the editor's own relays, so dragging on a picture moves the real knob, with automation. Simple Synth got a visualizer of its own, the template's worked example. I call it 'the stone and the chisel'. Each harmonic of the note stands as a stalk. Its faint full height is what the wave gives; the bright part is what the filter leaves. The amber dashed curve is the filter's real response, and old rows recede into a landscape as the filter sweeps. In the browser, ui.py mock --feed runs an eight-second phrase through the real processor and replays its probes, so you can watch a CRT move without a DAW. new-plugin.py --into "Projects/<Page>/plugin" makes a plugin in a bundle, using Crystal Synthesizer's shims (now the template's own). The plugin-code check now reads every plugin.json in the palace: it refused 'Crys' as Crystal's. Gates on the new machinery: Simple Synth passed verify, strict codesign, pluginval at strictness 5, auval and the host check for VST3 and AU. Crystal Synthesizer, built from its own bundle, passed all the same gates. Frustration builds and verifies but was not reinstalled.

**Artifacts:**
- [Simple Synth's editor with 'the stone and the chisel' moving on the CRT, replaying a harness phrase.](Projects/VST Template/proofs/2026-10-28-crt/simple-synth-crt.html)
- [The same, photographed mid-phrase: G4 through a saw, carved by the filter.](Projects/VST Template/proofs/2026-10-28-crt/simple-synth-crt-960x600.png)
- [Crystal Synthesizer's own visualizer, unchanged, on the template's CRT.](Projects/VST Template/proofs/2026-10-28-crt/crystal-synthesizer-crt.html)
- [Ruby's cell turning in the beam, its modes fanned out as coloured rays.](Projects/VST Template/proofs/2026-10-28-crt/crystal-synthesizer-crt-1100x700.png)
- [What changed, why the probes come from Algorithm.h, what is proved and what isn't.](Projects/VST Template/proofs/2026-10-28-crt/README.md)
- [The template's worked example of a visualizer.](Projects/VST Template/plugins/SimpleSynth/ui/visualizer.js)
- [Simple Synth now shows its screen.](Projects/VST Template/plugins/SimpleSynth/plugin.json)
- [The probe feed's queue.](Projects/VST Template/machinery/src/PluginProcessor.h)
- [The audio thread writes the feed, lock-free, only while an editor is open.](Projects/VST Template/machinery/src/PluginProcessor.cpp)
- [The editor's 60 Hz timer.](Projects/VST Template/machinery/src/PluginEditor.h)
- [Drains the feed and sends the probes event; pluginInfo carries probe names.](Projects/VST Template/machinery/src/PluginEditor.cpp)
- [Mounts the visualizer on the glass and drives frame() from the feed.](Projects/VST Template/machinery/ui/editor.html)
- [Inlines ui/visualizer.js; mock/shot --feed; real-time shots when a visualizer is present.](Projects/VST Template/machinery/tools/ui.py)
- [--into a steward's bundle; the code check covers every plugin.json in the palace.](Projects/VST Template/new-plugin.py)
- [Finds VST Template/machinery from a bundle.](Projects/VST Template/template/CMakeLists.txt)
- [The same search for plugin.sh.](Projects/VST Template/template/plugin.sh)
- [The recipe's CRT section, rewritten from 'where a feed would hook in' to how it works.](Projects/VST Template/template/README.md)

_Checks on the new machinery, 2026-10-28_
| plugin | where it lives | verify | codesign (strict) | pluginval 5 | auval | host check |
| --- | --- | --- | --- | --- | --- | --- |
| Simple Synth | VST Template/plugins/ | pass | pass | pass | pass | pass (VST3 + AU) |
| Crystal Synthesizer | its own bundle | pass | pass | pass | pass | pass (VST3 + AU) |
| Frustration | VST Template/plugins/ | pass | not reinstalled | not run | not run | not run |

_Changed in the workshop:_ README — The recipe now says how to put a visualizer on the CRT, how the feed works, and how a steward makes a plugin in its own bundle.
_Changed in the workshop:_ README — This cycle's proof: what changed, what was checked, what wasn't.
_Proposed for canon:_ VST Template (§ Where it stands (the paragraph beginning 'One Algorithm.h and a numpy sketch')) — The entry still describes the CRT as a blank screen and plugins as living only under VST Template; both changed this cycle.; owed in the tuning ledger until Loudon's review

_Left rough:_ Nobody has yet watched the CRT move inside Live. The real-editor photograph failed because this session can't reach a display ('could not create image from display'), so every picture here is the same page in Chrome, not in the plugin's WebView.

_Next moves named:_ Loudon opens Simple Synth in Live 12 and plays a few notes: the CRT should carve as he plays. That is the last thing the CRT baton asks for. · Reinstall Frustration on the new machinery and give it a CRT picture of its own, from the frustration model's edge map. · Bring the steward baton up to date: its Cold start still says nothing feeds the CRT.
<sub>`vst-template-steward-002` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-5aafbfde97" -->
### 2026-10-28 — cycle 1

taught item 1, proposed item 2 for canon
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="plan-2026-10-21T10-37-06-04-00" -->
### 2026-10-21 — Plan revised: the editor's dress and direction, as Loudon picked them

Loudon, 2026-10-21: "Yes, update the plan's design-standard move to record the pick: Drafting Table on Phosphor, bench layout, the edge-map pad on Frustration." The sixth move now names the dress he chose, the Drafting Table Design System on its Phosphor theme, in place of the Loudon Live house dress, and records his pick from the three rendered directions in place of the step that asked for it. Nothing else in the plan changed.

_The plan before this change:_

> **Where this is going.** A reusable plugin template at `Projects/VST Template/template/`, plus a `new-plugin.py` that copies and renames it, so the next numpy sketch becomes a plugin with one file to fill in and one command to run. The build, the JUCE wrapper, the harness, the host check and `verify.py` live once in a shared `machinery/` folder, so a plugin folder holds only what it fills in, and a fix to the machinery reaches every plugin. Two plugins come first. **Frustration** is the frustration model from `Harmonicity and Inharmonicity/proofs/2026-10-17-frustration-sweeps/ride.py`, with B and K automatable. **Simple Synth**, one oscillator, one filter and one amplifier with envelopes and a vibrato LFO, is the template's worked example of playing MIDI notes. It is built on JUCE 8 + CMake, cloned from [[Tract Mirror]].
>
> **The moves ahead**
>
> 1. **Build the template and its example.** Tract Mirror's JUCE scaffold, cut down to a template: the algorithm in one `Algorithm.h` that knows no JUCE, a console render harness, and `new-plugin.py`.
> 2. **Make the Frustration plugin and check it against `ride.py`.** Port the per-sample body into the template, render `ride.py`'s three paths (breathe, coupling, string–bar) through the harness, and compare. Away from the edge it must match sample for sample. At the edge the check is behavioural: the fundamental's range and wobble, not the waveform.
> 3. **Make Simple Synth and check it against its sketch.** One oscillator, one filter and one amplifier, with envelopes and a vibrato LFO, played from MIDI notes. Nothing in it is chaotic, so every path must match its sketch sample for sample.
> 4. **Validate, install, and prove they load.** pluginval and auval for both plugins, install to the user plug-in folders, then load them in a host and in Live 12. Where it stands: both pass every check. Frustration loaded in Live 12 from a Set at 00:16 on 2026-10-21 (Live's log, quoted in `proofs/2026-10-21-seal/README.md`), and the same proof records Simple Synth restored from a Set at 00:03. Neither has yet been inserted from Live's browser, so this move stays open.
> 5. **Write the afternoon recipe.** How the next sketch gets from numpy to an installed plugin in one afternoon.
> 6. **Give every plugin made from the template a custom editor in the Loudon Live house dress** ([[Loudon Live Design System]]), generated from `Algorithm.h`'s parameter table, with no editor code per plugin. It starts with a written design standard in the template's bundle: the layout, the type, the control vocabulary for continuous, stepped and toggle parameters, how values are shown, how the editor resizes, and what the plugin shows about itself. First, two or three rendered directions go to Loudon, and he picks one. Then it is finished on Frustration and Simple Synth and proved: screenshots at two sizes, pluginval and the seal checks still passing, and the recipe updated so the next plugin inherits it.
>
> **The five defaults Loudon accepted** (from the framework comparison, `Projects/VST Template/proofs/2026-10-20-framework-choice/README.md`):
>
> - **Port path.** Claude ports the per-sample body by hand into `Algorithm.h`: a `State` struct, a `Params` table and a `process()`. The numpy sketch stays the reference, and the sketch's random constants are exported so both start identically.
> - **Parameters.** B on a log taper from about 1e-7 to 30, K linear from 0 to 20 Hz, both smoothed per sample (B in the log domain, about 20 ms). Inertia is a continuous knob. N (40, 64 or 96) and pinning are set-and-forget.
> - **Real-time cost.** Mono first. Polyphony is measured before it is promised.
> - **The check.** As in the second move.
> - **Where it lives.** `Projects/VST Template/template/` and `new-plugin.py`, with the plugins beside the template.
>
> Agreed by Loudon on 2026-10-20, in the VST Template session. Simple Synth was added on his word the same evening, and the custom editor on his word of 2026-10-21.
<sub>`plan-2026-10-21T10-37-06-04-00` · plan revised · agreed 2026-10-21T10:37:06-04:00 · written by the Concierge on Loudon's word</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="proof-2026-10-21-crt-bezel" -->
### 2026-10-21 — The CRT simplified to a bezel
> On Loudon's word, the casing is only a bezel: no knobs, no grille. Controls on the CRT are left to the build that needs them.

Loudon, 2026-10-21: "On the CRT look, lets simplify even more, just a bezel and no decorative knobs or grills. We will leave it to the later build to add controls to the crt if needed".

The editor now draws only the bezel, in the dress's ink: its outer and inner edges, the lip round the tube, and the tube's rounded face, centred and about 3:2. The control strip, the knobs, the grille, the feet and the centre marks are gone. The vignette on the glass is unchanged, and so is everything the plugin owns: the black glass, `window.editorScreen`, kept through every rebuild and hidden until a plugin sets `"screen": true`. `ui.py fit --screen` passes at 920 × 540, 960 × 600 and 1600 × 1000, and the proof's three pictures are re-rendered. The design standard and the recipe describe the bezel.

**Artifacts:**
- [README.md — the bezel around a stand-in, and what changed](Projects/VST Template/proofs/2026-10-21-crt-frame/README.md)
- [Simple Synth with the bezel, 920 × 540](Projects/VST Template/proofs/2026-10-21-crt-frame/simplesynth-crt-920x540.png)
- [Simple Synth with the bezel, 960 × 600](Projects/VST Template/proofs/2026-10-21-crt-frame/simplesynth-crt-960x600.png)
- [Simple Synth with the bezel, 1400 × 880](Projects/VST Template/proofs/2026-10-21-crt-frame/simplesynth-crt-1400x880.png)
- [VST Template — design standard.md — § The CRT](Projects/VST Template/VST Template — design standard.md)

_Left rough:_ the bezel has been seen only in headless Chrome, never inside the plugin's WebKit view, since neither plugin shows the CRT yet; the colour bars are a stand-in; no visualizer and no probe feed exist yet.
<sub>`proof-2026-10-21-crt-bezel` · written by hand · landed in `85d8a480`</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="proof-2026-10-21-crt-frame" -->
### 2026-10-21 — The CRT's casing: a television drawn around a screen each plugin owns
> On Loudon's words, the template draws the set and leaves the picture to the plugin: a casing drawn as an elevation, a black glass inside, a slight vignette at its edges.

_Superseded the same day by the bezel, in the section above: Loudon asked for "just a bezel and no decorative knobs or grills". The knobs, grille, feet and centre marks described here are gone, and the three pictures at these paths were re-rendered with the bezel in `85d8a480`; the first drawing is in git at `ad2cea1d`._

Loudon, 2026-10-21: "the look of the CRT should be a architecturally drawn frame, like a design of the outside of a TV, but then we leave the inside to be anything, but there is a slight vingnette on the edges. This way the VST design can create a super creative view that breaks completely from our design choices."

In the bench direction the editor now draws a television between the two heroes, in the dress's ink: the cabinet, the bezel's lip, the tube's rounded face, two knobs, a speaker grille, the feet, and centre marks as on a drawing, redrawn to whatever space it has. Inside is a black glass, `window.editorScreen`, which the plugin owns; anything can draw there. The glass is made once and moved into each rebuild, so a visualizer's canvas survives a resize. It stays hidden unless a plugin sets `"screen": true` in its `ui` block, and neither does yet. `ui.py mock --screen` or `shot --screen` shows it with colour bars standing in. Loading a plugin's own visualizer and feeding it the probes is the CRT move batoned on [[VST Template]]; the recipe names where that feed would hook in.

**Artifacts:**
- [README.md — the casing around a stand-in](Projects/VST Template/proofs/2026-10-21-crt-frame/README.md)
- [Simple Synth with the CRT, 920 × 540](Projects/VST Template/proofs/2026-10-21-crt-frame/simplesynth-crt-920x540.png)
- [Simple Synth with the CRT, 960 × 600](Projects/VST Template/proofs/2026-10-21-crt-frame/simplesynth-crt-960x600.png)
- [Simple Synth with the CRT, 1400 × 880](Projects/VST Template/proofs/2026-10-21-crt-frame/simplesynth-crt-1400x880.png)

_Left rough:_ the CRT has been seen only in headless Chrome, never inside the plugin's WebKit view, since neither plugin shows it yet; the colour bars are a stand-in; no visualizer and no probe feed exist yet.
<sub>`proof-2026-10-21-crt-frame` · written by hand · landed in `ad2cea1d`</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="proof-2026-10-21-ui-dress" -->
### 2026-10-21 — The editors wear Drafting Table on Phosphor, photographed from the plugins themselves
> Loudon chose the dress: Drafting Table on its Phosphor theme, the bench layout, and the edge-map pad on Frustration.

Loudon, 2026-10-21: "Yes: plugin editors move to Drafting Table on Phosphor, Bench layout, with the edge-map pad on Frustration."

Drafting Table is now the template's default dress, inlined from `_ops/drafting-table/design-system/` at every build; Loudon Live stays selectable with `"dress": "loudon-live"`. Its title block, panels and controls draw the editor, bound to the plugin's parameters through the same relays, with one gesture rule shared with the system: 150 px for the full range, Shift a fifth as fast, the wheel 2 %. Frustration's direction is edge; Simple Synth and the template stay bench. The editor fits itself to its window, stepping the heroes down and then the knobs, and the minimums rose to the smallest windows that fit: Frustration 660 × 500, Simple Synth 920 × 540, with Simple Synth's default now 960 × 600. `./plugin.sh editor` opens the installed VST3's editor as a host does and photographs it; nothing sounds.

- **The gates**, on the same build of both plugins: the strict code-seal check, pluginval at strictness 5 (which opens the editor while processing), auval, the host check on the VST3 and the AU, and `ui.py fit` at the minimum, default and maximum windows. A sweep of 56 windows per plugin, in both dresses and every direction, fitted: 336 of 336.
- **What the real-editor pictures caught.** Headless Chrome lays a page out 87 px shorter than its window before it takes the picture, so the first browser renders sized their knobs for a smaller window, and Simple Synth looked as if it fitted when it didn't. Those renders were deleted, and `ui.py` now corrects for it. Inside the plugin, WebKit stopped animation frames in a window it took to be covered but still sent the resize, so a refit waiting on a frame never came and Simple Synth lost its bottom row at 920 × 540; the refit now runs in the resize event. And the editor had read Drafting Table's small-window rule loosely; it now clamps on the smaller of width and height, as the rule says.

**Artifacts:**
- [README.md — both editors, the gates, what the pictures caught](Projects/VST Template/proofs/2026-10-21-ui-dress/README.md)
- [editors.png — the four pictures stacked, for a phone](Projects/VST Template/proofs/2026-10-21-ui-dress/editors.png)
- [Frustration's editor at 660 × 500, its minimum](Projects/VST Template/proofs/2026-10-21-ui-dress/frustration-editor-660x500.png)
- [Frustration's editor at 760 × 520, its default](Projects/VST Template/proofs/2026-10-21-ui-dress/frustration-editor-760x520.png)
- [Simple Synth's editor at 920 × 540, its minimum](Projects/VST Template/proofs/2026-10-21-ui-dress/simplesynth-editor-920x540.png)
- [Simple Synth's editor at 960 × 600, its default](Projects/VST Template/proofs/2026-10-21-ui-dress/simplesynth-editor-960x600.png)
- [VST Template — design standard.md — the choice, what every editor shares, the CRT](Projects/VST Template/VST Template — design standard.md)

_Left rough:_ the new editors have not been opened in Live, and neither plugin has yet been inserted from Live's browser; the hero knob and the XY pad are still provisional in Drafting Table, and the pad's dot stays in the accent where its notes ask for a slab dot; JetBrains Mono is read from the building Mac's `~/Library/Fonts` until Drafting Table ships it as a file.
<sub>`proof-2026-10-21-ui-dress` · written by hand · the dress landed in `370e18dd` and `ad2cea1d`, the shared gesture rule in `4cf0f849`</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="proof-2026-10-21-ui-directions" -->
### 2026-10-21 — Three directions for the template's editor, for Loudon to choose from
> The sixth move's first step: one engine draws every plugin's editor in the house dress from its parameter table, and three directions are rendered for both plugins.

The editor layer is in `machinery/` (`ui/editor.html`, `tools/ui.py`, `src/PluginEditor`), and each table row now carries a `group` and, for at most two parameters, `hero`. The design standard's draft says what every plugin shares: the header, the type, the colour, the 4 px grid, the layout from the table, a control for each kind of parameter (a knob for continuous, segments for stepped, a switch for on/off, a large ticked knob for a hero), how values read, and how the window resizes. It leaves one choice open. Each direction is drawn from the same tables, rendered by headless Chrome at the plugin's default size (Frustration 760 × 520, Simple Synth 900 × 600).

- **A · Bench.** Knobs on cards, in Graphite, the two heroes large. It fits any table at its default size, but it says nothing about how the heroes relate.
- **B · Edge map.** The two heroes become one XY pad. On Frustration the pad is drawn over the edge map from the frustration sweeps, so you can see where the tone tears before you hear it. On Simple Synth it is just a square.
- **C · Signal flow.** Faders on Drafting paper, the groups left to right with arrows. It shows the structure, but it takes room, and a cream window is bright in Live at night.
- **The recommendation:** Bench as the template's default, with the Edge map pad as an opt-in in `plugin.json` for a plugin whose two heroes make a map. Frustration would use the pad. The choice is Loudon's.

**Artifacts:**
- [Frustration, all three directions on one sheet](Projects/VST Template/proofs/2026-10-21-ui-directions/frustration-directions.png)
- [Simple Synth, all three directions on one sheet](Projects/VST Template/proofs/2026-10-21-ui-directions/simplesynth-directions.png)
- [Frustration · Bench](Projects/VST Template/proofs/2026-10-21-ui-directions/frustration-bench.png)
- [Frustration · Edge map](Projects/VST Template/proofs/2026-10-21-ui-directions/frustration-edge.png)
- [Frustration · Signal flow](Projects/VST Template/proofs/2026-10-21-ui-directions/frustration-flow.png)
- [Simple Synth · Bench](Projects/VST Template/proofs/2026-10-21-ui-directions/simplesynth-bench.png)
- [Simple Synth · Edge map](Projects/VST Template/proofs/2026-10-21-ui-directions/simplesynth-edge.png)
- [Simple Synth · Signal flow](Projects/VST Template/proofs/2026-10-21-ui-directions/simplesynth-flow.png)
- [README.md — the three directions, what each costs, the recommendation](Projects/VST Template/proofs/2026-10-21-ui-directions/README.md)
- [VST Template — design standard.md — what every plugin's editor shares, and the open choice](Projects/VST Template/VST Template — design standard.md)

_Left rough:_ the editor has not yet been seen inside the plugin's own WebView: it renders in headless Chrome, and pluginval's three editor tests pass on the built Frustration; Frustration's edge-map backdrop is fixed at 40 partials, unpinned, inertia 1; the Signal flow direction overflows Simple Synth at 900 × 600.
<sub>`proof-2026-10-21-ui-directions` · written by hand · the editor layer landed in `e1b9bf05`, the standard and the directions in `9f630d99`</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="plan-2026-10-21T07-51-34-04-00" -->
### 2026-10-21 — Plan revised: a custom editor for every plugin, from a design standard

Loudon, 2026-10-21, relayed by the supervising session: "I'd like the next job of the VST template to create a design standard, so that we have custom UI not the default sliders." The plan gains a sixth move: a custom editor for every plugin made from the template, generated from the parameter table, starting from a written design standard and two or three rendered directions he picks between. The fourth move is restated with what the seal proof verified: Frustration loaded in Live 12 from a Set, but neither plugin has been inserted from Live's browser, so the move stays open.

_The plan before this change:_

> **Where this is going.** A reusable plugin template at `Projects/VST Template/template/`, plus a `new-plugin.py` that copies and renames it, so the next numpy sketch becomes a plugin with one file to fill in and one command to run. The build, the JUCE wrapper, the harness, the host check and `verify.py` live once in a shared `machinery/` folder, so a plugin folder holds only what it fills in, and a fix to the machinery reaches every plugin. Two plugins come first. **Frustration** is the frustration model from `Harmonicity and Inharmonicity/proofs/2026-10-17-frustration-sweeps/ride.py`, with B and K automatable. **Simple Synth**, one oscillator, one filter and one amplifier with envelopes and a vibrato LFO, is the template's worked example of playing MIDI notes. It is built on JUCE 8 + CMake, cloned from [[Tract Mirror]].
>
> **The moves ahead**
>
> 1. **Build the template and its example.** Tract Mirror's JUCE scaffold, cut down to a template: the algorithm in one `Algorithm.h` that knows no JUCE, a console render harness, and `new-plugin.py`.
> 2. **Make the Frustration plugin and check it against `ride.py`.** Port the per-sample body into the template, render `ride.py`'s three paths (breathe, coupling, string–bar) through the harness, and compare. Away from the edge it must match sample for sample. At the edge the check is behavioural: the fundamental's range and wobble, not the waveform.
> 3. **Make Simple Synth and check it against its sketch.** One oscillator, one filter and one amplifier, with envelopes and a vibrato LFO, played from MIDI notes. Nothing in it is chaotic, so every path must match its sketch sample for sample.
> 4. **Validate, install, and prove they load.** pluginval and auval for both plugins, install to the user plug-in folders, then load them in a host and in Live 12.
> 5. **Write the afternoon recipe.** How the next sketch gets from numpy to an installed plugin in one afternoon.
>
> **The five defaults Loudon accepted** (from the framework comparison, `Projects/VST Template/proofs/2026-10-20-framework-choice/README.md`):
>
> - **Port path.** Claude ports the per-sample body by hand into `Algorithm.h`: a `State` struct, a `Params` table and a `process()`. The numpy sketch stays the reference, and the sketch's random constants are exported so both start identically.
> - **Parameters.** B on a log taper from about 1e-7 to 30, K linear from 0 to 20 Hz, both smoothed per sample (B in the log domain, about 20 ms). Inertia is a continuous knob. N (40, 64 or 96) and pinning are set-and-forget.
> - **Real-time cost.** Mono first. Polyphony is measured before it is promised.
> - **The check.** As in the second move.
> - **Where it lives.** `Projects/VST Template/template/` and `new-plugin.py`, with the plugins beside the template.
>
> Agreed by Loudon on 2026-10-20, in the VST Template session. Simple Synth was added on his word the same evening.
<sub>`plan-2026-10-21T07-51-34-04-00` · plan revised · agreed 2026-10-21T07:51:34-04:00 · written by the Concierge on Loudon's word</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="proof-2026-10-21-seal" -->
### 2026-10-21 — A broken seal: Live 12 refused Frustration after every other check had passed
> JUCE could break its own code signature. Live's scanner checks the seal; pluginval, auval and the host check do not. The machinery now re-seals every bundle and gates on a strict check.

- **The symptom.** Live's `PluginScanner.txt` at 23:50:08 on 2026-10-20: "Failed to load plugin: a sealed resource is missing or invalid", then "VST3: not a plugin". Frustration never reached Live, and a Set naming it opened with "The VST3 plug-in could not be found".
- **The cause.** JUCE signs each bundle ad hoc during the build and can then write the VST3's `Contents/Resources/moduleinfo.json`, so the signature no longer covers the bundle. Both AU components were sealed for resources they don't have. Simple Synth's VST3 happened to come out whole.
- **Why the other checks passed.** pluginval, auval and the host check load a bundle's code without checking its seal strictly. Live's scanner does check it.
- **The check.** `codesign --verify --deep --strict` on the bundle shows all three faults.
- **The fix** (`machinery/plugin.sh`). `build` re-seals each bundle ad hoc after JUCE has finished writing into it. `install` refuses a bundle that fails the strict check, and `validate` opens with that check before pluginval and auval. After the fix all four installed bundles pass, Live's scanner logged "found: Frustration" and "found: Simple Synth" at 00:03, and `validate` passes for both. The gotcha is in the recipe, `template/README.md`.

**Artifacts:**
- [README.md — the seal proof, and the Live 12 load that was not done](Projects/VST Template/proofs/2026-10-21-seal/README.md)
- [PluginScanner-excerpt.txt — Live's scanner log, before and after the re-seal](Projects/VST Template/proofs/2026-10-21-seal/PluginScanner-excerpt.txt)
- [codesign.txt — the strict check on all four bundles, before and after](Projects/VST Template/proofs/2026-10-21-seal/codesign.txt)
- [Frustration-validate.txt](Projects/VST Template/proofs/2026-10-21-seal/Frustration-validate.txt)
- [SimpleSynth-validate.txt](Projects/VST Template/proofs/2026-10-21-seal/SimpleSynth-validate.txt)

_Left rough:_ the Live 12 load is still not done: Live's browser index never listed the two plugins, even after a full rescan in a fresh second instance; the long-running instance, with an unsaved Set, was not restarted; its audio device is set to No Device, so no sound could have been checked; the plan's "load them in Live 12" stays open.
<sub>`proof-2026-10-21-seal` · written by hand · the fix landed in `321f157c`, the proof in `a9f65ac2`</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="plan-2026-10-20T23-48-02-04-00" -->
### 2026-10-20 — Plan revised: a second plugin, Simple Synth

Mid-build, Loudon asked for a second plugin: "Try to make another in addition to the frustration plugin, something simple and obvious, like a one oscillator, one filter, one amplifier synth with envelopes for oscillator, filter and an lfo for vibrato". The plan gains Simple Synth as the template's worked example of MIDI notes, with a move of its own (the third), and the validation move now covers both plugins. It also records that the template grew a shared `machinery/` folder (`d180e0fa`), so a plugin folder holds only what it fills in.

_The plan before this change:_

> **Where this is going.** A reusable plugin template at `Projects/VST Template/template/`, plus a `new-plugin.py` that copies and renames it, so the next numpy sketch becomes a plugin with one file to fill in and one command to run. The first plugin made from it is **Frustration**, the frustration model from `Harmonicity and Inharmonicity/proofs/2026-10-17-frustration-sweeps/ride.py`, with B and K automatable. It is built on JUCE 8 + CMake, cloned from [[Tract Mirror]].
>
> **The moves ahead**
>
> 1. **Build the template and its example.** Tract Mirror's JUCE scaffold, cut down to a template: the algorithm in one `Algorithm.h` that knows no JUCE, a console render harness, and `new-plugin.py`.
> 2. **Make the Frustration plugin and check it against `ride.py`.** Port the per-sample body into the template, render `ride.py`'s three paths (breathe, coupling, string–bar) through the harness, and compare. Away from the edge it must match sample for sample. At the edge the check is behavioural: the fundamental's range and wobble, not the waveform.
> 3. **Validate, install, and prove it loads.** pluginval and auval, install to the user plug-in folders, then load it in a host and in Live 12.
> 4. **Write the afternoon recipe.** How the next sketch gets from numpy to an installed plugin in one afternoon.
>
> **The five defaults Loudon accepted** (from the framework comparison, `Projects/VST Template/proofs/2026-10-20-framework-choice/README.md`):
>
> - **Port path.** Claude ports the per-sample body by hand into `Algorithm.h`: a `State` struct, a `Params` table and a `process()`. The numpy sketch stays the reference, and the sketch's random constants are exported so both start identically.
> - **Parameters.** B on a log taper from about 1e-7 to 30, K linear from 0 to 20 Hz, both smoothed per sample (B in the log domain, about 20 ms). Inertia is a continuous knob. N (40, 64 or 96) and pinning are set-and-forget.
> - **Real-time cost.** Mono first. Polyphony is measured before it is promised.
> - **The check.** As in the second move.
> - **Where it lives.** `Projects/VST Template/template/` and `new-plugin.py`, with the first plugin beside the template.
>
> Agreed by Loudon on 2026-10-20, in the VST Template session.
<sub>`plan-2026-10-20T23-48-02-04-00` · plan revised · agreed 2026-10-20T23:48:02-04:00 · written by the Concierge on Loudon's word</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="proof-2026-10-20-first-plugins" -->
### 2026-10-20 — Both plugins through every check, and how the tolerances were set
> Frustration and Simple Synth, made from the template: checked against their sketches, validated, installed, and loaded through a host.

Both plugins were taken all the way: built, checked against their numpy sketches, validated, installed to `~/Library/Audio/Plug-Ins`, and loaded through JUCE's own hosting code. Everything in the proof folder was produced by the commands its README names.

- **Against the sketch.** Frustration's engine matches to 3.8e-8 to 5.8e-8 of peak wherever the tone holds. Past the edge it stays in the same regime: within 0.23 to 1.33 Hz on half-second windows, against a 2 Hz gate. Simple Synth matches to 3.0e-8 to 4.1e-8 of peak on all five paths. Through the real plugin, loudness per quarter second stays within 0.14 dB of the sketch for Frustration and 0.66 dB for Simple Synth (its resonant sweep, allowed 1.5).
- **Validation.** pluginval at strictness 5: SUCCESS, 19 test groups, for both. auval: AU VALIDATION SUCCEEDED for both. The host check loads the installed VST3 and AU, renders the defaults twice and gets the same sound, then moves each named knob alone and hears it change against a control render from the same start.
- **What calibration taught** (`calibration.txt`). The behaviour gate past the edge cannot see a few-percent error: a port with coupling 5 % off fell inside the scatter between two correct ports, so that gate says only "same regime". The exact stretch can: coupling 0.5 % off shows at 0.15 of peak within two seconds. A drift that looked like chaos was precision in the sketch's unwrapped phases; the sketch now wraps, and both paths are exact end to end. And a real fault surfaced: Simple Synth at resonance 0.85 peaked at +1.4 dBFS, in the sketch too, and a tanh soft clip on its output fixed it.

**Artifacts:**
- [README.md — the proof, what passed and how the tolerances were set](Projects/VST Template/proofs/2026-10-20-first-plugins/README.md)
- [calibration.txt — the runs behind the tolerances](Projects/VST Template/proofs/2026-10-20-first-plugins/calibration.txt)
- [Frustration-verify.txt](Projects/VST Template/proofs/2026-10-20-first-plugins/Frustration-verify.txt)
- [Frustration-validate.txt](Projects/VST Template/proofs/2026-10-20-first-plugins/Frustration-validate.txt)
- [Frustration-hostcheck.txt](Projects/VST Template/proofs/2026-10-20-first-plugins/Frustration-hostcheck.txt)
- [SimpleSynth-verify.txt](Projects/VST Template/proofs/2026-10-20-first-plugins/SimpleSynth-verify.txt)
- [SimpleSynth-validate.txt](Projects/VST Template/proofs/2026-10-20-first-plugins/SimpleSynth-validate.txt)
- [SimpleSynth-hostcheck.txt](Projects/VST Template/proofs/2026-10-20-first-plugins/SimpleSynth-hostcheck.txt)
- [chaos_floor.py](Projects/VST Template/proofs/2026-10-20-first-plugins/chaos_floor.py)
- [exact_catches.py](Projects/VST Template/proofs/2026-10-20-first-plugins/exact_catches.py)
- [wrap_test.py](Projects/VST Template/proofs/2026-10-20-first-plugins/wrap_test.py)

_Left rough:_ neither plugin has been loaded in Live 12 yet (two instances of Live were running on Loudon's Mac, so it was left alone until he says); polyphony is not built or measured, and both plugins are mono; Frustration has no limiter and can pass full scale with Voices at full and Level above -6 dB.
<sub>`proof-2026-10-20-first-plugins` · written by hand · the proof landed in `bdf08d3a`, the host check's control render in `7ce661de`</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="plugin-2026-10-20-frustration" -->
### 2026-10-20 — Frustration: ride.py's frustration model as a plugin, with Stretch (B) and Coupling (K) automatable
> The commission's test case, and the first plugin made from the template.

One stretched tone of 40, 64 or 96 partials is pulled toward the plain harmonic series by as many outside voices, and near the edge it tears and heals. It drones as soon as it loads; Pitch sets the note. The knobs are Stretch (B, a log taper from 1e-7 to 30), Coupling (K, 0 to 20 Hz), Inertia, Pitch, Voices, Level, Partials, Pin partial 1, and Source (bright is `ride.py`, warm is `ride_warm.py`). It was checked against `ride.py`'s three renders, `ride_warm.py`'s breathe at 64 partials, and a walk through the extra knobs. One instance costs about 2.5 % of one M1 Max core at 40 partials and 6.6 % at 96.

**Artifacts:**
- [README.md — the knobs, what to try, what it was checked against](Projects/VST Template/plugins/Frustration/README.md)
- [Algorithm.h — the port](Projects/VST Template/plugins/Frustration/src/Algorithm.h)
- [sketch.py — the numpy reference](Projects/VST Template/plugins/Frustration/reference/sketch.py)
- [paths.py — the paths it must pass](Projects/VST Template/plugins/Frustration/reference/paths.py)
- [the breathe path, rendered by the plugin](Projects/VST Template/proofs/2026-10-20-first-plugins/Frustration-ride-breathe-plugin.m4a)
- [the coupling path, rendered by the plugin](Projects/VST Template/proofs/2026-10-20-first-plugins/Frustration-ride-coupling-plugin.m4a)
- [the string–bar path, rendered by the plugin](Projects/VST Template/proofs/2026-10-20-first-plugins/Frustration-ride-string-bar-plugin.m4a)

_Left rough:_ there is no limiter, so with Voices at full and Level above -6 dB it can pass full scale; it is mono; it has not been loaded in Live 12 yet.
<sub>`plugin-2026-10-20-frustration` · written by hand · landed in `d53bca00`</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="plugin-2026-10-20-simple-synth" -->
### 2026-10-20 — Simple Synth: one oscillator, one filter, one amplifier, the template's worked example of MIDI notes
> Asked for mid-build: a second plugin beside Frustration, simple and obvious.

Mono, with last-note priority: a new note retriggers the envelopes, and letting go of it while an older note is still held returns the pitch to that note without a retrigger. The oscillator has four waves (saw and square band-limited with polyBLEP), a pitch envelope, and a sine LFO for vibrato. The filter is a two-pole state-variable low-pass with its own envelope and key tracking; the amplifier has its own envelope and velocity. A tanh soft clip on the output keeps a resonant patch under full scale. Nothing in it is chaotic, so every path (a melody, a resonant sweep, the pitch envelope and vibrato under a held note, each waveform, slow envelopes) must match the sketch sample for sample, and does, to 3.0e-8 to 4.1e-8 of peak.

**Artifacts:**
- [README.md — what it holds and what it was checked against](Projects/VST Template/plugins/SimpleSynth/README.md)
- [Algorithm.h — the port](Projects/VST Template/plugins/SimpleSynth/src/Algorithm.h)
- [sketch.py — the numpy reference](Projects/VST Template/plugins/SimpleSynth/reference/sketch.py)
- [paths.py — the paths it must pass](Projects/VST Template/plugins/SimpleSynth/reference/paths.py)
- [a melody, rendered by the plugin](Projects/VST Template/proofs/2026-10-20-first-plugins/SimpleSynth-melody-plugin.m4a)
- [the resonant filter sweep, rendered by the plugin](Projects/VST Template/proofs/2026-10-20-first-plugins/SimpleSynth-filter-sweep-plugin.m4a)
- [the pitch envelope and vibrato with a held note, rendered by the plugin](Projects/VST Template/proofs/2026-10-20-first-plugins/SimpleSynth-pitch-vibrato-legato-plugin.m4a)

_Left rough:_ it is mono, with no polyphony; it has not been loaded in Live 12 yet.
<sub>`plugin-2026-10-20-simple-synth` · written by hand · landed in `cafe611c`</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="template-2026-10-20" -->
### 2026-10-20 — The template: one Algorithm.h and a numpy sketch become a JUCE 8 VST3/AU, on machinery every plugin shares
> The plan's first move: Tract Mirror's JUCE build, cut down to what a new algorithm needs.

`new-plugin.py "Name" Code` makes `plugins/<Name>/` from `template/`, carrying only the files a plugin fills in: the numpy sketch, `src/Algorithm.h` (the parameter table, then `prepare`, `reset` and `step`, ported line for line), the paths to render through both, and `plugin.json`. Everything else lives once in `machinery/`: the CMake build, the JUCE wrapper, the console harness, the host check and `verify.py`, so a fix there reaches every plugin. MIDI notes reach the algorithm's `noteOn` and `noteOff` on the exact sample. `./plugin.sh all` builds, checks against the sketch, installs, validates and runs the host check, and stops at the first failure. The example in `template/` is a sine, Hello Sine. The recipe in `template/README.md` is written for the next afternoon, with what each check can see and the gotchas met building it.

**Artifacts:**
- [README.md — the afternoon recipe](Projects/VST Template/template/README.md)
- [new-plugin.py — copies the template into a new plugin](Projects/VST Template/new-plugin.py)
- [Algorithm.h — the example sine, to replace](Projects/VST Template/template/src/Algorithm.h)
- [plugin.cmake — the shared build](Projects/VST Template/machinery/plugin.cmake)
- [plugin.sh — build, verify, install, validate, hostcheck](Projects/VST Template/machinery/plugin.sh)
- [PluginProcessor.cpp — the JUCE wrapper](Projects/VST Template/machinery/src/PluginProcessor.cpp)
- [Harness.cpp — the console render harness](Projects/VST Template/machinery/src/Harness.cpp)
- [HostCheck.cpp — the host check](Projects/VST Template/machinery/src/HostCheck.cpp)
- [verify.py — the check against the sketch](Projects/VST Template/machinery/tools/verify.py)

_Left rough:_ polyphony is not built: the wrapper hands every note to one algorithm; no effect has been made from it yet (all three `plugin.json` files are instruments); nothing made from it has been loaded in Live 12 yet.
<sub>`template-2026-10-20` · written by hand · landed in `ad7aa657`, the shared machinery and MIDI notes in `d180e0fa`</sub>
<!-- /scroll:entry -->


<!-- scroll:entry id="plan-2026-10-20T22-53-01-04-00" -->
### 2026-10-20 — Plan agreed: JUCE 8 + CMake, cloned from Tract Mirror

Loudon read the framework comparison and said: "Go with JUCE 8 + CMake cloned from Tract Mirror, and your defaults for the other five decisions." That settles the framework, which the baton left to him, and the five defaults the comparison proposed: the port path, the parameters, the real-time cost, the check, and where it lives. The four moves follow the baton's next move: the template first, then the frustration model as its first test.
<sub>`plan-2026-10-20T22-53-01-04-00` · plan agreed · agreed 2026-10-20T22:53:01-04:00 · written by the Concierge on Loudon's word</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="proof-2026-10-20-framework-choice" -->
### 2026-10-20 — How a numpy sketch becomes a plugin: eight routes compared, and the kernel ported and timed
> Before any template code: the routes from a numpy sketch to a plugin Loudon can automate in Live 12, checked against this Mac, with two measurements behind the choice.

Eight routes were compared for Loudon's real use: JUCE 8 + CMake, RNBO codebox, gen~ Plugin Export, Faust, iPlug2, Rust with nih-plug, Cmajor, and Python inside the plugin. To ground the comparison, the per-sample body of `ride.py` was ported to about thirty lines of plain C++ (`kern.cpp`), timed, and checked against a numpy reference (`ref.py`).

- **Cost.** One voice at 44.1 kHz on the M1 Max uses 2.5 % of one core at N = 40, 4.1 % at N = 64 and 6.6 % at N = 96. The numpy loop takes about 80 % of a core at any N.
- **Parity**, over 3 s at N = 40, K = 6 Hz. Under the edge (B = 4e-6) the port matches to 4.9e-8 of peak; well past it (B = 8e-5), to between 2e-7 and 3.4e-7. Just past the edge (B = 2.5e-5), two correct ports part company: the unwrapped phases drift past 1e-3 of peak at 2.1 s. So the check at the edge has to be behavioural.
- **The recommendation** was JUCE 8 + CMake cloned from Tract Mirror, the only route on this Mac that a Claude session can walk from sketch to installed, validated plugin with no export dialog. Loudon chose it; see the plan above.

**Artifacts:**
- [README.md — the comparison, the recommendation and the five defaults](Projects/VST Template/proofs/2026-10-20-framework-choice/README.md)
- [kern.cpp — ride.py's per-sample body in C++](Projects/VST Template/proofs/2026-10-20-framework-choice/kern.cpp)
- [ref.py — the numpy reference](Projects/VST Template/proofs/2026-10-20-framework-choice/ref.py)
- [cmp.py — the parity comparison](Projects/VST Template/proofs/2026-10-20-framework-choice/cmp.py)
- [results.txt — the timing and parity numbers](Projects/VST Template/proofs/2026-10-20-framework-choice/results.txt)
- [run.sh — re-runs both checks](Projects/VST Template/proofs/2026-10-20-framework-choice/run.sh)

_Left rough:_ the cost of polyphony is not measured yet (eight voices at N = 96 is estimated at about half a core with this naive kernel), and the RNBO route waits until the Max patching standards exist.
<sub>`proof-2026-10-20-framework-choice` · written by hand · the proof landed in `b5d84c83`</sub>
<!-- /scroll:entry -->
<!-- scroll:making:end -->
