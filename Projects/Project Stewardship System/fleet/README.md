---
title: "README"
born: 2026-10-16
links:
  - target: "[[Project Stewardship System]]"
    type: connects-to
    label: workshop-of
forward_vector: "I am the workshop where Project Stewardship System builds its fleet reading — a script that gathers every steward's record into one dataset, a written reading of it, and a dashboard of stewardship health — until the reading earns a steward of its own."
---

# fleet — the fleet-reading workshop

The workshop for the scroll's Plan move G: the script that reads every steward's record into one dataset, the written fleet reading, and the stewardship-health dashboard. Workshop, not house — make freely here.

## What is here

- `fleet-reading.mjs` — reads every steward's record (the registry, each runtime's `state.json` and `history.jsonl`, the live and archived board, each scroll, the cycle transcripts' cost lines, the heartbeat's last batch, the triage digest) into `fleet.json`, then builds the dashboard. Read-only outside this folder. It classifies with the lane's own helpers from `_ops/stigmergy/orchestrator/src/`, so it can't disagree with the PROJECTS deck.
- `dashboard.template.html` — the page, in the house dress (Graphite, Drafting in light mode), with the review layer inlined at build.
- `reading.json` — the written reading: the headline and the suggestions, in the page's own words. Rewritten by hand each reading.
- `fleet.json`, `Stewardship Health.html` — generated. Open the HTML in a browser; steward names open their scrolls in Obsidian.
- `vst-path.mjs` — the VST path reading (Plan move H): for each of the nine stewards moved to the VST Template, whether its plugin is built, checked, installed (and whether the install is older than the build), any Live Set it wrote, its open asks, and Loudon's verdict from playing it. Writes `vst-path.json` and `VST Path — play sheet.html`. Whether he played one is the one thing it can't read from disk: add his verdict's board id to `HEARD` when it lands.

- `all-eight/` — the eight installed plugins in one Live Set, `All eight plugins.als`: a MIDI track each, played in turn (261 bars at 100 bpm, about 10½ minutes), a locator at each plugin's start. Shepard Tone's and Blood Compressor's tracks are lifted whole from their stewards' Sets; the other six ride the short guesses in `all-eight/rides/`, the two delays on Blood Compressor's drum loop (`drum-loop.wav`, a WAV, so it stays on this Mac). Remake: `python3 "Projects/Project Stewardship System/fleet/all-eight/make-set.py"`. Torus Singer joins once it is installed.
  Each track's Info Text and each locator name the steward that made it ("3 Action Potential - Action Potential Oscillator"), and `make-set.py` writes `all-eight/stretches.json`, the map of who plays when. `all-eight/route-notes.py` is the way back: talk while the Set plays (a phone memo started with play at bar 1, or `--from-bar N`, or takes recorded in the saved Set with `--set`), and it finds the stretches of talk by the silence around them, has Whisper (base) write each down, and files it under the plugin that was playing, or the one named out loud. It writes `all-eight/notes/<date>/`, one file per steward and an `index.md` with each steward's scroll link; nothing reaches the board. Proved on a synthetic memo (`test-memo.wav`, five lines spoken by `say`; `notes/test-2026-11-30/`): all five filed right. Wear headphones: music in the mic reads as talk.

Regenerate from the palace root: `node "Projects/Project Stewardship System/fleet/fleet-reading.mjs"`.

Reading 1 was hand-run on 2026-10-16 (Plan move G).
