---
title: Compressor Design
type: project
pillars:
  - tools
  - creation
  - philosophy
  - practice
born: 2026-01
stage: growing
status: active
links:
  - target: "[[Objects to Think With]]"
    type: exemplifies
    label: object-to-think-with
  - target: "[[Trickster]]"
    type: connects-to
    label: soft-knee-hides-discontinuity
  - target: "[[Retrospective Delay]]"
    type: couples-with
    label: shared-circular-buffer-primitive
  - target: "[[George Nakashima]]"
    type: contradicts
    label: reveal-the-break-vs-hide-it
  - target: "[[Quadratic Interpolation in DSP]]"
    type: emerged-from
    label: soft-knee-is-quadratic
  - target: "[[Boundary-Crossing Instruments]]"
    type: exemplifies
    label: ratio-as-slope
  - target: "[[Blood Compressor]]"
    type: connects-to
    label: hook
  - target: "[[Progressive Staging]]"
    type: exemplifies
    label: each-section-a-claim-its-lesson-tests
forward_vector: "I hold the fundamentals of the digital compressor as ten claims in the order they are taught, and I want each one to have a lesson that walks up to a test able to prove me wrong, so that the page and its lessons correct each other until the whole of dynamics can be learned here by ear."
---

# Compressor Design

![[Compressor Design — hero.png]]

A compressor taken apart to its fundamentals and built back up one block at a time, first in Max/MSP Gen~ as a teaching device. The design choice at every step is to make the invisible visible. The page is now the spine of a learning sequence that covers the whole of digital dynamics: every block a standard compressor has, and the designs most plug-ins are built from.

## The page and the lessons

Each section from The curve down is one fundamental, in the order the sequence teaches them. A section says the thing in plain words and numbers, names the setting that returns you to the section before, and ends on a claim. A section's lesson sits beside it and walks up to a test of that claim, one that can come out against the page ([[Progressive Staging]]). When it does, the page changes: the knee section once said a soft knee's harmonics stop, and its lesson measured that they don't.

Most sections have no lesson yet. Each one is meant to be a compressor you can play, built on the one before with nothing thrown away, and to show the gain moving, because the gain is the compressor. What has been made so far is on the scroll.

## The designs

One line of blocks holds every design on this page. The audio goes along the top; the sidechain underneath works out the gain.

```
in ─────────────── delay ──────────────── × ── makeup ── mix ── out
 └─ key filter → level → dB → curve → smooth → linear ─┘
```

In words: the signal is measured, the measurement is put in decibels, a curve turns it into a gain, the gain is smoothed and turned back into a multiplier, and the audio, delayed or not, is multiplied by it.

| Design | What marks it | Sections |
|---|---|---|
| Feedforward, gain smoothed in dB | The sidechain reads the input; attack and release act on the gain, after the curve. The reference digital design. | The curve to The ballistics |
| Feedforward, level detector first | Attack and release live inside a peak or RMS detector, before the curve. The older textbook layout. | The detector, The ballistics |
| Feedback | The sidechain reads the compressor's own output. The layout of most classic analog units, and of their models. | Feedback |
| Lookahead limiter | Infinite ratio, the audio delayed so the gain arrives first, peaks measured between the samples. | Lookahead and the limiter |
| Multiband | Crossover filters, one compressor per band, summed. | The family |

[[Blood Compressor]] is the first of these whole, in one body: a sidechain high-pass, a linked RMS detector, a soft knee, ballistics in dB, makeup, and a 5 ms delay that sits on the gain and not the audio, so it reacts late where a lookahead reacts early. This page is the same line taken apart.

## The curve

A compressor is a volume fader with a rule. The sidechain measures how loud the signal is and works out a gain, and the audio is multiplied by it: `y[n] = g[n] · x[n]`. Everything else on this page is about how `g` gets made.

The rule is a curve from level in to level out, with levels in decibels.

```
out  = in                     in ≤ T
out  = T + (in − T) / R       in > T
gain = out − in               in dB; never above 0 while R ≥ 1
```

Below the threshold T the output is the input. Above it, every R dB in gives one more dB out. The gain is what's left when you take the input from the output. The ratio sets the slope of the curve above the threshold: 1/R.

Here nothing remembers. The level is the size of each sample, so the curve bends the waveform itself and the compressor is a distortion, a clipper when the ratio is high. That is a complete instrument, and it is the reason every later section exists.

*Back a section:* a ratio of 1:1 is a wire. *The claim:* with no memory a compressor still turns the loud down, and pays for it in harmonics, because the gain moves inside every cycle.

## The knee

The hard curve turns a corner at the threshold. A knee of width W dB rounds it.

```
out = in + (1/R − 1) × (in − T + W/2)² / (2W)        |in − T| ≤ W/2
```

Within half the knee's width either side of the threshold, the output is the input less a share of the full reduction, and the share grows as the square of how far into the knee the level has come. So inside its width a knee turns down a little more than the corner does, most at the threshold, by (1 − 1/R) × W ÷ 8 dB, and it starts half its width under.

The quadratic is not arbitrary. It is the one parabola that leaves the lower line and joins the upper with no jump in slope ([[Quadratic Interpolation in DSP]]). A hard knee is a sudden change in the curve's slope, and its harmonics fall about 12 dB per octave. The quadratic knee turns the slope gradually, so they fall about 18 dB per octave: not bounded, but quieter, sooner. That was measured on a tone through this curve with no detector in front. In a whole compressor the detector smooths the level first, and the knee shapes how the gain moves.

The edges of the formula are where it teaches most:

- W = 0 divides by zero, so the hard knee needs a branch of its own. This is why conditionals exist.
- R = ∞ makes 1/R zero and the curve lies flat above the threshold: a limiter. With a hard knee, its slope becomes a step.
- R = 0 divides by zero. It catches anyone who took a ratio for a safe number.
- R below 1 turns the gain positive above the threshold: upward expansion. The expander most studios mean works below the threshold; it is this curve mirrored, and it arrives in The family.

*Back a section:* W = 0. *The claim:* a knee makes the harmonics fall faster than a corner does, and no width makes them stop.

## The detector

Here the compressor gets a memory. The level stops being one sample and becomes a measurement over a stretch of time, and the gain stops following the wave and starts following the note.

Two measurements are standard. Peak follows the size of the waveform, |x|. RMS follows its energy: square the samples, average them, take the root.

The average can be kept two ways. A ring buffer holds the last N squared samples and keeps a running sum by adding the newest and subtracting the oldest, first in, first out: an exact window, at the cost of N numbers of memory. A one-pole filter keeps a single number and lets the past fade, which is what `slide~` does. The compressor here uses the ring on purpose. You see exactly what averaging means: not a black-box formula but a literal window of samples, where each slot in the buffer is a moment in time.

The 500-sample window is 11ms at 44.1kHz. This is below the perceptual attack threshold of ~20ms, but long enough that the trade-off is heard. At 1000 samples the compressor becomes sluggish; at 100 the response becomes twitchy. The number is no longer abstract. It is time you can hear.

The same buffer, stretched to about a second, is the heart of [[Retrospective Delay]]: there it holds a phrase instead of an envelope. One primitive at two time scales — below perception here, fully perceptual there — so building both meets the same shape twice.

*Back a section:* a window of one sample. *The claim:* the window's length is a time you can hear; 100, 500 and 1000 samples can be told apart blind.

## The ballistics

A window treats rising and falling alike. Ballistics split them. Attack is how fast the gain comes down when the level jumps; release is how slowly it lets go. They are the compressor's temperament, and the gain meter is where you watch it.

```
α    = exp(−1 / (τ · fs))
s[n] = α_A · s[n−1] + (1 − α_A) · v[n]      v heading toward more reduction
s[n] = α_R · s[n−1] + (1 − α_R) · v[n]      otherwise
```

Each new value is mostly the last one plus a little of what just came in, and how little is set by the time τ. There are two such smoothers, one for each direction, and the direction of travel picks which runs. It is a first-order equation, the one [[Differential Equations]] holds.

τ is the time the smoother takes to cover 63% of a step. Some designs quote the time from 10% to 90% instead, which puts ln 9 where the 1 is, so two compressors both set to 10 ms need not agree.

Where the smoother sits is a design choice you can hear. It can smooth the level before the curve, or the gain after it. Smoothing the gain in decibels, after the curve, is the reference arrangement (Giannoulis, Massberg and Reiss, 2012). Smoothing the level first is the older layout: the level has to climb to the threshold before anything happens, so the attack seems to lag. Two more variations are common, a hold time before release begins and a release that lengthens the longer the compression has lasted.

*Back a section:* with α at 0 for both, the smoother passes the detector straight through. *The claim:* the same attack and release times make a different envelope depending on where the smoother sits.

## Makeup and mix

Compression only turns down. Makeup gain turns the whole result back up by a fixed amount, so what was loud ends up where it started and what was quiet ends up louder. Auto makeup takes the amount from the curve: the gain that brings a 0 dB input back out at 0 dB, which for a hard knee is −T × (1 − 1/R). At a −18 dB threshold and 4:1 that is 13.5 dB. Makeup also tilts every comparison, because turned up, the compressed version is simply louder.

Mix blends the compressed signal with the dry one: parallel compression. The dry path keeps the peaks and the wet one lifts what is under them. If the wet path is late, as it is after lookahead, the dry path has to be delayed to match or the two will comb.

*Back a section:* makeup at 0 dB, mix fully wet. *The claim:* the louder of two versions tends to win a blind comparison, so a compressor can only be judged with its makeup matched by ear.

## The sidechain

The detector does not have to hear what the audio path carries. A filter in the sidechain changes what counts as loud: a high-pass at 80 Hz stops a kick's fundamental from driving the gain, and a band around the sibilance makes a de-esser. An external key lets one signal turn another down, which is ducking. In stereo the two channels' levels are combined, by taking the larger or the mean, into one gain for both; left to themselves, the image leans whenever one side is louder.

*Back a section:* the key is the input, unfiltered. *The claim:* solo the key and you hear a different performance from the one in the audio path; change only what the compressor listens to and the whole mix changes.

## Lookahead and the limiter

A compressor can only react to a peak that has already arrived, so a fast transient slips through while the gain is still on its way down. Lookahead delays the audio by L samples and leaves the sidechain alone, so the gain is already down when the peak gets there. The price is L samples of latency, which the host has to be told about.

A limiter is this taken to its end: the ratio at infinity, and a gain that has finished falling inside the lookahead time. The one-pole smoother of The ballistics never quite finishes, so a limiter that must hold its ceiling uses one that does: the lowest gain wanted in the lookahead window, held, then averaged over it. One more step makes a ceiling you can trust. The waveform between two samples can rise above both of them, so a true-peak limiter measures an oversampled copy of the signal; ITU-R BS.1770's true-peak meter oversamples four times at 48 kHz.

*Back a section:* lookahead at zero. *The claim:* without lookahead a limiter overshoots its ceiling on a fast transient; with it, and a gain that settles inside L, the sample peaks stay under the ceiling, and the cost is exactly L samples of delay.

## Feedback

Everything so far is feedforward: the sidechain reads the input. Turn the arrow round and it reads the compressor's own output. That is feedback, the layout of most classic analog units. In code the loop has to read the output of one sample ago, since this sample's does not exist yet.

Two things follow. The same curve compresses less, because it is measuring a signal it has already turned down: worked through for a hard knee, a setting of R behaves as 2 − 1/R, so 4:1 gives 1.75:1 and infinity gives only 2:1. A feedback design needs a much steeper law in the sidechain to reach a useful ratio, and it approaches a true limit without arriving. And lookahead is impossible, because there is no future output to look at.

*Back a section:* flip the switch to feedforward. *The claim:* with the same blocks and the same settings, feedback compresses less, and no setting makes it a brick wall.

## What a moving gain costs

The gain is a signal too, and multiplying by it is modulation. Three costs follow, and every digital compressor either pays or dodges each.

- **Ripple.** When the release is short beside the period of a low note, the gain follows the wave itself and not its level, twice per cycle, and the note comes out with odd harmonics added. A longer release, or a window that spans the cycle, quiets them.
- **Aliasing.** A fast change of gain is wide in frequency. Whatever it makes above half the sample rate folds back down as tones that belong to nothing in the music. Running the gain stage oversampled moves the fold out of the way.
- **Latency.** Lookahead and oversampling filters both delay the signal, and the delay has to be reported and matched on any parallel path.

*Back a section:* oversampling at 1×. *The claim:* a 50 Hz tone through a 1 ms release comes out with harmonics far louder than a 100 ms release leaves.

## The family

The same blocks, aimed differently, make every standard dynamics device.

- **Limiter:** infinite ratio with lookahead, as above.
- **Expander and gate:** the curve bends below the threshold, `out = T + (in − T) × R` for `in < T`, so every dB under the threshold becomes R dB under. A gate is an expander with a steep ratio, a hold time, and two thresholds so it does not chatter.
- **Upward compressor:** lifts what is below the threshold and leaves the peaks alone.
- **De-esser:** a compressor whose sidechain hears only the sibilant band.
- **Ducker:** a compressor keyed from another signal.
- **Multiband:** crossover filters split the signal into bands, each band gets its own compressor, and the bands are summed. The crossover has to sum back flat, or the device colours the sound with every ratio at 1:1.
- **Dynamic EQ:** the computed gain moves one filter band and not the whole signal.
- **The analog characters:** VCA, FET, opto and vari-mu are these blocks with a particular curve, a particular timing and usually a particular topology. What each one's settings are is not yet written here.

*Back a section:* each device has a setting that is the plain compressor. *The claim:* a limiter, a gate, a de-esser and a ducker can each be made from the compressor of the earlier sections by re-aiming the curve and the sidechain; only the gate's second threshold is new.

## Cross-Domain Resonance

The soft knee's quadratic blend is structurally identical to the easing curves used in animation and UI design. A designer and a DSP engineer are solving the same mathematical problem: how to smoothly transition between two states without introducing artifacts. This connection, once seen, cannot be unseen. It is the [[Boundary-Crossing Instruments|Boundary-Crossing]] pattern: reframe the compression ratio as slope and the wall at infinite ratio disappears.
