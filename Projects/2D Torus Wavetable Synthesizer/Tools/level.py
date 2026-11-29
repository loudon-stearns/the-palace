#!/usr/bin/env python3
"""
level.py
========

The exact gain for a sample-by-sample blend, so a crossfade between two
frames holds its level (power) on the straight line between the ends.

Blending a and b by t gives power

    P(t) = (1-t)^2 Pa + 2 t (1-t) C + t^2 Pb

where Pa, Pb are each frame's mean square and C is the mean of a*b. The gain

    g(t) = sqrt( ((1-t) Pa + t Pb) / P(t) )

puts the power back on the line. Three numbers per pair, worked out once.
Level here means power, not loudness as the ear weighs it. It does not cure
the thinner middle of a blend between unlike frames; only a per-harmonic
blend does that (the Wavetable Scanner's law).

This is the standard every level baton of 2026-11-19 carries; see
[[1D Wavetable Scanning]] § The morph is a 2D linear interpolation.
"""
from __future__ import annotations

import numpy as np


def pair_stats(a: np.ndarray, b: np.ndarray) -> tuple[float, float, float]:
    """(Pa, Pb, C) for two frames of any shape."""
    a = np.asarray(a, dtype=np.float64)
    b = np.asarray(b, dtype=np.float64)
    return float(np.mean(a * a)), float(np.mean(b * b)), float(np.mean(a * b))


def exact_gain(stats, t):
    """g(t) for a pair's (Pa, Pb, C); t a float or an array in [0, 1].
    Where the blend has no power at all (both frames silent) the gain is 1."""
    Pa, Pb, C = stats
    t = np.asarray(t, dtype=np.float64)
    line = (1 - t) * Pa + t * Pb
    P = (1 - t) ** 2 * Pa + 2 * t * (1 - t) * C + t ** 2 * Pb
    with np.errstate(divide="ignore", invalid="ignore"):
        g = np.sqrt(np.where(P > 1e-12, line / np.maximum(P, 1e-12), 1.0))
    return g if g.ndim else float(g)


def blend(a: np.ndarray, b: np.ndarray, t: float, level: bool = True) -> np.ndarray:
    """(1-t) a + t b, with the exact gain applied when `level`."""
    out = (1.0 - t) * a + t * b
    if level:
        out = out * exact_gain(pair_stats(a, b), t)
    return out
