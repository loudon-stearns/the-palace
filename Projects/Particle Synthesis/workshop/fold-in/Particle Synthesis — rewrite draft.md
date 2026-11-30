# Particle Synthesis — the page as the builds left it (draft)

*Written 2026-11-30 by the Particle Synthesis steward, for the plan's last move: fold what the builds proved back into the page. A workshop draft, not an entry: it carries no entry frontmatter, and the page changes only on Loudon's yes. The proposed frontmatter change is in the block at the end. Each section says which build it rests on; the numbers are from the proofs' own reports, not from the scroll's headlines.*

*What changes, in one breath. The old page said the particle's flight makes the timbre, mapped position to filter and pitch, promised a 25× GPU speed-up, and called the fountain a Max device that solves the harmonic oscillator. The builds said something sharper. The particle decides **when** and **how hard**. The surface it strikes decides **what colour**. The mapping was the control, not the instrument. The GPU's lead is 4× to 40× depending on what you count. The fountain lives in a browser, and a thrown grain draws a parabola, not a sine.*

---

# Particle Synthesis

![[Particle Synthesis — hero.png]]

Granular synthesis reconceived through game-engine and GPU physics. A grain is not a window on a sample with a start time and an envelope. It is a particle with a mass, a radius and a velocity, flying under gravity and drag. It makes no sound while it flies. It sounds when it **strikes** something: the ice it lands on, or another grain in mid-air. Every sound starts at a moment the physics decides, and nothing in the instrument is an envelope, a grain window or a pitch knob.

## Who decides what

The builds split the work in two, and the split is the page's main find.

- **The particle is the score.** Its flight decides when each strike happens, how hard (the momentum the ice takes, mass × landing speed), how long the contact lasts (heavier is longer, faster is shorter, as Hertz contact says), and where it lands, which sets how far the sound travels to each pickup. Drag, the bounce that hands back 45 % of the speed, and the settle at the end are the rhythm.
- **The medium is the timbre.** Ice bends like a plate, and bending waves in a plate travel faster the higher they go. So every strike reaches a pickup as a **chirp**: the highs arrive first and the lows sweep in after. The farther the pickup, the longer and slower the sweep. That colour is the plate's, not the grain's: change the stiffness of the ice and every chirp changes; change the grain and only its force and timing do.

So dispersion does not emerge from the particle's trajectory, as the page used to say. It emerges from the thing the particle hits. The trajectory chooses the distance, and the distance chooses how far the colours run apart ([[Frequency-Time Duality]]).

## The prism, said carefully

A prism and an ice sheet are the same physics in one respect: the medium sends each frequency at its own speed, and the separation you see or hear is the medium's dispersion relation ω(k) written out in space or in time. For a plate, ω = C·k², so a frequency f arrives at distance r at time t = r / (2·√(2π·f·C)). The prism separates colours by angle; the ice separates them by arrival time. That is a real identity, not a metaphor. Where the old page went further, saying the particle's own path is the filter, the builds do not bear it out: the path places the strike, and the medium does the filtering.

## The architecture: one law, every sample, every grain

The computational model is a GPU particle system run at audio rate: 1024 grains, each moved and heard 48 000 times a second in a compute shader, then summed into two pickups. The motion is the semi-implicit Euler step of

- symbolic: `dv/dt = g − (k/m)·|v|·v ,  dp/dt = v`
- worded: `d(velocity)/dt = gravity − (drag/mass)·speed·velocity ,  d(position)/dt = velocity`

stepped in 32-bit floats. A CPU copy agrees with the GPU only when it steps in 32 bits too; in 64 bits the strikes drift a sample apart and the chirps decorrelate.

What the GPU buys, measured on an M1 Max:

| | GPU page | one CPU core, law as written | one CPU core, best copy |
|---|---|---|---|
| 1024 grains, no meetings | 0.09 of real time | 3.8 cores | 1.2 cores |
| 1024 grains, meetings on | 0.41 of real time | — | 1.7 cores |
| where it runs out | ≈ 3 000 grains with meetings, ≈ 28 000 without | | ≈ 200 grains in a quarter of a core |

So the GPU's lead is about 40× on the plain law, about 13× against a CPU copy written for the CPU, and about 4× once grains meet. A CPU copy that steps every grain one sample at a time, splits the chirp's envelope into tables, and searches for meetings on a grid, runs the same sound: against the page's exact throws it matches to within float rounding.

## Grains that meet

Collision is the second voice. Two nozzles 3 m apart throw ice grains at each other. Grains closer than their two radii, and closing faster than 0.1 m/s, swap an impulse (restitution 0.70) and each makes a short **clack** that travels through the air, not the ice. Momentum and energy balance to rounding. Whether two throws meet depends on where on the arc they cross more than on how close together they leave: near the top a 20 ms gap still meets, on the way down 10 ms can miss. Aim, how tightly the grains of one throw follow each other, became the knob that turns rain into clacks.

Meetings are chaotic, and that has a cost for checking: no CPU copy matches the GPU past about 0.95 once grains meet, because rounding moves one contact by a sample and the rest follow. The honest test of a copy is whether it scores what the page's own CPU mirror scores.

## Density is about landing, not texture

Past 1024 grains, the question turned out not to be smoother texture. A slot must hold its grain for the whole flight. If grains per second × time to first landing is more than the slot count, the instrument takes grains back in mid-air and heavy rain goes quiet. More slots let more rain land. Whether density past a few thousand still adds anything the ear can hear is not yet heard.

## The game engine, read from what was built

The old page mapped each particle property onto a synth parameter. The builds kept the properties and dropped the mapping:

- **Position** → where the strike lands, so its distance to each pickup, so each chirp's length and colour
- **Velocity** → the landing speed, so the strike's force and its contact time
- **Mass** → force, and a longer, darker contact (a heavier grain is a softer mallet)
- **Drag** → a slightly shorter flight: 1–7 cm short of the no-drag landing at the slow keys, up to 53 cm at the fastest
- **Life** → flight, then bounces, each with 45 % of the last speed, then the settle when the bounce falls under 0.12 m/s, which frees the slot

Mapping position straight to pitch and filter was built too, as the B side of an A/B, loudness-matched against the physics. It is the parameter modulation the page wants to get away from.

## What exists

Each is on the [[Particle Synthesis — scroll|scroll]], newest last:

- a dispersion prism and three dispersion renders, mild to strong (2026-06)
- the fountain on ice: particles fall and skip across a plate, every strike a chirp, at 64 and 1000 particles, with an interactive lesson (2026-09)
- grains that meet, first on the CPU (2026-09), then on the GPU, 1024 grains live, A/B against passing through (2026-10)
- the GPU fountain, A/B of physics against mapped grains, checked against a CPU copy (2026-10)
- **two hands of ice**, the instrument: three keyboard rows and MIDI throw grains from the left nozzle, the right, or both; Aim, Pour, ice stiffness and pickup place are its knobs (2026-11)
- past 1024: where the GPU runs out, and what rain needs to land (2026-11)
- a spec for Live, and a C++ core that replays the page's throws and matches it (2026-11)

## Particle Fountain: first build

The simplest form is a fountain: particles launched upward, slowed and pulled back by gravity, bouncing on ice until they settle. It was built in the browser on the GPU, not in Max.

**The physics-as-DSP insight.** The fountain connects directly to [[Differential Equations]]. The trajectory is the solution of m·ÿ = −m·g − k·|v|·v, solved one audio sample at a time. That is a second-order equation, but not an oscillator: gravity draws a parabola, not a sine. The only repetition comes from the bounce, where each strike hands back 45 % of the speed, so the strikes come closer and closer together, the way a dropped ball's do. What you see moving is what you are hearing. That makes the fountain an object to think with ([[Objects to Think With]]): you watch a differential equation's solution fall and skip, and you hear every place it touches the ice.

---

## Forward vectors

- Be heard: nobody has listened to the A/B or played the instrument yet, and the ear decides what it keeps
- A smaller copy in a plugin, through the [[VST Template]]: about 200 grains on one core, handfuls and showers rather than a downpour
- Other media: the grains are the score and the plate is the colour, so strike something else (a string, a bar, water) and the same throws make a different instrument
- Connect to [[Neural Granular Synthesis]]: can the throws be learned rather than played?
- Gen~ and Max are paused until there are patching standards; the spec for Live is written for when they exist

---

## The frontmatter, as proposed

```yaml
links:
  # unchanged, plus:
  - target: "[[VST Template]]"
    type: connects-to
    label: plugin-path
forward_vector: "I have a thousand grains of ice moving and heard on the GPU, and the physics decides every sound. Now I want to be played and listened to: hands on keys throwing grains, ears deciding whether it sounds like rain on ice or a synth pretending, and a smaller copy of me inside a plugin in Live. Past that, I want to strike other things, because the builds showed the grain is the score and the surface is the colour."
```

The stage stays `growing` until the instrument has been heard.
