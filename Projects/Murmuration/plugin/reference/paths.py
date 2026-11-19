"""paths.py — what Murmuration must pass (VST Template's template/reference/paths.py says what
each gate key means).

The flock is chaotic. A rounding difference anywhere in it (and the real plugin's smoothing
and block-wise automation are much more than a rounding) grows until two correct flocks
fly different paths. So each path is checked sample for sample over the stretch before they
part, and after that on the flock's order, phi, and on loudness. Every term has a path that
exercises it while the two are still exact: the strike and the startle, the hawk, the pad,
a small flock, spread and Doppler. Paths are short because the sketch is Python, one sample
at a time, with up to 64 grain voices.
"""
import numpy as np

SR = 44100

PHI = dict(probe="phi", window=0.25, mean_tol=0.12, std_tol=0.1)

PATHS = [
    # one held C3 while Disorder rises from ordered to melted, grains only
    dict(name="melt", secs=3.0,
         values=dict(disorder=lambda t: t / 3.0, pad=0.0),
         notes=[(0.0, 2.9, 48, 100)],
         gate=dict(exact_until=None, plugin_rms_db=3.0, behaviour=[PHI])),
    # three struck notes into a startled flock of 32, grains and pad together
    dict(name="strikes-pad", secs=3.0,
         values=dict(birds=1, disorder=0.3, strike=1.0, grains=0.7, pad=0.8),
         notes=[(0.0, 0.8, 45, 127), (0.9, 0.8, 52, 90), (1.8, 1.1, 57, 120)],
         gate=dict(exact_until=None, plugin_rms_db=3.0, behaviour=[PHI])),
    # the hawk hunting across a flock of 48 while a phrase glides under it. A hawk makes the flock
    # most sensitive: in the engine alone, moving the same hawk 16 to 128 samples later moves the
    # order phi by up to 0.13 in a quarter second (measured 2026-11-19). The plugin smooths Hunt
    # and Hawk X and lands them once a 64-sample block, and parts by 0.14, so this path allows 0.2.
    dict(name="hawk", secs=3.0,
         values=dict(birds=2, hunt=lambda t: np.clip((t - 0.3) / 0.4, 0.0, 1.0), hawk_x=lambda t: 0.2 + 0.2 * t,
                     hawk_y=0.5, glide=0.15, pad=0.4),
         notes=[(0.0, 1.0, 50, 100), (0.9, 1.0, 53, 100), (1.8, 1.1, 57, 100)],
         gate=dict(exact_until=None, plugin_rms_db=3.0, behaviour=[dict(PHI, mean_tol=0.2)])),
    # the wager's control: the flock plays, then the hand-dialed cloud takes over at 1 s under the
    # same struck notes and the same hawk, then the flock again at 2.2 s. The switch is thrown 10 ms
    # before a flock frame: thrown on one, the plugin (which lands it once a 64-sample block) catches
    # it a frame late, and one frame of the other source in a window moves phi's spread by 0.19.
    dict(name="hand", secs=3.0,
         values=dict(birds=2, hand=lambda t: ((t >= 0.99) & (t < 2.19)).astype(float), disorder=0.35, strike=1.0,
                     hunt=lambda t: np.clip((t - 1.4) / 0.3, 0.0, 1.0), hawk_x=lambda t: 0.3 + 0.2 * t, pad=0.5),
         notes=[(0.0, 0.9, 45, 110), (1.1, 0.9, 52, 127), (2.0, 0.9, 57, 100)],
         gate=dict(exact_until=None, plugin_rms_db=3.0, behaviour=[dict(PHI, mean_tol=0.2)])),
    # a small flock with wide pitch spread, full Doppler, little shimmer, no startle
    dict(name="small-wide", secs=2.0,
         values=dict(birds=0, spread=24.0, doppler=1.0, shimmer=0.2, startle=0, cohere=2.0, separate=0.5),
         notes=[(0.0, 1.9, 60, 110)],
         gate=dict(exact_until=None, plugin_rms_db=3.0, behaviour=[PHI])),
]
