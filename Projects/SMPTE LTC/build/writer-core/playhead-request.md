# A playhead for VST Template's machinery — asked by SMPTE LTC, 2026-11-29

Loudon, answering SMPTE LTC's ask of 2026-11-29 (`smpte-ltc-steward-027`), chose that VST Template adds the
playhead for every plugin, and asked for this note on VST Template's ledger. This is the draft of that note;
SMPTE LTC cannot write another page's ledger, so it is proposed, and posted to VST Template on the board.

**What is asked.** The machinery's `PluginProcessor::processBlock` hands `Algorithm::step()` the smoothed
parameters, one input sample and one output sample, and nothing of the host's transport. A plugin that
writes LTC needs to know, once a block, where the host's playhead is and whether it is playing. Nothing
else: no tempo, no bar, no loop points.

**The shape SMPTE LTC built against** (`Projects/SMPTE LTC/build/writer-core/writer.hpp`):

    struct Playhead { double seconds; bool playing; };

handed to the algorithm once a block, before its samples, through an optional hook, so every plugin
without one is untouched:

    // in Algorithm, optional:  void transport (const Playhead& p);
    // in processBlock, once a block, if the Algorithm declares it:
    //   if (auto* ph = getPlayHead()) if (auto pos = ph->getPosition())
    //       alg.transport ({ pos->getTimeInSeconds().orFallback (0.0), pos->getIsPlaying() });

`seconds` is the host's time at the block's first sample; `playing` is the transport, not whether the
track has audio. If the host gives no position, call nothing: the algorithm keeps its last.

**Two things the harness needs too.** `Harness engine|plugin` should accept a playhead track beside
`paths.f64` (two rows, seconds and playing, one value a block or a sample), so a check can drive a stand-in
host, as `writer-cli.cpp` does now outside the machinery. And `HostCheck` should run its control render
with the transport playing from 0, since a writer at its defaults is silent until the host plays.

**Why by moving.** The writer never sets its count to the playhead. It compares the frame the playhead
implies with its own and moves by the difference, in whole frames, only when off by a frame or more; an
error under a frame it chases by leaning its speed up to 0.1 %, which tears no frame. Checked
(`check-writer.mjs`, 18 claims): steady play is byte-equal to the plain encoder; a stop is silence; a
locate costs the reader one torn frame and 100 ms; a host clock 0.05 % fast costs nothing with the trim
and 139 frames a minute without it.
