"""paths.py — Torus Singer's test paths: what the sketch and the plugin must both do.

Every path is quasi-periodic, never chaotic (two phases, one coupling), so every
one must match sample for sample. Lock and surface steps land on multiples of
64 samples, where the plugin's block-wise automation lands too.
"""
import numpy as np

SR = 48000

LOCK = dict(pole=0, l11=1, l32=2, l23=3, l21=4, l12=5, l31=6)

PATHS = [
    # a melody on Penrose; the lock changes every second and the pitch must hold
    dict(name="sing-across-locks", secs=5.0,
         values=dict(surface=0, lock=lambda t: np.array([1, 2, 6, 0, 3])[np.minimum(4, np.floor(t).astype(int))]),
         notes=[(0.0, 0.9, 57, 100), (1.0, 0.5, 60, 90), (1.4, 0.6, 64, 100), (2.0, 1.0, 62, 100),
                (3.0, 0.9, 57, 80), (4.0, 0.9, 69, 110)],
         gate=dict(exact_until=None)),
    # one held note on Knot Shadow 3:2: grabbed, slipped, let go, grabbed again
    dict(name="grip-slip-let-go", secs=5.0,
         values=dict(surface=1, lock=2,
                     slip=lambda t: np.clip(t - 0.5, 0, 1) * 8.0,
                     let_go=lambda t: ((t >= 2.5) & (t < 4.0)).astype(float),
                     drift=3.0),
         notes=[(0.0, 4.8, 52, 100)],
         gate=dict(exact_until=None)),
    # the hands and the dead line on Chladni Ghost, legato notes over a longitude sweep
    dict(name="hands-dead-line", secs=4.0,
         values=dict(surface=3, lock=1, lon=lambda t: (0.25 + 0.2 * t) % 1.0,
                     bend_x=lambda t: 0.8 * np.sin(np.pi * t / 4.0), bend_y=lambda t: -0.5 * np.sin(np.pi * t / 2.0),
                     shear=lambda t: 0.3 * np.clip(t - 1.0, 0, 1),
                     het=lambda t: np.clip(t - 2.0, 0, 1), let_go=lambda t: (t >= 2.5).astype(float)),
         notes=[(0.0, 2.0, 48, 100), (1.5, 2.3, 55, 100)],
         gate=dict(exact_until=None)),
    # every surface for 0.8 s on 1:1 (each switch lands on a 64-sample boundary)
    dict(name="surfaces", secs=4.8,
         values=dict(lock=1, surface=lambda t: np.minimum(5, np.floor(t / 0.8)).astype(float)),
         notes=[(0.8 * k, 0.65, 50 + 2 * k, 100) for k in range(6)],
         gate=dict(exact_until=None)),
]
