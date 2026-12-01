# The ear check

The plan's first move is Loudon's ears on Mycelial Reverb in Live. This folder makes that one click.

**Open `Mycelial Reverb ear check.als` in Live 12 and press play.** The plugin is installed (`./plugin.sh install`). If Live is already open, rescan first: Settings → Plug-Ins → Rescan. One MIDI track: Live's Sampler plays a one-bar loop, and Mycelial Reverb sits after it. The loop is a knock on the one, two plucked notes on the two and its "and", then two empty beats for the room to answer in. Six sections, 44 bars at 100 bpm, about 1¾ minutes. Each clip is named for what to listen for:

1. **Newborn, held still.** One junction and three threads: three short loops that ring like a comb.
2. **Let it grow.** Hold is off, so every knock feeds the tips. Threads fork and fuse, and the room gets longer and smoother.
3. **Grown and held.** The room your beat grew, frozen.
4. **Carry ridden 1 to 10 s and back.** The same threads, living longer.
5. **The room alone.** The dry sound goes, and only the dish answers.
6. **Your turn.** It grows again. Grab any knob, click the dish to knock, Frost kills the dead ends, New spore starts over.

**The same room every time.** The plugin normally starts from a random spore. This Set's saved plugin state holds the newborn colony of spore 41, under the plugin's own `MycelialReverb` root, beside the knobs. So Live opens the room the preview rendered. Growth after that depends on the sound and the timing that reach it. Live's block size and sample rate differ from the preview's (256 samples, 48 kHz), so the grown room in Live is the same kind as the preview's, not the same thread for thread.

What the preview measured, through the plugin's own processBlock (`preview.cpp`), at each section's end:

| section | threads | loops | fruiting bodies | peak | loudness (RMS) | dish alone, RMS | guard |
|---|---|---|---|---|---|---|---|
| newborn, held | 3 | 0 | 0 | −2.1 dBFS | −22.4 dB | −22.9 dB | −1.1 dB |
| let it grow | 125 | 10 | 5 | −2.1 dBFS | −32.2 dB | −33.7 dB | 0 |
| grown, held | 125 | 10 | 5 | −11.1 dBFS | −34.8 dB | −37.8 dB | 0 |
| carry ridden | 125 | 10 | 5 | −11.1 dBFS | −35.0 dB | −38.0 dB | 0 |
| the room alone | 125 | 10 | 5 | −11.2 dBFS | −37.6 dB | −37.8 dB | 0 |
| your turn | 170 | 15 | 5 | −11.1 dBFS | −35.1 dB | −38.0 dB | 0 |

The dry loop at the default dry level is −37.5 dB RMS.

**The finding.** The newborn dish is about 15 dB louder than the grown one: −22.9 against −37.8 dB RMS, dish alone, fed the same loop. The grown room sits level with the dry beat. The newborn comb sits 15 dB over it. The guard touches only the newborn comb, and only by 1.1 dB, because it watches peaks over −10 dBFS and the comb's loudness is in its sustain, not its peaks. The dish's wet gain follows carry alone, never the size of the colony. This is evidence for the plan's next move, judging the guard. The level question may not be the guard's job at all. It may belong to a wet gain that falls as threads are added. The Set does not level-match. Loudon hears the plugin as it is, and the first clip's name warns him.

`ear-check-preview.wav` is the same ride, to hear before Live opens. The sections start at 0, 9.6, 48.0, 57.6, 76.8 and 86.4 s. `ear-check-counts.tsv` gives the colony's size after every 256-sample block.

The loop and the preview are WAVs, so they stay on this Mac and out of git. The Set finds the loop beside it. On another machine, build the preview and remake all of it:

```
clang++ -std=c++20 -O2 -ffp-contract=off -I ../src -I "../../../VST Template/machinery/src" preview.cpp -o preview
python3 ear-check.py
```

The Set is written by the Shopkeeper's `live-set.mjs`. Blood Compressor's `drums-into-plugin.mjs` lifts the Sampler in front of the plugin. Two things are done here that the writer does not know. *Hold it still*, a switch, is handed to it as linear 0–1 so it can be ridden. And the writer's plain knob state, which this plugin would refuse, is swapped for the plugin's own.

Not yet done: the writer's check has read the Set back (374 ids, all unique, the loop on disk, the plugin installed). Nobody has opened it in Live. Live has accepted the writer's JUCE state envelope before (Simple Synth, 2026-10-20), but this plugin's colony inside it has not been seen restored.
