#!/usr/bin/env python3
"""The Deep-Structure lens, first cut: an index of entries by recurring pattern,
and the rooms it would hand the next Weave.

Reads harvest.json (the tags) and families.json (Swarm Weave's grouping of
them), the newest palace map, and the community partition. For each family it
lists its entries, how many graph communities they span (cross-domain by
construction, or not), and the pairs inside it that carry no typed link yet:
the unsung candidates a deep-structure room would be asked about.
Read-only on canon; writes deep-structure-index.json beside itself.

  python3 "Projects/Swarm Weave/deep-structure/index.py"
"""
import glob, itertools, json, os, re, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))

harvest = json.load(open(os.path.join(HERE, 'harvest.json')))
fam = json.load(open(os.path.join(HERE, 'families.json')))
mpath = sorted(glob.glob(os.path.join(ROOT, '_ops/maps/palace-map-full-*.json')))[-1]
m = json.load(open(mpath))
ids = {n['id'] for n in m['nodes']}
types = {n['id']: n.get('type', '?') for n in m['nodes']}
linked = {frozenset((e['source'], e['target'])) for e in m['edges']}

with tempfile.NamedTemporaryFile(suffix='.json') as t:
    subprocess.run([sys.executable, os.path.join(ROOT, '_ops/swarm/partition-palace.py'),
                    '--lens', 'community', '--demote-hubs', '15', '--out', t.name],
                   check=True, capture_output=True)
    comm = {mem: c['id'] for c in json.load(open(t.name))['clusters'] for mem in c['members']}


def norm(s):
    s = re.split(r'\s+—\s+["“(]|\s+\(', s)[0]          # drop a quoted line or an aside
    s = s.split('/')[-1]
    s = re.sub(r'\.md$', '', s).strip()
    return s


seen_rows = set()
out = []
for f in fam['families']:
    ents, unknown = [], []
    for r in f['rows']:
        seen_rows.add(r)
        for e in harvest[r]['entries']:
            n = norm(e)
            if n in ids:
                if n not in ents:
                    ents.append(n)
            elif n.lower() not in ('none', '') and n not in unknown:
                unknown.append(n)
    found = {frozenset(map(norm, harvest[r]['entries'])) for r in f['rows']}
    unsung = []
    for a, b in itertools.combinations(sorted(ents), 2):
        if frozenset((a, b)) in linked or frozenset((a, b)) in found:
            continue
        if comm.get(a) != comm.get(b):
            unsung.append([a, b])
    out.append({**{k: f[k] for k in ('id', 'seed', 'gloss')},
                'finds': len(f['rows']), 'entries': ents,
                'communities': sorted({comm.get(e, '?') for e in ents}),
                'types': sorted({types[e] for e in ents}),
                'entry_community': {e: comm.get(e, '?') for e in ents},
                'unsung_cross_community_pairs': unsung, 'not_on_map': unknown})

missing = sorted(set(range(len(harvest))) - seen_rows - set(fam['not_a_pattern']))
res = {'map': os.path.relpath(mpath, ROOT), 'tags': len(harvest),
       'tags_using_a_july_name': sum(1 for h in harvest if any(
           s in h['pattern'].lower() for s in [x['seed'] for x in fam['families'] if x['seed']])),
       'unassigned_rows': missing, 'families': out}
json.dump(res, open(os.path.join(HERE, 'deep-structure-index.json'), 'w'), indent=1, ensure_ascii=False)
for f in out:
    print(f"{f['id']:38} finds {f['finds']:2}  entries {len(f['entries']):2}  "
          f"communities {len(f['communities'])}  unsung {len(f['unsung_cross_community_pairs']):2}"
          + (f"  off-map {f['not_on_map']}" if f['not_on_map'] else ''))
print('unassigned rows:', missing, '| tags using a July name:', res['tags_using_a_july_name'])
