# Level through the blend — 2026-11-25

Blending two frames sample by sample loses level wherever they disagree. Two paths here did that: the synth's **Crossfade** option, and any table of 257 frames or more, where the spectral morph has no room for in-between frames and the plain blend is all that is left. Both now hold their level. "Level" here is power (mean square), not loudness as the ear weighs it.

## What changed

- **The engine** (`synth/wt-synth.js`, and its port in `plugin/src/Algorithm.h`). When a table loads, it works out each frame's power `Pa` and each neighbouring pair's product `C` (the two frames multiplied and averaged), for every band-limited level. While playing, the blend at `t` between a pair is multiplied by
  `g(t) = √( ((1−t)·Pa + t·Pb) / ((1−t)²·Pa + 2t(1−t)·C + t²·Pb) )`,
  which holds the power on the straight line between the two ends. It is capped at ×4 (+12 dB) so two frames that all but cancel aren't blown up. One gain covers every path: Crossfade, 257+ frames, and the small dip left between the spectral morph's own in-betweens.
- **257 frames or more.** I applied the gain rather than lifting the 512-frame cap. Lifting it would double the table's memory (512 frames × 10 levels is already 20 MB) to cure what three numbers per pair cure exactly.
- **The study page's player** carries the same gain (`packer/build_page.py`), and a single table file longer than 512 frames is now thinned evenly, ends kept, as the exports and the plugin thin it. It used to keep the first 256.
- **Exports.** The study page now packs with the locked spectral morph, so the Serum, Vital, Surge and Ableton files carry the in-betweens. A host only crossfades, and that can't be cured inside the file, only made short: at 256 frames 0.57 dB is left (morphing straight to 256 leaves 0.62), at 512 frames 0.27 dB. `packCycles` keeps `crossfade` as its own default, because it is the function that matches `pack_wavetable.py`.
- **What the plain crossfade still does:** it thins the middle of a morph (the per-harmonic holes in `packer/morph_check.json`). The gain holds the total level and does not cure that; only the Spectral morph does.

## Measured (`node level_check.cjs` → `level_check.json`)

Worst power dip of the engine's blended frame against the straight line between its ends, t = 0.05 to 0.95:

| path | before | after |
|---|---|---|
| FM chain, Crossfade option (122 frames) | −2.19 dB, 57 of 121 pairs over 1 dB | 0.00 dB |
| FM chain, Spectral (485 frames) | −0.27 dB | 0.00 dB |
| organ + FM chains end to end, 276 frames, Spectral | −2.64 dB, 29 of 275 pairs over 1 dB | 0.00 dB |
| FM chain export at 256 frames, a host's plain crossfade | −2.19 dB (the old 122-frame export) | −0.57 dB, no pair over 1 dB |
| FM chain export at 512 frames (Surge), a host's plain crossfade | −2.19 dB | −0.27 dB |

The script asserts every "after" number: within 0.1 dB in the engine, within 0.6 dB for an export. `wt-synth.before.js` is the engine as it was, kept so the "before" column can be re-run.

## Checked

- The plugin against the browser engine (`./plugin.sh verify --no-cache`): four of five passages bit for bit, the fifth to 3.6e-8 of peak, as before the change. pluginval at strictness 5, auval and the host check pass on the rebuilt plugin, installed.
- `synth/synth_check.mjs`, `packer/study_check.mjs` and `packer/formats_browser_check.mjs` pass in Chrome, Firefox and WebKit. The exports still match the node export byte for byte, and the 485-frame Surge file reads back whole on the study page.

## To hear

`fm-crossfade-before.wav` and `fm-crossfade-after.wav`: twelve seconds, one held A2, Position swept across the FM chain with the Crossfade option. `organ-fm-276-before.wav` and `-after.wav`: sixteen seconds across the 276-frame table. Nobody has listened to them yet.

## What the sweeps show, and don't

In the rendered sweeps the change is small. The short-term level's wobble (20 ms windows against a quarter-second trend) goes from 0.63 to 0.49 dB on the FM chain and from 0.78 to 0.75 dB on the 276-frame table, and the deepest dip below the trend stays about −2.2 to −2.7 dB. Most of a sweep's wobble is frames that really do differ in level from their neighbours, and the gain leaves those alone: it holds the straight line between two frames, not one level for the whole table. Where the fix is plain is a note held still between two frames, as a pad with the wheel parked: there it is up to 2.2 dB on the FM chain with Crossfade, and 2.6 dB on the 276-frame table.
