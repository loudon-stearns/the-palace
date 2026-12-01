---
title: "ASK"
born: 2026-10-24
links:
  - target: "[[Splice Instrument Forge]]"
    type: connects-to
    label: the-one-ask
forward_vector: "I am what a session follows when Loudon asks the forge for something in his own words: from his sentence to a Set he opens, with the Splice connector doing the finding and forge.mjs doing the making."
---

# From a sentence to a Set

Loudon says what he wants ("a lo-fi kit at 85", "an analog bass Sampler", "a dark dubstep session at 140 in F minor"). The session does the rest. The Splice connector lives in the session, so the finding is yours; the making is one command.

## 0. Read what he has heard

```bash
node forge/forge.mjs notes .
```

Every note Loudon has left on a Set he heard, newest first, from `forge/taste-notes.json`. `build` prints the ones on the Set it is making and on its kind, but read them all before you search: a note on one kit ("the hats are too bright") is a note on the next. When a build changes because of a note, say so on the trail and set the note's `acted` to a line naming what changed.

## 1. Hear the kind

| He says… | kind | what gets made |
|---|---|---|
| kit, drum rack, drums, pads | `kit` | a Drum Rack `.adg` and a Set with a pattern |
| instrument, Sampler, multisample, a playable X | `instrument` | a Sampler `.adv` and a Set with a phrase |
| session, scenes, stack, a groove to jam over, a track | `stack` | a Session View Set, one track per layer, scenes |
| a song or track with its own drums and a playable bass or lead | `stack` with `set` layers | build the kit and the instrument first, then a stack whose layers name their Sets: one Session View Set with the rack and the Sampler beside the loops (`move-8-song/`) |

Unsure? A kit. It is the most forgiving and the most asked for.

## 2. Find the sounds (the connector)

- **kit**: one `describe_a_sound` per pad, `type: oneshot`, genre in the query ("lo-fi kick one shot dusty"). Eight pads is a kit: kick, snare, clap or rim, closed hat, open hat, perc, crash or ride, a sub or 808. Pick by tags and duration; the ear is Loudon's.
- **instrument**: `describe_a_sound` for single notes of one family, `type: oneshot`, and favour results whose names end in a note (`_C.wav`, `_F#.wav`): one family, several pitches. Three notes make a thin instrument; search per note if the family is thin.
- **stack**: `prompt_to_stack` with the sentence itself plus a BPM and `bpm_min`/`bpm_max` around it. It returns layers with roles, native BPM and keys. To build around a loop he picked, `create_stack` with its asset UUID instead.
  **Then find before you bend** (standing order). Choose the Set's key: the vocal's if there is one, else the bass's. For every layer whose BPM or key differs, search for a replacement that already matches: `describe_a_sound` with the role, the key and "loop" in the query and `bpm_min`/`bpm_max` set to the Set's tempo exactly (a 1 bpm difference is fine). Take a match when one is there; keep the original only when three searches find nothing, and say so. Drums have no key; match their tempo. Never replace or move the vocal.

Credits: spend freely; ask only before more than 200 at once (his standing order on the scroll).

## 3. Fetch before the links die

Make the folder (`workshop/<something>/`), call `download_asset` for every pick, then **at once** write `manifest.json` and run fetch. Presigned URLs last about two minutes.

```json
{ "into": "samples", "samples": [ { "file": "<File Name from the download result>", "uuid": "<Asset UUID>", "url": "<Download URL>" } ] }
```

Keep the `uuid`: the WAVs are gitignored and live only on this Mac, so the asset id is the one way back to a sample that goes missing (the 2026-10-24 samples were gone from disk by 2026-10-26, and only the stack Sets, whose Splice stack id was in the recipe, could be fetched again). They were lost because they were fetched inside a worktree (`palace-forge-format-study`): gitignored files never reach the main checkout, so they went when the worktree was removed, and every Set pointed at the dead path. Fetch and build in the main checkout's bundle, or move the samples there before a worktree is removed. A repeat download still spent a credit each time on 2026-10-26.

```bash
node forge/forge.mjs fetch "<folder>/manifest.json"
```

A FAILED line means an expired URL: call `download_asset` again for that one and re-run fetch. A repeat download may spend a credit again: on 2026-10-26 Splice reported "Credit Spent: yes" for five sounds first downloaded two days earlier, and on 2026-11-14 for all 26 sounds re-fetched for Spoiler Kit and the melodic techno Set.

**When a Set's samples go missing.** `node forge/forge.mjs sweep .` from `workshop/` checks every Set and names any with a missing sample. `node forge/forge.mjs missing <recipe>` lists the recipe's absent files, each with the `download_asset` id to fetch it again (or, for a recipe without ids, a note to search Splice by its filename and add the uuid). Fetch into the recipe's `samples/`, then `build --force`. The live links go only in the shell command or in `_ops/scratch/`, never in a bundle file. `build` warns when it runs inside a worktree.

## 4. Write the recipe

- **kit** — `kit.json` as `move-3-drum-rack/kit.json`: `kind: "kit"`, `name`, `tempo`, `pads` (`note`, `name`, `file`, `choke` for hats), `pattern` rows of sixteenths. Pads from 36 up (C1); hats share a choke group. Each pad's level follows the per-drum rule on the scroll (kick 0, hats −8, cymbals −10…) unless the pad names its own `db`; the rack's track sits in the foreground.
- **instrument** — `recipe.json`: `{ "kind": "instrument", "name", "tempo", "release": 0.5, "samples": "samples", "ground": "middleground" }`. Add `"roots_from": "names"` for formant-heavy sounds (growls, wobbles) whose pitch detection is unsure: the note in each filename wins. Roots are detected; the track takes its ground (middleground unless said) and a locator at bar 1.
- **stack** — `stack.json` as `move-4-session/stack.json`: `kind: "stack"`, `name`, `tempo`, `layers` (`role`, `file`, native `bpm` as Splice listed it), `scenes` (`name`, `play`). Eight scenes that add and remove layers read well: intro, build, drop, full, a breakdown, a second drop, outro. Each scene is also a section of the Arrangement (8 bars unless the scene names `bars`) with a locator at its start, so the Set plays as a track from bar 1 as well as from the grid. A layer may be `{ "role", "set": "<kit or instrument>.als", "riff"? }` instead of a loop: that Set's MIDI track is lifted in whole (`move-8-song/README.md`). Give every audio layer two `alternates` found the same way (same tempo, same key or unkeyed): they become take lanes on the track, so Loudon can swap options in without leaving Live.

## 5. Make, check, open

```bash
node forge/forge.mjs build "<folder>/<recipe>.json"
node forge/forge.mjs check "<folder>/<Name>.als"
node forge/forge.mjs open  "<folder>/<Name>.als"
```

Then `node forge/forge.mjs sketch "<folder>/<recipe>.json"` (kits, stacks and instruments) writes `<Name> — sketch.wav` beside the Set: a rough bounce at the forge's own levels, warps and keys, with rubberband standing in for Live. Hand it over with the Set, so Loudon can hear the shape before opening anything; when no Live can be launched it is all there is to hear. It is not Live's sound; say so. Then `node forge/forge.mjs listen .` from `workshop/` reads every bounce section by section (`forge/listen.json`, and `forge/Listening sheet — levels.svg`): a scene 6 dB or more under the Set's loudest is drawn red, a place to listen, not a fault. When he says something about a Set, keep it the moment he says it: `node forge/forge.mjs note "<folder>/<Name>.als" "<his words>"` (`--board <id>` when it came as an answer on the board). One note per Set is the ask; his words, not a summary of them.

`check` must end "nothing to look at", and its last column says what had to bend: aim for every layer "native" and "untransposed" (the build's own report says whether an untransposed vocal is in the Set's key); each "stretched" or transposed layer is one the search should have replaced. `open` starts a new Live 12 of its own (`open -n`), so Loudon's own Live is never touched. Prove a Set only in a Live started this way, never in one he started, and never hand a Set to a running Live with `open -a`: `open` keeps no record of the Live it launched, so nothing tells yours from his. If a Live 12 is already running, the new one stops on a message box ("Another instance…") that only a click clears. `open` now refuses when a Live 12 is running and says the proof stays owed; pass `--anyway` only when someone is there to click. When the screen is locked (`lsappinfo front` says loginwindow) no click can land: leave the proof owed, and say so in the hand-off. A Set Live calls corrupt leaves a modal error too, and the instance must then be quit. Then read Live's log for "Loading command-line document: done" without a warning, and hand the Set to Loudon with the Set's name and where it is. The sound is his call; never say it sounds right.

## 6. Leave the trail

A line on the scroll's trail: what he asked, what was found, credits spent, what `check` said, when Live loaded it, and later what he said. Prior art before anything new: the format study in `../format-study/`.
