# An offer to the VST Template: state beyond knobs, and acts

Workshop for the plan's move "offer the gap to VST Template", 2026-11-30, steward cycle 2. It is an offer, made from this bundle. Nothing in `Projects/VST Template/` was changed: the patch was applied to a copy in `/tmp`, built there, and checked there.

## What the gap was

When Mycelial Reverb became a plugin on 2026-11-10, it could not use the template's shared processor and editor, for three reasons:

1. **The template saves only the knobs.** A grown dish is not a knob. Reopen a session and the room you grew would be gone.
2. **It has no place for acts.** A knock, a frost or a new spore is something a player does, not a value you set, so it isn't a host parameter.
3. **Its editor is the house editor.** The reverb's editor is the dish.

And the template's host check failed it on one line. It renders the defaults twice and wants the same sound both times. A dish that grows on the first render plays the second through a bigger room. That is the instrument working.

## What this offers

`machinery.patch`, against the template's `machinery/src`, adding 140 lines and changing 9. It covers the first two gaps and the host check. The third it leaves alone (below).

- **State, opt-in.** An algorithm that grows declares a `Snapshot` (plain data the audio thread can copy without allocating), `snapshot`, `restore`, and `encode`/`decode` as text. After each block the wrapper copies a snapshot if it can take the lock without waiting. The host's save writes the knobs as before, plus that text in one more element, `ALGORITHM`. A load is decoded on the message thread and taken at the top of the next block. Text that `decode` refuses leaves the algorithm as it was. This is the reverb's own pattern, lifted out of its processor.
- **Acts, opt-in.** An algorithm lists `kActs` (names) and gives itself `act (i)`. The processor gets `requestAct`, by index or by name, and delivers each at the top of the next block. The house editor gets one more native function, `act (name)`, so a page can call one.
- **`--grows` for the host check.** Written in a plugin's `plugin.json` hostcheck list, the two renders of the defaults are still compared and printed, and their difference stops being a failure.

Both hooks follow the template's own idiom for notes (`HasNotes` and `deliverNote`): a concept, and small template helpers so a plugin without the hook never compiles the calls. The first version used `if constexpr` straight in the processor. That broke Simple Synth, because `if constexpr` only skips code inside a template, and the processor isn't one. The helpers fixed it.

## What was checked, on this Mac

| Check | Result | File |
|---|---|---|
| The patch applies to the template as it stands | all four files apply cleanly | — |
| **Grower** (`Grower/`), a toy delay whose length grows one sample per block it hears, through the patched processor with no host | STATE CHECK PASSED, 10 of 10: grows 48 → 248 on 200 blocks; save; `prune` brings it back; a fresh processor reopens at 248 with the knobs beside it and grows on from there; a state saying 999999 is refused; a `knock` reaches the sound; an unknown act is refused | `out/statecheck.txt` |
| Grower's VST3, loaded the way a DAW loads it, with `--grows` | HOST CHECK PASSED (the two renders differ by 0.95 of peak, reported) | `out/hostcheck-grows.txt` |
| The same, without `--grows` | HOST CHECK FAILED on that line, as the reverb did | `out/hostcheck-without.txt` (from the first build, the same host check code) |
| Grower's VST3 in pluginval, strictness 5 | SUCCESS | `out/pluginval-grower-tail.txt` |
| **Simple Synth**, which uses neither hook, rebuilt on the patched machinery | ALL GATES PASSED, engine = sketch to 4.1e-08 | `out/simplesynth-verify.txt` |

To run it again: copy `Projects/VST Template` without its build folders, `patch -p1 < machinery.patch` inside it, copy `Grower/` into `plugins/`, add an empty `reference/sketch.py`, then `DRAFTING_TABLE_DIR=<palace>/_ops/drafting-table/design-system sh plugin.sh build`. The `GrowerStateCheck` app is in the build folder.

Mycelial Reverb's colony would fit the state hook as it is: `algo::MycelColony` is trivially copyable, 83,504 bytes (checked with a `static_assert`).

## What it does not do, and what it costs

- **The editor gap stays open.** The reverb would still need its own page. A small next offer would let a plugin bring `ui/index.html` in place of the house page while keeping the house's bridge. Not built.
- **`--grows` weakens one guarantee.** The host check compares each knob's render with the defaults' render. In a plugin that grows, a dead knob still "changes the sound", because the dish grew between the two renders. So with `--grows` the knob check can pass a dead knob. A better check would freeze growth for the knob renders, which needs a "hold" the check can find. Not built.
- **A snapshot is copied after every block.** For Grower that is 8 bytes. For the reverb's colony it would be 83 kB per block; the reverb now copies once per feed of 512 samples. A plugin could ask for fewer copies; the patch doesn't offer that yet.
- **Not tested:** a real DAW session saved and reopened; the `act` native function from a real page (only `requestAct` was called, from C++); the AU through auval; that Simple Synth's saved state is byte for byte what it was (argued from the code: with no hook nothing is added).
- **Not moved:** Mycelial Reverb itself stays on its own processor. Moving it onto the template is the template steward's and Loudon's call, after the editor gap.

## Files

- `machinery.patch` — the offer, as a unified diff of `machinery/src`.
- `Grower/` — the toy plugin: `src/Algorithm.h`, `plugin.json`, `statecheck.cpp`, and its `CMakeLists.txt` (the template's three lines plus the state check's target).
- `out/` — what each check printed.
