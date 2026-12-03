# Which hidden slot is which — and what the old guess broke

2026-12-03, cycle 13.

Wavetable stores a modulation routing as `ModulationAmounts.0` … `.12` on each target, one number per source column of the Matrix. Nothing in the file names the columns. Since June this folder used a guess from 14 presets: slot 0 Env 2, 1 Env 3, 2 LFO 1, 3 LFO 2. On 2026-11-17 the [[Synth Templates]] steward flagged a different order: **slot 0 is the amp envelope**, so everything else moves one slot along. This folder now holds the check, and every script reads the result from `../wavetable_ids.py`.

## The check

`touched_test.py` reads Live 12's 270 factory Wavetable presets. When a designer routes a source, they have usually also set that source up. So for each slot it asks: in the presets that route this slot, how often is each modulator left at the init values, or (for an LFO) at zero amount?

| modulator | its slot, old guess | left untouched there | its slot, new order | left untouched there | across all presets |
|---|---|---|---|---|---|
| Env 3 | 1 | 44 of 244 (18%) | 2 | 11 of 225 (5%) | 20% |
| LFO 1 | 2 | 9 of 225 (4%) | 3 | 2 of 238 (1%) | 6% |
| LFO 2 | 3 | 21 of 238 (9%) | 4 | 9 of 227 (4%) | 14% |

Under the old guess, Env 3 was routed while untouched about as often as chance. Under the new order each modulator is nearly always set up in the presets that route its slot. Three more signs point the same way. Slot 9 drives an LFO's amount in 139 presets, which is the mod wheel fading vibrato in (the old describer called it "an unnamed controller"). Slot 7 only ever lands on pitch, so it is pitch bend. The init patch routes 5 → Amp (velocity), 7 → Pitch (bend), 11 → Pitch (MPE per-note bend), 12 → Osc 1 position (slide), and 8 → Osc 1 FX (pressure).

`census_270.py` was the first try. It tested whether a source can modulate its own parameters, and the test is void: Wavetable allows it. It is kept because it records the usage counts.

**Not yet confirmed:** nobody has read the Matrix itself. `audition-kit/Z decoder/Z00 slot decoder.adv` routes slot i to Filter 1 at (i+1)%. One look at the Matrix, MIDI and MPE tabs settles it. Slot 10 ("Random") is used by 8 presets and is the least sure.

## What the old guess broke

- **The ear kit's LFO ladders** (F rate, G synced rate, H fade-in) routed tremolo through slots 2 and 3, which are Env 3 and LFO 1. Half the wobble was a one-shot envelope swell, and LFO 2 wasn't routed at all. The kit has been rebuilt on slots 3 and 4. The describer now reads rung F07 as "LFO 1 … swells the volume; LFO 2 … swells the volume", where before it read "Env 3 swells the volume firmly; LFO 1 …".
- **The generated pads** ("light through deep water"). Each recipe's LFO 1 landed on Env 3, and its LFO 2 on LFO 1. Read truly, Caustics' life was "Env 3 (1 ms rise, 3.8 s fall) sweeping Osc 1's wave position": one sweep per note, not a drift. Regenerated, it is "LFO 1 (a drifting 0.37 Hz sine) sweeps Osc 1's wave position; LFO 2 (a drifting 0.23 Hz triangle) opens filter 1".
- **The reshaper's 'breathe'** routed its slow LFO through Env 3. Its three reshapes are redone.
- **The describer** named every factory routing one source off.

## Two filter facts, fixed with it

- `Voice_FilterN_Type` has five common values: low-pass, high-pass, band-pass, notch, morph. The old map called type 1 band-pass, so every high-pass among the 14 sample presets was described as band-pass. (Each of the four sits as the second filter in series at 60–280 Hz, which reads as a high-pass cleaning the low end.)
- The circuit (`CircuitLpHp`: clean, OSR, MS2, SMP, PRD) and the slope (`Slope`: 12/24 dB) are separate switches. The old map read the slope out of the circuit index.

Both follow Wavetable's menu order and haven't been read off the device.

## Files

- `touched_test.py` → `touched_test.json`: the test above
- `census_270.py` → `census_270.json`: usage counts, and the void self-modulation test
- `describe-before-after.txt`: the 14 sample presets as the describer told them before and after the fix
