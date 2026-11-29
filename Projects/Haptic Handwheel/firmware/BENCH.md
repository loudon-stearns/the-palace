# Haptic Handwheel — bench tests (before anything else is bought)

The feel lab guessed four numbers about the GM5208-12. Every feel's stability
and every feel's sound hangs on them. These tests replace the guesses. They
need the motor, its encoder, a driver board, a 12 V supply, a multimeter, and
one disc whose inertia you have measured (below: two threads and a stopwatch).

**Measure the disc before box day** (2026-11-07). Every number the bench
reports — inertia, torque per amp, drag, friction, the brake — comes out in
proportion to the disc's inertia. The analyzer used to take it as a flat solid
disc, ½·m·r². The drawn light cap carries its mass out in a skirt and is 1.178×
that (the Shopkeeper's CAD probe, 2026-10-20), so on the pretend motor every
number read 15–19 % low (`bench/cap_check.txt`). Friction reading 19 % low would
set the frets' push-off-the-ridge below the real friction, and frets would stick.
So hang the disc from two threads, twist it, and time twenty twists:

    python3 bench/disc_inertia.py --mass 0.0402 --spacing 0.060 --length 0.500 --seconds 29.0

It prints `--disc-J`; hand that to `run_bench.py` and `bench_analyze.py`. Any
disc or cap will do this way, at 100 % infill or not, since nothing rests on its
shape. (A 40 g disc 60 mm between threads 500 mm long twists in about 1.3–1.5 s.)

Nothing here has been run on a motor. The analyzer is checked only against a
pretend motor: `python3 bench/bench_analyze.py --selftest --plot selftest.png`
recovers its weight, strength, drag and brake within 5 %, its bumps and
friction within 1 %, and its winding inductance within 8 % (1 % across a
sweep of other inductances). See `bench/selftest.txt` and `bench/selftest.png`.

**The sketch compiles** (2026-10-13), with no warnings from our files, for the
Arduino Nano ESP32 (an ESP32-S3; the core already on this laptop) against
SimpleFOC **2.3.3**. SimpleFOC 2.3.4 and 2.4.0 refuse to build on that core:
they need arduino-esp32 3.x. So either pin SimpleFOC to 2.3.3, or update the
ESP32 core to 3.x first. Not yet compiled for the classic ESP32-DevKitC, and
never run on a board. On 2026-11-29 I tried to install Espressif's core
(esp32:esp32 2.0.17, which suits SimpleFOC 2.3.3) into a scratch folder, and
it stopped with "no space left on device": the laptop's disk had about 1.4 GB
free, and the core's toolchains want more than that. I deleted what I had
downloaded. So before box day, free a few GB, then in the Arduino IDE add
Espressif's board URL, install "esp32 by Espressif" 2.0.17, and pick "ESP32
Dev Module". The board you use is one of your two ESP32s: read its metal can
(order/PARTS.md § From your shelf) to know which branch of `pins.h` it takes.

**Pins** (2026-10-20) live in `handwheel/pins.h`, one set per board. The first
compile wrote GPIO 25/26/27/14 for every board; on the Nano ESP32, which numbers
pins the Arduino way by default, those numbers don't exist, so it built cleanly
and would have driven nothing. The Nano now uses D2–D5 and D10 (SPI on D11–D13).

**Box day** is [`box-day.html`](box-day.html): the wiring, the steps in order with
a pass and a fail for each, and a console that drives the knob from Chrome over
USB. The whole bench below runs in one command, which asks when to fit the disc
and when to start the mic recording:

    /usr/local/bin/python3 bench/run_bench.py --R <ohms per phase> --disc-J <from disc_inertia.py>

Rehearse it with `--fake`. (That Python is the one on this laptop with numpy and scipy.)

| Test | What you do | What it pins | Why it matters |
|---|---|---|---|
| meter | ohms across each pair of motor leads | R per phase (half the reading) | turns torque into volts |
| `bench coast` | nothing — it spins up and lets go twice | bearing drag, dry friction, **the motor's own brake** | the brake decides how stiff a feel can cross a cable, and how long the struck spring rings |
| `bench accel-bare`, then fit the disc, `bench accel-disc` | fit the disc you hung and timed between runs | rotor inertia, torque per amp | the feel lab's weight and strength |
| `bench cog` | hands off, ~100 s (one turn forward, one back) | cogging and friction around one turn; writes `handwheel/cog_map.h` so the firmware cancels the bumps | whether frets made in software are louder than the motor's own bumps |
| `bench chirp` + a contact mic | disc on, piezo taped to its rim, record it into your interface (start recording first; the analyzer finds the sweep by itself) | how much push survives 10 → 400 Hz, and the winding's inductance | the only real test of "can I feel a G" — the encoder only counts up to about 90 Hz |

Capture the serial lines to a file (the Arduino serial monitor, or `cat
/dev/cu.usbserial-* > capture.csv`), then:

    python3 bench/bench_analyze.py capture.csv --R <ohms per phase> --disc-J <from disc_inertia.py>

For the chirp, add the recording: `--mic chirp_mic.wav --plot bench.png`.

## Two decisions this bench settles, with the rule written down first

**Do software frets beat the motor's own bumps?** This motor has 12 slots and
14 magnets, so it should bump 84 times a turn. Frets at the default 0.03 N·m
should be at least 3× the raw bumps, and cancelling should leave them 20× or
more. If not, raise the fret strength or move to a smoother motor. (The pretend
motor gives 3.6× raw and 45× cancelled.) If the map looks smeared, the hold
spring (40 V/rad in `bench cog`) is too soft for this motor's bumps: double it.

**One motor, or does a small vibration motor join it?** The model says the
GM5208 moves the rim about 10 µm per volt at G3 (196 Hz), 60× what a fingertip
can detect. The rule: if the contact-mic curve shows 10× the threshold at 196 Hz
for **1 V of sine or less**, one motor carries the pitch and no second actuator
is bought. If it takes more than 1 V, the pitch would eat into the push the
other feels need, and a voice-coil or LRA joins the cap. The model can't
include a gripping hand, which loads the cap; the recording is taken hands-off,
so repeat the 196 Hz point with a finger resting on the rim before deciding.

**Do frets land in tune?** (added 2026-10-14, from `proofs/feel-lab/render_feel_map.mjs`)
With friction, a fret's pull is too weak to move the knob off the ridge between
two notes: in the model about one let-go in twenty stays balanced there, up to
50 cents off. The firmware now adds a small push off the ridge (`set kick`,
default 0.006 N·m, a little above the pretend motor's 0.004 N·m friction). The
model then lands every let-go within 2.4 cents. On the bench: run `feel frets`,
let go near the ridge between two notes twenty times, and read the angle from the
`a` lines. If any let-go stays put, raise `kick` to just above the friction that
`bench coast` measured.

**Does the turntable hold 33⅓?** (added 2026-10-14, from `proofs/feel-lab/render_turntable.mjs`)
A speed loop that only pushes in proportion to the error always idles short:
88% of speed with the brake cancelled, 52% with it on. The firmware now pushes
the known cost of spinning up front (`ffB`, `ffC`), and a small slow correction
trims what's left, learning only within 20% of speed so a hand holding the
platter can't teach it to shove. The analyzer prints the two numbers after
`bench coast` (`send to the knob: … set ffB … set ffC …`); send them with the
turntable selected. In the model, numbers 30% off still idle at full speed. On
the bench: `feel turntable`, hands off for five seconds, then read the speed
as angle travelled over time, not from one `a` line (the target is 3.49 rad/s).
The box-day console does this over half a second and shows the wobble beside
it. Before the bumps are cancelled, single readings swing about ±14% at 47 Hz
(84 bumps a turn at 33⅓) while the average holds 33.3 rpm; a pretend run read
28–31 rpm in headless Chrome only because the screen caught the low side of
that wobble (`proofs/feel-lab/render_turntable_bumps.mjs`). After the bumps
are cancelled the wobble should fall to about ±1%. If it doesn't, the bump map
is off, not the speed loop. Then drag it nearly to a stop for
a second and let go: it should be back within 1% in well under a second, with no
surge past about 115%. If it hunts or surges, lower `ki`; if it idles short,
check that `ffB` and `ffC` were sent to the turntable, not another feel (each
feel keeps its own settings now).

**Does the cancelled brake still brake?** (added 2026-11-07, from `proofs/feel-lab/pendulum_check.mjs`)
The struck spring, the pendulum and the turntable cancel the motor's own brake:
the firmware adds kt·ω volts to undo the back-EMF. If the kt it uses reads even
1–2% high, what's left is a push, not a brake. In the model, a struck spring
then swings up until it hits the torque cap, and a pendulum goes over the top
in a fraction of a second. Warm magnets lose about 0.1% of kt per °C, so a kt
measured cold reads high on a warm motor. So the firmware now cancels **none**
of the brake until it is told how much is safe (`set cancelMax`), and the
analyzer prints that number after `bench accel-disc`, beside `set kt`: the most
it can cancel and still be braked if kt is 5% high, (1 + b_bearings/b_backemf)/1.05,
0.98 on the pretend motor. The cost is a shorter ring. In the model, a struck
spring that rang for 1.4 s with an exact cancel rings 0.4–1.4 s under the rule,
depending on how strong the brake turns out to be. On the bench: send `set kt`
and `set cancelMax`, pick `feel struck`, pull it about a third of a turn and let
go, hands off. It should ring down within about three seconds. If it rings
longer, or grows, lower `cancelMax` by 0.02 and try again; if it barely rings,
the brake is stronger than guessed and the rule is doing its job.
