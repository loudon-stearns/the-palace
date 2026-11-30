#!/usr/bin/env python3
"""The Deep-Structure lens as rooms: one family per room, ready for a worker.

Reads deep-structure-index.json (index.py), harvest.json and families.json.
Each room carries the family's shape, the finds that named it, its pages, the
unlinked pairs inside it, and a handful of *probe* pages the harvest never
touched, drawn across graph communities. The worker's job has two halves:

  inside   — test each unlinked pair with the swap test (swap in a different
             partner; if the reading doesn't change, the find is fake)
  outside  — say which probes show the same shape, quoting both pages

The outside half is the real test of an index key. A family whose finds all
came from one September room may only be that room's mood; a shape that also
turns up in pages nobody tagged is a pattern the palace actually keeps.
So each room also records how concentrated its finds are in one origin room.
Read-only on canon; writes rooms.json beside itself.

  python3 "Projects/Swarm Weave/deep-structure/rooms.py" [--probes 6] [--seed 20261130] [--out rooms.json]
"""
import argparse, collections, glob, json, os, random, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
PROBE_TYPES = {'concept', 'project', 'practice', 'specialist', 'person', 'source'}

ap = argparse.ArgumentParser()
ap.add_argument('--probes', type=int, default=6)
ap.add_argument('--seed', type=int, default=20261130)
ap.add_argument('--out', default=os.path.join(HERE, 'rooms.json'))
args = ap.parse_args()

idx = json.load(open(os.path.join(HERE, 'deep-structure-index.json')))
harvest = json.load(open(os.path.join(HERE, 'harvest.json')))
fam = {f['id']: f for f in json.load(open(os.path.join(HERE, 'families.json')))['families']}
m = json.load(open(os.path.join(ROOT, idx['map'])))
node = {n['id']: n for n in m['nodes']}
tagged = {e for f in idx['families'] for e in f['entries']}
comm = {e: c for f in idx['families'] for e, c in f['entry_community'].items()}


def origin(path):
    return re.sub(r'^(child|elder|schema)__', '', path.split('/')[-1][:-5])


# probe pool: pages the harvest never touched, sorted by community via a fresh partition read
import subprocess, sys, tempfile
with tempfile.NamedTemporaryFile(suffix='.json') as t:
    subprocess.run([sys.executable, os.path.join(ROOT, '_ops/swarm/partition-palace.py'),
                    '--lens', 'community', '--demote-hubs', '15', '--out', t.name],
                   check=True, capture_output=True)
    allcomm = {mem: c['id'] for c in json.load(open(t.name))['clusters'] for mem in c['members']}
pool = collections.defaultdict(list)
for n in m['nodes']:
    if n['id'] not in tagged and n.get('type') in PROBE_TYPES and n['id'] in allcomm:
        pool[allcomm[n['id']]].append(n['id'])

rooms = []
for f in idx['families']:
    rows = fam[f['id']]['rows']
    origins = collections.Counter()
    for r in rows:
        for o in {origin(s) for s in harvest[r]['seen_in']} - {'synthesis-data'}:
            origins[o] += 1
    top = origins.most_common(1)[0] if origins else (None, 0)
    rng = random.Random(f"{args.seed}:{f['id']}")
    cs = sorted(pool)
    probes = []
    while len(probes) < args.probes and any(pool[c] for c in cs):
        for c in cs:
            left = [p for p in sorted(pool[c]) if p not in probes]
            if left and len(probes) < args.probes:
                probes.append(rng.choice(left))
    rooms.append({
        'family': f['id'], 'gloss': f['gloss'], 'continues_july': f['seed'],
        'finds': [{'pattern': harvest[r]['pattern'], 'entries': harvest[r]['entries'],
                   'structure': harvest[r]['structure']} for r in rows],
        'pages': {e: node[e]['path'] for e in f['entries']},
        'pairs': f['unsung_cross_community_pairs'],
        'probes': {p: node[p]['path'] for p in probes},
        'origin_rooms': dict(origins),
        'one_room_share': round(top[1] / len(rows), 2) if rows else 0,
        'one_room': top[0]})

json.dump({'map': idx['map'], 'seed': args.seed, 'rooms': rooms},
          open(args.out, 'w'), indent=1, ensure_ascii=False)
for r in rooms:
    print(f"{r['family']:38} pages {len(r['pages']):2}  pairs {len(r['pairs']):2}  "
          f"probes {len(r['probes'])}  from one room {r['one_room_share']:.0%} ({r['one_room']})")
