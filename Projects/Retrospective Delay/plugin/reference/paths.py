"""paths.py — Retrospective Delay's test paths: a phrase played into one measure of
tape, then silence, through both the sketch and the plugin.

Each path is a small performance: play, stop, summon the ghost, re-lag it, play over
it, change the tempo under it. The model is not chaotic, so every path must match the
sketch sample for sample from start to finish.
"""
import numpy as np

SR = 44100


def pluck(t, start, f, dur=0.35, amp=0.25):
    u = t - start
    on = (u >= 0) & (u < dur)
    env = np.where(on, np.minimum(1.0, u / 0.003) * np.exp(-u * 9.0), 0.0)
    return amp * env * (np.sin(2 * np.pi * f * u) + 0.3 * np.sin(4 * np.pi * f * u))


def phrase(starts_notes, pan=0.3):
    """starts_notes: [(start s, midi)]; returns inputs(t, sr) -> (2, steps)."""
    def fn(t, sr):
        x = np.zeros_like(t)
        for i, (s, m) in enumerate(starts_notes):
            x += pluck(t, s, 440.0 * 2.0 ** ((m - 69) / 12.0))
        l = x * (1.0 - pan * 0.5)
        r = np.roll(x, 37) * (1.0 + pan * 0.5) * 0.8      # a little width, so the sides differ
        return np.stack([l, r])
    return fn


# 120 bpm: one measure is 2 s. The phrase fills the first measure, then you stop.
ONE_BAR = [(0.0, 62), (0.25, 65), (0.5, 69), (0.75, 72), (1.0, 70), (1.25, 69), (1.5, 65)]

# A phrase that begins on beat three of the first bar and runs over the bar line: held, its
# first note sits halfway round the ring, after the gap where you stopped.
PICKUP = [(1.0, 62), (1.25, 65), (1.5, 69), (1.75, 72), (2.0, 70), (2.25, 69), (2.5, 65)]


def ramp(points):
    ts, vs = zip(*points)
    return lambda t: np.interp(t, ts, vs)


PATHS = [
    # Play one bar, stop; the tape holds it. Summon it up over a second, dismiss, summon.
    dict(name="summon", secs=10.0,
         values={"gain": ramp([(0, 0), (2.5, 0), (3.5, 0.85), (6.5, 0.85), (7.5, 0), (8.5, 0.6)]),
                 "lag": "half", "bpm": 120.0},
         inputs=phrase(ONE_BAR),
         # Summon's 20 ms smoothing trails a ramp; where the ramp leaves or reaches zero
         # (2.5 s, 7.5 s) the ghost is so quiet that the trail reads as up to 1.8 dB in a
         # quarter second. Every other window is within 0.4 dB. Measured 2026-11-03.
         gate=dict(exact_until=None, plugin_rms_db=2.0)),
    # The ghost held at full; re-lag it twice. Two heads crossfade, so no click.
    dict(name="relag", secs=9.0,
         values={"gain": 0.8,
                 "lag": lambda t: np.where(t < 4.37, 1, np.where(t < 6.61, 0, 2)),
                 "bpm": 120.0},
         inputs=phrase(ONE_BAR),
         gate=dict(exact_until=None)),
    # Play over the ghost: the tape listens again and the new phrase overwrites the old.
    dict(name="overwrite", secs=9.0,
         values={"gain": 0.8, "lag": "whole", "bpm": 120.0, "dry": 0},
         inputs=phrase(ONE_BAR + [(4.6, 74), (4.85, 72), (5.1, 69)]),
         gate=dict(exact_until=None)),
    # The tempo slides under a held ghost: the measure shrinks and the heads follow.
    dict(name="tempo", secs=8.0,
         values={"gain": 0.8, "lag": "half", "bpm": lambda t: np.where(t < 4.0, 120.0, 150.0)},
         inputs=phrase(ONE_BAR),
         gate=dict(exact_until=None)),
    # Speed: the held ghost slows to half (an octave down), runs backwards, races at
    # double, stalls, then comes home to 1 and fades back onto the beat.
    dict(name="speed", secs=12.0,
         values={"gain": 0.8, "lag": "half",
                 "speed": ramp([(0, 1), (2.5, 1), (3.0, 0.5), (5.0, 0.5), (5.4, -1), (7.4, -1),
                                (7.8, 2), (9.0, 2), (9.6, 0), (10.2, 0), (10.6, 1), (12, 1)])},
         inputs=phrase(ONE_BAR),
         # The engine matches exactly. The plugin can't, while Speed is away from 1: where
         # a head sits is Speed summed over time, so Speed's 60 ms smoothing leaves the
         # plugin's ghost a few tens of ms of tape behind the sketch's, and a quarter-second
         # window lands on a pluck in one and a gap in the other (up to 16 dB). Once Speed is
         # home both fade back onto the lag: from 11 s on every window is within 1e-6 dB.
         # This loudness gate is therefore wide open; the exact gate is the real check.
         # Measured 2026-11-03.
         gate=dict(exact_until=None, plugin_rms_db=17.0)),
    # Wear: one bar held and summoned; Wear rises, and every lap the held measure is
    # re-recorded through a little tape, darker and quieter; then you play again and
    # the fresh phrase is written bright over the worn one.
    dict(name="wear", secs=16.0,
         values={"gain": 0.8, "lag": "half",
                 "wear": ramp([(0, 0), (2.5, 0), (3.5, 1.0), (16, 1.0)])},
         inputs=phrase(ONE_BAR + [(12.0, 74), (12.25, 72), (12.5, 69), (12.75, 67)]),
         gate=dict(exact_until=None)),
    # On cue: a phrase that starts on beat three and runs over the bar line is held; Summon
    # comes up mid-phrase with On cue off (the ghost enters halfway through a word), is
    # dismissed, then comes up again with On cue set and waits for the phrase's first note.
    dict(name="cue", secs=12.0,
         values={"gain": ramp([(0, 0), (3.6, 0), (4.6, 0.8), (6.2, 0.8), (7.2, 0), (8.1, 0), (9.1, 0.8), (12, 0.8)]),
                 "lag": "half", "cue": lambda t: np.where(t < 7.4, 0.0, 1.0)},
         inputs=phrase(PICKUP),
         # Summon's 20 ms smoothing trails its ramps, as on the summon path, so the ramps take
         # a second (at 0.2 s the trail read 4.4 dB in a window at -43 dB). Even so, the window
         # where the first ramp leaves zero (3.5 s, -57 dB, On cue off) reads 2.4 dB; every
         # other window is within 1.1 dB. The door opens on the same sample in both, at the
         # read head's entry to the phrase's cell. Measured 2026-11-21.
         gate=dict(exact_until=None, plugin_rms_db=2.5)),
]
