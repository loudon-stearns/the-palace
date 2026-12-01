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
- **Hand** (in Flock) is the wager's control. On, the voices are fed by a cloud dialed by hand instead of the flock: what a good granular patch would do with the same knobs. Disorder sets how far each voice's heading strays, through the flock's own measured curve of order against Disorder, so a held setting sits where the flock would settle. Alignment sets how smooth each voice's wander is, Cohesion how far it strays from home; Separation does nothing. A strike widens the whole cloud's spread through its envelope, and the strike and the hawk push near voices away and swell them, but nothing passes between voices and nothing re-forms. The flock keeps flying underneath, so the switch is an A/B you can throw mid-phrase.

## The screen

The flock over its own terrain, in 3D (`ui/visualizer.js`). The ground is the wavetable: height is how bright the waveform at that spot is, colour is which corner it leans to (sine blue, saw amber, square rose, bell green). A bird's altitude is how steady its course has been, the same number that sets its grain length, so the ordered flock lifts off as one sheet and the melted one sinks into churn. Alarmed birds flash white. The hawk is an amber kite with the ring inside which birds see it. Pad cells rise as pillars when Pad is up. The sky clears as the order φ rises. Shift-drag orbits.

The screen gets every bird from the probes, packed two to a bird so it stays exact in float32 (`src/Algorithm.h` § probes). No per-bird state is computed in the page.

## What was checked (2026-11-19)

- **Engine = sketch, sample for sample**, on all five paths at full length: worst 5.3e-8 of peak (tolerance 1e-6). The paths cover the melt, strikes with the pad, the hawk, the Hand switch thrown and thrown back under strikes and the hawk (added 2026-11-19), and a small flock with wide spread and full Doppler. The flock is chaotic, so `#pragma clang fp contract(off)` keeps the C++ from fusing a multiply-add that numpy doesn't. Without that the two would part within a second.
- **The real plugin**, with smoothing and automation once a 64-sample block, keeps the order φ within 0.12 in every quarter second (0.2 on the hawk path, see `reference/paths.py`: moving the hawk 16 samples later in the engine alone shifts φ by up to 0.13), and loudness within 3 dB.
- `codesign --strict`, pluginval at strictness 5, auval, and the host check on VST3 and AU: all pass. The editor fits at 1060 × 680, 1200 × 760 and 1900 × 1200.

## The wager, played (2026-11-19)

`check/wager.py` plays one score twice through the engine, flock and Hand: six identical strikes on A2, 4 s apart, then the hawk, then Disorder up through the knee and back (`check/wager.png`, `check/wager.json`, the takes `check/wager-flock.wav`, `check/wager-hand.wav`, and both in one file, `check/wager-flock-then-hand.wav`). Times below are in the takes.

- **The hand cloud answers every strike the same way.** Order drops to 0.15–0.26 and is back within 0.25 s, six times out of six (spread 0.01 s); 7–10 voices alarmed.
- **The flock remembers.** The first strike knocks a settled flock from 0.96 to 0.30, and it hasn't come back when the next lands 4 s later, so the strikes pile up. The alarm runs through 26 to 59 birds, different every time.
- **Under the hawk the flock re-forms while the hawk is still there**, to 0.9, and its alarm ends; the hand cloud's alarm lasts as long as the hawk is near.
- **The knee has hysteresis in the flock only.** Going up, the flock melts 1.6 s after the cloud. Coming back, the cloud is ordered again by 41 s; the flock is still at 0.3 when the take ends.

The blind pair copied the flock's statistics frame by frame and couldn't be told apart. Here the statistics are free to differ, and they do: the flock has a history, and the dialed cloud has none. Whether that history feels alive or just sluggish under the hand is the question only playing answers.

## Level across the field (2026-12-01)

The four corners blend bilinearly, and the plain blend lost level wherever corners disagree. The saw corner rose (2p − 1), so its fundamental was upside down against the sine, square and bell: halfway from sine to saw the fundamentals cancelled, 9.3 dB under the straight line between the ends' power, 11 dB at the worst point of the field, and past u ≈ 0.7 the second harmonic outweighed the first. Two changes, in `src/Algorithm.h` and `reference/sketch.py` alike:

- **The saw falls now** (1 − 2p). Same waveform, turned over; on its own it sounds the same. In a blend its fundamental adds instead of cancelling, which takes the worst dip to 1 dB before any gain.
- **The Gram gain** holds the rest: `g = √( Σ wᵢPᵢ / wᵀGw )`, with G the corners' Gram matrix, worked out once in `prepare`. Every blend now sits within 0.01 dB of the line, and no blend peaks above 1.11.

Level here means power, not loudness as the ear weighs it. The engine still matches the sketch on all five paths (worst 5.7e-8 of peak); pluginval, auval and the host check pass. The flock is untouched, so every order number above still holds; the wager takes and *First flight* sound different now, and `check/first-flight.wav` is the new engine's. The measurements, the walk and the before/after are in `../level/` (`check.py` asserts every number).

## What wasn't

- **Nobody has played or heard it.** Every sound here is a render, the wager takes included.
- The real editor window wasn't photographed (`plugin.sh editor` gets no picture from this session). `proofs/` holds the mock page, which draws the same screen from a harness replay.
- The flock's cost per block hasn't been measured inside a DAW. In the browser twin, 64 birds sat well under the ceiling.

## Files

- `reference/sketch.py` the reference, one sample at a time; `reference/paths.py` the four paths and their gates.
- `src/Algorithm.h` the port. `ui/visualizer.js` the screen.
- `check/wager.py` the wager, played (above).
- `check/render.cpp` renders long takes through the engine without the harness's per-sample probe dump. `check/performance.py` writes *First flight*, a 48 s score: melt, order, six struck notes with the pad coming in, the hawk, melt again. Run it with `~/.venvs/palace-vital/bin/python3` (it needs matplotlib).
- `proofs/murmuration-crt.html` the editor page with the screen replaying a phrase; `proofs/murmuration-editor-1200x760.png` its picture.
