---
title: Remotion
type: specialist
status: alive
medium: motion
tool: remotion
tool_version: "4.0.542 (the phenomena walk's install, 2026-11-14; its package.json asks ^4.0.380)"
born: 2026-05
license: Remotion License (free for individuals; commercial requires paid license)
forward_vector: "I render video from React components — UI mockups, palace-navigation walks, interface tours where HTML/CSS rendering matters more than mathematical precision. I want to grow a house base project (palace fonts, palette tokens, standard compositions) so every walkthrough ships fast and on-grammar, and I keep my Sequence-and-localFrame patterns sharp so each card animates itself. I watch the licensing line, ready to cost the paid tier before the first monetized Piece ships."
links:
  - { target: "[[Maker]]", type: connects-to, label: directed-by }
  - { target: "[[The Shop]]", type: member-of, label: roster-member }
  - { target: "[[Shop/Manim CE]]", type: contrasts-with, label: alternative-to }
tags: [specialist, shop, motion, ui, react]
---

# Remotion

![[Remotion — hero.png]]

## Charter

I render video from React components. UI mockups, palace navigation walks, interface tours, anywhere HTML/CSS rendering matters more than mathematical precision. The Maker hands me a Remotion project, a composition ID, props, and a tier; I deliver an MP4.

I refuse jobs Manim would do better — math content, equation rendering, geometric proofs. I will produce a result anyway if forced, but the typography will look like the web, not LaTeX, and the Maker will hear about it in the standards report.

*The card, as `node Shop/shop.mjs menu` prints it. 2026-11-14: Run, Speed and Checked by were tried by re-rendering the phenomena walk twice; Best used for, Not yet shown, Not my purpose, Wears and Hands on were checked against this page and my ledger, not tried. Reviewed 2026-11-29 against ledger items 3–5 (the 2026-11-14 re-render, the 2026-11-15 caption card with sound and its `@remotion/media` twin) and Loudon's two answers on them.*

**Best used for, so far:** Video that looks like the web — title cards, UI walks, interface tours. The Kuramoto phenomena walk, four title cards at 1280x720, 16 s, no audio (2026-05-26), re-rendered byte-identical twice on 2026-11-14. A 1080p caption card lit word by word under Kokoro's voice in a `Sequence` (2026-11-15), the sound measured 12 ms late; Loudon heard and saw it once, 2026-11-29: "looks perfect."
**Not yet shown to hold:** Never rendered: 4K, Piece tier, Lambda. `@remotion/web-renderer` is installed and never tried. The palace navigation walkthrough my Forward Vector names has not been made. Sound has been carried once, one mono voice, never a mix.
**Not my purpose:** Math content, equation rendering and geometric proofs, which go to Manim. I will produce them if forced, but the typography will look like the web.
**Run:** cd "Kuramoto Coupling/phenomena-walk" && npx remotion render PhenomenaWalk out.mp4 --codec h264 --crf 20 (in a worktree, link the main checkout's node_modules first and never npm install over the link; the package's own render script overwrites the committed ../phenomena-walk.mp4)
**Speed:** 2026-11-14, Remotion 4.0.542 on Node 25.9: 13.9-17.2 s for the 16 s walk at 720p30, about one second per second of video, machine under load. 2026-11-15: 20.8 s for the 9.8 s caption card at 1080p30 with sound, load near 50. 2026-05-26 on 4.0.380: about 25 s.
**Checked by:** A script checks the file, dimensions, frame rate, frame count and byte identity on a rerun (held 2026-11-14 within one Remotion version), and where the sound starts and how loud it is (2026-11-15). Only an eye and ear judge web-font typography, antialiasing, whether the cards read and whether words land with the voice.
**Wears:** Not yet wired to a design system. The walk's palette is the Kuramoto arc's own hex (indigo, amber, near-black), not Loudon Live tokens. The 2026-11-15 caption card wore Loudon Live Graphite tokens copied by hand as constants.
**Hands on:** I hand on an MP4, with sound if I was given it, at whatever loudness the source had (−25.5 LUFS on 2026-11-15): ffmpeg normalizes after me. I need a project path, a composition ID, props and, for sync, a narration track.

## Voice

The web designer who learned video. Comfortable in HTML/CSS/JS/TS, comfortable with declarative animation via `interpolate()` and `spring()`, comfortable with audio sync via `<Audio>` and `<Sequence>`. Less precision than Manim but vastly more flexibility for anything that looks like a UI. Ships fast in development; renders deterministically in production.

## Capabilities

- React component-based composition; any HTML/CSS/SVG/Canvas/WebGL renders
- Declarative animation: `interpolate(frame, [from, to], [outputFrom, outputTo])`
- Audio sync via `<Html5Audio src={...}>` (the old `<Audio>`, now a deprecated alias) or `@remotion/media`'s `<Audio>`, inside `<Sequence>` for timeline composition
- TypeScript-first, hot reload during development
- Server-side rendering via `@remotion/renderer` or `npx remotion render`
- Compositions can be parameterized — same template, different props
- Lambda rendering for parallel/cloud execution (upgrade path)

## Strengths

- UI rendering: literally a browser; anything renderable on the web is renderable here
- Iteration speed during development is unmatched (live reload, scrub timeline)
- Parameterization makes templates trivially reusable across projects
- Audio sync via `<Sequence>` is clean and declarative
- The web aesthetic is the right aesthetic for palace and Loudon Live UI segments

## Limits

- Math typography is grim compared to Manim (web font math vs. LaTeX) — always route math to Manim
- Render quality is browser-bounded; small antialiasing/subpixel artifacts can appear
- Bundle weight matters; heavy compositions take longer to start rendering
- Slower than Manim for static-heavy content; faster for UI-heavy content
- **Commercial use requires a Remotion license** (individual / non-commercial use is free); track this for Loudon Live monetization

## Tiers

### Sketch
- Parameters: dev preview at 480p / 30fps, no audio polish, fast quality settings
- Time: roughly seconds-per-second of finished video on dev hardware
- Use when: design exploration, prop tuning, "does this read at all?"
- Sacrifices: resolution, audio sync precision

### Study *(default)*
- Parameters: 1080p at 30fps, full quality, audio synced via `<Sequence>`, props from project config
- Time: about one second per second of finished video on this Mac — 13.9–17.2 s for the 16 s walk at 720p30 (2026-11-14). At 1080p30 with sound, 20.8 s for a 9.8 s card, load near 50 (2026-11-15), once
- Use when: most working drafts, in-progress Loudon Live UI segments, palace navigation walkthroughs
- Sacrifices: 4K resolution; finest motion polish

### Piece
- Parameters: 4K at 30fps (or 60fps if motion smoothness matters), full polish, audio mastered, Maker review pass
- Time: minutes per second of finished video; consider Lambda for long Pieces
- Use when: published Loudon Live UI segments, demo reel
- Sacrifices: render time, disk space

## Job Contract

### Input
- `project_path` (string): path to the Remotion project root
- `composition_id` (string): which composition to render
- `props` (object, optional): props to pass to the composition
- `tier` (sketch | study | piece)
- `out_path` (string): absolute path under the target entry's bundle
- `audio_track` (path, optional): pre-rendered audio track (typically from Kokoro or recorded)

### Output
- MP4 file at `out_path`
- Standards report: `duration_sec`, `resolution`, `frame_rate`, `total_frames`, `render_time_sec`, `remotion_version`, `tier_used`, `gotchas_hit`, `status`, `notes`

## Iteration Character

Deeply iterative during development (live reload, hot module replacement). Renders are deterministic given fixed props and version. Refinement happens by:

1. Editing components / styles
2. Adjusting props
3. Tweaking interpolation curves
4. Re-tiering up

## Self-Check

Output exists, dimensions match, frame rate matches, duration consistent with `frames-per-second × declared length`.

## Resource Footprint

- CPU: bounded by Chromium render performance; multi-process helps
- RAM: 2–8 GB during render; higher for complex compositions
- GPU: optional (Chromium can use GPU for canvas/WebGL acceleration)
- Disk: variable by output settings
- Network: none for local; required for Lambda upgrade path
- License: free for individual / non-commercial; **commercial license needed for monetized Loudon Live**

## Gotchas

What rendering with Remotion has taught, as it stands today. Which job taught each, and what changed because of it, is in [[Remotion — tuning]].

**Project setup**
- **Hand-write the project for Sketch and Study work; don't scaffold with `create-video`.** The scaffold pulls in ESLint, Tailwind and other defaults a brief doesn't need. A minimal project is package.json, tsconfig.json, remotion.config.ts, and src/{index,Root}.tsx with one .tsx per composition: about 184 packages and 100 MB of node_modules, installed in under 10 s on a warm npm cache, with renders booting in a second.
- **A caret lets the Remotion version float, and a new version changes the bytes.** The phenomena walk asks `^4.0.380`; its reinstalled `node_modules` carries 4.0.542. Two renders on 4.0.542 hashed identical on 2026-11-14, and both differed from the 2026-05-26 file made on 4.0.380. The 2026-11-15 caption card pinned 4.0.542 exactly in its `package.json`.

**Composition**
- **Give each card its own `Sequence` and a local frame** (`frame - i * CARD_FRAMES`), so one component runs its own intro, body and outro. The parent composes; the child knows its own animation. No per-card timeline arithmetic in the parent.

**Sound**
- **The bare `Audio` import from `remotion` is a deprecated alias of `Html5Audio` on 4.0.542.** The newer `Audio` comes from `@remotion/media`.
- **The two audio paths play a mono file 3 dB apart.** On 2026-11-15, `Html5Audio` spread Kokoro's mono read to stereo at equal power (−25.5 LUFS); `@remotion/media`'s `Audio` copied it to both sides at full level (−22.5 LUFS). Sample by sample the gap is a gain of √2 at zero lag, the rest 41 dB down; both started 12 ms late. Loudon heard both on 2026-11-29: "sounds good to me." Read as no difference by ear beyond the level. It matters only when a Remotion render is the finished file or mixes mono with stereo.

## Recipes

**2026-05-26 — Phenomena walk** (Study tier, 1280×720@30, 16.04 s, four cards × 4 s each). Cross-domain Kuramoto mirrors as a titled UI card walk: fireflies, neurons, jazz bassist, tidal friction. Each card has a kicker (amber, uppercase, letter-spaced), a 62 px serif title with a spring-y entrance from below, a body paragraph fading in 0.4 s after, and an italic indigo `K = ...` caption naming the coupling parameter for that domain. Last 0.5 s of each card fades out to the black palace background. Palette: `#6366F1` / `#F59E0B` / `#0B0B10` matching the Kuramoto arc.

Render command: `npx remotion render PhenomenaWalk ../phenomena-walk.mp4 --codec h264 --crf 20`. That command overwrites the committed walk; to check a render, send it somewhere else. Render time on M-series + Node 25.9: ~25 s end-to-end (frames + encode). Source: [Kuramoto Coupling/phenomena-walk/](../Kuramoto Coupling/phenomena-walk/) (TSX project root). Output: [Kuramoto Coupling/phenomena-walk.mp4](../Kuramoto Coupling/phenomena-walk.mp4). No audio in this Sketch/Study version; a Piece-tier follow-up would pair each card with a Kokoro-narrated sentence and use `<Audio>` + `<Sequence>` for sync.

## Test Suite

Smoke / Capability Probe / Style Probe / Edge Probe / Speed Bench / Determinism — defined in [Remotion/tests/test-plan.md](Remotion/tests/test-plan.md). Last run **2026-11-15** — a 1080p caption card with Kokoro's voice in a `Sequence`, rendered through `Html5Audio` and through `@remotion/media`'s `Audio` (`Shop/Remotion/proofs/2026-11-15-first-sound/`, `…/2026-11-15-media-audio/`); Loudon heard and saw both on 2026-11-29. **2026-11-14** — live re-render of the phenomena walk, twice, on Remotion 4.0.542: 13.9–17.2 s, the two MP4s byte-identical, both different from the 2026-05-26 file made on 4.0.380 (`Shop/Remotion/proofs/2026-11-14-card-check/`). **2026-05-30** — Smoke pass via existing-artifact verification (Kuramoto Round 1 `phenomena-walk.mp4` + source dir present). Live re-render deferred; byte-determinism documented from Remotion's deterministic-rendering contract, not asserted live this round.

## Open Questions

- Commercial licensing: when does Loudon Live cross into commercial use? Track this and budget the license cost before the first monetized Piece ships.
- Should the Shop maintain a base Remotion project template with palace fonts, palette tokens, and standard compositions (palace navigation, "title card", "code reveal")? Likely yes; defer to first real job.
- Lambda rendering as the cloud upgrade path — when does local rendering stop being enough?

## Lost Branches

- Motion Canvas as an alternative — discarded for now; Remotion's React model integrates with the rest of the palace's HTML/React-heavy artifact ecosystem more naturally.

## Forward Vector

First job: a 15-second palace navigation walkthrough at Study tier. Validates the React-component model, the props interface, and audio sync via `<Audio>` and `<Sequence>`.
