# Shimmer Cloud — the plugin

The prism as a VST3 and AU effect for Live, made from [VST Template](../../VST%20Template/template/README.md) on 2026-11-29 (`new-plugin.py "Shimmer Cloud" Shcl --kind effect --into …`). Code `Shcl`, under Plug-Ins → Loudon Live.

## What it does

The input jumps once at the door (a two-tap pitch shifter; 0 st is no jump), splits into 16 bands from 80 Hz to 11 kHz, and each band runs into its own delay line, with its lenses' mean fed back in for the tail. Every lens reads one band at its own delay and breathes slowly, a few cents of drift, panned across the stereo field. So each frequency leaves at its own time: the prism.

| knob | range | what it does |
|---|---|---|
| Spread | 1 ms – 8 s, log | how far the prism smears |
| Bend | −1 … +1 | −1 lows arrive last · 0 no sort, a scattered cloud · +1 highs arrive last |
| Lenses | 16 · 32 · 64 · 128 · 256 | how many lenses (16 per band at the top) |
| Drift | 0.01 – 100 ct, log | how far each lens wanders in pitch |
| Interval | −12 … +24 st | one jump at the door |
| Tail | 0.05 – 60 s, log | how long the cloud hangs (to −60 dB per band) |
| Mix | 0 – 100 % | dry to wet |

Every range spanning decades is log, so it goes very far and still resolves very small amounts: Spread moves as finely between 1 and 2 ms as between 4 and 8 s.

## Not in this build

- **The swell** (the cloud arriving before the sound). It needs lookahead, reported to Live as latency so Live delays everything else to match. The template's shared machinery doesn't report latency yet; that's a change in `VST Template/machinery`, not here.
- **The face.** The editor is the template's own knobs. The screen drawing light through a prism is the plan's next step.
- **Max/RNBO** waits for the patching standards.

## Checks

`./plugin.sh all`: build, verify against `reference/sketch.py` on five paths (the phrase, a bend sweep from lows-last to highs-last, a fifth at the door, spread swept to 6 s with 256 lenses, and very small spreads with the interval swept two and a half octaves), install, pluginval at strictness 5 plus auval, host check. Every path is sample-exact: the tail feeds back at less than unity, so nothing amplifies rounding.

The takes on [the listening page](../proofs/2026-11-29-plugin-listening.html) are rendered by the sketch, which verify holds to the plugin.
