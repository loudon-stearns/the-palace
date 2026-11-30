#!/usr/bin/env python3
"""Check every quote a room worker returned against the page files.

  python3 check-quotes.py verdict-*.json
Prints each quote that is not found verbatim (after flattening whitespace and
markdown emphasis) in the page it was attributed to. Read-only.
"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..', '..'))
def flat(s): return re.sub(r'\s+', ' ', re.sub(r'[*_`\\]', '', s)).strip()
for vf in sys.argv[1:]:
    v = json.load(open(vf))
    room = json.load(open(vf.replace('verdict-', 'room-')))
    paths = {**room.get('pages', {}), **room.get('probes', {}), **room.get('reference', {})}
    text = {k: flat(open(os.path.join(ROOT, p)).read()) for k, p in paths.items()}
    def look(page, q, where):
        if not q: return 0
        if page not in text: print(f'  ? {where}: {page} not in room'); return 1
        if flat(q) not in text[page]: print(f'  MISSING {where}: {page}: {q[:80]}'); return 1
        return 0
    n = bad = 0
    for p in v['pairs']:
        for side in 'ab':
            q = p.get('quote_' + side); n += bool(q); bad += look(p[side], q, 'pair')
    for p in v['probes']:
        q = p.get('quote'); n += bool(q); bad += look(p['page'], q, 'probe')
    print(f'{os.path.basename(vf)}: {n - bad} of {n} quotes found')
