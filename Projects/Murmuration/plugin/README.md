# Murmuration — the plugin

A flock walks a 2D wavetable, and every bird is a grain. Made from [VST Template](../../VST%20Template/template/README.md) on 2026-11-19, on Loudon's word of 2026-11-10: "throw max away and build a playable VST plugin with creative interface." VST3 and AU, installed on this Mac. To play it: in Live, Settings → Plug-Ins → Rescan, then Plug-Ins → Loudon Live → Murmuration.

## What you play

A mono instrument, last note priority, with glide. The flock runs between notes, silent, so every note lands on a flock already in motion.

- **Disorder** (big knob) is the heading noise, η = 0.25 · Disorder², so the knee between order and chaos sits near the middle. Low: the birds agree, the grains sing long and in unison on the note. High: they tumble, and the sound is a cloud of short clicks. It is a real phase transition, not a crossfade.
- **Cohesion** (big knob), **Alignment**, **Separation**: the three Reynolds rules. **Birds**: 16, 32, 48 or 64. Changing it restarts the flock.
- **The hawk.** Hawk X and Hawk Y place a predator; Hunt is how present it is. Drag on the screen and the hawk follows your hand and hunts while you hold. The flock parts round it, the alarm runs through the birds' seven nearest neighbours, and they re-form behind it.
- **Strike.** Every note drops a strike on the flock's centre, as hard as Strike × velocity. It fades in about a third of a second. **Startle** turns the alarm's spread between birds on or off.
- **Listen by.** Grains: each bird a grain voice reading the waveform under it. Pad: the flock's density over an 8 × 5 grid, each cell an octave pair at the pitch of the birds' local heading. They are two levels, so choosing a reading is a mix.
- **Voice.** Pitch spread is how far a bird's pitch bends with its heading away from the flock's mean (12 = half an octave either way). Doppler adds pitch from each bird's speed toward or away from the centre. Shimmer is how much a grain re-phases at random when it restarts.
- **Amp.** Attack, Release, Level.

## The screen

The flock over its own terrain, in 3D (`ui/visualizer.js`). The ground is the wavetable: height is how bright the waveform at that spot is, colour is which corner it leans to (sine blue, saw amber, square rose, bell green). A bird's altitude is how steady its course has been, the same number that sets its grain length, so the ordered flock lifts off as one sheet and the melted one sinks into churn. Alarmed birds flash white. The hawk is an amber kite with the ring inside which birds see it. Pad cells rise as pillars when Pad is up. The sky clears as the order φ rises. Shift-drag orbits.

The screen gets every bird from the probes, packed two to a bird so it stays exact in float32 (`src/Algorithm.h` § probes). No per-bird state is computed in the page.

## What was checked (2026-11-19)

- **Engine = sketch, sample for sample**, on all four paths at full length: worst 5.3e-8 of peak (tolerance 1e-6). The paths cover the melt, strikes with the pad, the hawk, and a small flock with wide spread and full Doppler. The flock is chaotic, so `#pragma clang fp contract(off)` keeps the C++ from fusing a multiply-add that numpy doesn't. Without that the two would part within a second.
- **The real plugin**, with smoothing and automation once a 64-sample block, keeps the order φ within 0.12 in every quarter second (0.2 on the hawk path, see `reference/paths.py`: moving the hawk 16 samples later in the engine alone shifts φ by up to 0.13), and loudness within 3 dB.
- `codesign --strict`, pluginval at strictness 5, auval, and the host check on VST3 and AU: all pass. The editor fits at 1060 × 680, 1200 × 760 and 1900 × 1200.

## What wasn't

- **Nobody has played or heard it.** Every sound here is a render.
- The real editor window wasn't photographed (`plugin.sh editor` gets no picture from this session). `proofs/` holds the mock page, which draws the same screen from a harness replay.
- The flock's cost per block hasn't been measured inside a DAW. In the browser twin, 64 birds sat well under the ceiling.

## Files

- `reference/sketch.py` the reference, one sample at a time; `reference/paths.py` the four paths and their gates.
- `src/Algorithm.h` the port. `ui/visualizer.js` the screen.
- `check/render.cpp` renders long takes through the engine without the harness's per-sample probe dump. `check/performance.py` writes *First flight*, a 48 s score: melt, order, six struck notes with the pad coming in, the hawk, melt again. Run it with `~/.venvs/palace-vital/bin/python3` (it needs matplotlib).
- `proofs/murmuration-crt.html` the editor page with the screen replaying a phrase; `proofs/murmuration-editor-1200x760.png` its picture.
