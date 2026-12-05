# The host's playhead, for every plugin — 2026-12-05

**What changed.** The shared machinery now hands an algorithm the host's transport, once a block, through an optional hook: `void transport (const tpl::Playhead& p)`, with `seconds`, `playing`, `bpm` (0 = none), `numerator`, `denominator` (`machinery/src/Playhead.h`). An algorithm without the hook never compiles the call, so every other plugin builds and sounds as before.

**Who asked.** SMPTE LTC (`smpte-ltc-steward-027`, 2026-11-29: Loudon chose VST-TEMPLATE, "VST Template adds the playhead for every plugin"): the time and whether it is playing, for its LTC writer. And Semantic Delay, in a draft of 2026-11-19 (`Projects/Semantic Delay/plugin/machinery-transport-hook.md`): the tempo and time signature, for its Sync knob. The two asked for different shapes, so the one struct carries all five, and each plugin reads what it needs.

**What it touched.**
- `machinery/src/Playhead.h` (new): the struct, the `HasTransport` concept and `deliverTransport`, shaped like the notes hook.
- `machinery/src/PluginProcessor.cpp`: in `processBlock`, after the reset and before the first sample, read `getPlayHead()->getPosition()`. Seconds if the host gives them, else samples ÷ rate. With neither, no call.
- `machinery/src/Harness.cpp`: `--playhead head.f64`, two rows (seconds, playing) or five (with bpm, numerator, denominator), read at each block's first sample, in engine and plugin mode alike. In plugin mode a stand-in host gives the real processor that playhead.
- `machinery/src/HostCheck.cpp`: every render runs with a transport playing from zero, 120 bpm, 4/4, as a DAW gives one.
- `machinery/tools/verify.py`: a path may carry `playhead=`; the sketch receives the same once-a-block calls as `playhead=[dict(sample, seconds, playing, bpm, numerator, denominator), …]`. The harness is now always told its block (64).
- `plugins/TransportClick/`: the worked example.

**Checked.**

| plugin | verify | pluginval 5 | auval | host check |
|---|---|---|---|---|
| Transport Click (new) | 5 paths, sketch = engine to 3e-8 of peak; plugin = sketch to one 16-bit step | pass | pass | VST3 and AU pass (it sounds only because the playhead arrives) |
| Simple Synth (rebuilt) | all gates | pass (built bundle) | — | VST3 and AU pass, all four moves (built bundles) |
| Frustration (rebuilt) | all gates | pass (built bundle) | — | VST3 and AU pass, all nine moves (built bundles) |

Simple Synth and Frustration were not reinstalled, because Live 12 was open and might hold them. Their code doesn't call the hook, so the installed copies are the same plugins.

[transport-click-paths.png](transport-click-paths.png) shows, for each path, where the host says the song is against the time that passed, with every click the real plugin made. [transport-click-five-paths.wav](transport-click-five-paths.wav) is the same five, one after another (stays on this Mac). `draw.py` makes both from `plugins/TransportClick/out/`.

**What it found.** A host moves its playhead only at a block's first sample. A test that "locates to exactly beat 2 at 1.0 s" really lands 1.4 ms past the beat at the next block (44,160 samples), and the plugin rightly waits for the next beat. Tests that locate land on `n * 64 / SR`.

**Not done.**
- Nobody has played Transport Click in Live.
- Semantic Delay's `transport (bpm, numerator, denominator)` doesn't match the new shape, so it still falls back to its Tempo knob until its steward changes that line to read `p.bpm`, `p.numerator` and `p.denominator`.
- The playhead carries no beat position (PPQ), loop points or tempo ramps. Nobody has asked for them.
