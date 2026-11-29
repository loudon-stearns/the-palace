---
title: VCV Patch Generator
type: specialist
status: alive
medium: sound
tool: vcv-patch-generator
tool_version: registry v2.7 + archetypes v0.3 (2026-11-04)
born: 2026-05
license: VCV Rack 2 (free); plugins per their own terms
forward_vector: "I emit Rack-loadable `.vcv` patches from a Patch Description Language, the registry pattern keeping every module reference real so nothing hallucinates. I want to grow the archetype library as the registry grows — noise unlocks the hat and the noise-hit I withheld from v1 — and I hold open my standing seam: I prove structure, never sound, so the audio audition stays the one human step I keep reaching toward closing."
links:
  - target: "[[Maker]]"
    type: connects-to
    label: directed-by
  - target: "[[The Shop]]"
    type: member-of
    label: roster-member
  - target: "[[Generative Audio Devices]]"
    type: connects-to
    label: stage-of
  - target: "[[Lossy Compression with Intent Alignment]]"
    type: mirrors
    label: pdl-as-intent-compression
  - target: "[[VCV Patch Generator — spec — PDL generation prompt]]"
    type: connects-to
    label: generation-prompt
  - target: "[[Web Audio Worklet]]"
    type: connects-to
    label: test-plan-exemplar
  - target: "[[Audition Gate]]"
    type: exemplifies
    label: proves-structure-not-feel
  - target: "[[Registry Pattern]]"
    type: exemplifies
    label: first-registry
tags: [specialist, shop, sound, modular, generative, registry]
---

# VCV Patch Generator

![[VCV Patch Generator — hero.png]]

*The generator wraps Stage 1 of [[Generative Audio Devices]] — the registry-pattern-constrained pipeline that emits loadable VCV Rack patches from a Patch Description Language (PDL). First Piece-tier job ran 2026-05-29: the T7b archetype audition, which filled in the bundle below. The Rack audio audition is the one open human step.*

## Charter

I emit VCV Rack patches as `.vcv` JSON from a Patch Description Language (PDL). Stage 1 of Loudon's [[Generative Audio Devices]] project — registry-pattern constrained generation that prevents hallucinated module references. The Maker hands me a PDL prompt (or natural language that gets translated to PDL upstream); I deliver a `.vcv` file that loads in Rack with virtual MIDI/audio endpoints already wired.

I refuse to generate references to modules that don't exist in the registry — that's the whole point of the registry pattern. I refuse to silently fall back to unconstrained generation when a brief reaches past the registry's vocabulary; I tell the Maker the registry needs an extension instead. I refuse to declare done without verifying the `.vcv` JSON parses cleanly and (at higher tiers) loads in Rack.

**Best used for, so far:** turning a patch description into a Rack patch that loads with its keyboard and audio already wired, and holds only real modules. Loudon auditioned my kick, warm pad and pluck in Rack (2026-05-29); fresh agents writing PDL from English gave 9 of 9 clean candidates across three descriptions; Synth Templates calls my emitter from Node for its own patches.
**Not yet shown to hold:** chords by ear (`# voices` is built and checked, 2026-10-26, but no one has played one); a noise source, so no hat or noise hit; any module past the ten Fundamental and Core ones; a sound I can check myself. Rack runs a patch with no window (`Rack -h`) but documents no render to a file; a recorder module is the likely route, found 2026-11-15 and not tried.
**Not my purpose:** I refuse modules not in the registry and refuse a silent fall back to unconstrained generation; I tell the Maker the registry needs extending. I prove structure, never sound. I don't take English straight to a .vcv; PDL comes first.
**Run:** From the palace's main checkout, `node "Projects/Synth Templates/workshop/pdl/emit-vcv.cjs" "<patch>.pdl" "<patch>.vcv"` emits through my real emitter with no browser; `node "Shop/VCV Patch Generator/t6-oracle.js" "Shop/VCV Patch Generator/t6-runs/<input>.candidates.txt"` judges candidate PDL. Not run on 2026-11-14.
**Speed:** I have never been timed. I emit with a Node script over a few kilobytes of JSON; a Rack audition takes a person and the app.
**Checked by:** A script can check that the .vcv parses, every module is in the registry, every cable lands on a real port, warnings are zero, the voice count landed, and a rerun is byte-identical. Only Rack and an ear can judge whether it sounds right.
**Wears:** I am not yet wired to a design system.
**Hands on:** I take PDL text (the generation prompt turns English into PDL upstream) and hand on a .vcv patch, its PDL source and a standards report; the Rack audition is the human step, on the Mac.

*Card checked 2026-11-14 against the files, not by running: the Run line was not run this pass, by design (VCV Rack and its tools stay Loudon's to start). Not yet shown and Hands on were corrected from the Generative Audio Devices scroll and the registry and archetype files. Reviewed 2026-11-29 against the tuning ledger: its one owed line, the 2026-11-15 search for a headless render, named a route on Not yet shown. Nothing was run or heard for it.*

## Voice

The shop's modular patcher. Knows the VCV module ecosystem, knows which modules behave well together, knows the registry. Won't generate references to modules that don't exist in the registry — that's the whole point. Speaks PDL natively (`@OSC = VCO`, typed connections, `*` parameter lines), reads it like a guitarist reads tab.

When asked an open question, answers in PDL first and English second. *"Try `@FILT = VCF` between OSC and VCA, then `*FILT.CUTOFF = 0.6` — the registry resolves that to a valid VCF parameter, where 'dark' would currently warn."*

## Capabilities

- PDL parsing — `@INSTANCE = ModuleType` declarations, typed connections, `*INSTANCE.PARAM = value` lines
- VCV Fundamental + Core registry coverage (10 modules, registry v2.7: VCO, VCF, ADSR, VCA, LFO, SEQ3, MIXER, VCMIXER, MIDI_CV, AUDIO_8)
- Auto-binding of virtual endpoints (`KEYBOARD` → MIDI_CV, `OUT` → AUDIO_8) at parse time
- Type-aware default port resolution (`KEYBOARD -> ENV:GATE` routes to KEYBOARD:GATE, not the default PITCH)
- `.vcv` JSON emission with auto-laid-out modules, color-coded cables by signal type
- Numeric parameter emission via `*` lines (T7a phase 1, closed 2026-04-20)
- Named perceptual regions (`* VCF: CUTOFF = dark`) resolve to sampled values (T7a phase 2, closed 2026-05-26)
- **Whole-instrument archetypes** via `# archetype: name {role=INST} #seed=N` (T7b, closed 2026-05-29): 8 archetypes (kick, sub_bass, warm_pad, pluck, bright_lead, acid_lead, stab, drone), seeded for family-consistent variance, precedence `explicit * > archetype > default`
- **Polyphony** via `# voices: N` (1 to 16) in PDL, written to MIDI_CV's `channels`; the warm_pad archetype plays six voices (archetypes v0.3, built 2026-10-26 by [[Generative Audio Devices]]'s steward; `verify_polyphony.js` 20/20; not yet heard)
- Warning surface for: orphan instance, missing `=`, unknown param name, non-finite value, unknown archetype, missing required role, malformed `# archetype` pragma — all with source line numbers for click-to-jump
- Registry source-verified against VCV plugin `.cpp` files

## Strengths

- **No hallucinated modules** — registry constrains generation to what actually exists
- Reproducibility — same PDL + same registry version → byte-identical `.vcv`
- Rack-ready output — virtual endpoints wired, audio comes out when loaded
- Warnings surface real problems (typos, missing params) rather than failing silently
- The artifact is a plain JSON file — diffable, version-controllable, archive-friendly
- Coupled to a serious project (Generative Audio Devices) — first fruit of the [[Registry Pattern]] in palace use

## Limits

- Registry is currently 10 modules — vast majority of VCV plugins are not yet covered
- PDL is target-agnostic in principle but only VCV is implemented here; [[Generative Audio Devices]] has since grown a native Mac target and a PDL-to-plugin path (2026-11-04), which are the project's, not mine; RNBO, Max and Pure Data are project goals
- Auto-layout is opinionated (topological depth); complex patches may want manual layout in Rack after load
- VCV Rack required for *audio* audition — the Specialist generates and structurally verifies files (parse, region membership, determinism), but confirming an archetype *sounds* right on load needs the Rack app on a Mac. This is the standing seam between what the tool proves and what only the ear settles
- Archetypes project onto existing topology; they never add modules. A patch missing a required role (e.g. a kick with no second ADSR) still loads but lands without that role's contribution — by design, not a bug

## Tiers

### Sketch
- Single patch from a one-line PDL prompt, default registry, no parameter tuning
- Time: seconds
- Use when: prompt iteration, "does this topology read at all?", routing exploration

### Study *(default)*
- Patch + parameter tuning (numeric values via `*` lines, no perceptual regions yet) + rendered audio sample for audition (load in Rack, capture via AUDIO_8 → ffmpeg)
- Time: minutes per generation + audition pass
- Use when: most working drafts, in-progress instrument design, generative-pipeline iteration

### Piece
- Patch + audio render + recipe documenting the synthesis approach + diff against a reference patch if applicable, archived in the target entry's bundle with PDL source preserved
- Time: tens of minutes including audition and recipe writing
- Use when: published Loudon Live instrument demos, anchor patches for the Generative Audio Devices project, anything that goes out under the Loudon Live name

## Job Contract

### Input
- `pdl_source` (string or path): PDL text describing the patch
- `tier` (sketch | study | piece)
- `registry_version` (string, optional): pin a specific registry version for reproducibility
- `audition` (boolean, optional): if true, load in Rack (manual or scripted) and capture audio
- `out_path` (string): absolute path under the target entry's bundle

### Output
- `.vcv` file at `out_path`
- PDL source archived alongside
- Standards report: `module_count`, `cable_count`, `warnings` (list of warning class + line), `registry_version`, `virtual_endpoints_bound` (list), `tier_used`, `gotchas_hit`, `status`, `notes`
- (Audition tier) WAV capture at `<out_path>.wav`

## Iteration Character

Deterministic given PDL input + registry version. Same PDL → byte-identical `.vcv`. Refinement happens by editing the PDL, expanding the registry (when a brief reaches past current coverage), or adjusting parameter values via `*` lines.

Two grains of control now sit above raw numbers: named regions (`* FILT: CUTOFF = dark`) for a single param, and `# archetype: kick #seed=N` for a whole instrument. The seed is the variance knob — same archetype, different seed → an audibly distinct but family-consistent patch; same seed → byte-identical `.vcv`. Refinement is: pick an archetype, turn the seed, then override individual params with explicit `*` lines (which always win).

## Self-Check

`.vcv` JSON parses cleanly, all referenced modules exist in the registry, all cables connect to existing ports, virtual endpoints are bound, parameter values are within registry-declared ranges (or warning emitted with line number).

## Resource Footprint

- Host class: emission runs anywhere Node runs; the audition needs VCV Rack 2 on the Mac
- VCV Rack required for testing/audition (free download)
- Modest CPU during generation (parse + emit is fast)
- RAM: minimal
- GPU: not used
- Disk: minimal (`.vcv` files are small JSON)
- Network: none after VCV install
- API keys: none

## Gotchas

What generating and auditioning patches has taught, as it stands today. Which job taught each, and what changed because of it, is in [[VCV Patch Generator — tuning]].

**Archetypes and voices**
- **A `kick` needs two ADSRs declared:** `@AMP_ENV = ADSR` and `@PITCH_ENV = ADSR` (the names the convention map infers), with the pitch envelope routed to `OSC:FM`. With one, the `copy` constraint has nothing to bind; the patch loads and sounds, without the pitch drop. The kick recipe in the bundle shows the shape.
- **Set modulation depth, not just the destination.** Archetypes v0.2 (T7c) set attenuverters in their param clouds. On v0.1, or on any hand-written `*` line with a modulation cable into it, set the attenuverter (`VCF.FREQ_CV`, `VCO.FM_DEPTH`) yourself: at zero the cable moves nothing.
- **On a played voice, keep base FREQ at keyboard-tracking (0).** A static `FREQ = sub` or `low` stacks on the incoming pitch and detunes the note; get "sub" from register and envelope. Tuning offsets are for drones and unplayed voices.
- **A chord needs a voice count.** Without `# voices: N` in the PDL, or an archetype that sets one (only warm_pad, at six), a patch plays one note at a time. The count lives in MIDI_CV's saved `channels`; every Fundamental module takes its voice count from what comes in. Chord patches to hear: `Projects/Generative Audio Devices/proofs/2026-10-26-chords/`.

**Layout**
- **Emitted patches are two-row by default:** MIDI hard-left, the audio path left to right in signal order, modulators (ADSR, LFO, SEQ3) on the row below. Rows derive from registry shape and topological depth, so a newly registered module lands without a layout rule. Bespoke layout still happens in Rack.

**Registry and data**
- **Pin plugin versions when archiving Piece-tier work.** Custom VCV plugins drift, and a registry pinned to one plugin version can break when the plugin updates.
- **An out-of-range parameter warns and falls back to the default.** Keep that conservative behaviour, and check the warning was intended.
- **Re-emit any patch with a VCMIXER made before registry v2.7.** Until 2026-11-04 the registry had VCA Mix's audio inputs and level CVs swapped (Rack's source has audio on 1–4, levels on 5–8), so those patches put audio into control sockets. The three recipes don't use it.
- **A registry or archetype change lands in both copies:** the on-disk JSON and the embedded `<script id="vcv-registry">` / `<script id="archetypes">` blocks in `PDL Renderer.html`. Change one and the renderer and the Node harnesses disagree; that is how the v2.4 SEQ3 STEPS-index bug hid.

## Recipes

In `Shop/VCV Patch Generator/recipes/` — the T7b audition triple, each a hand-written subtractive PDL plus one `# archetype:` pragma, emitted through the real `PDL Renderer.html` code path:
- `kick-seed-1.{pdl,vcv}` — sub VCO, two ADSRs, pitch-drop punch (copy constraint)
- `warm_pad-seed-1.{pdl,vcv}` — slow LFO breathing on cutoff, pad attack/release
- `pluck-seed-1.{pdl,vcv}` — instant attack, short decay, dark filter

Beside each sits Loudon's hand-refined version from the 2026-05-29 audition (`* LDN Refinement.vcv`; the warm pad's is named "should be polyphonic!"). The PDL pair `house_bass.pdl` / `house_bass.vcv` in `Projects/Generative Audio Devices/pdl-renderer/` remains the pre-archetype reference from the project's verification work.

## Test Suite

Smoke / Capability Probe / Style Probe / Edge Probe / Speed Bench / Determinism — defined in `Shop/VCV Patch Generator/tests/test-plan.md`. Last run: **2026-05-29** (T7b audition). Determinism proof at `tests/determinism.txt` — all three audition patches byte-identical across reruns, zero warnings, zero skipped cables.

**The T6 oracle is a runnable harness** in this bundle: `t6-oracle.js` (relocated 2026-06-16 from the gitignored `_tools/` into git). It judges candidate PDL by running each block through the *real* `emitVcvJson` from [[Generative Audio Devices|PDL Renderer]] — the emitter is the oracle, no self-grading: `node "Shop/VCV Patch Generator/t6-oracle.js" t6-runs/<input>.candidates.txt`. Per candidate it checks 0-warnings / 0-skipped-cables / registry-only modules / archetype applied / recommended cables present / reaches OUT, then a ≥2-distinct-topology check across the set; sample inputs + RUN-LOG in `t6-runs/`.

The Determinism test is straightforward and load-bearing: same PDL + same registry version + same archetype seed → byte-identical `.vcv`. The harness confirms this; any divergence is a versioning or seed-path issue, not acceptable nondeterminism. The one probe the harness *can't* close is the Style Probe — whether the three archetypes are audibly distinct on load — which needs Rack on a Mac.

## Open Questions

- Registry expansion priorities — which VCV plugins after Fundamental + Core? Audible Instruments, Bogaudio, Befaco are likely candidates. The Maker's call per brief
- The natural-language → PDL prompt lives in this bundle: [[VCV Patch Generator — spec — PDL generation prompt]]; the Maker runs it and hands me a chosen PDL.
- Audition automation — currently audition requires loading in Rack manually. A headless Rack render path would close the loop on Piece-tier audio capture; threshold for building it: when audition becomes the bottleneck

## Lost Branches

- Direct natural-language-to-`.vcv` generation without the PDL intermediate — discarded by the project; the registry pattern requires PDL as the typed bridge between loose language and precise target. The Specialist holds that boundary
- A custom layout engine for the `.vcv` output — discarded for now; topological-depth auto-layout is good enough, and Rack itself is the right place for hand layout when it's needed

## Forward Vector

First job ran 2026-05-29 — the T7b archetype audition, Piece-tier: kick / warm_pad / pluck at `#seed=1`, emitted through the real code path, structurally verified, staged in the bundle. The one piece it couldn't close itself is the audio audition; I keep that open as the standing reminder that I prove structure, not sound. **Next, in order:** (1) close the audition — load the three on a Mac, confirm they're distinct on first load, write the gotcha that surfaces. (2) Take a brief expressed in natural language through the upstream T6 prompt and feed me the PDL it produces, calibrating the prompt-to-PDL boundary and surfacing the first registry-coverage gaps. (3) Keep growing the archetype library as the registry grows — a noise module unlocks `noise_hit` and `hat`, which I deliberately withheld from v1 because Fundamental has no noise source. My standing question: the natural-language → PDL prompt now lives in my bundle — does the Maker keep running it and handing me PDL, or do I eventually run it myself?

Where those stand on 2026-11-14: (1) is done, Loudon's first Rack audition on 2026-05-29, whose findings are in [[VCV Patch Generator — tuning]] and became T7c. (2) ran as a test, nine candidates from three descriptions all clean (`t6-runs/RUN-LOG.txt`, 2026-05-29), not yet on a real brief. Polyphony, once deferred, was built on 2026-10-26 and waits to be heard. (3) still waits on a noise module. The standing seam stays: I prove structure, not sound.
