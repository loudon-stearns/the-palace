"""paths.py — Transport Click's test paths. The format is the template's
(template/reference/paths.py), plus:

  playhead  function of t (seconds, an array) -> (host seconds, playing 1/0)
            or (host seconds, playing, bpm, numerator, denominator), one value
            per sample; left out, bpm is 0 (none) and the meter 4/4. verify.py reads it once a 64-sample block and
            hands it to the sketch, the engine and the real plugin alike.
"""
import numpy as np

SR = 44100


def play(t):
    return t, np.ones_like(t)


def stop_start(t):
    # plays 1.1 s, stops 0.6 s (the host's time holds), plays on from where it stopped
    stopped = (t >= 1.1) & (t < 1.7)
    secs = np.where(t < 1.1, t, np.where(stopped, 1.1, t - 0.6))
    return secs, np.where(stopped, 0.0, 1.0)


def locate(t):
    # plays from zero, then at 1.3 s the host jumps to 10.25 s and plays on
    return np.where(t < 1.3, t, 10.25 + (t - 1.3)), np.ones_like(t)


JUMP_AT = 690 * 64 / SR   # a block's first sample: a host moves its playhead only there


def back_on_a_beat(t):
    # plays from 2.2 s, then at a block start near 1 s jumps back to exactly beat 2
    # (1.0 s at 120 bpm), so it must click at once
    return np.where(t < JUMP_AT, 2.2 + t, 1.0 + (t - JUMP_AT)), np.ones_like(t)


def waltz(t):
    # plays from zero in 3/4 at the host's 120 bpm (the click keeps its own knob)
    return t, np.ones_like(t), 120.0, 3, 4


PATHS = [
    dict(name="play", secs=3.0, values={"bpm": 120.0}, playhead=play,
         gate=dict(exact_until=None)),
    dict(name="stop-start", secs=3.0, values={"bpm": 100.0}, playhead=stop_start,
         gate=dict(exact_until=None)),
    dict(name="locate", secs=3.0, values={"bpm": 120.0, "accent": 0}, playhead=locate,
         gate=dict(exact_until=None)),
    dict(name="waltz", secs=3.0, values={"bpm": 120.0}, playhead=waltz,
         gate=dict(exact_until=None)),
    dict(name="back-on-a-beat", secs=2.5, values={"bpm": 120.0}, playhead=back_on_a_beat,
         gate=dict(exact_until=None)),
]
