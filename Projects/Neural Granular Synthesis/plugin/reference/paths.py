"""paths.py — what Neural Granular must pass (the template's paths.py says what
each gate key means). Most paths run a crowd of 64 so the Python sketch stays
quick; one runs the default 128. The first four are mono (voices=0, one crowd) and
must sound as the instrument did before it had voices; the next two play chords;
the last turns on the chord pull."""
import numpy as np

SR = 44100

PATHS = [
    # one held C3 while tightness climbs through the lock point (1.0 with no pacemakers):
    # hiss, then the crowd snapping into a tone
    dict(name="lock-sweep", secs=4.0,
         values=dict(voices=0, size=1, life=0.0, tight=lambda t: 0.5 * t),
         notes=[(0.0, 3.8, 48, 110)],
         gate=dict(exact_until=None, plugin_rms_db=1.5)),
    # tight held past the bare lock point while the pacemaker share rises, moving the lock away
    dict(name="life-rises", secs=3.0,
         values=dict(voices=0, size=1, tight=1.6, life=lambda t: 0.2 * t),
         notes=[(0.0, 2.9, 45, 100)],
         gate=dict(exact_until=None)),
    # The plugin smooths tightness and lumpiness and lands automation once per 64-sample
    # block. A crowd near its lock point is sensitive to when a move lands, so the
    # plugin's crowd reaches the same lock a few milliseconds apart from the sketch's:
    # up to 1.06 dB in a quarter second (measured 2026-11-07, the phrase path). These paths allow 1.5 dB.
    # a phrase with glide, lumpiness swept from even to lumpy, the spike widening
    dict(name="phrase-lump-width", secs=3.0,
         values=dict(voices=0, size=1, tight=1.1, life=0.1, glide=0.12,
                     lump=lambda t: t / 3.0, width=lambda t: 0.6 * (4.0 ** (t / 3.0))),
         notes=[(0.0, 0.7, 43, 100), (0.6, 0.9, 50, 70), (1.4, 0.6, 55, 120), (2.0, 0.9, 47, 90)],
         gate=dict(exact_until=None, plugin_rms_db=1.5)),
    # the default crowd of 128 with even level off: the lock is also a swell
    dict(name="swell-128", secs=2.0,
         values=dict(voices=0, even=0, spread=0.2, tight=lambda t: 0.4 + 0.6 * t),
         notes=[(0.0, 1.9, 52, 127)],
         gate=dict(exact_until=None, plugin_rms_db=1.5)),
    # four crowds, one per note of an A minor seventh, entering one by one while
    # tightness climbs through the lock: each crowd locks in its own time
    dict(name="chord", secs=3.0,
         values=dict(voices=3, size=0, life=0.1, tight=lambda t: 0.4 + 0.45 * t),
         notes=[(0.0, 2.9, 45, 110), (0.35, 2.55, 52, 95), (0.7, 2.2, 55, 90), (1.05, 1.85, 60, 100)],
         gate=dict(exact_until=None, plugin_rms_db=1.5)),
    # two crowds for five overlapping notes: the oldest held note is stolen, a released
    # crowd is reused, a repeated note returns to its own crowd; then one voice, mono
    dict(name="steal", secs=3.0,
         values=dict(voices=lambda t: np.where(t < 2.2, 1, 0), size=0, tight=1.3, life=0.2, release=0.3),
         notes=[(0.0, 1.2, 48, 100), (0.3, 0.6, 55, 90), (0.6, 0.8, 52, 80), (1.0, 0.5, 55, 120),
                (1.5, 1.4, 59, 100), (2.4, 0.5, 50, 100)],
         gate=dict(exact_until=None, plugin_rms_db=1.5)),
    # cycle 20: below the lock line, A2, E3 and A3 (an octave and a fifth) and a tritone
    # E-flat 3 above the A, while the chord pull rises from 0 to 1: the consonant crowds
    # pull each other into agreement, the tritone is left alone.
    # Exact for 2 s, then loudness only: crowds surging just under the lock are chaotic. The
    # engine and the sketch differ by 1e-16 in agreement on every path (rounding in sums);
    # here that grows to 1e-7 by 2.5 s, in the tritone crowd too, which feels no chord pull
    # (measured 2026-11-29, cycle 20). On the paths above it stays at 1e-15.
    dict(name="chord-pull", secs=3.0,
         values=dict(voices=3, size=0, life=0.1, tight=0.8, chord=lambda t: np.clip(t / 2.0, 0.0, 1.0)),
         notes=[(0.0, 2.9, 45, 110), (0.1, 2.8, 52, 100), (0.2, 2.7, 57, 100), (0.3, 2.6, 51, 100)],
         gate=dict(exact_until=2.0, plugin_rms_db=1.5)),
]
