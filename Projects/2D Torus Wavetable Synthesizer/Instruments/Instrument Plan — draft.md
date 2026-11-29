---
title: "2D Torus Wavetable Synthesizer — Instrument Plan (draft)"
born: 2026-10-20
---

# The Torus Ensemble — a plan for instruments that could play the étude

Loudon, on the hero's-journey draft (2026-10-18): *"The example is great as it is. Let's go back to the origins of the project. Let's take what we have here and make a plan for an instrument, or collection of instruments, that could be used to create songs like this."*

So this page reads the étude backwards. Étude No. 2e is 4:27 of music made by one engine, `RNBO/torus_2d_hopf.codebox`, running eleven times on different surfaces. Nobody played it. It was written as knob moves in a script (`Etude/render_etude_2e.mjs`), about 600 lines of them. Every line of that script is something a player would have to do by hand. The question this plan answers is: which of those lines should become an instrument, so a person could make the next song by playing instead of programming?

## What the score had to do by hand

Read the script and the same few gestures come back again and again. Counted from the source, as places in the script (a loop counts once):

| gesture | what it is in the script | how often | who did it |
|---|---|---|---|
| **sing** | a note list turned into baseHz ramps, with a scoop into each note, a glide on tied notes, vibrato that arrives late, a swell or a fall at the end | 29 | hero, mentor, reed |
| **pitch arithmetic** | every voice needs its own formula to turn a note into baseHz: `hz/6` for the hero at the pole, `hz` for the reed on 1:1, `hz/2` for the mentor on 3:2, `3hz/8` for the hero on the pad | every note | all pitched voices |
| **grab and let go** | coupling stepped up (the voice snaps onto a ratio) or dropped (it drifts off and shimmers) | 25 | hero, mentor, reed, drone |
| **the slip** | height set a hair off a lock with `het` up, so the dead line beats slowly | 17 | hero, mentor, reed |
| **atlas click** | height jumps to a lock a:b with a short gain dip; the ~15 ms smoothing sweeps through the locks between, and that flicker is part of the sound | 5 loops, about a hundred clicks | trickster, stair, the torn reed |
| **the hands** | stir, shear and bend ramped by hand to make a voice growl, churn or wobble | 16 | guardian, shadow, drone |
| **the clock** | a tempo curve with stretched eighths (12/8, jembe feel) or 2+2+3 aksak, accelerating and sliding down | 2 | everything rhythmic |
| **drums from surfaces** | a kick from the 1D pole at 23 Hz, a bell and shaker from Chladni off every ratio, fully stirred | hundreds of hits, from 4 loops | the drums |

The biggest finding is the second row. **The locked pitch is `2·baseHz/(a+b)`, so the same knob setting means a different note on every lock.** The script hid this by giving each voice its own formula, chosen by hand for the lock it sat on. A player can't do that arithmetic in real time. Any instrument here has to take a note and solve for baseHz itself, on whatever lock the voice is on right now. Every other gesture is easy to put on a knob once that is true.

## The ensemble: five instruments

The cast of the étude splits cleanly into four sounding instruments and one that conducts.

### 1 · The Singer — the lead voice

*Plays: the hero, the mentor, the reed.*

One Hopf voice that you play from a keyboard. A note sets the pitch you hear, not the knob: the Singer solves baseHz for the current lock, so changing the lock changes the colour and keeps the note. Expression is built in rather than drawn: scoop, glide on legato, delayed vibrato and the end-of-note swell are the `sing` function's defaults, turned into four knobs. The sphere is the second hand: height and longitude on an XY pad or a mod wheel, so the voice climbs from the 1D pole (where it is the classic wavetable synth) up through the locks.

Two performance gestures get their own controls because the étude leaned on them hardest:
- **Grab / let go** — a momentary pedal or button. Let go and the coupling drops and the voice drifts off its ratio and shimmers (the refusal). Grab and it snaps back (the reward).
- **Slip** — a knob that sets how far off the lock the voice sits, in Hz of beating, so "far away and faint" (the call) is one gesture.

### 2 · The Atlas — clicking through locks as a rhythm

*Plays: the trickster, the stair, the torn reed in the ordeal.*

A grid of pads, one per lock, laid out like the voicing atlas: nineteen locks with a and b up to 5. Hitting a pad jumps the voice to that lock, with the gain dip and the flicker of the locks in between. It has two modes, and the étude showed that they're different instruments:
- **Same note, new face** (the trickster). The Atlas holds the pitch fixed and each pad changes only the colour. On Matérn Field this measured 439.5 Hz after every click.
- **The Farey scale** (the stair). Each pad plays its own pitch, `baseHz·2b/(a+b)`, a nineteen-note scale that is partly tonal and partly strange. The hero's motif A C E D is in it, with only the C off, by 15 cents.

A step sequencer sits on the grid, so a cycle of five locks can run against twelve eighths and the colours never line up with the bar. That was the trickster's whole trick in the tests chapter.

### 3 · The Threshold — the weird sounds

*Plays: the guardian, the shadow, the refusal's smear.*

A voice that lives off every ratio by design: its height sits near golden-ratio points, far from any lock, so it never settles into a pitch. Its knobs are the three hands, stir, shear and bend, on big macro controls, with a surface selector (Chladni for metal, Fisher Ridge for churn) and a low baseHz range. This is the instrument for the parts Loudon asked to have back: the non-tonal sound design, the growl at the door, the void.

### 4 · The Hands — drums grown from surfaces

*Plays: the kick, the bell, the shaker, the drone.*

A drum voice per lane, each one the same engine set up as a drum: the kick is the 1D pole at 20–30 Hz with a pitch drop, the bell and shaker are Chladni off every ratio, fully stirred, with short envelopes. The grooves Loudon liked live here as feels, not quantize settings: 12/8 with stretched eighths (0, 0.31, 0.645 of the beat), 7/8 aksak 2+2+3 with the long beat 1.4 short beats, plus a little humanising. It also has a drone lane, Membrane on 1:1, under everything.

### 5 · The Conductor — time and the whole room

*Plays: no sound. It moves everyone at once.*

Two things in the étude were done to every voice together, and no single instrument can own them:
- **The tempo curve.** Tempo that arrives (46 → 80 at the threshold), holds, and then slides down and doesn't come back (80 → 40 in the cave). Free time between grooves. The Conductor is a tempo lane you can draw or ride live, and every instrument's clock follows it.
- **Let go together / grab together.** The resurrection and the ending are every pitched voice letting go at once, being stirred, and then being grabbed back onto the same ratio. One button, sent to every Singer and Atlas.

The Conductor also records. Everything a player does becomes knob moves, the same format the étude script writes, so a played take can be rendered offline through the codebox exactly as the étude was. Played and programmed music end up in one format.

## The étude's cast, mapped

| character | surface | instrument | mode |
|---|---|---|---|
| the hero | Penrose | Singer | starts at the pole, climbs |
| the mentor | Knot Shadow, 3:2 | Singer | slip, then locked |
| the ally (the reed) | Knot Shadow, 1:1 | Singer | locked, grooves |
| the trickster | Matérn Field | Atlas | same note, new face |
| the stair | Stiff String | Atlas | Farey scale |
| the guardian | Chladni Ghost | Threshold | stir + shear |
| the shadow | Fisher Ridge | Threshold | stir + bend, low |
| kick, bell, shaker, drone | Sine Cycle Sweep, Chladni, Membrane | Hands | 12/8 and 7/8 feels |
| tempo, the let-go, the grab | — | Conductor | moves everyone |

Five instruments, one engine underneath all of them. That matters for the commercial question the page carries: it may be one device with five faces rather than five devices.

## Where it gets built

Max work is paused until there are patching standards. So the instruments are built in the **browser first**, on the engine that already runs there (`Hopf/hopf-control-surface.html`) and is checked against the codebox offline. A browser instrument is playable today with a MIDI keyboard through Web MIDI, and its recorded takes render through the real codebox text. The RNBO version follows once two things are true: the A/B patch (`RNBO/torus-ab.maxpat`) has shown that the codebox reads the surface the way `2d.wave~` does, and the patching standards exist. What each instrument will need in Max (its parameters, its signal flow, the note-to-baseHz solve) is written down as each one is built, so the port is quick.

## The order, proposed

1. **The Singer.** Note-to-baseHz solving on any lock, the four expression knobs, grab/let go and slip. It's first because it carries the melody and because the pitch solve underlies every other instrument. Done when the hero's opening and the mentor's canon can be played by hand from a keyboard and sound like the étude.
2. **The Atlas.** The lock grid in both modes, with the step sequencer. Done when the trickster's five-against-twelve and the stair's descent in the cave can be played.
3. **The Hands and the Conductor together.** The drum lanes with their feels, and the tempo lane they follow. Done when the tests chapter's groove runs with a sliding tempo.
4. **The Threshold.** The macro hands on off-ratio voices. Done when the threshold chapter's growl can be ridden live.
5. **The ensemble page.** All five on one screen, recording to knob moves. Done when a new short piece (a minute or two, not a copy of the étude) has been played on it and rendered through the codebox.
6. **The port.** RNBO versions, once the A/B passes and the Max standards exist.
7. **The decision.** Signature device or teaching test bed, made with the ensemble in hand.

## What this plan doesn't know yet

- Whether a player can actually make the étude's sounds live. The étude's slips and clicks were placed to the millisecond; played by hand they may land differently, maybe better.
- Nobody has heard the fifth draft, so the cast is chosen from the score, not from what Loudon thinks works.
- Web MIDI and AudioWorklet latency on this Mac haven't been measured.
- Whether the Atlas should be one instrument with two modes or two instruments. The trickster and the stair felt different in the score; the plan keeps them as one grid for now.

## The Singer — first build (2026-10-20, cycle 23)

Built in the browser: `Instruments/singer.html` (made from `singer.template.html` by `build_singer.mjs`, which inlines the Hopf engine so there is still one engine). `render_singer_demo.mjs` runs the same script offline.

**The pitch solve turned out to need one more idea than the plan said.** On a lock the scan repeats at f₀ = 2·base/(a+b), but a surface can have nothing at that first harmonic, and the ear hears a higher one. So the Singer reads the surface's own Fourier coefficients and, for each lock, adds up the energy at each harmonic k of f₀ (a coefficient c_mn lands on k = |m·b + n·a|). The heard partial k\* is the lowest harmonic carrying at least 30% of the loudest. Then base = note·(a+b)/(2·k\*). With no hand tuning, this gives all four of the étude's per-voice formulas: note/6 for the hero at the pole, 3·note/8 for the pad on 1:2 (both Penrose), note/2 for the mentor on 3:2 and note for the reed on 1:1 (both Knot Shadow).

**A bug the render caught.** A grip or slip set in Hz can push a low note out of its own lock's band and into the next one; a slipped A3 on 1:1 jumped to 5:4. The grip is now capped at 0.4 of the gap to the nearest other lock, and the offset at 0.45 of it.

**What the RNBO port will need** (Max work is paused; this is the spec):
- params: note (Hz or MIDI), lockA, lockB, scoop, glide, leap, vib, vibDelay, vibRate, swell, release, grip, slip, drift, letGo (momentary), het, longitude, level;
- the register table k\*(lock) per surface, computed offline from the surface and loaded beside the buffer (one small table per surface, not a per-sample cost);
- control at block rate (32 samples): pitch glide in log-frequency, scoop over 80 ms, vibrato that waits then rises over 450 ms, then base = hz·(a+b)/(2k\*) and h = (a−b)/(a+b) + the capped offset; the codebox below it is `torus_2d_hopf.codebox` unchanged.

**Not known yet:** whether it plays well by hand. On some locks (Penrose on 3:2) the heard partial sits in a cluster (22, 24 and 36 of a 20 Hz period), so the pitch may read as a chord rather than a note.

## The Atlas — first build (2026-11-29, cycle 25)

Built in the browser: `Instruments/atlas.html` (made from `atlas.template.html` by `build_atlas.mjs`, which inlines the Hopf engine and the Singer's pitch solve, so there is still one engine and one solve). `render_atlas_demo.mjs` runs the same script offline, checks both modes and prints the scale every surface makes (`atlas_scales.json`).

**The grid is the lattice.** Rows a, columns b, 1 to 5; the 19 coprime cells are pads, the six that reduce (2:4 is 1:2) stay as dashed cells so the grid reads as the lattice it is. The pole 0:1 sits under it.

**The two modes, checked offline.** Same note on Kuramoto Bloom, A4 held through nine pads: the peak sits on 440.0 Hz on every one. Its own scale on Knot Shadow, ten rungs down and back: every pitch within 2 cents of k*·2·base/(a+b).

**What the scales taught.** A surface that is the same under swapping its two axes makes a:b and b:a the same note, so its scale has duplicates: Membrane gives 7 distinct notes from 19 pads, Theta 8, Chladni and Kuramoto Bloom 9. Penrose and Knot Shadow have no such symmetry and give 18. The surface's symmetry class sets the size of its scale. In the étude the stair used Stiff String, which the browser engine does not have yet.

**The sequencer is two loops.** A bar of eighths with a feel (the étude's stretched 12/8, the 2+2+3 aksak, or straight) says where hits fall; a cycle of locks advances one per hit at its own length. The pattern comes home after the lengths' least common multiple. "The trickster's five" loads the étude's five-lock cycle.

**Not known yet.** Same note holds the pitch, but on 2:1 and at the pole on Kuramoto Bloom the note sits 11–12 dB under the octave above it, so the ear may hear the octave. At the pole the solve sums energy over the whole surface while the engine reads one row, so its k* there is only a guess. Nobody has clicked it by hand or heard the demo.

**What the VST will need** (the next stage, after the five web instruments): params mode, note, pad a, pad b, grip, dip, flicker, decay, tear, het, longitude, level, tempo, feel, hits mask, cycle; the k* table per surface for all 19 locks (offline, beside the surface); control at 32 samples: the height ramp, the 4 ms / 20 ms notch, the pluck or hold envelope, then the Hopf engine unchanged.

## The Hands and the Conductor — first build (2026-11-29, cycle 26)

Built together, as the plan's order says, in one page: `Instruments/hands.html` (made from `hands.template.html` by `build_hands.mjs`, which inlines the Hopf engine). `render_hands_demo.mjs` runs the same scripts offline and plays the étude's threshold, tests and cave, then four bars of the aksak and the road back, about 96 seconds.

**The Conductor is the étude's Clock made playable.** A beat is three eighths; the tempo is a curve in beats that holds its last value; dg/dt = bpm(g)/60, integrated by midpoint every 32 samples; a feel change waits for the bar line. Checked against the étude's own `Clock` class (copied verbatim into the render), on the same curve and bars: 345 eighths, worst 0.01 ms, through the 46 → 80 arrival, the 80 → 56 → 40 slide and a 7/8 section. You can draw the curve, ride it ±30 bpm, and hold let go, which every listener hears (the drone here; the Singer and the Atlas on the ensemble page).

**The Hands are four engines.** Kick: Sine Cycle Sweep (built in the page exactly as `Tools/build_catalog.py` builds it) at the pole, struck at row 0.18·v and falling to the sine in 13 ms, pitch falling from about 160 Hz to 46. Bell and shaker: Chladni Ghost at h = 0.236, stirred. Drone: Membrane on 1:1, coupled; let go drops the coupling and drifts it off the lock (61% of its energy on the 55 Hz harmonics locked, 36% let go, 61% again on the grab). Patterns are two bars, A and B, per feel, with the étude's defaults. One change from the étude: the strike envelope multiplies the engine's output per sample, because the engine smooths its gain over 15 ms and a 1 ms attack would smear. Kick onsets land 0.2 ms after the strike (median), 1.4 ms worst.

**Not known yet.** Nobody has heard it. The lane levels are set by RMS, not by ear. Four engines in a ScriptProcessor may glitch on a slow machine; not measured. Humanising only delays (a live clock can't play early), so a 3 ms humanise also moves the groove 1.5 ms late on average.

**What the VSTs will need.** Conductor: the tempo curve as breakpoints (or the host's tempo, with the curve as an offset), feel, ride, let go as a broadcast parameter. Hands: per lane level, mute, and the voice knobs (kick strike and length, bell high and low, shaker pitch and stir, drone base and duck); the patterns as state, not parameters; the Sine Cycle Sweep and Chladni tables beside the engine; control at 32 samples, envelopes per sample.

## The Threshold — first build (2026-11-29, cycle 27)

Built in the browser: `Instruments/threshold.html` (made from `threshold.template.html` by `build_threshold.mjs`, which inlines the Hopf engine). `render_threshold_demo.mjs` runs the same script offline, ridden as a player would ride it, and writes `threshold_demo_checks.json`. With it, all five instruments of the ensemble exist as web pages.

**The doorway is a real place on the sphere.** Every lock a:b sits at height (a−b)/(a+b). The doors are the middles of the gaps between neighbouring locks, widest first: 1:1 | 5:4 and its mirror (gap 0.111), then 3:1 | 4:1, then 2:1 | 5:2 at 0.381, which is exactly where the étude's shadow sat. The guardian sat at edge −0.73 of that same door. So the plan's "near golden-ratio points" became "the middle of a gap", which can be computed and listed.

**Edge is the bifurcation on one knob.** The coupling needed to lock is K* = base·|h − h(a:b)|, and the voice locks exactly when the pull K ≥ K*. Edge walks h from the door (0) to the lock on either side (±1). Because K* scales with base, a chord crosses the threshold one note at a time, lowest first. Offline: A1 was grabbed at 37.78 s against 37.76 predicted, E2 at 39.52 against 39.51; both let go within 20 ms of prediction on the way back (the engine's 15 ms smoothing and one block).

**What the checks showed.** Through the guardian and the shadow, 2480 blocks sounding, not one locked; slipping 1–23 Hz. Energy on the nearest lock's harmonic series: 20% for the guardian, 9% for the churning shadow, 4–14% in the crossing's doorway, against 4–7% by chance (3.6% for the E2); 99.8% once locked. Stir at 1 raises the energy above 12 kHz from 0.014% to 0.05%, so it does not alias.

**What the doors taught.** At bass pitches the doors are narrow in Hz: a 61 Hz voice in the widest door needs only 3.4 Hz of pull to lock. Off-ratio in this engine means a near-harmonic series smeared by a slip of a few Hz (a growl, a beating), not a free inharmonic spread. A wider spread would need either higher base, or locks limited to a, b ≤ 3 so the gaps open up. That is a choice for the VST, not made here.

**What the VST will need:**
- params: note (MIDI, up to four voices), surface, door, edge, pull, rumble, stir, shear, bend, churn depth, churn rate, swell, fade, level, pitch wheel (±2), hold;
- the door table (19 lock heights sorted, the gap middles) computed once at load; h = door + edge·(neighbour − door);
- control at block rate (32 samples): churn adds 0.8·depth·sin(2π·rate·t) to bend and 0.35·depth·sin(2π·0.71·rate·t + 1.3) to shear; bX = bend, bY = −bend;
- one stir field and one loudest row per surface, shared by every voice; swell and fade multiply each engine's output per sample from outside, as the Hands do.

**Not known yet.** Nobody has played it. The guardian at stir 1 has steps up to 0.26 between samples, which reads as Chladni's sharp ridges but might sound like grit nobody wants. Fisher Ridge is built here from its formula with its mean removed; the browser engine still lacks it, and so does Stiff String.
