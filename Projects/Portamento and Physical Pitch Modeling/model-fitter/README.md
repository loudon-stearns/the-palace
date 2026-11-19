# model-fitter — recover ζ and ωₙ from a real pitch glide

The second-order model run **backward**. Given an audio file containing one
portamento, this tool tracks the instantaneous pitch f(t), fits the analytic
step response of the damped oscillator, and reports the recovered damping
ratio ζ, natural frequency ωₙ, the regime, and the fit residual.

This is the bridge from the synthetic ear set to real instruments — the open
question in the project's forward vector ("how well does the model predict
actual portamento trajectories?") becomes a measurement instead of a hope.

## Files

- `fit_portamento.py` — the tool. numpy + scipy, no system libraries.
- `validation_results.json` — fit results on the 12 labelled synthetic examples.
- `fit_validation.png` — tracked pitch (color) vs. recovered model (white dashed),
  one panel per example.

## Run it

```bash
# Validate against the labelled set (proof the measurement works):
python3 fit_portamento.py --validate --plot fit_validation.png

# Fit any single recording (this is the real-instrument path):
python3 fit_portamento.py path/to/cello-glide.wav
```

## Validation result (the proof)

Run on the 12-example curated ear set, where every file's true ζ is known
because we rendered it:

- **Regime classification: 12 / 12 correct.**
- **Mean |ζ error|: 0.120.**
- Smooth (over/critical) cases fit to **sub-Hz residual**.

The one honest caveat: for ζ well above 1 (deep overdamping) the trajectory
shape is nearly insensitive to the exact ζ — the slow exponential dominates —
so ζ is only weakly determined there (e.g. true 2.0 → recovered 2.5) even
though the residual stays tiny. The *regime* is never in doubt; the precise ζ
is, by the physics of the inverse problem, not the tool.

## The point about hearing vs. measuring

Loudon's note on the synthetic deck: *"I found it impossible to tell the
audible difference between underdamped and critically damped."* The fitter does
not listen. It reads the difference off the trajectory geometry. The
`overshoot_measured` column is the tell:

| regime | overshoot beyond target |
|---|---|
| critically damped | **0.0%** (every case) |
| underdamped | **37 – 114%** |

For a passive spring, an overshoot above target is underdamped, full stop —
even when the overshoot is too brief or too small for the ear to catch. With a
player in the loop it is not: see § The player fit below, where a glide that
aims sharp overshoots with no ringing at all. The number sees what the ear
misses.

## The onset lesson (why the first pass scored 4/12)

The renders hold f0 for a beat before the glide begins. The step-response model
assumes the glide launches at t=0 from rest, so a leading plateau gets absorbed
as sluggish overdamping and dragged every fit toward ζ≈0.6–0.8. Detecting the
glide onset (first 2% departure from f0) and fitting from there took the score
from 4/12 to 12/12. Any real recording needs the same onset trim — it is built
in.

## The player fit — `fit_controller.py`

The Plan's move after the controller is to read real glides, and the fitter has to read the
controller's glides first. `fit_controller.py` tracks one glide and fits two models: the spring
above, and the player of `../controller/loop.py` — a muscle (a spring, ωₘ) following a plan aimed
some cents off the note, and an ear that hears τ late and corrects with Kp and Ki, either a bare ear
(compares with the note) or a knowing ear (compares with what it meant to hear). Six free numbers:
onset, aim, Kp, Ki, τ, ωₘ; nine starts per ear; least squares in cents.

Run: `../../../.venvs/kokoro/bin/python3 fit_controller.py --validate --plot controller_fit.png`
(about 90 s). Results in `controller_fit_results.json`, picture in `controller_fit.png`.

| glide | the spring reads it as | spring off by | player: aim (true) | τ (true) | player off by |
|---|---|---|---|---|---|
| spring | ζ 0.96, critical | 0.4 c | — the spring is enough | — | 0.2 c |
| ear-instant | ζ 2.6, overdamped | 2.4 c | stays put | 0 (0) | 0.2 c |
| ear-100 | ζ 0.23, underdamped | 18 c | stays put | 97 (100) ms | 0.3 c |
| ear-150 | ζ 0.07, underdamped | 78 c | wrong (see below) | 155 (150) ms | 3.2 c |
| ear-careful | ζ 2.0, overdamped | 2.0 c | wrong | 245 (120) ms | 1.0 c |
| aim-flat | ζ 3.0, overdamped | 14 c | −116 (−120) c | 125 (120) ms | 0.5 c |
| aim-flat-eager | ζ 2.8, overdamped | 14 c | −117 (−120) c | 122 (120) ms | 0.5 c |
| aim-sharp | ζ 0.50, underdamped | 24 c | +124 (+120) c | 108 (120) ms | 0.6 c |
| hunting | ζ 1.8, overdamped | 37 c | −119 (−120) c | 120 (120) ms | 1.1 c |

What it shows:

- **A planned glide gives its plan away.** For every glide with a knowing ear, the fit recovers
  the aim within 5 cents, the ear's delay within 12 ms, and the gains within about 10 per cent. The
  scoop's knee — where the muscle has finished the plan and the ear has not yet heard — is what
  carries τ.
- **The spring misreads a player in both directions.** A scoop (aims flat) it calls deep
  overdamping, ζ ≈ 3, and misses the knee by 14 cents; an aim past the note it calls ζ = 0.5
  ringing, though nothing rings. So the spring's regime is not a reading of a singer: a ζ fitted
  to a real glide says what the curve looks like, not what made it.
- **Overshoot alone cannot tell its two sources apart; the shape after it can.** Aims-sharp
  overshoots once, sits, and sinks; the eager ear rises late, after a knee. Both fit to under a
  cent with the right story.
- **A glide found by ear alone is hard to read.** With a bare ear the plan and the gains trade
  against each other: the careful ear's delay comes back as 245 ms, not 120, and the plain spring
  is fitted just as well by a bare ear with a stiff muscle. Rule for real glides: if the spring
  fits within a couple of cents, keep the spring; reach for the player only when it does not.
- **A glide still moving at the end fools the target estimate.** The fitter takes the note as the
  median of the last 0.3 s; ear-150 is still swinging there, so its note comes out about 90 cents
  sharp and its aim with it. A real recording needs a held note after the glide.

Not checked: real glides. Every number above is the fitter reading back renders made with the same
law, on a clean six-harmonic tone; a voice's vibrato, jitter and formants are not in it. Seashore's
measured traces are not yet in hand: his book gives averages, and the trace figures would have to be
digitized.
