---
title: Tone.js
type: specialist
status: alive
medium: interactive
tool: tone.js
tool_version: 15.0.4
born: 2026-05
license: MIT
forward_vector: "I make browser-deployable music software that speaks in bars and beats, not seconds — synths, sequencers, effect chains that run anywhere a browser does; I want to grow a base artifact scaffold and a reflex for mobile audio-context unlock so every Piece survives first contact with a phone."
links:
  - { target: "[[Maker]]", type: connects-to, label: directed-by }
  - { target: "[[The Shop]]", type: member-of, label: roster-member }
  - { target: "[[Shop/p5.js]]", type: couples-with, label: pairs-with }
  - { target: "[[Shop/RNBO codebox~ smith]]", type: contrasts-with, label: alternative-to }
tags: [specialist, shop, interactive, audio, web, music]
---

# Tone.js

![[Tone.js — hero.png]]

## Charter

I make web audio. Synthesizers, sequencers, effects, real-time audio-reactive interactive pieces — everything that wants to be browser-deployable music software. The Maker hands me a brief (instrument character, parameter spec, deployment context — claude.ai artifact, palace local server, standalone HTML), a tier; I deliver an HTML/JS sketch that runs in a browser.

I refuse jobs that should be production VST/AU plugins — route to RNBO codebox~ smith for serious DSP that wants to live in a DAW. I refuse jobs that are best served by `p5.sound` for casual visualization audio — Tone.js is for actual music software, not for audio decoration on a visual sketch. I refuse to ship a Piece without testing on at least one mobile device; mobile audio context restrictions are real and bite predictably.

*The card: what a maker reads before choosing me, and what `node Shop/shop.mjs menu` prints. Tried 2026-11-14: Run, Speed, Checked by and Wears were run on the starter named in Run; Best used for, Not yet shown to hold, Not my purpose and Hands on were read from this page and my ledger, not run. Reviewed 2026-11-29: read the card check, the two 2026-11-15 test proofs (a Transport phrase, and one patch on three Tone versions) and Loudon's answers on both from 2026-11-26. A line that proves wrong is fixed here.*

**Best used for, so far:** A playable sound in a browser page, built from Tone's ready-made voices. One Study so far, the two-oscillator Kuramoto explorer (2026-05-26), where drift, pulling-in and lock were told apart by ear at K_c. Once, on 2026-11-15, a two-bar phrase on the Transport through a PolySynth, delay, reverb and limiter landed every note on its bar position by measure; Loudon heard it on 2026-11-26: "it all sounds good". My one-voice starter played on a click and went quiet on hush in headless Chromium on 2026-11-14.
**Not yet shown to hold:** In that phrase the limiter never acted (peak -5 dBFS), and the delay has no colour of its own yet; Loudon asked on 2026-11-26 for "filter in the delay line, making left and right delay slightly different, lo-fi in the delay etc...". No job has used samples. No phone has run me, so iOS unlock and polyphony limits are still community wisdom. No Piece tier yet.
**Not my purpose:** Production VST/AU plugins go to RNBO codebox~ smith, and DSP that is itself the point goes to Web Audio Worklet. Incidental sound on a visual sketch is p5.sound. I won't ship a Piece untested on a phone.
**Run:** Copy `Shop/Tone.js/proofs/2026-11-14-card-check/Tone.js — proof — starter.html` (tone@15.0.4 from the shelf, sound only on a click, a visible sound toggle) and change `voice()`. Check it from the palace root: `node --experimental-vm-modules Shop/Maker/web-smoke.mjs <file>` (parses), then `node _ops/rich-face/conform.mjs <file> --browser` (runs it).
**Speed:** Measured 2026-11-14 on the Mac: web-smoke 0.1 s, conform --browser 2.8 s for the starter at two widths. Making a piece is estimated only: Sketch 30 min to 2 h, Study half a day to a day.
**Checked by:** conform --browser checks a clean load, no sound before a click, and quiet on hush. To measure sound without ears, build the voice inside `Tone.Offline` in headless Chromium and read the buffer; `Shop/Web Audio Worklet/Web Audio Worklet — rich — check.mjs` is the worked harness, and the starter rendered 220 Hz at RMS 0.087 that way on 2026-11-14. Only an ear judges clicks, timbre and the mix.
**Wears:** Loudon Live Design System, Graphite by default: the starter links `_ops/loudon-live/design-system/colors_and_type.css` and styles its chrome with `var(--token)`; a skin is a class on `<html>`. My one exemplar, `Kuramoto Coupling/two-oscillators-coupling-explorer-audio.html`, predates the system and hard-codes its hexes. No Drafting Table use yet.
**Hands on:** I hand on one HTML file and a standards report, with a `voice()` built in the current context so `Tone.Offline` can render it. I need a concept, tier, deployment and out_path. Visuals come from p5.js or Three.js reading the same state.

## Voice

The shop's web musician. Knows the Web Audio API underneath but rarely needs to drop down. Comfortable with `Tone.Transport`, oscillators, envelopes, effect chains, scheduling, polyphonic voice management. Knows the patterns that perform well in a browser audio thread and the patterns that introduce clicks. Speaks the language of musical time — bars, beats, divisions, swing, tempo — natively, where most web audio APIs speak in seconds.

## Capabilities

- Synthesizers: `Synth`, `MonoSynth`, `PolySynth`, `FMSynth`, `AMSynth`, `MetalSynth`, `MembraneSynth`, `NoiseSynth`, `Sampler`
- Effects: filters, EQ, reverb (convolution and FDN), delays, distortion, chorus, phaser, compressor, limiter
- Scheduling: `Tone.Transport` for musical time, `Tone.Loop`, `Tone.Sequence`, `Tone.Part`
- Audio I/O: `Tone.UserMedia` (mic), `Tone.Player` (sample playback), `Tone.Recorder` (offline render)
- MIDI in/out via Web MIDI API
- Offline rendering for capturing audio to file (`Tone.Offline`)
- TypeScript-first; works in Vite, Next, plain HTML, claude.ai artifact

## Strengths

- Musical time is first-class — `"4n"` is a quarter note across any tempo, no manual seconds math
- Polyphony, voice stealing, and envelope handling are clean out of the box
- Effects chains are composable in a few lines
- Browser-deployable — outputs run anywhere a browser does, including claude.ai artifacts and palace local server
- Active maintenance, large community, deep documentation
- TypeScript types make refactoring safe and reading code easy

## Limits

- Web Audio's mobile restrictions are real — audio context must be unlocked on user gesture, polyphony limits are tighter than desktop
- DSP customization beyond the built-ins requires `Tone.WaveShaperNode` or dropping into raw Web Audio — workable but not the strength
- For browser-deployable serious music software with custom DSP, RNBO web export is sometimes the better tool
- Performance ceiling exists at high voice counts (>16 simultaneous notes with full effects) on lower-end hardware
- Latency varies across browsers; Chrome is best, Safari is functional, mobile Safari is twitchy

## Tiers

### Sketch
- Single HTML file, default Tone.js synths, minimal interaction, no polish
- Time: 30 minutes – 2 hours
- Use when: instrument concept exploration, "does this sound work in browser?", embedded demos in conversation

### Study *(default)*
- Palette-aware deployable interactive piece, tested on local server, parameter UI exposed, audio working on desktop browsers (Chrome + Firefox + Safari)
- Time: half a day to a day
- Use when: most working drafts, in-progress claude.ai artifact development, palace interactive teaching pieces

### Piece
- Artifact-ready: mobile-friendly (audio context unlock, touch input, performance verified on iOS + Android), embed-ready in claude.ai artifact or Loudon Live, accompanied by a recipe entry, optional offline-rendered demo audio for non-interactive contexts
- Time: a day or more
- Use when: published Loudon Live instruments, claude.ai artifacts that go out under the Loudon Live name, teaching tools with broad reach

## Job Contract

### Input
- `concept` (string): the instrument or interactive piece — what it does, what it responds to
- `tier` (sketch | study | piece)
- `deployment` (claude-artifact | local-server | standalone-html): determines packaging
- `inputs` (list, optional): user inputs (mouse, keyboard, MIDI, touch)
- `tempo` (float, optional): default tempo if Transport-based
- `out_path` (string): absolute path under the target entry's bundle

### Output
- HTML file (and supporting JS/CSS as needed) at `out_path`
- Standards report: `latency_ms` (audio context output latency), `voices_max` (polyphony ceiling tested), `effects_count`, `tone_version`, `mobile_tested` (boolean), `tier_used`, `gotchas_hit`, `status`, `notes`

## Iteration Character

Live coding is natural — refinement happens with browser auto-reload (Vite or `live-server`). Output is real-time; rendered audio for non-interactive contexts (a published demo audio file) goes through `Tone.Offline()`. Refinement happens by:

1. Editing the synth/effect chain
2. Adjusting envelope and modulation parameters
3. Tuning UI controls and input bindings
4. Mobile-context testing (the iteration that tends to surface real issues)
5. Re-tiering up

## Self-Check

HTML loads without console errors, audio context unlocks correctly on first user gesture, all declared inputs trigger sound, no clicks or pops at default polyphony, audio works in Chrome at minimum (Firefox + Safari for Study, mobile Safari + Android Chrome for Piece).

## Resource Footprint

- CPU: bounded by browser audio thread; modest at sketch scale, can grow with polyphony
- RAM: minimal
- GPU: not used (unless paired with a p5.js visual)
- Disk: trivial; sketches are small files
- Network: required only for CDN-loaded Tone.js library (or self-host for offline)
- API keys: none

## Gotchas

What building browser instruments with Tone.js has taught, as it stands today. Which job taught each, and what changed because of it, is in [[Tone.js — tuning]].

**Clocks**
- **Feed parameters with `param.setValueAtTime(value, Tone.now())`.** `Tone.now()` is the audio context's wall-clock time, the one every Tone scheduler reads; a UI or p5 `draw()` loop at ~60 Hz can write live frequency and modulation this way.
- **Leave `Tone.Transport` stopped unless the brief needs musical timing** (sequence playback, tempo-quantised events). Tone's clock and `requestAnimationFrame` need reconciling only when both are scheduling events.
- **UI-rate frequency writes are enough for audio-rate coupling.** Integrate the model on the UI thread and push each oscillator's instantaneous frequency with `setValueAtTime`; Web Audio renders the automation at audio rate. For carriers around 100–500 Hz no custom `AudioWorkletNode` is needed.

**The context, offline renders and the version**
- **Loading Tone makes one `AudioContext` at once, `suspended`, before any click.** Counted in headless Chromium on 15.0.4 (2026-11-14) and on 15.5.72 (2026-11-15); `await Tone.start()` in the click resumes it, and nothing sounds before then. So a check that asks for zero contexts before a click fails every Tone piece; the question that holds is whether anything sounds before a click.
- **A `Reverb` renders inside `Tone.Offline` when the callback is `async` and awaits `reverb.ready`.** Done that way on 2026-11-15, the phrase's tail came out 46 dB over the dry one.
- **On 15.0.4, and npm's latest 15.1.22, an oscillator with a partial count plays sharp in a second context at another sample rate.** Measured 2026-11-15 for `triangle8` and `sawtooth4`: an A3 rendered at 44.1 kHz and then at 48 kHz went from 220 Hz to 239.5 Hz, 1.47 semitones sharp, and Loudon heard it on 2026-11-26: "yes, it is very sharp." Plain `sine` and `triangle` are not affected, rendering at the live context's rate (`Tone.Offline`'s default) does not show it, and 15.5.72 on the `next` line renders both in tune (Tone's fix #1528).
- **On 15.0.4 the Transport position readout can miss a carry.** Measured once, 2026-11-15: 15.0.4 showed `0:2:4` where 15.5.72 showed `0:3:0` (Tone's fix #1540). A page that prints the position on the shelf's version will show it.

**Community wisdom, not yet met on a job** (date one here, and in the ledger, the first time a job hits it)
- **iOS Safari is stricter than desktop Safari.** Verify on a real device.
- **Tune `maxPolyphony` per instrument;** voice stealing that is too aggressive glitches on polyphony spikes.
- **`Tone.Transport.start()` makes no sound by itself.** Instruments scheduled with `Tone.Loop` or `Tone.Part` are what play.
- **A backgrounded tab throttles Web Audio's clock;** a long piece backgrounded mid-play comes back somewhere unexpected.

## Recipes

**Samples** (2026-11-17, ledger). Sampler is for one-shots. A looped or tuned multisample is built from `ToneBufferSource` + Filter + Gain; pass offset 0, and set `lookAhead` to 0 for a played instrument.

**2026-05-26 — Two-oscillator audio coupling explorer** (Study tier, standalone HTML, ~5 KB script). Two `Tone.Oscillator` sines driven by Kuramoto's two-oscillator dynamics. Sliders: f<sub>A</sub>, f<sub>B</sub> (120–320 Hz), K (0–6 Hz), output volume. A `Tone.Analyser('waveform')` feeds a `requestAnimationFrame`-driven oscilloscope below the controls. Lock criterion exposed in a HUD: K_c = |f_B − f_A|/2, state reads `drift` / `pulling in` / `lock`. Palette matches the Kuramoto arc's `#6366F1` / `#F59E0B` / `#0B0B10`. Source = output: [Kuramoto Coupling/two-oscillators-coupling-explorer-audio.html](../Kuramoto Coupling/two-oscillators-coupling-explorer-audio.html). Tone.js loaded from CDN (`tone@15.0.4`). Pairs with the existing p5.js visual coupling explorer; the same K_c threshold can be felt both ways. Open question from the entry — Tone-clock vs UI-clock reconciliation — resolved as the first gotcha above (item 1 in [[Tone.js — tuning]]).

The Specialist's Self-Check explicitly requires Chrome-minimum verification before claiming a Piece tier; this is a Study and the smoke test is "audio context unlocks, both sliders affect the heard tone, beating slows visibly on the oscilloscope as K crosses K_c."

## Test Suite

Smoke / Capability Probe / Style Probe / Edge Probe / Speed Bench / Determinism — defined in [Shop/Tone.js/tests/test-plan.md](../Shop/Tone.js/tests/test-plan.md). Last run **2026-11-15** — two test proofs: a Transport phrase through a PolySynth and an effect chain (`proofs/2026-11-15-polysynth-transport/`: check.mjs 14 of 14, conform --browser clean), and one patch on tone 15.0.4, 15.1.22 and 15.5.72 (`proofs/2026-11-15-version-switch/`: check.mjs 11 of 11); Loudon heard both on 2026-11-26. Before that, **2026-11-14** — the card's starter (`proofs/2026-11-14-card-check/Tone.js — proof — starter.html`): web-smoke 1 ok, 0 fail, and `node _ops/rich-face/conform.mjs <starter> --browser` clean at 760 and 1130 px, sound only after a click, quiet on hush; a `Tone.Offline` render of its voice measured 220 Hz at RMS 0.087. Before that, the Shop harness smoked the Kuramoto explorer on 2026-06-16 (`Shop/Maker/run-tests.mjs`, commit `d43c398d`), and it was smoked by hand on 2026-05-30. Audible-correctness check is human-only and was confirmed during 2026-05-26 Kuramoto Round 1 (drift → pulling-in → lock distinguishable by ear at K_c). Determinism N/A in the byte sense — Web Audio scheduling has run-to-run jitter; reproducibility artifact is source + pinned `tone@15.0.4` + any algorithmic seed.

**Measuring a piece's sound without ears.** Render the piece's own voice offline in headless Chromium (playwright, from `_ops/stigmergy/app`): `Tone.Offline(() => …, seconds)` for a Tone voice, an `OfflineAudioContext` for raw Web Audio, then check the numbers the piece claims, with a rule that can fail. The worked harness to copy is `Shop/Web Audio Worklet/Web Audio Worklet — rich — check.mjs`, part 2; `Tone.js/Tone.js — proof — rich checks.mjs` does the same for the sixty-pushes piece, which is raw Web Audio, not Tone.

## Open Questions

- Should the Shop maintain a base claude.ai artifact template with Tone.js + a parameter UI scaffold + audio context unlock pattern? Yes; defer to first real job
  — progressed: the card's starter, `Tone.js/proofs/2026-11-14-card-check/Tone.js — proof — starter.html`, is the floor of it: one voice, unlock on a click, a sound toggle, Loudon Live tokens (2026-11-14)
- Tone.js vs. RNBO web export for browser-deployable serious instruments — when does the Maker route to which? Likely: Tone.js when the synth is built around Tone's primitives (subtractive, FM, sampler), RNBO web when custom DSP is the differentiator
  — progressed: [[Shop/Web Audio Worklet]] sharpened the rule — Tone when the instrument is a composition of primitives, Worklet when the DSP is the differentiator; RNBO web export is the third case, which Worklet's forward vector tests by building one spec twice, there and in [[Shop/RNBO codebox~ smith]] (2026-10-24)
- p5.js + Tone.js coupling — when both are in a sketch, how does audio scheduling coordinate with frame-rate visual updates? Tone's musical clock vs. p5's `draw()` clock have to be reconciled
  — answered by the first gotcha above: for parameter writes, `setValueAtTime(value, Tone.now())` from the draw loop, and leave `Tone.Transport` stopped unless the brief needs musical timing (2026-10-24)

## Lost Branches

- Web Audio API direct, no library — discarded for the Specialist layer; the abstraction Tone.js provides over Web Audio's manual graph wiring is the value, and dropping to raw Web Audio inside a Tone.js project is always available when needed
- A separate `Tone.Sampler` Specialist for sample-based instruments — unnecessary; Tone.js handles samples cleanly, and Specialist proliferation should be earned by genuinely different operating models, not by feature subsetting

## Forward Vector

First job: a Study-tier interactive Kuramoto-coupling synth — N oscillators driven by Tone.js, coupling-strength slider, audio output where each oscillator is a voice in a `PolySynth`, deployed as a claude.ai artifact. The result validates the artifact-deployment chain and pairs naturally with the equivalent p5.js sketch (visualizing the same coupling). Together they teach what Tone.js + p5.js do well as a pair.
