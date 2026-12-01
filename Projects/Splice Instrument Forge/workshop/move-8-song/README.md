---
title: "README"
born: 2026-12-01
links:
  - target: "[[Splice Instrument Forge]]"
    type: connects-to
    label: move-eight-of
forward_vector: "I am the folder where the forge's own sentence came true: a dubstep drum rack at 140, a growl-bass Sampler and eight scenes, one Set; I say how, so the next song is a recipe."
---

# A song: kit, instrument and loops in one Set

**Spoiler Growl Song** is the forward vector's own example, built literally: a Drum Rack, a growl-bass Sampler and eight scenes at 140, in F minor. Six tracks:

| track | what it is | ground |
|---|---|---|
| Kit | Spoiler Kit Drum Sampler's MIDI track, lifted whole: eight Drum Sampler pads and its four-bar pattern | foreground −4 |
| Growl | Disciple Growl (`growl/`), a Sampler from three Disciple Samples growl one-shots (F, G, A), playing a two-bar riff the recipe writes | foreground −4 |
| Bass loop | the Flowers Stack's growl loop, F minor, native 140 | foreground −4 |
| Perc loop | Flowers' second drum loop, 150 stretched to 140 in Beats | background −12 |
| Pads | Flowers' cavern pad, E minor up one to F minor, Complex | background −12 |
| Vocals | Flowers' vocal atmosphere, B major, never moved | middleground −8 |

Scenes: Intro, Build, Drop (kit and growl alone), Drop full (kit, growl, the bass loop, perc), Break, Build 2, Drop 2 (kit, the bass loop and the growl together, vocal), Outro. Each is eight bars of the Arrangement with a locator, as every stack is.

## The recipe and the commands

`song.json` is a stack recipe (`kind: "stack"`) with one new kind of layer: `{ "role", "set": "<a forge Set>.als" }`. The builder (`../move-4-session/forge-session.mjs`) lifts that Set's one MIDI track whole, rack or Sampler and all, renumbers its pointees from this Set's `NextPointeeId`, rewrites every sample's relative path from this Set's folder (the absolute path stays), sets its fader by ground, and loops its clip into every slot and section whose scene plays the role. A `riff` (`{ beats, rows: { "<midi note>": "X--x....o..." } }`, sixteenths, X 127, x 100, o 50, `-` holds) replaces the clip's notes. It refuses a Set whose track refers to its own pointees (automation or a mapping), since lifting would break those.

```bash
node ../forge/forge.mjs build growl/recipe.json      # the Sampler first, so the song has a Set to lift
node ../forge/forge.mjs build song.json
node ../forge/forge.mjs check "Spoiler Growl Song.als"
node ../forge/forge.mjs sketch song.json
```

`check` now reads MIDI tracks in a Session Set too: slots against scenes, arranged clips against slots, every sample on disk, every relative path resolving. `forge.mjs check` sends a Session Set to the stack checker before testing for a Drum Rack, since a song holds both.

## What changed elsewhere to make it

- **Roots from filenames.** Autocorrelation could not find the growls' fundamentals: their energy sits in a formant near 350 Hz, and all three came back wrong: the A and the F as F3 and F#3, the G as F1. An instrument recipe may say `"roots_from": "names"`: the note in each filename wins, in the octave nearest the family's most confident detection (`detect-roots.py --trust-names`). Here that is F1, G1, A1. The filename claim is now read in lower case too (`_f.wav`), and a flat names its own note (Db was read as D#).
- **The bounces loop.** `kit-sketch.py` and `instrument-sketch.py` read only the Arrangement's clips now (a Session slot's clip is not on the timeline) and loop each across its section. Spoiler Kit and Astromode Analog bounce byte-identical to before.
- **Drum Sampler pads bounce.** `kit-sketch.py` plays a DrumCell pad in Trigger mode, flat for its Hold, then down over its Decay, at its Volume and velocity scaling. Spoiler Kit Drum Sampler has its first bounce.
- **The stack bounce mixes MIDI in.** `stack-sketch.py` bounces a song's MIDI layers from the built `.als` with those two scripts and adds them before scaling.

## What it showed, and what is not known

- The bounce's section levels: Drop full and Drop 2 are the loudest; Drop, with only the kit and the growl under the pad, is 6.5 dB under them. The lifted tracks carry Live's default −12 dB on the device itself (Sampler and Drum Sampler both), where an audio loop has none, so at the same ground a MIDI part sits about 12 dB under a Splice loop. A rough starting point, as the grounds say; not changed here.
- The kit's 808 is a C. In an F minor Set it is the one pitched part off the key; the forge doesn't transpose a kit yet.
- The growl's roots are Splice's tags, not anything measured or heard.
- Not opened in Live. Live's log still ends at the recovery question for another project's Set (Acid Bass — one sitting.als), and every new Live stops on it.
