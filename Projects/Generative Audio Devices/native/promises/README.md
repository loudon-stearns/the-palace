# Do the feel-words keep their promises?

Built 2026-11-25 (steward cycle 6). Every named region in the vocabulary (`dark`, `pad`, `screaming`, …) promises something about how a sound behaves. `promise_test.js` renders each region at its midpoint, the value an archetype gets when it names that region, through the native engine (`gad_kit.h`, which follows VCV Fundamental's curves line by line). It measures the one number the word promises and says whether the promise was kept. A shifted region breaks in Rack the same way, by the same curve, but nobody has checked that in Rack itself.

| File | What it is |
|---|---|
| `promise_test.js` | `node promise_test.js` → `results.json`; `--candidate` tests `candidate_regions.json` instead → `results-candidate.json`. About 20 s. |
| `probe.cpp` | One held C3 through a generated patch, written as a float WAV. |
| `measure.py` | The numbers a word can promise: rise time, fall to −20 dB, held level, tail to −40 dB, brightness, the level of each harmonic, pitch and LFO rate. |
| `candidate_regions.json` | Proposed cutoff regions for VCF FREQ. Not in the vocabulary: a candidate until Loudon hears the A/B. |
| `archetypes/` | One seed-1 PDL per archetype. Kick, pluck and warm pad are copies from `Shop/VCV Patch Generator/recipes/`; the other five were written for this test. |
| `render_archetypes.js` | Renders all eight archetypes as they are now, and the seven that name a cutoff word again with the candidate regions, keeping the seed's place inside the region. Also writes one audition WAV and `takes.json`. |

## What it found (2026-11-25)

31 of 34 promises are kept. Every envelope word, every oscillator pitch word and every LFO rate word does what it says.

- **The filter's cutoff words sit about two octaves low.** Rack's cutoff is 261.6 Hz · 2^(10·knob − 5). 'dark' (knob 0.15–0.4) is a 23–100 Hz cutoff, so a held C3 comes out 34 dB under the raw saw, close to silent. 'open' (0.4–0.75) sounds dark: 14% of the raw saw's brightness. The filter doesn't follow the keyboard, so the lower the note, the worse this gets: **sub_bass, which names 'dark', resolves to a 26 Hz cutoff under a 65 Hz note and plays at about −50 dBFS.** acid_lead's resting cutoff is 33 Hz. Pluck gets away with 'dark' because its envelope opens the filter about four octaves on every note.
- **'screaming' barely clears 'vocal'.** Rack's ladder starts to sing on its own near RES 0.63, inside 'vocal'. 'screaming' measures 19.2 dB of resonant lift against 'vocal''s 15.5. That misses the 20 dB line I set, and by less than the line itself could be argued. The regions are left as they are.
- **The candidate** (`closed` 0–0.35, `dark` 0.35–0.6, `open` 0.6–0.8, `bright` 0.8–1) keeps all four cutoff promises: 33 of 34.

My first brightness lines (dark under 40% of the raw saw, bright over 75%) were a guess. They were set before measuring, and they were too high for a 24 dB/oct filter on a raw saw whose brightness centre sits near 4 kHz. I moved them once (dark under 15%, open 15–45%, bright over 45%), after seeing the numbers, and the same lines judge both the vocabulary and the candidate. The level finding needs no line: −34 dB is close to silence.

## A bug it found on the way

Hosts reach a patch's keyboard as the first member of `struct Voice` (`host_common.h`). A patch with no keyboard (an LFO straight to the speakers) had its first module's knobs overwritten by the host's key presses, so the LFO ran at 0.5 Hz whatever its knob said. Since 2026-11-25, `emit_native.js` gives every patch with no keyboard an unplayed one. Every patch that has a keyboard emits byte-identical headers, and all 292 Synth Templates cards have one, so nothing that shipped was affected.
