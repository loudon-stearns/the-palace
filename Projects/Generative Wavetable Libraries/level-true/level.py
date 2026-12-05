#!/usr/bin/env python3
"""
level.py — the exact gain, for this project's generators and packers.

Blending frames sample by sample loses level (power) wherever they disagree.
For two frames a, b blended by t the power is a parabola,

    P(t) = (1-t)^2 Pa + 2 t (1-t) C + t^2 Pb,     C = mean(a*b)

and the gain g(t) = sqrt(((1-t) Pa + t Pb) / P(t)) puts it back on the
straight line in power between the ends. For any weighted blend of many
frames (the Gaussian blur along Position) the same rule is

    g = sqrt( sum_i w_i P_i  /  w' G w ),         G_ij = mean(f_i * f_j)

Level here means power, not loudness as the ear weighs it. The gain does not
cure the thinner middle of a blend between unlike frames; only a
per-harmonic blend does that. This is the standard of the 2026-11-19 level
batons ([[1D Wavetable Scanning]] § The morph is a 2D linear interpolation);
the 2D Torus project keeps its own copy in its Tools/level.py.
"""
from __future__ import annotations

import numpy as np


def pair_stats(a, b):
    a = np.asarray(a, np.float64); b = np.asarray(b, np.float64)
    return float(np.mean(a * a)), float(np.mean(b * b)), float(np.mean(a * b))


def exact_gain(stats, t):
    Pa, Pb, C = stats
    t = np.asarray(t, np.float64)
    line = (1 - t) * Pa + t * Pb
    P = (1 - t) ** 2 * Pa + 2 * t * (1 - t) * C + t ** 2 * Pb
    with np.errstate(divide="ignore", invalid="ignore"):
        g = np.sqrt(np.where(P > 1e-12, line / np.maximum(P, 1e-12), 1.0))
    return g if g.ndim else float(g)


def blend(a, b, t, level=True):
    out = (1.0 - t) * a + t * b
    return out * exact_gain(pair_stats(a, b), t) if level else out


def weighted_gain(frames, w):
    """g for sum_i w_i f_i, so its power is sum_i w_i P_i."""
    f = np.asarray(frames, np.float64)
    w = np.asarray(w, np.float64)
    G = f @ f.T / f.shape[1]
    num = float(w @ np.diag(G))
    den = float(w @ G @ w)
    return float(np.sqrt(num / den)) if den > 1e-12 else 1.0


def lerp_dips_db(frames, n_t=33):
    """For each neighbouring pair, the deepest the host's plain crossfade
    falls below the straight line in power, in dB (0 = holds level)."""
    f = np.asarray(frames, np.float64)
    t = np.linspace(0, 1, n_t)
    out = []
    for a, b in zip(f[:-1], f[1:]):
        Pa, Pb, C = pair_stats(a, b)
        line = (1 - t) * Pa + t * Pb
        P = (1 - t) ** 2 * Pa + 2 * t * (1 - t) * C + t ** 2 * Pb
        with np.errstate(divide="ignore", invalid="ignore"):
            r = np.where(line > 1e-12, P / np.maximum(line, 1e-12), 1.0)
        out.append(10 * np.log10(max(float(r.min()), 1e-12)))
    return np.array(out)


def fill_frames(frames, cap=256):
    """Bake in-between frames with the exact gain, as many as the cap allows.

    A host lerps between neighbouring frames with no correction, so the gain
    has to be in the file. Between every pair of source frames, put m-1
    leveled in-between frames, m = floor((cap-1)/(n-1)); the source frames
    keep their places at every m-th frame. With m = 1 (a table already at the
    cap) nothing changes.
    """
    f = np.asarray(frames, np.float64)
    n = len(f)
    if n < 2:
        return f, 1
    m = max(1, (cap - 1) // (n - 1))
    if m == 1:
        return f, 1
    out = []
    for a, b in zip(f[:-1], f[1:]):
        st = pair_stats(a, b)
        for k in range(m):
            t = k / m
            out.append(((1 - t) * a + t * b) * exact_gain(st, t))
    out.append(f[-1])
    return np.array(out), m
