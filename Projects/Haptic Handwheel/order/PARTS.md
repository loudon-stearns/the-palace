# Haptic Handwheel — first parts order (a draft, nothing bought)

Everything needed to put the bench tests and the first feels in a hand. It
replaces the starter brief's list where the simulation argued with it. Prices
were read on 2026-10-13; the ones marked *search* came from search summaries,
not the shop page. Nothing here has been ordered, and the order waits on your
yes (you said WAIT on 2026-11-17; it still waits).

**Rebuilt around your shelf** (2026-11-29). You told me on 2026-11-07 that you
have a handful of Arduinos, a BeagleBone, two ESP32s, a bench supply, a wide
range of carpentry and metalworking tools, and no 3D printer, lathe or
Bridgeport. So the controller and the supply come off the order, and every
printed part becomes something cut in your shop: see
[`shop-made.svg`](shop-made.svg) and [`shop_caps.mjs`](shop_caps.mjs).

## What to buy

| # | Part | Pick | Price | Why this one |
|---|---|---|---|---|
| 1 | Motor + encoder | [iFlight GM5208-12 with AS5048A](https://shop.iflight.com/ipower-motor-gm5208-12-brushless-gimbal-motor-with-as5048a-encoder-pro248) | $61.99, in stock (read on page) | Unchanged from the brief. 15.2 Ω across two leads, 456–504 rpm no-load at 20 V, 209 g, Ø63 mm, hollow shaft 15 mm outside / 12 mm inside. |
| 2 | Driver ×2 | [SimpleFOC Mini v1 (DRV8313)](https://www.tindie.com/products/adz1122/simplefocminiv10-bldc-driver-drv8313-module/) | ~$8.80 each, *search* | **Changed from the brief's SimpleFOCShield.** The motor's own brake only exists when the driver sets volts and doesn't measure current. The Mini v1 does exactly that, costs a third as much, and the second one is a spare for the first wiring mistake. 8–35 V, about 2.5 A. |
| 3 | Contact mic | a piezo pickup with a ¼″ jack (skip it if one is already in a drawer) | ~$9–15, *search* | Taped to the cap, into your interface. It is the only real test of whether you can feel a G: at 196 Hz the cap moves about 2 µm, which the encoder can't see. |
| 4 | Capacitor | 470 µF, 35 V electrolytic, across the driver's power input | ~$1 | When your hand spins the motor it becomes a generator and pushes current back. A bench supply can't swallow it; the capacitor can. |
| 5 | Steel dowel pins | eight 3/8″ × 1/2″ | ~$5 for a pack | The weights for the maple cap below: press them in or punch them out, and the same cap plays at three weights. |
| 6 | Wiring | dupont jumpers (the motor uses 2.5 mm dupont); a short encoder lead | ~$5 | Keep the encoder lead short and away from the motor wires; encoder noise is this motor's known weak spot. |

**About $90–100, or about $80 with a piezo you already own.** The October
list was $145–185 with a supply, or $75–95 without one. The controller and
the printed caps have now come off it too, and the dowel pins have gone on.

## From your shelf

| Part | What you have | What it needs |
|---|---|---|
| Controller | one of your two ESP32s | **Read the metal can on the board first.** "ESP32-WROOM-32" or "-WROVER" is a classic ESP32 and takes the DevKitC pins in `firmware/handwheel/pins.h` as written (GPIO 25/26/27/14, chip-select 5). "ESP32-S3" means the pins move, as they did for the Nano ESP32. Either way, this laptop has to install Espressif's ESP32 core before it can compile for the board, and that needs a few GB of free disk (see the note in [BENCH.md](../firmware/BENCH.md)). |
| Bench supply | yours | start every new firmware at 12 V with the current knob at 0.5 A; see the volts section below for when to go up. |
| Multimeter | yours | For the first bench test: ohms across each pair of motor leads. |
| The Arduinos and the BeagleBone | yours | Not needed for the first build. A BeagleBone's two PRUs could run a feel loop of their own one day; that is a later question, not this order's. |

## Made in your shop (no printer, no lathe)

Drawn in [`shop-made.svg`](shop-made.svg). Each part is a hole-saw cut, a drill
press, a file and a clamp.

- **The light cap: a 3 mm aluminium plug, or a 1/2″ walnut one, 80 mm.**
  A 3-1/4″ hole saw leaves a plug of about 80 mm. Bolt it to the motor's top,
  spin the motor slowly under power and hold a file to the rim, and the motor
  turns the cap true: the motor is the lathe. From `shop_caps.mjs`, either
  plug weighs 41 g and carries the same inertia as the 40 g printed cap the
  feel lab was tuned on, within 1 %. **So every feel tuned in simulation
  carries to it unchanged.** Maple of the same size is 45 g and 6 % heavier.
- **The weighted cap: the 1/2″ maple plug with eight 3/8″ through-holes at
  32 mm from the centre**, holding 0, 4 or 8 steel dowel pins. Four pins make
  it 71 g and half again as heavy as the lab's cap; eight make it 97 g and
  nearly twice as heavy. The brief's 150 g cap, as a plain 80 mm disc, would
  be 2.4 times the lab's, so even eight pins stop short of it; 1/4″ brass
  plugs in the same holes would reach it, if the steel ones leave you wanting
  more. One cap, three weights: the first real test of the
  page's open question, whether a light cap with weight modelled by the motor
  feels like a cap that is really heavy.
  **But play it bare against all eight pins first** (2026-11-29,
  [`cap_sweep.mjs`](cap_sweep.mjs), [`cap-sweep.png`](cap-sweep.png)). The
  numbers above use the lab's light rotor. If the motor's bell is as heavy as
  its parts add up to (about 89 g, 6.9×10⁻⁵ kg·m²), its own flywheel shrinks
  every cap's share of the moving part: bare to four pins is then only 25 %
  heavier and four to eight 20 %, both under the roughly 28 % touch needs
  (a figure from search summaries, unchecked). Bare to eight in one jump is
  50 %, and still 41 % at the heaviest rotor the shape allows. A bigger
  98 mm plug (a 4″ saw) barely helps the middle step, so it isn't worth the
  saw. The middle weight is worth trying only once box day has measured the
  rotor and found it light.
  **Softened on 2026-11-29, by reading the paper itself**
  ([`cap_jnd.mjs`](cap_jnd.mjs), [`cap-jnd.png`](cap-jnd.png)). The 28 % was
  cautious. Debats and colleagues (2012, PLoS ONE 7(9): e42941) find a twisted
  inertia told apart at 22 % with a light push and 13 % with a firm one, beside
  Knowles and Sheridan's 15 %. Against that band, the heavy-bell steps of 25 %
  and 20 % sit right at the edge, not under it: twist firmly and all three
  weights should part; twist lightly and the four-to-eight step may blur. So
  still play bare against eight first, then try the middle, **and twist hard
  when you compare** — a firm push is what sharpens the hand. Their hand swung
  a rod about a fixed axis; fingers on a knob are near kin, not the same test.
- **The inertia disc for the bench is the light cap itself.** Since 2026-11-07
  the bench measures a disc by hanging it from two threads and timing its
  twists (`firmware/bench/disc_inertia.py`), so the cut plug serves; nothing
  rests on its shape.
- **The mount: a hardwood block, about 150 × 100 × 45 mm, clamped to the bench
  with two C-clamps.** A Ø50 forstner pocket 15 mm deep takes the encoder board
  under the motor, and a Ø16 hole down takes its lead. The base must not move
  when the knob pushes back.
- **Measure the motor's two bolt patterns when it arrives**, top and bottom;
  the shop page doesn't give them. Drill the cap and the block from the motor,
  not from a drawing. The cap needs a Ø12 relief over the hollow shaft and
  nothing more.

What the cap does to the feels (`shop_caps.json`; the rotor's own inertia is
still the lab's guess of 3×10⁻⁵ kg·m², so these numbers will move on box day):

| cap | grams | weight against the lab's | struck spring rings at | a stiff feel survives a cable this much slower |
|---|---|---|---|---|
| the feel lab's (printed) | 40 | ×1.00 | 5.9 Hz | ×1.00 |
| 3 mm aluminium, 80 mm | 41 | ×1.01 | 5.9 Hz | ×1.00 |
| 1/2″ walnut, 80 mm | 41 | ×1.01 | 5.9 Hz | ×1.01 |
| 1/2″ maple, 80 mm | 45 | ×1.06 | 5.7 Hz | ×1.03 |
| 1/4″ aluminium, 80 mm | 86 | ×1.60 | 4.7 Hz | ×1.26 |
| maple + 4 pins | 71 | ×1.49 | 4.8 Hz | ×1.22 |
| maple + 8 pins | 97 | ×1.92 | 4.3 Hz | ×1.39 |

A heavier cap rings lower and survives a slower cable, and it takes a harder
hand to flick. Steel pins sit above the motor, away from the encoder's magnet
underneath; aluminium, wood and brass don't disturb it at all.

## Why 24 volts, not 12

The firmware asks the driver for volts. Part of that pushes on your hand; the
rest cancels the motor's own brake, and that part grows with speed. The
driver can put about the supply ÷ √3 on the motor. So the supply sets two
things at once: how hard the knob can push, and how fast it can spin before
a cancelled brake runs out of volts and the struck spring, the pendulum and
the turntable start to feel braked again. From
[`fit_check.mjs`](fit_check.mjs), with the datasheet's brackets:

| supply | hardest push, worst motor … middle | brake stays cancelled up to | …while also pushing 0.08 N·m | most current |
|---|---|---|---|---|
| 12 V | 0.082 … 0.18 N·m | 158 … 241 rpm | 132 rpm | 0.9 A |
| 16 V | 0.11 … 0.24 N·m | 210 … 321 rpm | 212 rpm | 1.2 A |
| 24 V | 0.16 … 0.35 N·m | 315 … 481 rpm | 373 rpm | 1.8 A |

What the feels ask for: a turntable at 33⅓ is 33 rpm, so any supply will do.
A struck spring flicked half a radian at 5.9 Hz peaks at 177 rpm, which is
past what 12 V can give while it is also pushing. On the worst motor, 12 V
gives exactly the brief's 0.08 N·m target and nothing to spare. So: do the
bench tests at 12 V, then move to 24 V with the firmware's `voltage_limit`
held down until the heat is known. 24 V is above the motor's 3–5S rating
(9–15 V nominal, though the shop page also quotes its speed at 20 V). The
firmware caps the volts it actually puts on the motor, so the supply's
number is headroom, not what the winding sees — but that is my reading, not
something checked against the maker. The 1.8 A worst case is a full push
held still, under the Mini's 2.5 A but over the 2 A it likes long term.

## What I left out, and why

- **The load cell and touch sensing** the brief's test order mentions. Nothing in
  the first feels needs them; the hand's grip shows up in the motor's own numbers.
- **A second, small vibration actuator** for feeling a pitch. Wait for the
  contact-mic test: if this motor can carry 196 Hz, it isn't needed.
- **The lever or bar.** It trades force for travel and asks for a stronger motor;
  that is a second build.

## In what order, once it arrives

1. Meter the leads. 2. Flash the firmware at 12 V, current knob at 0.5 A.
3. `bench coast`, then the two `accel` runs, `cog`, and `chirp` with the contact
mic (see [BENCH.md](../firmware/BENCH.md)). 4. Run `bench_analyze.py` and send
me the numbers; the feel lab gets re-tuned to the real motor. 5. Play the
feels from the console in [`box-day.html`](../firmware/box-day.html), which talks
to the knob from Chrome; the Max host patch waits for the Max standards.
The whole day, step by step, is that page; `bench/run_bench.py` runs step 3 in
one command.
