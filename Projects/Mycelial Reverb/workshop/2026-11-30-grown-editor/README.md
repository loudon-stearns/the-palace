# The editor, shown a grown dish — 2026-11-30 to 2026-12-01

Until now the plugin's editor (`plugin/ui/index.html`) had only ever drawn a newborn dish. The editor keeps no colony of its own: the processor sends it one JSON frame about 30 times a second. So this folder grows colonies with the plugin's own engine and hands the page those frames, the way the processor would.

- `frames.cpp` grows three colonies (seeds 41, 42, 43) with `Algorithm.h`, fed the check script's plucked notes in 512-sample blocks. It writes each stage's frame with `Editor::timerCallback`'s own format strings: newborn, 20, 80 and 170 threads, then frosted, held, with the guard at −7 dB. Build line at its top. Output: `frames-41.jsonl` and the others.
- `shots.mjs` opens the page in Chrome at the editor's two sizes (720 × 560 and 1000 × 760), feeds each frame 75 times at 30 a second, and times each parse and draw. It checks whether the status line fits and photographs seed 41 at every stage. It also opens the page fresh on a full dish, the way a reopened session would. Output: `shots.json` and the pictures.

## What it found

The dish draws grown at both sizes with no page errors, and a reopened session's first frame draws the whole dish at once. A frame of 170 threads is about 9 KB. Parsing and drawing it takes a median of 1.6–1.8 ms and at worst 7.1 ms. A frame comes every 33 ms.

**The status line was cut off.** At 720 wide it ran off the edge at every stage. At 1000 wide it ran off once the dish was held with the guard working. The part it lost came last, and that was the part a player most needs: *held still*, *the guard is holding it back 7 dB*.

**Fixed in `plugin/ui/index.html`.** The dish's state now comes first and brighter, and the line wraps between parts, never inside one. Re-run, it fits at every stage, size and seed. The cost is one more line when it wraps, so at 720 × 560 the dish shrinks from 553 × 332 to 527 × 316. The plugin was rebuilt, passed pluginval at strictness 5, was reinstalled, and passed the strict signature check and auval.

## Not verified

This is Chrome drawing the page, not the plugin's WebView inside a host. The host-drawn pictures (`./plugin.sh editor`) could not be retaken: on 2026-12-01 `screencapture` answered "could not create image from display", so `plugin/out/editor-*.png` are still the newborn pictures from 10 November. Nobody has clicked the grown dish, and nobody has heard it.
