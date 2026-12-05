"""sketch.py — Transport Click: a click on every beat while the host plays.

The contract is the template's (template/reference/sketch.py), plus one keyword:

  render(v, sr, inputs=None, notes=(), playhead=None)
      playhead  the host's transport as the plugin hears it: a dict(sample,
                seconds, playing, bpm, numerator, denominator) at each block's
                first sample, handed over before that sample is computed. verify.py passes it only to a path that has
                one.

The loop is Algorithm.h's, line for line.
"""
import math

import numpy as np

JUMP = 1e-3
CLICK_SECS = 0.012


def render(v, sr, inputs=None, notes=(), playhead=None):
    bpm_v, level_v, accent_v = v["bpm"], v["level"], v["accent"]
    steps = len(bpm_v)
    out = np.zeros((1, steps))
    p_secs, p_env = np.zeros(steps), np.zeros(steps)
    decay = math.exp(-1.0 / (CLICK_SECS * sr))
    pos, playing, last_beat, bpm, per_bar = 0.0, False, -1.0, float(bpm_v[0]), 4
    env, cphase, cfreq = 0.0, 0.0, 1000.0
    calls = iter(playhead or ())
    call = next(calls, None)
    for i in range(steps):
        while call is not None and call["sample"] <= i:
            seconds, now_playing = call["seconds"], call["playing"]
            jumped = abs(seconds - pos) > JUMP
            started = now_playing and not playing
            pos, playing = seconds, now_playing
            per_bar = call["numerator"] if call["numerator"] > 0 else 4
            if jumped or started:
                last_beat = math.ceil(pos * bpm / 60.0) - 1.0
            call = next(calls, None)
        bpm = float(bpm_v[i])
        if playing:
            b = math.floor(pos * bpm / 60.0)
            if b > last_beat:
                last_beat = b
                env, cphase = 1.0, 0.0
                cfreq = 2000.0 if (accent_v[i] > 0.5 and math.fmod(b, float(per_bar)) == 0.0) else 1000.0
            pos += 1.0 / sr
        out[0, i] = 10.0 ** (level_v[i] / 20.0) * env * math.sin(2.0 * math.pi * cphase)
        cphase += cfreq / sr
        cphase -= math.floor(cphase)
        env *= decay
        p_secs[i], p_env[i] = pos, env
    return dict(out=out, probes={"seconds": p_secs, "env": p_env})
