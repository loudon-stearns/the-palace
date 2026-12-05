# Level held — the 2026-11-19 level baton, done

Cycle 23, 2026-12-05. On 2026-11-19 Loudon heard "level through the blend" ("wow, this perfect curve makes a huge difference!") and asked that every wavetable project in the palace be brought up to that standard. The baton for this page said: make the generators and packers level-true, measure dips against the straight line in power, re-export a library and measure it before and after.

Level here means **power**, not loudness as the ear weighs it.

## What the measuring found

1. **The host's crossfade was never the big leak.** `survey.py` measured every shipped table: between neighbouring frames, a plain crossfade falls at most 1.06 dB below the straight line in power (the organ centroid order), and under 0.9 dB everywhere else. Cycle 21's align-then-blur had already made neighbours alike. So baking extra in-between frames into the files (`level.fill_frames`) wasn't needed, and isn't used.
2. **The blur was the leak.** The one-frame blur every packed table carries since 2026-11-10 is itself a sample-by-sample blend of about seven frames. Where those frames disagree it loses power: on the FM centroid order a median 2.4 dB a frame, 4.3 dB at worst; on the AI cycles up to 6.0 dB. It loses it unevenly, so the level rides up and down along Position by 2.3 to 5.5 dB, in holes wherever neighbours differ (`level_ride.png`, red).
3. **The crystal generator's docstring was wrong.** It said re-normalising each frame meant the morph "never dips in level". Peak-normalising holds the peak, not the level: its frames sit −0.1 to +0.6 dB off the power line. Small, but not what it claimed.

## What changed

- `akwf-import-pipeline/pack_wavetable.py` — `smooth_along_position` now scales each blurred frame so its power is the blur's weighted mean of the powers it blends: the exact gain for a blend of many frames, `g = √(Σ wᵢPᵢ / wᵀGw)`. On by default (`SMOOTH_LEVEL = True`). `--no-level` gives back the tables as packed before. Every packer inherits it: scale-up, organ, AI, the recording intake.
- `crystal-bravais/generate.py` — running it now writes the table with the exact gain between keyframes and one scale for the whole table. `--as-accepted` writes the June table Loudon heard. The function's own default stays the accepted one, because the rich face's check pins it.
- `akwf-scale-up-fmsynth/scale_up.py` — `level_dips_db` measures against the straight line in power, the deepest point of each crossfade. Every table's `worst_dip_db` now uses it. `morph_dips_db`, the older mean-of-RMS measure, stays as it was because the rich face's check pins its numbers. `user-cycles/bring_your_own.py` uses the new one.
- `level.py` — this project's copy of the exact gain. The 2D Torus project keeps its own in its `Tools/level.py`.

## Proof (`check.py`, all pass; `compare.json`)

| check | result |
|---|---|
| packer with the switch off vs the 29 shipped tables | identical, sample for sample |
| crystal `--as-accepted` vs the shipped table | identical |
| crystal, level held: frames on the power line | within 0.0000 dB |
| blur on FM centroid, level held | within 0.0000 dB (was median −2.44, worst −4.28) |
| blur on the AI cycles, level held | within 0.0000 dB (was median −1.13, worst −6.02) |
| any frame's shape changed | no: every table ≤ −100 dB, only gains move |
| the rich face's own check | still all ok |

What holding the level cost, across the 29 tables: the measured buzz rose 0.3 to 2.1 dB (the AI chain −34.9 → −32.8 dB). The three family chains still sit 9.5 to 16 dB under where they were before the blur (FM −26.1 → −35.6, organ −25.4 → −38.0, AI −16.9 → −32.8). The blur's thinning had happened exactly where neighbours jumped, so it was hiding a little of each jump. Each table also comes out up to 1.6 dB quieter overall, because the held frames peak higher before the one joint scale.

## Where the files are

The rebuilt tables sit **beside** the shipped ones, in `tables/<set>/tables/`, and nothing shipped was overwritten. Loudon heard the shipped tables, and the swap waits on his ears. `rebuild_beside.py` rebuilds them (it holds the organ set to the same 142 cycles). `crystal/` holds the leveled crystal table, CLM and Ableton.

## Open this

`ai_cycles_family_chain_AB_shipped_then_level.wav`: the AI family chain sweep, 24 s as shipped, one second of silence, then 24 s with the level held. This table moved the most, up to ±4.75 dB. **Listen for** the holes in the first half, where the sound sags for a moment and comes back as Position passes a run of unlike frames, and whether the second half rides level through them. Then check what it cost: is the second half any grainier?

In Serum or Vital: drag `tables/ai_cycles/tables/ai_cycles_family_chain.wav` onto oscillator A next to the shipped one, and sweep Position slowly. In Ableton: `…_ableton.wav` onto the Wavetable display.

## Not verified

Nobody has listened. The crystal change (under 0.6 dB) is probably below hearing, so it has no A/B. The Floquet and Shepard generators also peak-normalise each frame, but each of their frames is synthesised, not blended, so that is a choice of level per frame, not a dip. They are left as they are. The user-cycles test tables weren't rebuilt.
