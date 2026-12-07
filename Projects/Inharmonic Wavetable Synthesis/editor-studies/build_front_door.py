"""Build the editor's front door: two Wavetable B editors on one page, and a matching test.

Draw the curve by hand, or pick a named physical family and turn its knob. Both
edit the same 24-partial line and play through the same voice. A hidden target
(one of four measured materials) is the test: match it by ear with each editor,
and the page logs how close you got and how long it took.

Reads ../trajectory-library, computes the Bessel and bar mode ratios here (no
scipy on this Mac), inlines everything, and writes front-door.html beside this
script. Also prints how close each family can get to each target at its best
setting, so the post can quote what the library can and can't reach.

    python3 build_front_door.py
"""
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(HERE, '..', 'trajectory-library')
NP = 24


def load(name):
    with open(os.path.join(LIB, name + '.wtb.json')) as f:
        return json.load(f)


# ---- Bessel zeros, by bisection on the integral form of J_m ----
def jm(m, x, steps=400):
    h = math.pi / steps
    s = 0.5 * (math.cos(0) + math.cos(m * math.pi - x * math.sin(math.pi)))
    for k in range(1, steps):
        t = k * h
        s += math.cos(m * t - x * math.sin(t))
    return s * h / math.pi


def jm_zeros(m, count):
    zs, x, step = [], 0.5, 0.05
    prev = jm(m, x)
    while len(zs) < count:
        nx = x + step
        cur = jm(m, nx)
        if prev * cur < 0:
            lo, hi = x, nx
            for _ in range(50):
                mid = 0.5 * (lo + hi)
                if jm(m, lo) * jm(m, mid) <= 0:
                    hi = mid
                else:
                    lo = mid
            zs.append(0.5 * (lo + hi))
        x, prev = nx, cur
    return zs


def bar_betas(count):
    # free-free bar: cos(b)cosh(b) = 1, roots near (2n+1)pi/2
    out = []
    for n in range(1, count + 1):
        lo, hi = (2 * n + 1) * math.pi / 2 - 0.3, (2 * n + 1) * math.pi / 2 + 0.3
        f = lambda b: math.cos(b) * math.cosh(b) - 1
        for _ in range(80):
            mid = 0.5 * (lo + hi)
            if f(lo) * f(mid) <= 0:
                hi = mid
            else:
                lo = mid
        out.append(0.5 * (lo + hi))
    return out


def rank_cents(ratios):
    return [round(1200 * math.log2(ratios[k] / (k + 1)), 1) if k < len(ratios) else None for k in range(NP)]


MEMBRANE = {str(m): [round(z / zs[0], 5) for z in zs] for m in (0, 1, 2) for zs in [jm_zeros(m, NP)]}
betas = bar_betas(NP)
BAR = [round((b / betas[0]) ** 2, 5) for b in betas]


def piano_target(name, label):
    d = load(name)
    return {'label': label, 'cents': [round(c, 1) for c in d['fit_curve_cents'][:NP]]}


def modal_target(name, label):
    d = load(name)
    return {'label': label, 'cents': rank_cents(d['mode_ratios'][:NP])}


TARGETS = [
    piano_target('piano-A2', 'a low piano string (A2)'),
    piano_target('piano-C6', 'a short treble piano string (C6)'),
    modal_target('vibraphone-C4', 'a vibraphone bar (C4), filed by rank'),
    modal_target('bell-brooklyn-C6', 'a small struck bell, filed by rank'),
]

DATA = {'np': NP, 'membrane': MEMBRANE, 'bar': BAR, 'targets': TARGETS}


# ---- the same families the page offers, for the best-fit table ----
def fam(name, p, depth=1.0, m='0'):
    out = []
    for i in range(NP):
        n = i + 1
        if name == 'string':
            c = 600 * math.log2(1 + p * n * n)
        elif name == 'log':
            c = 1200 * math.log2(1 + p * math.log(n))
        elif name == 'membrane':
            c = depth * 1200 * math.log2(MEMBRANE[m][i] / n)
        else:
            c = depth * 1200 * math.log2(BAR[i] / n)
        out.append(c)
    return out


def err(curve, target):
    pairs = [(c, t, 1 / (i + 1)) for i, (c, t) in enumerate(zip(curve, target)) if t is not None]
    w = sum(p[2] for p in pairs)
    return math.sqrt(sum(p[2] * (p[0] - p[1]) ** 2 for p in pairs) / w)


def best(name, target):
    if name == 'string':
        grid = [(0.012 * (k / 400) ** 2,) for k in range(401)]
        return min(err(fam('string', *g), target) for g in grid)
    if name == 'log':
        grid = [(-0.06 + 0.12 * k / 400,) for k in range(401)]
        return min(err(fam('log', *g), target) for g in grid)
    if name == 'membrane':
        return min(err(fam('membrane', 0, d / 100, m), target) for d in range(101) for m in ('0', '1', '2'))
    return min(err(fam('bar', 0, d / 100), target) for d in range(101))


if __name__ == '__main__':
    tpl = open(os.path.join(HERE, 'front-door.template.html')).read()
    out = tpl.replace('/*DATA*/null', json.dumps(DATA, separators=(',', ':')))
    open(os.path.join(HERE, 'front-door.html'), 'w').write(out)
    print('wrote front-door.html', len(out), 'bytes')
    print('J0 zero ratios', MEMBRANE['0'][:6])
    print('bar ratios    ', BAR[:6])
    print('\nbest a family can do on each target (weighted rms cents off):')
    for t in TARGETS:
        row = {f: round(best(f, t['cents'])) for f in ('string', 'log', 'membrane', 'bar')}
        flat = round(err([0] * NP, t['cents']))
        print(f"  {t['label']:<40} flat {flat:>5}  " + '  '.join(f'{k} {v:>5}' for k, v in row.items()))
