"""The glide as a closed loop: a planned command, a muscle that follows it, and an ear that hears late.

Pitch p (cents from the target) is moved by a muscle, modelled as the page's own spring
driven by a command u:      p'' + 2*zm*wm*p' + wm^2 * (p - u) = 0
The ear hears the pitch tau seconds late:   h(t) = p(t - tau)
The command is a plan plus a PID on what the ear hears:
      u = plan + Kp*e + Ki*integral(e) + Kd*de/dt
Two ears. A bare ear compares what it hears with the note:   e = 0 - h
An ear that knows its plan (expect=True) compares what it hears with what it meant to hear
at that moment, the spring's glide to the true note, heard tau late:   e = p_meant(t - tau) - h
With a perfect aim the second ear hears nothing wrong and the glide is the spring itself.
The plan is where the singer aims before hearing anything: 0 is the note itself, c0 is
staying put (an ear-only loop, which has to find the note by hearing alone).
With no ear (all gains 0) and plan = 0 the muscle is exactly the passive spring.
"""
import numpy as np

CR = 2000            # control rate, Hz
WM, ZM = 40.0, 1.0   # the muscle: a critical spring, 95% of the way in about 0.12 s

def run(c0=-700.0, plan=None, kp=0.0, ki=0.0, kd=0.0, tau=0.0, dur=2.3, wm=WM, zm=ZM, expect=False):
    if plan is None: plan = c0
    n = int(dur * CR); dt = 1.0 / CR; d = int(round(tau * CR))
    p = np.empty(n); p[0] = c0; v = 0.0; integ = 0.0; e_prev = None
    if expect:
        pm = run(c0=c0, plan=0.0, dur=dur, wm=wm, zm=zm)
    for i in range(n - 1):
        h = p[i - d] if i >= d else c0           # before the first sound reaches the ear, it hears the start
        e = ((pm[i - d] if i >= d else c0) - h) if expect else -h
        de = 0.0 if e_prev is None else (e - e_prev) / dt
        e_prev = e; integ += e * dt
        u = plan + kp * e + ki * integ + kd * de
        a = -2 * zm * wm * v - wm * wm * (p[i] - u)
        v += a * dt; p[i + 1] = p[i] + v * dt
    return p

def measure(p, c0=-700.0):
    t = np.arange(len(p)) / CR
    jump = abs(c0)
    over = float(max(p.max(), 0.0))
    # arrival: last time it is outside +-5% of the jump (35 cents for a fifth)
    out = np.nonzero(np.abs(p) > 0.05 * jump)[0]
    arrive = float(t[out[-1]]) if len(out) else 0.0
    if len(out) and out[-1] == len(p) - 1: arrive = float("inf")
    unstable = bool(np.abs(p[-int(0.3 * CR):]).max() > 0.5 * jump)
    return dict(overshoot=over, arrive=arrive, unstable=unstable, final=float(p[-1]))
