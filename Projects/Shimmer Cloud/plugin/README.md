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

## The face

The screen between the two big knobs is `ui/visualizer.js` (added 2026-11-29). On the left the input comes in as a white beam, jumps at the door if Interval is set, and splits in the prism into sixteen rays, red the lowest band to violet the highest. On the right each band is a lane, and across is *when* its light leaves, on a log clock from 1 ms to 10 s. Every lens is a glint at its own delay, from the same random draw as the engine, breathing with Drift and lit by the light leaving its band now. Each band's tail runs on behind it to where it has fallen 60 dB. Drag the cloud across for Spread and up and down for Bend; shift is fine.

The face also draws the music's breath (added 2026-11-29, cycle 8): it times the gaps between the input's phrases, a start of sound after a quiet of at least a quarter second, and draws the median of the last five as a dashed line on the clock. When the cloud's far edge (1 ms + Spread) passes it, the line turns amber and DRONE lights. That is where shimmer turns to drone, measured in [the drone proofs](../proofs/2026-11-29-drone-listening.html): the wet level stops following the phrasing once Spread reaches about the time between the phrases' starts (2.4 s for phrases 2.5 s apart, just past 5 s for 5 s apart), and Tail barely moves it. Music with no quiets draws no line. It reads the editor's whole probe history (`window.editorProbes.h`), so a slow window still times the quiets; `proofs/2026-11-29-drone/breath-test.mjs` checks it against the plugin's own probes.

It is fed by 32 probes added to `Algorithm.h` for it: the light entering each band (`i0`–`i15`) and leaving through its lenses (`o0`–`o15`), peak followers falling 60 dB in 0.6 s. They change nothing in the sound, and verify still holds the engine to the sketch sample for sample. The sketch doesn't compute them; nothing compares them.

To see it without Live: [the face page](../proofs/2026-11-29-face.html) replays an eight-second phrase's probes, and you can drag on it.

## Not in this build

- **The swell** (the cloud arriving before the sound). It needs lookahead, reported to Live as latency so Live delays everything else to match. The template's shared machinery doesn't report latency yet; that's a change in `VST Template/machinery`, not here.
- **Max/RNBO** waits for the patching standards.

## Checks

`./plugin.sh all`: build, verify against `reference/sketch.py` on five paths (the phrase, a bend sweep from lows-last to highs-last, a fifth at the door, spread swept to 6 s with 256 lenses, and very small spreads with the interval swept two and a half octaves), install, pluginval at strictness 5 plus auval, host check. Every path is sample-exact: the tail feeds back at less than unity, so nothing amplifies rounding.

The takes on [the listening page](../proofs/2026-11-29-plugin-listening.html) are rendered by the sketch, which verify holds to the plugin.
