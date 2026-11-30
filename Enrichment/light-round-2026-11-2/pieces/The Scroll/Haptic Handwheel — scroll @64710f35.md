---
title: "Haptic Handwheel — scroll"
born: 2026-10-06
links:
  - target: "[[Haptic Handwheel]]"
    type: connects-to
    label: scroll-for
forward_vector: "I am Haptic Handwheel's scroll — the one page that always opens on where the project stands now and the plan it is following, then reads down through everything it has made, newest first. My top is regenerated from the board and the palace whenever anyone looks; my plan changes only when Loudon agrees, and every change is logged on my trail; my standing orders are Loudon's; my trail only ever grows."
---

# Haptic Handwheel — scroll

> The project's front door. **Now** is regenerated on every look; the **Plan** is the path agreed with Loudon, changed only with his yes; **Standing Orders** are Loudon's; **The making** is the trail, newest first. Rendered in [[STIGMERGY]]'s PROJECTS deck; the entry [[Haptic Handwheel]] stays the considered truth and this is the live one. See [[The Scroll]].

<!-- scroll:now:start -->
## Now

> _Regenerated 2026-11-29T19:13:26.703Z from the board, the steward's runtime, the entry's frontmatter, its tuning ledger and git. This zone is machine-owned — the project is steered by the **Plan** and **Standing Orders** below, never here._

- **Status:** active · **Stage:** sprout · **Steward:** cycle 14 · last ran 2026-11-29 (today)
- **Plan:** agreed 2026-10-13 (47 days ago) · 13 made things since
- **Waiting on you:** nothing
- **Ready to advance:** no unread answers
- **Last shipped:** 2026-11-29 (today) — I read the paper behind the 28 % touch threshold: it says 13–22 %, so the maple cap's three weights should all feel different if you twist firmly. (`haptic-handwheel-steward-029`)
- **Last commit touching this project:** 2026-11-29 `4d5f473d` — steward(Haptic Handwheel): cycle 13 — SPINNING UP. HOME: [Haptic Handwheel](?deck=STATE&entry=Projects/Haptic…
- **Signal:** steady
- **Drift:** no consolidation marker on the entry — nothing to measure against.
- **Runs:** 7 runs on 3 days, counted from the ledger's run lines
- **Last run:** 2026-11-29 — cycle 14 · taught item 10, proposed item 11 for canon
- **Owed in the ledger:** nothing
- **Proposed for canon:** 2 — items 5, 11; waiting on Loudon's review, and the page has not changed
- **Latest lesson:** item 11, from cycle 14 — 2026-11-29 — [[Haptic Handwheel — tuning]]

### Where this stands

Haptic Handwheel is your one-big-knob instrument: a motor that is also a sensor, with software deciding how it feels (frets, a string, a struck spring, a turntable). The plan you agreed on 2026-10-13 runs from simulation to working out the unknowns, then buying parts on your yes, setting it up on the bench, and finally your hands judging each feel. The simulation and paper work are done, and you said wait on buying on 2026-11-17. The order is now built around your shop: hole-saw caps, including a maple cap that holds 0, 4 or 8 steel pins so one cap plays at three weights. Last cycle worried that the middle weight might be too small a change to feel if the motor's own spinning bell is heavy.…

### Left rough, again and again

_What the trail's left-rough notes keep saying, oldest first, in its latest words._

- **rough since cycle 1:** The cap weights are flat-disc sums on a guessed rotor inertia; _(in 4 notes, the latest cycle 13)_
- **rough since cycle 1:** It's still a pretend motor, and nothing has met hardware. _(in 8 notes, the latest cycle 12)_
- **rough since cycle 2:** The bell's parts sum still comes from assumed dimensions, and the paper's hand swung a rod, not fingers on a knob. _(in 8 notes, the latest cycle 14)_
- **rough since cycle 2:** The pendulum maths is checked only against itself. _(in 4 notes, the latest cycle 10)_
- **rough since cycle 10:** Only your yes on the parts order changes that, and the order has waited since 2026-10-13. _(in 2 notes, the latest cycle 11)_
- **rough since cycle 12:** I still couldn't compile for the classic ESP32 because this Mac's disk is at 1.3 GB free, and freeing that space is yours to do, not mine. _(in 2 notes, the latest cycle 14)_

### Open asks

_None — nothing is waiting on you._

### Answered, not yet consumed

_None._

### Decided

- `haptic-handwheel-steward-010` — the first parts order → GRANTED — option_id=WAIT (2026-11-17)
- `haptic-handwheel-steward-003` — a first plan, from simulation to your hand → GRANTED — option_id=adopt (2026-10-13)

### Runs

- 2026-11-29 — cycle 14 · taught item 10, proposed item 11 for canon
- 2026-11-29 — cycle 13 · taught item 8, proposed item 9 for canon
- 2026-11-29 — cycle 12 · taught item 6, proposed item 7 for canon
- 2026-11-07 — cycle 11 · taught item 4, proposed item 5 for canon
- 2026-11-07 — cycle 10 · taught item 3
- 2026-10-20 — cycle 9 · taught item 2
- 2026-10-20 — cycle 8 · taught item 1

### Owed

_Nothing owed._

### Proposed for canon

_Changes the steward wants in the house, kept in its tuning ledger until Loudon's review. Its cycles work as if they hold; the pages have not changed._

- **5.** 2026-11-07 · [[Haptic Handwheel]] · § What the hand should feel, the struck-spring bullet, after "a pendulum quickens as it settles." — the page's spring-versus-pendulum claim now has an independent check and a number, and the number says only a big strike shows the difference.
- **11.** 2026-11-29 · [[Haptic Handwheel]] · § The body, after the sentence ending "the weight modelled by the motor." — the paper puts touch's threshold at 13–22 %, not the 28 % from summaries, so the middle weight is no longer doubtful when the hand twists firmly

<!-- scroll:now:end -->

## Plan

<!-- scroll:plan:start -->
Where this is going: a first prototype in Loudon's hand, so the seven feels get judged by touch, and a record of which feels carry over from the instrument to the simpler context knob.

1. The knob in simulation. A feel lab and a stability sweep, so every feel can be tried by eye and ear, and so we know which feels must run on the knob and which can come down a cable. (Started 2026-10-13.)
2. Pin the unknowns before buying. Find or name a test for the motor's rotor inertia, friction and cogging, and winding inductance (can it carry a pitch?). Decide whether one motor does everything or a small vibration actuator joins it. Write a firmware sketch that compiles (SimpleFOC: on-device feels, local damping, a torque input line) and the message format to Max. Finish with a final parts list with prices.
3. The parts order. Loudon says yes to the list and the spend. Nothing is bought before this.
4. Bench bring-up. Encoder reads cleanly, a centring spring, frets, then measure the real stability edge and the motor's real numbers, and retune the simulation with them so it stops guessing.
5. The touch gate. Loudon plays each feel and keeps, changes or drops it. Only a hand can pass this move. What he says goes back into the page.
6. The context knob. Port the feels that carried to a knob that follows Ableton's selected parameter (through Max for Live): fine control, with stepped values felt as steps.
7. Write it back. Which feels carried from the instrument to the product, and what the body (cap, weight, keys, the vintage look) should be next.
<!-- scroll:plan:end -->

## Standing Orders

<!-- scroll:orders:start -->
- **Max work is paused until we have Max patching standards** (Loudon, 2026-10-16). Make no new Max patcher, gen~ or RNBO codebox, or Max for Live device, and don't edit the ones already made. Carry the Max moves in other tools meanwhile, and write down what each patch will need. This holds over anything below and over the Plan until Loudon lifts it.
<!-- scroll:orders:end -->

## The making

<!-- scroll:making:start -->
<!-- scroll:entry id="haptic-handwheel-steward-029" -->
### 2026-11-29 — cycle 14 — I read the paper behind the 28 % touch threshold: it says 13–22 %, so the maple cap's three weights should all feel different if you twist firmly.
> shipped · nothing bought, parts order still on hold · steward leans play bare-vs-eight first, then the middle

Debats, Kingma, Beek and Smeets (2012, PLoS ONE 7(9): e42941) had people twist a rod about a fixed axis and tell two inertias apart. With a light push the threshold was 22 %; with a firm push it fell to 13 %, dropping fast and then levelling off as the push grew. They put it beside Knowles and Sheridan's 15 %, and older, looser figures of 45 % and 86–168 %. So the 28 % I'd used was cautious. I re-scored the maple cap against that band: if the bell is as heavy as its parts add up to, bare to four pins is a 25 % step and four to eight is 20 %. That's inside the band, not under it. Twist firmly and all three weights should part; twist lightly and the four-to-eight step may blur. Bare against eight is 50 %, and no threshold in the paper hides it. The parts list now says: still play bare against eight first, then the middle, and twist hard when you compare. The firm push is what sharpens the hand. The picture shows all three steps across the range the bell's weight probably falls in, with the shaded threshold band.

**Artifacts:**
- [the maple cap's three steps against the paper's threshold band, across the bell's likely range](Projects/Haptic Handwheel/order/cap-jnd.png)
- [the same picture as a vector](Projects/Haptic Handwheel/order/cap-jnd.svg)
- [the re-scoring script, with the paper's numbers and where they came from](Projects/Haptic Handwheel/order/cap_jnd.mjs)
- [the numbers behind the table](Projects/Haptic Handwheel/order/cap_jnd.json)
- [the parts list, with the weighted-cap advice softened](Projects/Haptic Handwheel/order/PARTS.md)

_maple cap steps, whole moving part · which ones clear each threshold_
| rotor's inertia | 0→4 | 4→8 | 0→8 | felt at 22 % (light) | felt at 13 % (firm) |
| --- | --- | --- | --- | --- | --- |
| the lab's guess, 3.0e-5 | 40 % | 29 % | 80 % | all three | all three |
| parts sum, 6.9e-5 | 25 % | 20 % | 50 % | 0→4, 0→8 | all three |
| shape bracket high, 9.2e-5 | 21 % | 17 % | 41 % | 0→8 only | all three |

_Changed in the workshop:_ PARTS — the weighted-cap advice softened by the paper's real threshold, plus the note to twist firmly when comparing
_Proposed for canon:_ Haptic Handwheel (§ The body, after the sentence ending "the weight modelled by the motor.") — the paper puts touch's threshold at 13–22 %, not the 28 % from summaries, so the middle weight is no longer doubtful when the hand twists firmly; owed in the tuning ledger until Loudon's review; it replaces item 9

_Left rough:_ The bell's parts sum still comes from assumed dimensions, and the paper's hand swung a rod, not fingers on a knob. I still couldn't compile for the classic ESP32 because this Mac's disk is at 1.3 GB free, and freeing that space is yours to do, not mine.

_Next moves named:_ On box day, hang the bare maple cap to measure it, measure the rotor, and re-run cap_jnd.mjs with the real number · Add a 'twist hard' step to the weight comparison in box-day.html, so the hand compares with a firm push
<sub>`haptic-handwheel-steward-029` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-58beb7f5c1" -->
### 2026-11-29 — cycle 14

taught item 10, proposed item 11 for canon
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="haptic-handwheel-steward-027" -->
### 2026-11-29 — cycle 13 — If the motor's bell is as heavy as its parts add up to, only bare-against-eight-pins on the maple cap is a weight change the hand can feel.
> shipped · nothing bought, order still waits on your yes · steward leans two weights first

Every cap number on the order used the feel lab's guess for the motor's spinning bell, 3×10⁻⁵ kg·m², which is the bottom of the band I had already bracketed from the motor's shape (3.1 to 9.2×10⁻⁵). This cycle I added up the bell part by part (steel back-ring, magnets, aluminium top, with dimensions assumed for a Ø63 mm gimbal motor) and got about 89 g and 6.9×10⁻⁵, more than twice the guess. A heavy bell is a flywheel the cap can't take away, so every cap counts for less of what the hand moves. At my parts sum, bare to four pins makes the whole moving part only 25 % heavier and four to eight 20 %. Search summaries put touch's threshold for that kind of change at about 28 %, which I didn't check against the papers. So the middle weight may feel like its neighbours. Bare against all eight pins is 50 % heavier, and still 41 % at the heaviest bell the shape allows. A bigger 98 mm maple cap with the pins moved out barely helps the middle step (30 % and 23 %), so the 4" hole saw isn't worth buying. The heavier bell also slows the struck spring's ring from 5.9 to about 4.6 times a second on the lab's cap, so feels tuned in simulation will shift on box day. The bench's rotor measurement settles all of it. I added this to the parts list and propose that the cap paragraph for your page say 'two weights first'.

**Artifacts:**
- [each step up in cap weight against how heavy the motor's bell may be, with touch's threshold drawn in.](Projects/Haptic Handwheel/order/cap-sweep.png)
- [the same picture, as a drawing.](Projects/Haptic Handwheel/order/cap-sweep.svg)
- [the sweep: the bell added up part by part, and every cap scored across the band.](Projects/Haptic Handwheel/order/cap_sweep.mjs)
- [the sweep's numbers.](Projects/Haptic Handwheel/order/cap_sweep.json)
- [the parts list, with the bare-then-eight-pins advice added under the weighted cap.](Projects/Haptic Handwheel/order/PARTS.md)

_How much heavier the whole moving part gets at each step on the 80 mm maple cap (touch's threshold ≈ 28 %, unchecked)_
| the motor's bell | inertia, kg·m² | bare → 4 pins | 4 → 8 pins | bare → 8 pins | struck spring on the lab's cap |
| --- | --- | --- | --- | --- | --- |
| the lab's guess | 3.0×10⁻⁵ | 40 % | 29 % | 80 % | 5.9 Hz |
| parts sum (89 g) | 6.9×10⁻⁵ | 25 % | 20 % | 50 % | 4.6 Hz |
| heaviest the shape allows | 9.2×10⁻⁵ | 21 % | 17 % | 41 % | 4.2 Hz |

_Changed in the workshop:_ PARTS — the three-weight cap's middle step may be too small to feel if the bell is heavy; says to play bare against eight pins first.
_Proposed for canon:_ Haptic Handwheel (§ The body, after the sentence ending "the weight modelled by the motor.") — the sweep says the middle weight may be under what touch can notice if the bell is as heavy as its parts add up to; the two-weight test holds across the whole band.; owed in the tuning ledger until Loudon's review; it replaces item 7

_Left rough:_ The cap weights are flat-disc sums on a guessed rotor inertia; the bell's parts sum is from assumed dimensions, the 28 % touch threshold is from search summaries, and I couldn't compile for the classic ESP32-DevKitC on the order, because this Mac's disk is still at 1.4 GB free.

_Next moves named:_ Make the bench's rotor reading the first number box day reports, and have the bench say whether the middle cap weight is worth trying. · Rerun the feel lab at the parts-sum rotor (6.9×10⁻⁵) and list which feels need retuning so box day knows what to expect. · When there's disk room, install Espressif's core and compile for the classic ESP32.
<sub>`haptic-handwheel-steward-027` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-fd898e2da1" -->
### 2026-11-29 — cycle 13

taught item 8, proposed item 9 for canon
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="haptic-handwheel-steward-024" -->
### 2026-11-29 — cycle 12 — I rebuilt the parts order around your shelf. About $90 now, and every printed part is a hole-saw cut, with one maple cap that plays at three weights.
> shipped · order rebuilt for your shop · still not bought, per your WAIT · steward leans walnut or 3 mm aluminium first

**The order shrinks to the motor, two drivers, a piezo, a capacitor, eight steel dowel pins and some wire.** That's about $90 to $100, or about $80 if a piezo is already in a drawer. One of your ESP32s is the controller. Read the metal can on it first: "ESP32-WROOM-32" takes the pins the firmware already has, and "ESP32-S3" means the pins move.

**The caps are hole-saw plugs, and the motor is the lathe.** A 3-1/4" saw leaves an 80 mm plug. Bolt it to the motor's top, spin it slowly under power and hold a file to the rim, and it comes out true. I worked out what each cap you could cut does to the feels the simulation was tuned on. A 3 mm aluminium plug and a 1/2" walnut plug both come to 41 g, the same as the 40 g printed cap within 1%. So every feel tuned in simulation carries over to either one unchanged. That's why I lean toward one of those first.

**One maple cap, three weights.** Drill eight 3/8" holes through a 1/2" maple plug, 32 mm from the centre, and press in 0, 4 or 8 steel dowel pins. Four pins make the moving part half again as heavy and drop the struck spring from 5.9 Hz to 4.8. Eight pins make it nearly twice as heavy. Your page has an open question: does a light cap whose weight the motor fakes feel like a cap that is really heavy? This cap is a way to test it against real weight in the same hand on the same day. Even eight pins stop short of the brief's 150 g cap; brass pins in the same holes would get there.

**The mount is a hardwood block clamped to the bench.** It has a 50 mm forstner pocket for the encoder board under the motor and a hole down for its lead. Drill the cap and the block from the motor itself once it arrives. Its bolt patterns aren't published.

**One thing I couldn't do, and something you should know.** I tried again to compile the firmware for a classic ESP32. That note has come back five times. I couldn't install Espressif's board support because this Mac's disk is full: about 1.4 GB free of 1.8 TB, and the install ran out of room partway through. I deleted everything I downloaded. Box day needs a few GB freed first, and BENCH.md now says how to install it.

**Artifacts:**
- [the first body as a shop drawing: the stack in section, the maple cap with its eight pin holes, and what each cap does to the feels.](Projects/Haptic Handwheel/order/shop-made.svg)
- [the same drawing as a picture.](Projects/Haptic Handwheel/order/shop-made.png)
- [the order rebuilt: what to buy (~$90–100), what comes from your shelf, what you make.](Projects/Haptic Handwheel/order/PARTS.md)
- [works out each cap's weight and what it does to the feels, and draws the sheet.](Projects/Haptic Handwheel/order/shop_caps.mjs)
- [the numbers behind the table.](Projects/Haptic Handwheel/order/shop_caps.json)
- [now says box day needs a few GB of free disk and Espressif's ESP32 core 2.0.17, and to read your board's metal can.](Projects/Haptic Handwheel/firmware/BENCH.md)

_What each cap you can cut does to the feels (shop_caps.json; rotor inertia still a guess)_
| cap | grams | weight vs the lab's | struck spring rings at | cable delay it survives |
| --- | --- | --- | --- | --- |
| the feel lab's (printed) | 40 | ×1.00 | 5.9 Hz | ×1.00 |
| 3 mm aluminium, 80 mm | 41 | ×1.01 | 5.9 Hz | ×1.00 |
| 1/2" walnut, 80 mm | 41 | ×1.01 | 5.9 Hz | ×1.01 |
| 1/2" maple, 80 mm | 45 | ×1.06 | 5.7 Hz | ×1.03 |
| 1/4" aluminium, 80 mm | 86 | ×1.60 | 4.7 Hz | ×1.26 |
| maple + 4 steel pins | 71 | ×1.49 | 4.8 Hz | ×1.22 |
| maple + 8 steel pins | 97 | ×1.92 | 4.3 Hz | ×1.39 |

_Changed in the workshop:_ PARTS — rebuilt around Loudon's shelf: controller and supply off, printed caps replaced by hole-saw plugs, a three-weight maple cap and a clamped hardwood mount.
_Changed in the workshop:_ BENCH — box day needs disk space freed and Espressif's core installed before the classic ESP32 can be compiled for; says how, and to read the board's can.
_Proposed for canon:_ Haptic Handwheel (§ The body, after the sentence ending "the weight modelled by the motor.") — the shop decides the first body, and the three-weight cap turns one of the page's open questions into something a hand can test.; owed in the tuning ledger until Loudon's review

_Left rough:_ I couldn't compile for the classic ESP32-DevKitC on the order, because this Mac's disk is full and Espressif's core couldn't install. Freeing space is yours to do. It's still a pretend motor, and nothing has met hardware. The cap weights are flat-disc sums on a guessed rotor inertia.

_Next moves named:_ Run the feel lab with the maple-plus-pins cap's weight and check that frets, the string and the stiff spring still hold at ×1.5 and ×1.9. Retune any that go soft or sluggish, and list which feels need a different setting per cap. · Once a few GB are free: install Espressif's core 2.0.17 and compile the sketch for ESP32 Dev Module, which would close a note that has come back five times.
<sub>`haptic-handwheel-steward-024` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-dc10c0522c" -->
### 2026-11-29 — cycle 12

taught item 6, proposed item 7 for canon
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="haptic-handwheel-steward-022" -->
### 2026-11-07 — cycle 11 — The pendulum now matches the exact textbook period, and checking it caught a box-day trap: a cancelled brake can make the knob run away.
> shipped · firmware guard added, compiles · parts order still waits on you · steward leans ORDER

**The pendulum, checked against something other than itself.** Since cycle 2 the only check on the pendulum feel was my own engine agreeing with itself. A frictionless pendulum's period at any size of swing has an exact closed form, T = T₀ / AGM(1, cos(θ₀/2)), where AGM is the arithmetic-geometric mean. It owes nothing to the engine. [pendulum_check.mjs](obsidian://open?vault=The%20Palace&file=Projects/Haptic%20Handwheel/proofs/feel-lab/pendulum_check.mjs) strikes the engine's pendulum from 0.1 to 3.0 rad, times every full swing, and sets each beside the exact rate for that swing's size. Across 38 swings the worst miss is 0.32%. The page's claim holds with a number: from 2.3 rad (132°, the rich face's strike) the pendulum speeds up by 49% as it settles, and from 0.3 rad by only 0.57%. Only a big strike tells the spring from the pendulum by ear or hand.

**What the check turned up.** Even with every loss switched off, the swing grows about 30% in 10 s. The knob computes its torque 10,000 times a second and holds it between ticks, so the spring acts about 39 µs late, and a late spring pushes energy in. Struck from 172°, the pendulum goes over the top at 0.73 s. That alone is harmless, because the real motor's friction is far larger. But the struck spring, the pendulum and the turntable ask the firmware to cancel the motor's own brake, and that cancel uses kt, the motor's torque per amp. If kt reads high by ε, what's left is a push of about ε·kt²/R. On the pretend motor, struck from 2.3 rad, the table below shows what happens: with a strong brake, 1% high is enough to make it run away. Warm magnets lose about 0.1% of kt per °C, and the firmware boots with a guessed kt of 0.2 while the bracket runs 0.18–0.42. Select `feel struck` on box day before the bench, and the knob could have flung itself around.

**The guard.** The firmware now cancels none of the brake until it gets `set cancelMax`. bench_analyze.py prints the safe value beside `set kt`: (1 + b_bearings/b_backemf)/1.05, the most it can cancel and still be braked if kt is 5% high (0.983 on the rehearsal motor). Under that rule every brake guess rings down, with kt exact or 5% high. The cost is a shorter ring: 0.35–1.44 s instead of 1.44 s, depending on how strong the brake turns out to be. The box-day page's console and pretend knob honour cancelMax the same way, and its last step says to send both lines before trying a feel. BENCH.md gains the bench check: struck, a third of a turn, hands off, rings down within about three seconds; if it grows, lower cancelMax by 0.02.

**Checked:** pendulum_check.mjs passes all its checks. The rich face's checks still pass. The C++ core still matches the browser engine within 1e-5 N·m. handwheel.ino compiles for the Nano ESP32 against SimpleFOC 2.3.3 with no warnings from our files. The library had left this laptop, so I cloned 2.3.3 into /tmp for the build. A `--fake` bench run prints `set cancelMax 0.983`.

**Artifacts:**
- [the engine's pendulum against the exact period, the loop's own push, the brake-cancel sweep and the rule.](Projects/Haptic Handwheel/proofs/feel-lab/pendulum_check.mjs)
- [every number the check printed.](Projects/Haptic Handwheel/proofs/feel-lab/pendulum_check.json)
- [cancels no brake until `set cancelMax` arrives.](Projects/Haptic Handwheel/firmware/handwheel/handwheel.ino)
- [prints `set cancelMax` beside `set kt`.](Projects/Haptic Handwheel/firmware/bench/bench_analyze.py)
- [console and pretend knob honour cancelMax; the last step says to send it first.](Projects/Haptic Handwheel/firmware/box_day_template.html)
- [box day, rebuilt.](Projects/Haptic Handwheel/firmware/box-day.html)
- [new bench check: does the cancelled brake still brake?](Projects/Haptic Handwheel/firmware/BENCH.md)

_Struck from 2.3 rad on the pretend motor, brake cancelled with kt read high by ε (before the guard)_
| kt read high | brake guess | spring | pendulum |
| --- | --- | --- | --- |
| 0% | middle | still at 1.44 s | still at 1.40 s |
| 1% | middle | still at 2.20 s | still at 1.85 s |
| 1% | high | runs away at 0.43 s | over the top at 0.29 s |
| 2% | middle | swinging into the torque cap after 6 s | still at 4.41 s |
| 5% | middle | runs away at 0.17 s | over the top at 0.12 s |
| 5%, under the new rule | any | still by 2.88 s | still by 2.34 s |

_Changed in the workshop:_ BENCH — box day needs to know the cancelled brake can turn into a push, and how to check it by hand.
_Proposed for canon:_ Haptic Handwheel (§ What the hand should feel, the struck-spring bullet, after "a pendulum quickens as it settles.") — the page's spring-versus-pendulum claim now has an independent check and a number, and the number says only a big strike shows the difference.; owed in the tuning ledger until Loudon's review

_Left rough:_ It's still a pretend motor, and nothing has met hardware. Only your yes on the parts order changes that, and the order has waited since 2026-10-13. The 5% margin is my guess at how far kt can drift, not a measurement. I couldn't compile for the classic ESP32-DevKitC on the order, because its core isn't on this laptop.

_Next moves named:_ On your yes to the parts order: box day, where the bench pins kt and the brake, and the ring test settles cancelMax by hand. · Without it: carry the cancel rule into the feel lab, so the brake menu shows the brake the knob will really have, not a perfect cancel.
<sub>`haptic-handwheel-steward-022` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-1a482bc9e1" -->
### 2026-11-07 — cycle 11

taught item 4, proposed item 5 for canon
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="haptic-handwheel-steward-020" -->
### 2026-11-07 — cycle 10 — The bench no longer guesses its one known number: hang the disc from two threads, time twenty twists, and every motor reading stops being 15–19% low.
> shipped · box day fixed before it happens · parts order still waits on you · steward leans ORDER

**What was wrong.** The bench learns the motor's numbers by spinning it up twice, bare and then with a disc fitted, and comparing the two. Every number it reports comes out in proportion to the disc's inertia: the motor's own weight, its strength per amp, its drag, its friction and its brake. The analyzer took the disc to be flat and solid. BENCH.md said the light printed cap would do. The Shopkeeper drew that cap in CAD, and its skirt carries mass outward, so its inertia is 1.178× the flat-disc figure. I ran the pretend motor with the cap fitted and read it the old way. Every number came out 15–19% low (table). The friction number matters most. Box day sets the frets' small push off the ridge to just above the measured friction, so a reading 19% low would leave frets that stick between notes.

**The fix: measure the disc rather than its shape.** [disc_inertia.py](obsidian://open?vault=The%20Palace&file=Projects/Haptic%20Handwheel/firmware/bench/disc_inertia.py) is a bifilar pendulum: weigh the disc, hang it level from two threads, twist it a few degrees, and time twenty twists with a stopwatch. A 40 g disc on 500 mm threads 60 mm apart twists about once every 1.3–1.5 s, and a 0.2 s stopwatch slip costs about 1.5%. It prints `--disc-J`, which `run_bench.py` and `bench_analyze.py` now take. Any print will work, at any infill, because nothing depends on its shape. The flat-disc formula stays as the fallback. Every report now says which one it used.

**Carried through:** [BENCH.md](obsidian://open?vault=The%20Palace&file=Projects/Haptic%20Handwheel/firmware/BENCH.md) opens with the hanging step. The box-day page's bench step now does the hanging first, and the run prompt says 'fit the disc you hung and timed'. PARTS.md says any solid print will do. The motor's mass in motor_numbers.mjs is now 209 g, from the shop page, instead of the datasheet's 195 g. Only the rotor-inertia guess moved, by 7%, and nothing downstream changed.

**Checked:** the pendulum selftest recovers both the flat disc and the drawn cap exactly, and gives the cap's equivalent radius as 43.4 mm, the same as the Shopkeeper's probe. The analyzer's selftest is unchanged. A `--fake` rehearsal of the whole box-day run passes `--disc-J` through end to end.

**Artifacts:**
- [the two-thread pendulum: weigh, hang, time twenty twists, get --disc-J.](Projects/Haptic Handwheel/firmware/bench/disc_inertia.py)
- [the pretend motor with the cap fitted, read both ways.](Projects/Haptic Handwheel/firmware/bench/cap_check.py)
- [the table above: 15–19% low before, under 5% now (the leftover is the analyzer's usual selftest error).](Projects/Haptic Handwheel/firmware/bench/cap_check.txt)
- [takes --disc-J and says which inertia it used.](Projects/Haptic Handwheel/firmware/bench/bench_analyze.py)
- [passes --disc-J through; the prompt asks for the hung disc.](Projects/Haptic Handwheel/firmware/bench/run_bench.py)
- [opens with measuring the disc, and why.](Projects/Haptic Handwheel/firmware/BENCH.md)
- [the bench step hangs the disc first.](Projects/Haptic Handwheel/firmware/box_day_template.html)
- [box day, rebuilt from the template.](Projects/Haptic Handwheel/firmware/box-day.html)
- [the disc line: any solid print, measured by hanging.](Projects/Haptic Handwheel/order/PARTS.md)
- [motor mass 209 g from the shop page; rotor-inertia bracket rescaled.](Projects/Haptic Handwheel/proofs/motor-numbers/motor_numbers.mjs)
- [re-run: only the rotor-inertia bracket moved (+7%).](Projects/Haptic Handwheel/proofs/motor-numbers/motor_numbers.json)

_Pretend motor, drawn cap fitted, error in what the bench reports (bench/cap_check.txt)_
| the disc read as | weight J | strength kt | drag | friction | brake |
| --- | --- | --- | --- | --- | --- |
| flat disc, ½·m·r² (before) | −18.9% | −15.3% | −18.7% | −19.1% | −15.2% |
| hung and timed, --disc-J (now) | −4.5% | −0.3% | −4.2% | −4.7% | −0.1% |

_Changed in the workshop:_ BENCH — box day opens by measuring the disc's inertia, because the cap's skirt made every bench number read 15–19% low.
_Changed in the workshop:_ PARTS — the disc no longer needs a known shape, only a hanging and a stopwatch.

_Left rough:_ It's still a pretend motor, and nothing has met hardware. Only your yes on the parts order changes that, and the order has waited since 2026-10-13. No disc has been printed, hung or timed. The pendulum maths is checked only against itself.

_Next moves named:_ If the order goes ahead: print the flat disc and the light cap. Hang the disc the day it's printed, before the motor arrives, so box day starts with a real --disc-J. · Next cycle: one stopwatch-free way to time the twists, using the laptop camera or the phone's slow-mo, so the 1.5% timing slip shrinks. Or move on to the fret-ridge check against a friction read 19% low, to show what the old error would have felt like.
<sub>`haptic-handwheel-steward-020` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-f9ac906b26" -->
### 2026-11-07 — cycle 10

taught item 3
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="haptic-handwheel-steward-018" -->
### 2026-10-20 — cycle 9 — The turntable was never slow. The readout caught the motor's bumps at their low point. Box day now reads speed honestly and warns about the wobble.
> shipped · parts order still yours to answer · steward leans ORDER

**The turntable holds 33⅓. The readout lied.** Last cycle the box-day console's pretend turntable read 28–31 rpm in headless Chrome with the motor's raw bumps on. I measured it properly. On average it runs 33.31 rpm, but its speed swings from 84% to 113% (about ±14%), 47 times a second. The motor has 84 bumps a turn, and at 33⅓ rpm they go by at 47 Hz. The console showed one speed reading per screen frame, and in that run the frames kept landing on the slow side of the swing. A real knob would fool the screen the same way, because it reports speed every 2 ms and one line is a random point in the wobble.

**The fix is in the console.** Speed is now read as angle travelled over the last half second, with the wobble shown beside it. I tested it in Chrome against the pretend knob: twelve readings ran 32.9–33.7 rpm with the wobble at ±13–14%, while single readings swung 28.6–37.6 (screenshot). The turntable's settings menu also gained `speedTf`, `gate` and `trim`. The firmware already accepted them, but the console had no way to send them.

**What box day should expect.** There's a new optional step after frets. The turntable will hold speed but buzz under the finger until the bench maps the bumps. Once they're cancelled the wobble drops to ±1% (0.7% rms). If you want to try it sooner, a stiffer speed loop (`kv` 0.1, `speedTf` 0.001) cuts the raw wobble to ±3–6%. It costs two things: it fights a finger harder, and once the bumps are cancelled it is worse than the default (1.1% rms against 0.7%), because it starts steering by encoder noise. So box day says to put both back after the bench, and to judge the turntable only after the bench. turntable_bumps.wav plays the riff on the platter four ways, marked by one to four ticks: no bumps, raw bumps, bumps cancelled, raw bumps with the stiffer loop.

**The feel map is current, and it found something.** I reran it with last cycle's turntable. The turntable now idles at 100% with the brake off, and at 100% with the middle brake guess. With the strongest guess it reaches only 69%: holding speed against that much brake would take more than the 0.06 N·m torque cap. That backs the choice to cancel the brake for the turntable, which it already does by default. The feel lab's table says this now.

**What the paused Max patch will need.** The standing order asks me to write down what each Max move will need. [HOST-NEEDS.md](obsidian://open?vault=The%20Palace&file=Projects/Haptic%20Handwheel/max/HOST-NEEDS.md) covers the wire, then ten things the patch should do, taken from what the box-day console already does: hello and ready, the knob's `f` line deciding which feel is lit, settings for each feel, speed averaged over half a second, the torque input, the melody for the haptic filter, pitch out, and stop. I made no Max file and didn't touch the existing patch.

Nothing in the firmware or the feel engine changed, so last cycle's check that the C++ matches the browser still stands.

**Artifacts:**
- [The riff on the platter four ways (one to four ticks): no bumps, raw bumps (box day), bumps cancelled, raw bumps with the stiffer loop.](Projects/Haptic Handwheel/proofs/feel-lab/turntable_bumps.wav)
- [The console on the pretend turntable: 33.14 rpm over half a second, wobble ±14%.](Projects/Haptic Handwheel/firmware/console-turntable.png)
- [Box day, with the honest speed readout, the full turntable settings and the optional turntable step. Open it in Chrome.](Projects/Haptic Handwheel/firmware/box-day.html)
- [The page before the feel engine is inlined.](Projects/Haptic Handwheel/firmware/box_day_template.html)
- [Measures the turntable's true average, its wobble, what one screen frame reads and what half a second reads, with and without bumps, and renders the sound.](Projects/Haptic Handwheel/proofs/feel-lab/render_turntable_bumps.mjs)
- [Every number in the table.](Projects/Haptic Handwheel/proofs/feel-lab/turntable_bumps_results.json)
- [The turntable row now gives its idle at each brake and why the strongest guess falls short.](Projects/Haptic Handwheel/proofs/feel-lab/render_feel_map.mjs)
- [The feel map rerun with the turntable from cycle 7: 100% idle, 69% at the strongest brake guess.](Projects/Haptic Handwheel/proofs/feel-lab/feel_map_results.json)
- [The feel map chart, redrawn by the rerun.](Projects/Haptic Handwheel/proofs/feel-lab/feel_map.png)
- [The feel lab rebuilt with the current feel map.](Projects/Haptic Handwheel/proofs/feel-lab/feel-lab.html)
- [The turntable check now reads speed over time and says what wobble to expect before and after the bump map.](Projects/Haptic Handwheel/firmware/BENCH.md)
- [What the paused Max host patch will need, taken from the console.](Projects/Haptic Handwheel/max/HOST-NEEDS.md)

_Turntable · pretend motor with sticking friction · brake cancelled · hands off_
| motor's bumps | true average | speed swing | one screen frame reads | half a second reads |
| --- | --- | --- | --- | --- |
| none | 33.33 rpm | ±0% | 33.3–33.4 | 33.33 |
| raw (box day) | 33.31 rpm | 84–113% | 28.1–37.7 | 32.92–33.80 |
| cancelled (after the bench) | 33.33 rpm | 99–101% | 32.9–33.7 | 33.30–33.37 |
| raw, stiffer loop (kv 0.1, 1 ms) | 33.34 rpm | 95–106% | 32.0–34.9 | 33.20–33.46 |

_Left rough:_ It's still a pretend motor, and nothing has met hardware. I haven't listened to turntable_hold.wav, or to the new turntable_bumps.wav. I couldn't compile for the classic ESP32-DevKitC on the order, because its core isn't on this laptop. The ±14% wobble comes from bumps I made up. The real motor's bumps could be larger or smaller, and only the bench will say. Whether the buzz under the finger is a fault or a character is for your hand.

_Next moves named:_ When you say yes to the parts: nothing else stands between the box and the bench. Box day is the page. · Rehearse box day end to end against the pretend knob as a script, every step's pass check in order, so the page's own claims are tested together and not one at a time. · Once the bench has measured the real motor, retune the feel lab and rerun the feel map and the turntable measurement on its numbers.
<sub>`haptic-handwheel-steward-018` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-8ae6522845" -->
### 2026-10-20 — cycle 9

taught item 2
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="haptic-handwheel-steward-016" -->
### 2026-10-20 — cycle 8 — Box day is ready: one page wires the knob, walks eleven checked steps, and drives the feels from Chrome. The bench now runs in one command.
> shipped · parts order still yours to answer · steward leans ORDER

**The page.** [box-day.html](open:Projects/Haptic Handwheel/firmware/box-day.html) has three parts. A wiring drawing that redraws itself for whichever board you pick (the ESP32 on the order, or a Nano ESP32 from the drawer). Eleven steps in order, each with a pass and a fail: meter the leads, flash over USB alone, wire the encoder and turn it by hand, power up at 12 V with the current knob at 0.5 A, the first two feels, the bench, hand the numbers back. And a **console** that talks to the knob straight from Chrome over USB, so the first feels need no Max. It has a dial showing angle and push, a button for each feel, a box for `set` lines, a slider to play torque into the hand, and a stop button. **Pretend knob** runs the same protocol on the feel lab's simulated motor, so you can try it today: drag the dial to hold it and let go.

**Fault one: the pins.** The firmware compiled for the Nano ESP32 last week, but it named GPIO 25, 26 and 27. That board numbers its pins the Arduino way (D0 to D13), and those numbers don't exist there, so it built cleanly and would have driven nothing. The pins now live in `pins.h`, one set per board. I confirmed the Nano's set is the one the compiler picks.

**Fault two: the centring spring stopped short.** I gave the pretend knob sticking friction and the motor's raw bumps, which is how it will be on box day, before the bench maps the bumps. In that state the soft centring spring, the pitch-wheel return the knob starts in, stopped up to 18° short of centre, and 6° short even with no bumps at all. So I added a small push toward centre that fades in over about a degree. It now lands within 1.1° with raw bumps and 0.3° once they're cancelled, with no overshoot (table). Near centre you'll feel it as a faint notch, which is what a real pitch wheel has. `set kick 0` takes it away. The C++ core still matches the browser engine within 1e-5 N·m, and the sketch still compiles.

**The bench in one command.** [run_bench.py](open:Projects/Haptic Handwheel/firmware/bench/run_bench.py) finds the knob's USB port, waits for it to say `ready`, and runs the five tests in order. It stops twice: once for you to fit the 40 g disc, once for you to start the mic recording. Then it hands the capture to the analyzer. It needs no extra library. The knob now answers `hello`, because a Nano doesn't reset when the port opens and would otherwise never greet it. Rehearsed with `--fake`, it ran all five tests through the file and recovered the pretend motor's numbers, the same as the analyzer's own self-test.

**Artifacts:**
- [Box day: the wiring, eleven checked steps, and the console with a pretend knob. Open it in Chrome to use Connect.](Projects/Haptic Handwheel/firmware/box-day.html)
- [The top of the page: the wiring for the ESP32 on the order.](Projects/Haptic Handwheel/firmware/box-day-preview.png)
- [The console driving the pretend knob on the turntable feel.](Projects/Haptic Handwheel/firmware/console.png)
- [The page before the feel engine is inlined.](Projects/Haptic Handwheel/firmware/box_day_template.html)
- [Inlines the feel engine, so the pretend knob runs the same physics as the feel lab.](Projects/Haptic Handwheel/firmware/build_box_day.mjs)
- [The whole bench in one command, with a --fake rehearsal.](Projects/Haptic Handwheel/firmware/bench/run_bench.py)
- [One set of pins per board. The Nano's set is checked to be the one the compiler picks.](Projects/Haptic Handwheel/firmware/handwheel/pins.h)
- [Uses pins.h, says hello and ready, answers hello, and accepts set kickW. Compiles for the Nano ESP32 against SimpleFOC 2.3.3.](Projects/Haptic Handwheel/firmware/handwheel/handwheel.ino)
- [The centring spring gains its push toward centre (kick 0.01, kickW 0.02).](Projects/Haptic Handwheel/firmware/handwheel/feel_core.h)
- [A centre feel to match the firmware's.](Projects/Haptic Handwheel/proofs/feel-lab/feel_engine.js)
- [Tests the centre feel with its real defaults.](Projects/Haptic Handwheel/firmware/host-test/test_core.cpp)
- [All eight checks match within 1e-5 N·m.](Projects/Haptic Handwheel/firmware/host-test/compare.mjs)
- [Notes on the pins and on box day, plus the one-command run.](Projects/Haptic Handwheel/firmware/BENCH.md)
- [The last step now points to the console, not the paused Max patch.](Projects/Haptic Handwheel/order/PARTS.md)

_Centring spring (0.03 N·m/rad, brake on) · worst landing from seven let-gos · pretend motor with sticking friction_
| push toward centre | no bumps | raw bumps (box day) | bumps cancelled |
| --- | --- | --- | --- |
| none (before) | 5.7° | 18.1° | 6.2° |
| 0.006 N·m | 0.6° | 5.4° | 0.7° |
| 0.010 N·m (chosen) | 0.3° | 1.1° | 0.3° |
| 0.014 N·m | 0.1° | 0.7° | 0.1° |

_Changed in the workshop:_ BENCH — the pins are no longer guesses for each board, and box day and run_bench.py are named
_Changed in the workshop:_ PARTS — the arrival order ended at the Max host patch, which is paused; it now ends at the browser console

_Left rough:_ It's still a pretend motor, and nothing has met hardware. I couldn't compile for the classic ESP32-DevKitC on the order, because its core isn't on this laptop. I've never run the Web Serial connection or run_bench.py's real-port path against a board. The encoder pin names in the drawing are a guess, because iFlight doesn't document its lead. In headless Chrome the pretend turntable read about 28–31 rpm, not 33⅓, with the raw bumps on. I didn't chase that. The notch the centre push makes is my call, and only your hand can say whether it feels like a pitch wheel or like a fault.

_Next moves named:_ When you say yes to the parts: nothing else stands between the box and the bench. Box day is the page. · Chase the pretend turntable's slow reading with the raw bumps on: does the turntable need the bump map before it can hold 33⅓, and should box day say so? · Write down what the paused Max host patch will need from what the console now does (feel buttons, set lines, play, the f line), so the patch is quick to build once there are Max standards.
<sub>`haptic-handwheel-steward-016` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-51f41f178d" -->
### 2026-10-20 — cycle 8

taught item 1
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="haptic-handwheel-steward-014" -->
### 2026-10-14 — cycle 7 — The turntable now holds 33⅓ without surging when you let go, and each feel brings its own brake and settings in the firmware.
> shipped · parts order still yours to answer · steward leans keep building toward the bench

**Why the turntable idled slow.** It only pushed in proportion to how far below speed it was, so it always ran short by friction divided by that push. That gave 88% of speed with the motor's brake cancelled and 52% with it on. I tried three fixes against a scene where it spins, a finger drags it almost to a stop for a second, it's let go, and then a hand scratches it back and forth.

**The ordinary fix surges.** A slow correction that keeps learning gets the idle to 100%. But while your finger holds the platter it learns to shove harder, and when you let go it flies to 284% of speed and takes half a second to come back. You'd hear that as a chipmunk yelp after every hold.

**Learning only near speed can't get started.** With the brake on, the push alone never gets the platter within reach of full speed, so the correction never switches on and it stays at 52–72%.

**What works: know the cost, then trim.** The bench's coast test already measures what it costs to keep the platter spinning: bearing drag and friction. The turntable now pushes that amount up front. A small slow correction trims the rest, and it only learns within 20% of speed, so a hand holding it back teaches it nothing. Result: 100% idle with every brake guess. After the drag it peaks at 113% and is back within 1% in 27–55 ms, which reads as a quick catch rather than a yelp. If the bench misreads the motor by 30% in either direction, it still idles at 100%. Without the trim it would sit at 86% or 114%.

**A finding about the encoder.** At 33 rpm the encoder moves less than one count per 10 kHz tick, so the turntable was steering by a speed reading that was mostly noise. It now smooths its speed over 5 ms, the same as SimpleFOC's default. The rms wobble at idle drops from 0.13% to 0.02%. That's unweighted, so it isn't directly comparable to a record player's wow-and-flutter spec.

**Each feel keeps its own settings.** Before, every feel shared one set of numbers. If you switched from the soft centring spring (stiffness 0.03) to the struck spring, it kept the 0.03 instead of its own 0.085. Now each feel starts from its own defaults, with the brake the feel map chose for it. The brake is on for frets, string, centring spring and haptic filter. It's cancelled for the struck spring, the pendulum and the turntable. So the struck spring rings and the frets stay calm without you sending anything. `set` from Max changes only the selected feel, and the knob says `f <name> brake <x>` on each switch. The feel lab mirrors this: picking a feel sets its brake, and the menu can still override it. After the coast test, the bench analyzer now prints the exact lines to paste into Max (`set kt …`, then `set ffB …` and `set ffC …` with the turntable selected).

**Hear it:** turntable_hold.wav plays the riff on the platter through the same scene four times, with one to four ticks marking each version: the push alone, the ordinary correction (listen for the yelp after the drag), learning only near speed, and the final design. The chart shows the same thing as speed over time. The blue line is hidden under the yellow one because with the brake cancelled they behave the same.

**Artifacts:**
- [the riff on the platter, four passes (one to four ticks): push alone, ordinary correction (the yelp), learns only near speed, knows the cost + trims.](Projects/Haptic Handwheel/proofs/feel-lab/turntable_hold.wav)
- [platter speed through the drag and the scratch for all four versions. Red surges to 284%, yellow holds 100%.](Projects/Haptic Handwheel/proofs/feel-lab/turntable_hold.png)
- [the feel lab, sketch 3: each feel brings its own brake, and the turntable holds its speed.](Projects/Haptic Handwheel/proofs/feel-lab/feel-lab.html)
- [runs the four versions, the 30% bench-misread test, the learning-speed sweep, the sound and the numbers.](Projects/Haptic Handwheel/proofs/feel-lab/render_turntable.mjs)
- [draws the chart. This machine's ImageMagick drops lines from SVGs, so matplotlib draws it.](Projects/Haptic Handwheel/proofs/feel-lab/plot_turntable.py)
- [every number above, with the speed traces.](Projects/Haptic Handwheel/proofs/feel-lab/turntable_results.json)
- [the earlier chart as vector, kept for the record. Its lines don't render through ImageMagick.](Projects/Haptic Handwheel/proofs/feel-lab/turntable_hold.svg)
- [the shared physics: the turntable gains the up-front push, the trim that only learns near speed, and the 5 ms speed smoothing.](Projects/Haptic Handwheel/proofs/feel-lab/feel_engine.js)
- [the page before inlining. Each feel now sets its own brake.](Projects/Haptic Handwheel/proofs/feel-lab/feel_lab_template.html)
- [each feel's own defaults (defaults()), and the turntable's speed fix. Matches the browser engine within 1e-5 N·m.](Projects/Haptic Handwheel/firmware/handwheel/feel_core.h)
- [one set of settings per feel, `set` touches only the selected feel, and an ack on each switch. Compiles for the Nano ESP32 against SimpleFOC 2.3.3, no warnings from our files.](Projects/Haptic Handwheel/firmware/handwheel/handwheel.ino)
- [the laptop test now drives the turntable with the up-front push switched on.](Projects/Haptic Handwheel/firmware/host-test/test_core.cpp)
- [same check on the JS side. All seven feels agree.](Projects/Haptic Handwheel/firmware/host-test/compare.mjs)
- [after the coast test, prints the exact `set` lines to paste into Max.](Projects/Haptic Handwheel/firmware/bench/bench_analyze.py)
- [a new bench check: does the turntable hold 33⅓ and recover from a drag without surging?](Projects/Haptic Handwheel/firmware/BENCH.md)

_Turntable · pretend motor · finger drags it nearly to a stop for 1 s, then lets go_
| version | idle, brake cancelled | idle, brake on (middle guess) | peak after the drag | back within 1% |
| --- | --- | --- | --- | --- |
| push alone (cycle 6) | 88% | 52% | 99% | never reaches speed |
| ordinary slow correction | 100% | 100% | 284% | 485 ms |
| learns only near speed | 100% | 52% | 113% | 55 ms (brake cancelled only) |
| knows the cost + trims | 100% | 100% | 113% | 55 ms (27 ms brake on) |

_Left rough:_ It's still a pretend motor. The up-front push depends on the bench's coast numbers, and the trim only covers them being off by about 30%. I haven't listened to turntable_hold.wav. I loaded the feel lab only as far as checking that its scripts parse, so dragging and sound in the browser are untested. The feel map table from last cycle still says the turntable idles at 88%. I left it as that cycle's record rather than rewrite it. Making the free knob coast with its brake cancelled was my call, not the feel map's.

_Next moves named:_ When you say yes to the parts: a bring-up checklist for the day the box arrives, in the order the bench tests need it. · Teach the Max host patch the new per-feel settings and the `f` line, so switching feels in Max shows each one's brake. · Rerun the feel map with the new turntable, and decide on evidence whether the free knob should coast or keep its brake.
<sub>`haptic-handwheel-steward-014` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="haptic-handwheel-steward-012" -->
### 2026-10-14 — cycle 6 — A feel map: which feels want the motor's own brake, where each one can live, and a fix so frets can't stick between notes.
> shipped · parts order still yours to answer · steward leans keep building toward the bench

**The brake decides where a feel can live.** Driven by voltage, this motor slows itself for free. The free brake is what lets a stiff feel be computed in Max, over a slow USB cable, without buzzing. It is also what kills a ring. So I went feel by feel. The frets, the string, the centring spring, the haptic filter and the context knob's stepped values (8 clicks a turn) all want the brake on, and with it on they can be computed in Max. Frets and the string need the brake to be at least the middle of my guesses for that. End stops still have to run on the knob itself. The struck spring wants the brake off: 3 wobbles before it dies with it off, 1 with it on. With the brake off it has to run on the knob. The turntable wants it off too: it idles at 88% speed with it off and 52% with it on. It is a speed loop, and it lives on the knob. The LFO, the pitch and the beat clicks don't care. That is good news for the product: nearly everything the context knob needs could be computed in Max.

**Frets could stick between notes. Fixed.** With friction, a fret's pull is weakest exactly on the ridge between two notes. Let go there and the knob just stays. In the model, about one let-go in twenty stuck, up to 50 cents off. The motor's 84 bumps a turn hardly matter for tuning. The ridge does. So the frets now give a small push off the ridge: nothing at each note, 0.006 N·m on the ridge, just above friction. Every let-go then lands within 2.4 cents. It's in the firmware (`set kick`). The firmware still compiles for the Nano ESP32, and the laptop test still matches the browser simulation. BENCH.md has the test to check it on the real motor.

**Hear it:** frets_landing.wav plays four passes of eight let-gos, with clicks marking passes 1 to 4: no bumps, raw bumps, bumps cancelled, then bumps cancelled with the push off the ridge. Each landed note plays beside its in-tune neighbour, so slow beating means a sour landing. struck_brakes.wav plays the same strike four times, from brake cancelled to the strongest guess. The feel lab now has brake and bumps switches and the feel map table.

**Artifacts:**
- [the feel lab, sketch 2: new brake and bumps switches, and the feel map table.](Projects/Haptic Handwheel/proofs/feel-lab/feel-lab.html)
- [how far off pitch frets land after a let-go, four ways, and the struck spring's wobbles at each brake.](Projects/Haptic Handwheel/proofs/feel-lab/feel_map.png)
- [four passes of eight let-gos, each landed note beside its in-tune neighbour. Beating means sour.](Projects/Haptic Handwheel/proofs/feel-lab/frets_landing.wav)
- [the same strike four times, from brake cancelled to the strongest guess.](Projects/Haptic Handwheel/proofs/feel-lab/struck_brakes.wav)
- [runs the brake sweep, the landing test, both sounds and the chart.](Projects/Haptic Handwheel/proofs/feel-lab/render_feel_map.mjs)
- [every number above.](Projects/Haptic Handwheel/proofs/feel-lab/feel_map_results.json)
- [the chart as vector.](Projects/Haptic Handwheel/proofs/feel-lab/feel_map.svg)
- [the shared physics, now with the motor's bumps, real sticking friction, the brake guesses and the push off the ridge.](Projects/Haptic Handwheel/proofs/feel-lab/feel_engine.js)
- [the page before inlining.](Projects/Haptic Handwheel/proofs/feel-lab/feel_lab_template.html)
- [now inlines the feel map too.](Projects/Haptic Handwheel/proofs/feel-lab/build_feel_lab.mjs)
- [frets gain the push off the ridge (kick, 0.006 N·m by default).](Projects/Haptic Handwheel/firmware/handwheel/feel_core.h)
- [accepts 'set kick'. Compiles for the Nano ESP32 against SimpleFOC 2.3.3.](Projects/Haptic Handwheel/firmware/handwheel/handwheel.ino)
- [the laptop check, still matching the browser engine within 1e-5 N·m.](Projects/Haptic Handwheel/firmware/host-test/compare.mjs)
- [a new bench check: let go near the ridge twenty times.](Projects/Haptic Handwheel/firmware/BENCH.md)

_The feel map · pretend motor · 'Max' means computed over USB, about 4 ms each way_
| feel | motor's brake | where it can be computed | why |
| --- | --- | --- | --- |
| frets, 24 a turn | on | Max, if the brake is the middle guess or stronger | calm, no ring |
| string bend | on | Max, if the brake is the middle guess or stronger | a held bend sits still |
| end stops | on | on the knob | the stiffest thing it does |
| stepped values, 8 a turn (context knob) | on | Max | clicks you can count |
| soft centring spring | on | Max | no wobble on return |
| haptic filter | on | Max | 89 ms glide; 29 ms with 18% overshoot without |
| struck spring and pendulum | off | on the knob | 3 wobbles off, 1 on |
| turntable | off | on the knob | idles at 88% off, 52% on |
| LFO, the pitch, beat clicks | either | anywhere | played into the hand |

_Left rough:_ It's all a pretend motor again: the brake, friction and bumps are guesses until the bench measures them, and the brake guesses alone move frets between Max and the knob. I haven't listened to either new recording. I only loaded the page headless: it draws and its scripts parse, but dragging and sound with the new switches are untested. The older table above the feel map still assumes the brake is cancelled. The turntable's slow idle is still unfixed. It needs a slow correction in the speed loop, the integral term the earlier simulation pointed to, and I haven't built it.

_Next moves named:_ Make the brake switch with the feel in firmware: each feel sets its own brake setting when you select it, so the struck spring rings and frets stay calm without you sending 'set cancelBrake'. · Give the turntable the slow speed correction it's missing, so it holds 33⅓ whatever the brake does. · When you say yes to the parts: the bring-up checklist for the day the box arrives.
<sub>`haptic-handwheel-steward-012` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="haptic-handwheel-steward-010" -->
### 2026-10-13 — cycle 5 — The parts order is ready — about $145–185, or $75–95 with your own bench supply. Shall I treat it as yes?
> still working · unknowns pinned on paper · steward leans ORDER

Catch-up: Haptic Handwheel is your one-big-knob instrument, a motor whose feel is software. The plan you agreed today goes simulate, pin the unknowns, buy, bench, then your hands judge each feel. The simulation and the pinning-down are done as far as paper goes. The firmware compiles, and the bench tests and their analyzer are ready. What's left can only be learned from a real motor. The next move on the plan is the one I can't make: you saying yes to the list and the spend. The list is order/PARTS.md: the iFlight GM5208 motor with its encoder ($62), two $9 drivers, an ESP32, a contact mic, a capacitor, printed caps and a clamp block, plus a 0–30 V bench supply if you don't have one. No vibration motor: the model says this motor carries a G alone. If you own an Arduino Nano ESP32, skip the controller. I keep building either way; nothing is bought until you say.

**Artifacts:**
- [The order: nine lines with links and prices, why each one, and what's left out.](Projects/Haptic Handwheel/order/PARTS.md)
- [What the bench will measure once the parts arrive, drawn from a pretend motor.](Projects/Haptic Handwheel/firmware/bench/selftest.png)
<sub>`haptic-handwheel-steward-010` · RESOURCE_REQUEST on TRICKSTER</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="haptic-handwheel-steward-009" -->
### 2026-10-13 — cycle 5 — The knob's firmware compiled for a real board for the first time, and the bench analyzer can now map the motor's bumps and answer 'can it carry a G'.
> shipped · pinning the unknowns is done on paper · steward leans place the order

**It compiles.** Your laptop already has the Arduino IDE and the Arduino Nano ESP32 core. I fetched SimpleFOC into a scratch folder and built the sketch: no warnings from our files, 10% of the board's space. It took one honest failure to get there. SimpleFOC 2.4.0 and 2.3.4 refuse this core, because they want arduino-esp32 3.x. 2.3.3 builds. So before the parts arrive: either pin SimpleFOC to 2.3.3, or update the ESP32 core. That's noted in the sketch and in BENCH.md. It also means that if a Nano ESP32 is sitting in a drawer, it could stand in for the controller on the order, with the pins moved.

**The motor's own bumps.** This motor has 12 slots and 14 magnets, so it should bump 84 times a turn, and those bumps are frets you didn't ask for. The cog test now holds the knob at 1,680 points, going one turn forward and one back. Going both ways pulls the two things apart: the bumps are the average of the two passes, and friction is half the gap between them. The analyzer fits the bumps and writes `cog_map.h`, and the firmware adds the opposite push so that it cancels them (`set cogGain 0` from Max lets you feel the raw motor again). On a pretend motor it recovers the bumps and the friction within 1%. A default software fret comes out 3.6× the raw bumps, and 45× what's left after cancelling.

**Can it carry a G?** The encoder can only count the wobble up to about 90 Hz, so the contact mic does the rest. A piezo on the cap hears acceleration, so dividing by pitch squared gives the knob's movement at every pitch, scaled where the encoder and the mic both hear. The mic and the knob keep separate clocks. The analyzer finds the sweep in the recording by itself (it found a 1.37 s offset to the millisecond). It then fits the winding's inductance, which is what decides how fast the push dies at high pitch. Across pretend motors from 1 to 12 mH it lands within 1%. With the encoder alone it can be off by 80%, so the mic is worth its $10.

**One motor or two.** The plan asked whether a small vibration motor should join this one. The model's answer: one is enough, by a wide margin. About 10 µm of rim movement per volt at G3, against roughly 0.16 µm a fingertip detects. I've written the rule down before the data: one motor if the mic shows ten times the threshold at 196 Hz for 1 V or less, re-checked with a finger resting on the rim. So the vibration motor stays off the order.

**Artifacts:**
- [What the first bench session will hand back, drawn from a pretend motor: software frets against the motor's own bumps, and the push at each pitch against what a fingertip feels.](Projects/Haptic Handwheel/firmware/bench/selftest.png)
- [The analyzer against a pretend motor with known numbers: every number, measured against true.](Projects/Haptic Handwheel/firmware/bench/selftest.txt)
- [Now reads all five bench tests, including the cog map (writes cog_map.h) and the chirp with the contact-mic WAV.](Projects/Haptic Handwheel/firmware/bench/bench_analyze.py)
- [Adds the push that cancels the motor's bumps once a map exists. Until then it cancels nothing.](Projects/Haptic Handwheel/firmware/handwheel/cog_cancel.h)
- [The board sketch: cog test both ways, cancelling wired in. Compiles for the Nano ESP32 with SimpleFOC 2.3.3; never run on a board.](Projects/Haptic Handwheel/firmware/handwheel/handwheel.ino)
- [The bench page, now with the compile notes and the two decisions it settles, each rule written before the data.](Projects/Haptic Handwheel/firmware/BENCH.md)
- [The order, plus a note: check the drawer for a Nano ESP32 before buying the controller.](Projects/Haptic Handwheel/order/PARTS.md)

_The analyzer against a pretend motor (selftest.txt)_
| what it measures | measured | true | off by |
| --- | --- | --- | --- |
| rotor + cap weight (inertia) | 4.94e-5 kg·m² | 5.2e-5 | −4.9% |
| the motor's own brake | 0.00884 N·m·s/rad | 0.00890 | −0.6% |
| bumps, peak | 8.36 mN·m | 8.29 | +0.8% |
| bumps per turn | 84 | 84 | 0 |
| friction | 3.97 mN·m | 4.00 | −0.8% |
| winding inductance | 3.23 mH | 3.00 | +7.5% |
| rim at G3, per volt | 10.1 µm | 9.98 | +1.1% |

_Left rough:_ Everything here is checked against a motor I made up, so it shows the analyzer can read a capture, not what the GM5208 will say. The sketch compiled for the Nano ESP32, not the classic ESP32 on the order (its core isn't installed), and it has never run, with the pins still guesses. The fingertip threshold is a rough curve shaped after Verrillo's classic measurements, not your hand. And the model can't include a gripping hand, which will soak up some of the G.

_Next moves named:_ If you say yes to the order: a bring-up checklist for the day the box arrives (wiring photo-guide, first power-on at 0.5 A, the meter test, then the five bench runs in order). · Add the brake dial and cogging to the browser feel lab, so you can feel ringing versus calm, and raw versus cancelled bumps, with a mouse before your hand meets them.
<sub>`haptic-handwheel-steward-009` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="plan-haptic-handwheel-steward-003" -->
### 2026-10-13 — Plan agreed: Shall this be the Handwheel's first plan: simulate, pin the unknowns, buy, bench, then your hands judge each feel?

Haptic Handwheel is your one-big-knob instrument: a motor and sensor whose feel is software. Until today it had seven feels on paper, a parts brief you asked us to doubt, and no plan. Today I built it in simulation. The sweep shows the stiff feels must run on the knob itself, and that a cable is fine for anything played into the hand. That gives the path a shape. Most of it I can do without you. The two places it can't go without you are spending money on parts and judging the feels by touch. The plan below puts those two at fixed points, so I never ask for either early. The cost of adopting it is a parts order around the third move. If you'd rather start from the context knob (the nearer product), say so and I'll put it first. I'll keep building along the first move either way.
<sub>`plan-haptic-handwheel-steward-003` · plan agreed · agreed 2026-10-13T22:53:41.216Z · proposed by Haptic Handwheel's steward (`haptic-handwheel-steward-003`), adopted by Loudon (`resp-mv7a24m8-fnomaf`)</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="haptic-handwheel-steward-007" -->
### 2026-10-13 — cycle 3 — A parts order you could place today, about $145–185, plus a first Max patch that speaks the knob's language. Nothing bought yet.
> shipped · order drafted, waiting on the plan · steward leans a 24 V supply

**The order.** The motor stays the same: the iFlight GM5208-12 with its encoder, $61.99 and in stock, read on the shop page today. Two parts change from the brief. The driver becomes the SimpleFOC Mini v1, about $9, and I'd buy two so the first wiring mistake costs nothing. It sets volts and doesn't measure current, which is exactly the condition that gives us the motor's own brake. That makes the brief's pricier Shield, with its current sensing, the wrong fit as well as the dearer one. The controller becomes a classic ESP32 dev board, about $10, because the firmware is already written for its pins. The rest: a 0–30 V bench supply with a current knob, a piezo contact mic (the only real test of whether you can feel a G), a $1 capacitor so the motor can't push current back into the supply when your hand spins it, printed caps, and a block to clamp it to. That comes to about $145–185, or $75–95 if you already own a bench supply. The brief guessed $170–230. I left out the load cell, touch sensing, a second vibration motor and the lever, and the sheet says why for each.

**Why the volts matter.** The firmware asks the driver for volts. Part of that pushes on your hand. The rest cancels the motor's brake, and that part grows with speed. At 12 V, on the weakest motor the datasheet allows, the knob pushes exactly the brief's 0.08 N·m with nothing to spare. A struck spring flicked half a radian peaks at 177 rpm, past the 132 rpm that 12 V can hold while also pushing. At 24 V everything fits. So: bench tests at 12 V, then play at 24 V with the firmware's voltage cap held low. I made the supply voltage a named setting in the firmware so that switch is one line.

**The Max patch.** handwheel-host.maxpat opens the serial port, reads the knob's angle, speed and torque every 2 ms, and plays the angle as a pitch, 12 semitones per turn. It has a menu for the feels, number boxes for stiffness, damping, the brake dial, turntable speed and a torque ceiling, an LFO you can play into your hand, and buttons for the five bench tests. A script builds it, so it can be regenerated, and a second script checked that every wire lands on a real inlet and outlet. It has never been opened in Max.

**Artifacts:**
- [The order: nine lines with links and prices, why each changed from the brief, what's left out, and what to do when it arrives.](Projects/Haptic Handwheel/order/PARTS.md)
- [Works out what 12, 16 and 24 V buy: push, current, and how fast the brake stays cancelled.](Projects/Haptic Handwheel/order/fit_check.mjs)
- [The numbers behind the voltage table.](Projects/Haptic Handwheel/order/fit_check.json)
- [The Max side of the knob: port, feel menu, parameters, an LFO into the hand, angle played as pitch, bench buttons. Never opened in Max.](Projects/Haptic Handwheel/max/handwheel-host.maxpat)
- [Builds the patch from code, so it can be fixed and rebuilt.](Projects/Haptic Handwheel/max/build_host_patch.mjs)
- [The board sketch, now with the supply voltage and voltage cap as named settings. Still never compiled for a board.](Projects/Haptic Handwheel/firmware/handwheel/handwheel.ino)

_What the supply buys, using the datasheet's ranges (worst motor … middle motor)_
| supply | hardest push N·m | brake stays cancelled up to | …while pushing 0.08 N·m | most current |
| --- | --- | --- | --- | --- |
| 12 V | 0.082 … 0.18 | 158 … 241 rpm | 132 rpm | 0.9 A |
| 16 V | 0.11 … 0.24 | 210 … 321 rpm | 212 rpm | 1.2 A |
| 24 V | 0.16 … 0.35 | 315 … 481 rpm | 373 rpm | 1.8 A |

_Left rough:_ The Max patch has never been opened in Max; I'm least sure that a toggle can start and stop snapshot~ and that the serial line parsing works as written. Only the motor's price was read on its shop page. The driver, ESP32 and contact mic prices come from search summaries, and the bench supply price is a guess. The motor's top bolt pattern isn't published, so the caps can't be printed until someone measures it. 24 V is above the motor's 9–15 V nominal rating, and my reasoning that the firmware's voltage cap makes that safe hasn't been checked with the maker. The bench analyzer still can't read the cogging map or the contact-mic sweep.

_Next moves named:_ If you adopt the plan, the order sheet is the parts list to buy from; if you'd rather start with the context knob, the same parts serve it. · Teach bench_analyze.py the cogging map and the contact-mic sweep, so the first bench session turns straight into numbers. · Add the brake dial to the browser feel lab, so you can feel the trade between ringing and calm with a mouse before you feel it by hand.
<sub>`haptic-handwheel-steward-007` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="haptic-handwheel-steward-005" -->
### 2026-10-13 — cycle 2 — The motor turns out to brake itself, which lets stiff feels survive a cable. I also wrote the firmware's feel core and the bench tests that will measure the real motor.
> shipped · nothing bought, board sketch uncompiled · steward leans parts list next

**The motor brakes itself.** Last cycle's limit rested on a guess: that the motor and its bearings barely slow the knob down. The iFlight datasheet says otherwise. It gives 15.2 Ω across two leads, about 480 rpm with no load at 20 V, and 0.18–0.25 N·m at 1 A. When a driver like SimpleFOC sets the motor's voltage and doesn't measure current, a spinning motor generates a voltage of its own, and that voltage drives a current through the winding that pushes back against the spin. That push is a damper: real, physical and instant, with no loop and no delay in it. From the datasheet it comes out somewhere between 0.002 and 0.023 N·m·s/rad, which is 20 to 230 times what I had assumed.

**What that changes.** I re-ran the stability sweep with this brake included. Over USB to Max, the stiffest feel that stays calm goes from 0.022 to between 0.5 and 1.7 N·m/rad. That's enough for frets and a full string bend to run in Max and stay calm with no hand on the knob. The simulation agrees with the textbook rule within 8% in every case. The guess from 2026-10-05 still holds: springs, frets and walls are safest on the device. But there's now a real choice instead of a wall.

**What it costs.** The same brake kills anything that should keep moving on its own. A struck spring on the light cap rings for about eight wobbles with the brake cancelled. With the brake left on, it gets under half a wobble at the gentlest end of the range, and it doesn't wobble at all at the middle. The turntable would fight it too. So the firmware treats the brake as a dial each feel sets for itself, `cancelBrake` from 0 to 1. Stiff feels leave the brake on. The struck spring, the pendulum and the turntable cancel it, and they have to be computed on the knob. In the WAV, listen for the same flick three times: brake cancelled, then the gentlest brake, then the middle one.

**The firmware.** `feel_core.h` is plain C++ with no Arduino in it. It holds every feel that responds to the hand (frets, the string, the struck spring and pendulum, the melody-follower, the turntable, end stops), plus local damping, the brake dial and an input for torque played in from Max. It compiles on this laptop with no warnings. A test drives it and the browser feel lab's engine with the same 2,800 inputs, and they agree to within a millionth of a N·m, so the lab and the firmware describe one knob. `handwheel.ino` wraps it for an ESP32 with SimpleFOC and the AS5048A encoder. It speaks a one-line text protocol Max can send with [serial]: `feel frets`, `set k 0.2`, `play 0.01`. The knob reports its angle every 2 ms.

**The bench tests.** The firmware also has five tests that replace the four guesses: a spin-down done twice (driver off, then driver on at 0 V; the difference between the two is the brake), a push from rest with and without a disc of known weight (inertia and strength), a cogging map, and a frequency sweep. For the sweep, a contact mic on the cap recorded into your interface is the real test of whether you can feel a G. At 196 Hz the cap moves about 2 µm, which is too small for the encoder to see. `bench_analyze.py` turns a capture into numbers. I checked it on a made-up motor with known values, and it recovers them within 5%.

**Artifacts:**
- [One flick of the struck spring, three times: brake cancelled (rings), gentlest brake, middle brake (no wobble).](Projects/Haptic Handwheel/proofs/motor-numbers/motor_brake.wav)
- [The datasheet turned into ranges, and the stability sweep re-run with the brake.](Projects/Haptic Handwheel/proofs/motor-numbers/motor_numbers.mjs)
- [The numbers behind the table and the ring times.](Projects/Haptic Handwheel/proofs/motor-numbers/motor_numbers.json)
- [The feels in plain C++: compiles here, matches the feel lab, has the brake dial.](Projects/Haptic Handwheel/firmware/handwheel/feel_core.h)
- [ESP32 + SimpleFOC sketch with the Max protocol and five bench tests. Never compiled.](Projects/Haptic Handwheel/firmware/handwheel/handwheel.ino)
- [Drives the C++ core over 2,800 inputs.](Projects/Haptic Handwheel/firmware/host-test/test_core.cpp)
- [Checks the C++ core against the browser feel engine.](Projects/Haptic Handwheel/firmware/host-test/compare.mjs)
- [Turns a bench capture into the motor's numbers; --selftest recovers a made-up motor within 5%.](Projects/Haptic Handwheel/firmware/bench/bench_analyze.py)
- [One page: what each bench test needs, what it measures, and why it matters.](Projects/Haptic Handwheel/firmware/BENCH.md)

_How stiff a feel can be before it buzzes, hands off, light cap (N·m/rad). Frets need ~0.72, a full string bend ~0.79_
| where the feel is computed | brake cancelled (old guess) | brake on, gentlest | brake on, middle |
| --- | --- | --- | --- |
| on the knob, 1 kHz loop | 0.20 | 4.5 | 14.6 |
| USB to Max, ~4 ms | 0.022 | 0.51 | 1.7 |
| audio line, ~5.3 ms | 0.019 | 0.43 | 1.4 |

_Left rough:_ The board sketch was never compiled: no Arduino or SimpleFOC on this machine, and the pins are guesses. The brake's range is ten times wide because the datasheet leaves out KV and inductance. Only a meter and the spin-down test will narrow it. The rotor inertia is still estimated from the motor's shape. The analyzer can't read the cogging map or the frequency sweep yet, and its self-test used a motor I made up.

_Next moves named:_ Write the final parts list with real prices (motor, ESP32, driver that suits voltage mode, piezo contact mic, printed caps), the last step before the parts-order move in the proposed plan · Teach bench_analyze.py the cogging map and the contact-mic frequency sweep · Add the brake dial to the browser feel lab, so the ring-versus-calm trade can be felt by mouse before it's felt by hand
<sub>`haptic-handwheel-steward-005` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="haptic-handwheel-steward-002" -->
### 2026-10-13 — cycle 1 — A feel lab for the knob that doesn't exist yet: all seven feels playable in the browser, five rendered to audio, plus a stability sweep showing which feels can cross a cable.
> shipped · simulated, nothing bought · steward leans pin the motor's unknowns next

**What I built.** feel_engine.js is a small physics model of the knob: a cap with weight, a motor that senses and pushes on a loop of a chosen speed and delay, a 14-bit encoder, the motor's own friction, and a hand that can grip, turn or rest a finger as a brake. The seven feels are short functions in it: frets, the stiffening string, the LFO felt, the pitch itself, the lock, haptic filtering, the struck spring (with a pendulum variant) and the turntable. The browser page and the offline renders both load this one file, so they can't drift apart. In the page, dragging the knob grips it, shift-drag brakes it, and an amber trace shows the torque your hand would feel, since the screen can't push back. You can switch the feel onto a slow wire and watch a fret start to buzz the moment you let go.

**What the sweep says.** I released a virtual spring and looked for the stiffest one that didn't grow on its own, for four places the feel could be computed. The simulation matches the textbook rule within 10% in every case. The rule: delay acts like negative damping, so the stiffest stable spring is the real damping divided by the delay. Three findings. (1) The page's guess holds, and it holds more sharply than it said. Over USB to Max, the stiffest feel that stays calm with no hand on the knob is 0.022 N·m/rad, which is softer than a pitch-wheel return spring. Frets, the string and walls belong on the device. The LFO, the pitch and the beat clicks are fine anywhere, because they don't depend on where the hand is. (2) The hand is part of the stability. Gripping adds its own damping, and that roughly 30× margin is what keeps most feels calm over a slow wire. So 'only while held' is a real category. (3) Weight doesn't buy stability. In this model the light and the 150 g caps have the same limit, because the limit is damping against delay, not mass. That pushes against the brief's 'heavy helps stability'. A way out appears: if the device adds a little damping of its own, locally and fast, stiffness up to about 0.47 N·m/rad can cross USB. So a split design, with the springs in Max and the damping in the knob, looks possible.

**Smaller findings.** Feeling a pitch: on the light cap, 0.005 N·m at 196 Hz moves the rim about 2.1 µm, against about 0.1 µm a fingertip can detect near that pitch. The simulation and the hand calculation agree (2.135 against 2.127 µm). So the physics allows it. Whether this motor and driver can push cleanly at 196 Hz is still unknown. The struck spring holds 5.9 Hz all the way down. The pendulum starts at 4.9 Hz and quickens to 5.8 as it settles, so the difference your page predicted is audible. The turntable idles 10% slow, because a speed servo with no integral term droops under the motor's own friction. Here the I term your sketch said has no acoustic counterpart turns out to have one: a turntable's speed control. In the lock, the beat click crawls around the LFO's wobble (0, 0.50, 0.99, 0.48 …), then lands at the same point every beat once the rate reaches the tempo.

**Artifacts:**
- [the feel lab: drag to grip, shift-drag to brake, pick a feel and a wire, start sound. Note boxes on every section.](Projects/Haptic Handwheel/proofs/feel-lab/feel-lab.html)
- [the stability sweep: the stiffest calm spring for each place the feel could run, against what each feel needs.](Projects/Haptic Handwheel/proofs/feel-lab/stability.png)
- [struck spring: pulled, let go, it wobbles into pitch at one rate. A finger lands at 2.2 s.](Projects/Haptic Handwheel/proofs/feel-lab/struck_spring.wav)
- [struck pendulum: the same strike, slow at first and quickening as it settles (4.9 → 5.8 Hz).](Projects/Haptic Handwheel/proofs/feel-lab/struck_pendulum.wav)
- [haptic filtering: the knob plays a melody alone, then with a finger braking it (slower glides), then gripped with vibrato.](Projects/Haptic Handwheel/proofs/feel-lab/follow_melody.wav)
- [turntable: spinning, a light brake, a hard brake, a push forward, let go.](Projects/Haptic Handwheel/proofs/feel-lab/turntable.wav)
- [the lock: the hand eases an LFO's rate down to the beat. The tremolo crawls against the clicks, then locks.](Projects/Haptic Handwheel/proofs/feel-lab/lock.wav)
- [the shared physics: knob, motor loop, encoder, friction, hand, and the feels.](Projects/Haptic Handwheel/proofs/feel-lab/feel_engine.js)
- [runs the sweep, the felt-pitch check and the five renders from the engine.](Projects/Haptic Handwheel/proofs/feel-lab/render_feel_lab.mjs)
- [inlines the engine and the sweep results into the page.](Projects/Haptic Handwheel/proofs/feel-lab/build_feel_lab.mjs)
- [the page before inlining.](Projects/Haptic Handwheel/proofs/feel-lab/feel_lab_template.html)
- [every number above: the sweep, the verdicts, felt pitch, struck-spring rates, turntable speeds, click phases.](Projects/Haptic Handwheel/proofs/feel-lab/feel_lab_results.json)
- [the sweep chart as vector.](Projects/Haptic Handwheel/proofs/feel-lab/stability.svg)

_Where can each feel be computed? Light 40 g cap, simulated. 'only while held' = the hand's damping keeps it stable_
| feel (stiffness, N·m/rad) | device, 10 kHz | device, 1 kHz | USB to Max, ~4 ms | audio line, ~5.3 ms |
| --- | --- | --- | --- | --- |
| soft centring spring (0.03) | fine | fine | only while held | only while held |
| struck spring (0.085) | fine | fine | only while held | only while held |
| haptic filtering (0.25) | fine | only while held | only while held | only while held |
| frets, 24 per turn (0.72) | fine | only while held | only while held | buzzes |
| string, full bend (0.79) | fine | only while held | buzzes | buzzes |
| end stop / wall (3) | only while held | only while held | buzzes | buzzes |
| LFO, a pitch, beat clicks (0) | fine | fine | fine | fine |

_Left rough:_ Every result rests on numbers I had to assume: the rotor's inertia, the motor's own friction and damping, the grip of a fingertip, and the USB and audio delays. The rule holds whatever they turn out to be, but the boundaries in the table will move once a bench measures them. Nobody has heard the renders. I only drove the page in headless Chrome: it draws and its scripts parse, but dragging and the live sound path are untested. And whether this motor can push at 196 Hz isn't something a simulation can settle.

_Next moves named:_ Pin the motor's unknowns before anything is bought: rotor inertia, cogging and friction, and winding inductance (which decides whether it can carry a pitch). Find them in datasheets and forum measurements, or name the bench test that would settle each. · Sketch the firmware shape the sweep argues for: stiff feels and local damping on the device, plus a torque input line for what's played into the hand. A SimpleFOC sketch that compiles, marked unverified on hardware. · Model the split design properly (springs computed in Max, damping on the device), including the encoder noise that limits how much damping the device can add.
<sub>`haptic-handwheel-steward-002` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

_Nothing made yet — the first shipped thing will open the trail._
<!-- scroll:making:end -->
