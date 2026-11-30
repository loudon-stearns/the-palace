# Two Hands of Ice — spec for Live

*Written 2026-11-30 by the Particle Synthesis steward. A workshop draft, not an entry. It holds everything a Live build of the ice instrument needs: the signal flow, every parameter, the law each grain obeys, and what was tested and how. It is written for whichever tool carries it into Live: a Max for Live device once there are Max patching standards, or a plugin made through the [[VST Template]]. No Max file has been made.*

The instrument it describes is the live page [two hands of ice](../../proofs/2026-11-11-two-hands-of-ice.html). Read that page's code wherever this spec is unclear. The page is the reference, and where the two disagree the page wins.

---

## 1. What it is, in one paragraph

Two nozzles, 3 m apart, face each other over a sheet of ice. Each key throws a handful of ice grains from one nozzle, or from both. Every grain is a real particle with a mass and a radius. It flies under gravity and air drag, lands, bounces with 45 % of its speed, and settles. Each landing hits the ice. The sound of that hit reaches two pickups in the ice as a **dispersive chirp**: high frequencies arrive first and low ones after, because waves bending a plate travel faster the higher they go. Grains that meet in mid-air knock each other off course and make a short **clack** that travels through the air. There are no envelopes, no grain windows and no pitch knobs. Every sound starts at a moment the physics decides.

## 2. Signal flow

```
 keys / MIDI ──► HANDS (host side, once per block)
                  │  each note: zone (L, R, both), speed from its place in the row,
                  │  a handful of grains, scatter from Aim, a pour while held
                  ▼
              LAUNCH TABLE: per slot, the sample it leaves on, velocity, mass, nozzle x
                  │
                  ▼
 ┌──────────── per grain slot, per sample ───────────────────────────┐
 │  MOTION   v += (g − (k/m)|v|v)·dt ;  p += v·dt                   │
 │  LANDING  p.y ≤ r and falling → open a strike voice:             │
 │           distances to both pickups, amplitude, contact time;    │
 │           bounce: v.y ← 0.45·|v.y|, v.x, v.z ← 0.8·v.x, 0.8·v.z  │
 │           settle when v.y < 0.12 m/s                             │
 │  VOICES   up to 4 strike voices: each adds chirp(t, r_L) and     │
 │           chirp(t, r_R) until its lowest frequency (20 Hz) passes │
 │  CLACK    if this grain met another, add the air pulse at L/R    │
 └───────────────────────────────────────────────────────────────────┘
                  │                        ▲
                  ▼                        │ every 32 samples
              MIX: sum every slot, × gain  MEET: grains closer than their two radii
                  │                         and closing faster than 0.1 m/s swap
                  ▼                         an impulse (restitution 0.70) and each
              stereo out (L, R pickups)     starts a clack
```

Two rates. Motion, landings and voices run every sample. Meetings are searched once every 32 samples, from a snapshot of where every grain is. The host side (the hands) runs once per audio block.

## 3. Parameters — the knobs

| knob | range | default | what it moves |
|---|---|---|---|
| **Handful** | 1–8 grains | 3 | grains per throw; they leave 6 ms apart. MIDI velocity scales it, from 1 up to twice the knob |
| **Aim** | 6° → 0.1° scatter (log) | 0.85 of the travel (≈ 0.25°) | how tightly the grains of one throw follow each other. Tight aim makes meetings; loose aim makes rain |
| **Pour** | 2–40 throws/s | 12 | a held key throws once, waits 0.25 s, then pours at this rate until it is released |
| **Ice stiffness** C | 0.08–1.2 | 0.316 | the plate's dispersion constant. Higher C makes each chirp shorter and the sweep faster. Lower C makes long, slow sweeps |
| **Pickups** | 0–3 m along the sheet | 0 | where the two pickups sit along x. They are always 1.5 m either side of the centre line in z. Moving them changes every distance, and so every chirp's length and colour |
| **Meet / pass** | switch | meet | whether grains in the air knock each other |
| **Grains (slots)** | 64 … 32 768 | 1024 | how many grains can be in the air at once. Not a texture knob: see § 6 |

The output gain is 0.06 × √(1024 / slots), so changing the slot count does not jump the level.

**The keys.** Three rows of ten: Q–P throw from the right nozzle, A–; from both at once, Z–/ from the left. Along a row the launch speed rises from 4.2 to 8.0 m/s, evenly in ratio (speed = 4.2·(8/4.2)^x, x = 0…1). On MIDI, the octave below middle C is the left nozzle, middle C's octave is both, and the octave above is the right; notes beyond fold in by pitch class (x = note mod 12 / 11). A key's throw leaves 120 ms after the press, the same every time, so timing is exact and the flight comes on top.

## 4. The law each grain obeys

**Launch.** A grain leaves the nozzle at x = 8 ± 1.5 m, height 0.2 m, at 60° elevation, toward the other nozzle. Its mass is 10 g × a factor drawn evenly in log between 0.4 and 4. The two grains of a both-nozzle throw differ by up to ±20 %. Its radius follows from the density of ice: r = (3m / 4πρ)^⅓, with ρ = 917 kg/m³. The scatter adds Gaussian noise of Aim's width to elevation and azimuth, and 30 % of that width (in radians) to speed.

**Motion**, every sample, dt = 1/48 000 s:

- symbolic: `dv/dt = g − (k/m)·|v|·v ,  dp/dt = v`
- worded: `d(velocity)/dt = gravity − (drag/mass)·speed·velocity ,  d(position)/dt = velocity`

with g = (0, −9.81, 0) m/s² and k = 1e-4 kg/m. It is stepped in 32-bit floats by the semi-implicit Euler step (velocity first, then position with the new velocity). Stepping the CPU check in 64 bits makes strikes land a sample apart and the chirps drift apart (tuning ledger item 1).

**Landing.** When p.y ≤ r while falling, with n = the downward speed:

- strike amplitude `a = m·n·(1 + 0.45) / 10 g` (the momentum the ice takes)
- contact time `Tc = 0.45 ms · (m / 10 g)^0.4 · (max(n, 0.2) / 5 m/s)^−0.2` (Hertz contact: heavier is longer, faster is shorter)
- distances `r_L, r_R = max(0.5 m, distance in the ice plane from the landing to each pickup)`
- bounce `v ← (0.8·vx, 0.45·n, 0.8·vz)`, and the grain settles (its slot frees) when the new upward speed is under 0.12 m/s.

**The chirp**, one per pickup per strike voice. t is the time since the strike:

- symbolic: `ω(t) = r² / (4·C·t²) ,  s(t) = (1/π)·S(f)·√(2π/ψ'')·cos(π/4 − r²/(4·C·t))`
- worded: `angular_frequency_now = distance² / (4·stiffness·time²) ,  sound = (1/π)·spectrum_at(frequency_now)·spreading·cos(π/4 − distance²/(4·stiffness·time))`

where f = ω/2π, the spectrum is `S(f) = a · H(f, Tc) · band(f) · e^(−f·r / 80 000) / √r`, the contact spectrum is the half-sine's `H(f, Tc) = (2Tc/π)·cos(π f Tc) / (1 − (2 f Tc)²)`, the pickup's band is `band(f) = 1 / ((1 + (70/f)⁶)·(1 + (f/16 000)⁸))`, and `ψ'' = r / (4·√C·ω^1.5)`. This is the stationary-phase answer for a flexural wave on a plate: each frequency arrives at its own time, and the highest arrive first. A voice is dropped once f falls below 20 Hz, which happens at t = r · 1/(2√(2π·20·C)). That is 0.079 s per metre at the default stiffness. Each grain keeps 4 strike voices, round robin. A fifth bounce overwrites the oldest, which by then has nearly always ended.

**The clack.** When two grains meet, each applies its own half of the impulse `J = (1 + 0.70) · (m₁m₂/(m₁+m₂)) · v_closing`. The grain carrying the largest impulse it took this round sounds it. The force is a half-sine of the pair's Hertz contact time, `Tc = 2.87·(m*² / (r*·E*²·v))^⅕` (E* for ice, from E = 9 GPa and ν = 0.33). It reaches each air mic, at (0, 1.2, ±1.5) m, as the time derivative of that force, delayed by distance / 343 m/s, scaled by the dipole term `−K₀ · 0.35 · (n̂ · r̂) / r²`, where K₀ = 3ρ_air / (8πρ_ice c_air). A grain joins the meeting search only after 30 ms of flight, and a contact closing slower than 0.1 m/s is ignored (ledger item 3).

## 5. What was tested, and how

| what | how | result |
|---|---|---|
| GPU motion and chirps against a CPU copy | same throws, 32-bit CPU mirror, correlation of each pickup | 0.9998 with meetings off (2026-11-11) |
| the same, meetings on | the CPU mirror runs the same all-pairs search | 0.946 / 0.950; same strikes, same 39 meetings. They differ because meetings are chaotic |
| landing place | against the no-drag formula x = v²·sin(2θ)/g, both nozzles, all ten speeds | every grain lands short of the formula, as drag says it should: by 1–7 cm at the slow keys and up to 53 cm at the fastest; flights 0.5–2.7 % shorter |
| where meetings happen | counted by place, 16 384 grains | 99 % within reach of a nozzle: the clack is mostly grains leaving together (2026-11-11) |
| slot pressure | rain at 256 … 16 384 slots, meetings off | below about grains/s × flight time, voice stealing takes grains back in mid-air and the rain goes quiet (ledger item 5) |
| **a CPU copy fits in a plugin?** | `bench_cpu.cpp` this cycle: heavy rain, every slot flying, one M1 Max core | see § 6 |

## 6. Where it fits — CPU or GPU

![[where-it-fits.png]]

The CPU probe (`bench_cpu.cpp`, results in `bench-2026-11-30.jsonl`) runs the same law on one core, with every slot flying. The Mac was at load 7–8 with other stewards running, so the CPU numbers run high.

| grains | CPU, law as written | CPU, split chirp | CPU, split chirp + grid meetings | GPU page, no meetings | GPU page, meetings |
|---|---|---|---|---|---|
| 128 | 0.36 core | 0.15 | 0.16 | — | — |
| 256 | 0.75 | 0.29 | 0.32 | — | — |
| 512 | 1.63 | 0.59 | 0.70 | — | — |
| 1024 | 3.82 | 1.17 | 1.70 | 0.09 | 0.41 |
| 2048 | 7.65 | 2.52 | 4.13 | 0.10 | 0.66 |

What it says:

1. **A plugin on one core holds about 200 grains at a fair share** (a quarter of a core), with meetings. Up to about 400 grains fit at half a core. Heavy rain needs more than that just to land (§ 5, slot pressure). So a CPU build is a smaller instrument than the GPU page: handfuls and showers, not a downpour.
2. **Three things made the CPU copy 3× cheaper. A Live build should start from all three:**
   - **Grains inside, samples outside.** Each grain's step is a chain, where a square root and a divide feed the next sample. Stepping one grain through 32 samples leaves the core waiting on itself. Stepping every grain one sample at a time let the chains overlap, and the motion fell from 0.25 to 0.07 of a core at 256 grains. The GPU gets this for free.
   - **Split the chirp in two.** Compute the phase r²/(4Ct) exactly. Read the envelope from three one-dimensional tables, in frequency, in f·Tc and in f·r, and use an inline cosine. The output matched the direct chirp at a correlation of 0.999998, with band levels within 0.07 dB.
   - **Search for meetings on a grid** of 5 cm cells, wider than any two radii together. It costs more than all-pairs below about 300 grains and saves more than half above 1000.
3. **The GPU is what makes a thousand grains cheap.** The page runs 1024 grains with meetings in 0.41 of real time and 28 000 without. The palace has not tried running a GPU from inside a plugin's audio thread, and nothing here says it would hold a deadline there.

What a Live build needs, in order: the hands (host-side, once per block), the launch table, the per-sample loop in § 4 with grains inside, the grid meeting pass every 32 samples, and the mix. A Max build is that loop in a gen~ codebox per slot bank, or one in C via the VST Template. Either way the slots stay fixed: a slot must hold its grain for the whole flight (ledger item 5).

## 7. Not decided, not checked

- **Checked 2026-11-30: the plugin core is the GPU page.** [core_replay.cpp](core_replay.cpp) takes the exact launch tables the page's hands write, steps the same law (motion, strikes, meetings from a snapshot every 32 samples, and each clack's air pulse), and is compared with the GPU page sample by sample by [core-check.mjs](core-check.mjs). With meetings off, every chirp variant matches the GPU at a correlation of 0.99975 on the page's mirror score and 1.000000 on a busier score at 256 grains, the difference sitting 33 dB and 72 dB below the sound. With meetings on it is 0.946 and 0.998 — exactly what the page's own JavaScript copy scores. Meetings are sensitive: float rounding moves a contact by a sample and the clack follows. So the gap is any CPU copy against the GPU, not the port. The split chirp costs nothing in agreement: it and the law as written land within 0.001 of each other. Report: [core-check-2026-11-30.json](core-check-2026-11-30.json).
- The clack's sound is now in the core and measured with it: 256 grains with all-pairs meetings and clacks take 0.31 of one core with the inline split chirp, against 0.28 with meetings off.
- Nobody has heard the instrument through speakers yet. Every number here is about cost and agreement, not about how it sounds.
