#!/usr/bin/env python3
"""Harvest every `deep_pattern` tag the 2026-09-24 Weave's workers left behind.

The 09-24 plan asked each worker to name, optionally, which recurring pattern a
find instances. This gathers those tags into one list, one row per distinct
find (same pattern text + same two entries = one find, however many copies of
the run's JSON carry it). Read-only; writes harvest.json beside itself.
"""
import glob, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
RUN = os.path.join(ROOT, '_ops/swarm/sessions/weave-2026-09-24')


def ends(o):
    a = o.get('tool') or o.get('source')
    b = o.get('thought') or o.get('target')
    return [x for x in (a, b) if x]


finds = {}
for f in sorted(glob.glob(os.path.join(RUN, '**/*.json'), recursive=True)):
    try:
        d = json.load(open(f))
    except Exception:
        continue
    stack = [d]
    while stack:
        o = stack.pop()
        if isinstance(o, dict):
            if o.get('deep_pattern'):
                pair = tuple(sorted(ends(o)))
                key = (' '.join(o['deep_pattern'].split()[:8]).lower(), pair)
                row = finds.setdefault(key, {
                    'pattern': o['deep_pattern'], 'entries': list(pair),
                    'spark': o.get('spark'), 'lens': o.get('lens') or ('bridge' if 'tool' in o else 'community'),
                    'structure': o.get('shared_structure') or o.get('rationale', ''),
                    'seen_in': []})
                row['seen_in'].append(os.path.relpath(f, RUN))
            stack.extend(o.values())
        elif isinstance(o, list):
            stack.extend(o)

rows = sorted(finds.values(), key=lambda r: (-(r['spark'] or 0), r['pattern']))
json.dump(rows, open(os.path.join(HERE, 'harvest.json'), 'w'), indent=1, ensure_ascii=False)
print(f'{len(rows)} finds tagged with a deep pattern')
