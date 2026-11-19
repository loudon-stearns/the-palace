# controller — Portamento and Physical Pitch Modeling

The Plan's move after the corrections: give the passive spring a player. The glide becomes a closed loop:
a **plan** (where the singer aims), a **muscle** that follows the command (the page's own spring, critical,
ωₘ = 40 rad/s, so alone it lands within 5% in 4.7/ωₘ ≈ 0.12 s, near Seashore's 0.15 s mean portamento),
and an **ear** that hears the pitch τ late and corrects it with a PI controller.

    p'' + 2·ζₘ·ωₘ·p' + ωₘ²·(p − u) = 0          the muscle
    u = plan + Kp·e + Ki·∫e                       the command
    bare ear:     e = 0 − p(t − τ)                 (plan = stay on the old note)
    knowing ear:  e = p_meant(t − τ) − p(t − τ)    (p_meant = the spring's glide to the true note)

The knowing ear is an efference copy: it compares what it hears with what it meant to hear at that moment,
so a perfect aim gives exactly the spring. Kd stays 0 in the renders, to keep the ear to two knobs;
`tune.py`'s grid includes it.

## The nine glides (C3 → G3)

| study | setup | overshoot | lands within 35 c |
|---|---|---|---|
| spring | no ear, aims true | 0 | 0.12 s |
| ear-instant | bare ear, delay 0, Kp .4 Ki 8 | 0 | 0.38 s |
| ear-100 | same, delay 100 ms | 264 c | 0.75 s |
| ear-150 | same, delay 150 ms | 544 c | still swinging at 2.3 s |
| ear-careful | bare ear, 120 ms, Kp .1 Ki 2 | 0 | 1.10 s |
| aim-flat | aims 120 c flat, knowing ear, 120 ms, Kp .2 Ki 4 | 3 c | 0.35 s (a scoop) |
| aim-flat-eager | same, Kp .3 Ki 6 | 29 c | 0.29 s |
| aim-sharp | aims 120 c sharp, Kp .2 Ki 4 | 108 c | 0.35 s (sinks onto the note) |
| hunting | aims flat, Kp .5 Ki 10 | 89 c | 1.22 s, wobbling at 1.9 Hz |

## What it answers

**Does delay alone give a singer's overshoot?** Yes, and far too much of it. A bare ear fast enough to
land in 0.38 s with no delay overshoots by 264 cents at 100 ms and is barely stable at 150 ms; turned down
until it is safe, it takes over a second. Seashore's singers glide in 0.15 s, shorter than the ear's own
delay, so the glide cannot be heard into place. It has to be planned, and the ear corrects afterward.

**Where a singer's overshoot comes from, in this model.** Two places. The aim: a plan that overreaches
sits sharp until the ear hears it, so the delay sets how long the overshoot lasts, not whether it happens.
Or the correction: a plan that falls short, fixed by a keen ear, rises past the note (29 cents at 120 ms).
A short aim with a moderate ear gives the scoop, a rise into the note after the glide, the shape of
Seashore's gliding attacks (97 of 100 rise into the note, pp. 270–272).

**A delayed ear does not make vibrato.** At the edge of stability it wobbles at about 1.4 Hz for 120 ms of
delay, 1.9 Hz with the hunting study's gains, and still only about 3.3 Hz at 30 ms. Vibrato is 5–7 Hz.

One oddity to know: the careful bare ear lands *faster* as the delay grows (1.5 s at 0 → 0.74 s at 200 ms),
because during the delay its integral keeps charging on the old error, a blind push that happens to help.

## Files

| file | what |
|---|---|
| `loop.py` | the law (semi-implicit Euler at 2 kHz) and the measures |
| `tune.py` | the gain grid: fastest bare ear with ≤ 35 c overshoot per delay |
| `render.py` | the nine WAVs in `audio/`, `controller.png`, `delay-sweep.png`, `studies.json` |
| `build_page.py` + `page_template.html` → `controller.html` | the listening page, and a live loop to steer: delay, eagerness, aim, bare or knowing ear. Its JS loop matches `loop.py` within 0.007 cents. |

Run: `../../../.venvs/kokoro/bin/python3 render.py && python3 build_page.py`

Not checked: the ear delay values. 100–150 ms is from memory of pitch-shift reflex studies (Burnett and
colleagues, 1998), not read again here. The muscle as a critical spring is a choice. Nobody has listened yet.
