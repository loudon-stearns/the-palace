# summarize.py — reads wash.jsonl, prints the medians per stage and the paired 10-vs-170 counts; writes summary.json
import json, statistics as st
rows = [json.loads(l) for l in open('wash.jsonl')]
stages = ['3', '10', '25', '60', '110', '170', 'frosted']
def med(v):
    v = [x for x in v if x is not None]
    return round(st.median(v), 4) if v else None
out = {'stages': [], 'paired': {}}
for s in stages:
    r = [x for x in rows if x['stage'] == s]
    d = {'stage': s, 'n': len(r), 'threads': med([x['threads'] for x in r]), 'loops': med([x['loops'] for x in r]), 'thread_ms': med([x['thread_ms_median'] for x in r])}
    for ear in ['built', 'spore']:
        for k in ['t2k', 't24k', 'ned', 'dens50', 'dens200', 'ned_damped']:
            d[ear + '_' + k] = med([x[ear][k] for x in r])
        d[ear + '_never_ned'] = sum(1 for x in r if x[ear]['ned'] is None)
        d[ear + '_never_t24k'] = sum(1 for x in r if x[ear]['t24k'] is None)
    out['stages'].append(d)
by = {}
for x in rows: by.setdefault(x['seed'], {})[x['stage']] = x
for a, b in [('10', '170'), ('25', '170'), ('170', 'frosted')]:
    for ear in ['built', 'spore']:
        for k in ['t24k', 'ned', 'ned_damped']:
            sooner = later = same = 0
            for sd, v in by.items():
                p, q = v[a][ear][k], v[b][ear][k]
                if p is None or q is None: continue
                if q < p - 1e-9: sooner += 1
                elif q > p + 1e-9: later += 1
                else: same += 1
            out['paired'][f'{a}->{b} {ear} {k}'] = {'sooner': sooner, 'later': later, 'same': same}
json.dump(out, open('summary.json', 'w'), indent=1)
hdr = ['stage', 'threads', 'loops', 'thread_ms', 'built_t2k', 'built_t24k', 'built_ned', 'spore_t24k', 'spore_ned', 'built_ned_damped', 'built_dens50', 'built_never_ned']
print(' | '.join(hdr))
for d in out['stages']: print(' | '.join(str(d[h]) for h in hdr))
for k, v in out['paired'].items(): print(k, v)
