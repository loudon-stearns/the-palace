# listen -- what to hear before Live opens anything: every Set that has a bounce, its level section by section, and what
# Loudon has said about it. The taste step's first move (agreed 2026-11-30): each Set ships with its bounce and this reading,
# he leaves one note, and `forge.mjs note` keeps it in taste-notes.json, which every later `build` reads back.
# A section is a scene of a stack (as the Arrangement lays them) and a bar of a kit or an instrument. Level is RMS in dBFS
# of the bounce, not LUFS and not Live's sound: a stack's bounce is scaled to peak at -1 dBFS with no Limiter, a kit's and
# an instrument's are at the Set's own levels. So compare sections within a Set; across Sets only the kits and the
# instrument share a scale.
#   python3 listen.py [workshop-folder]     writes listen.json and "Listening sheet — levels.svg" beside this file
import json, os, sys, glob, subprocess, numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..'))
PALACE = ROOT[:ROOT.index('/Projects/')]
def read(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-f', 'f32le', '-ac', '2', '-ar', '44100', '-'], check=True, capture_output=True).stdout, np.float32).reshape(-1, 2).astype(np.float64)
db = lambda x: 20 * np.log10(max(x, 1e-9))
notes = json.load(open(os.path.join(HERE, 'taste-notes.json'))) if os.path.exists(os.path.join(HERE, 'taste-notes.json')) else []

sets = []
for rp in sorted(glob.glob(os.path.join(ROOT, '**', '*.json'), recursive=True)):
    if '/samples/' in rp: continue
    try: r = json.load(open(rp))
    except Exception: continue
    if not isinstance(r, dict) or r.get('kind') not in ('kit', 'stack', 'instrument') or 'name' not in r: continue
    d = os.path.dirname(rp); wav = os.path.join(d, r['name'] + ' — sketch.wav'); als = os.path.join(d, r['name'] + '.als')
    if not os.path.exists(wav) or not os.path.exists(als): continue   # a recipe whose Set or bounce is gone (stack-v1-bent.json) has nothing to hear
    a = read(wav); SR = 44100; bar = 4 * 60 / r['tempo']
    if r['kind'] == 'stack': spans = [(s['name'], s.get('bars', 8)) for s in r['scenes']]
    else:   # a kit's pattern bars, then whatever rings past them as a tail, which is not counted as a section
        n = (r.get('pattern') or {}).get('bars') or max(1, int(round(len(a) / SR / bar)))
        spans = [(f'bar {i + 1}', 1) for i in range(n)] + ([('tail', len(a) / SR / bar - n)] if len(a) / SR / bar - n > 0.05 else [])
    secs, at = [], 0
    for name, bars in spans:
        x = a[int(at * bar * SR):int((at + bars) * bar * SR)]; at += bars
        if len(x): secs.append({'tail': name == 'tail', 'name': name, 'rms_db': round(db(np.sqrt(np.mean(x ** 2))), 1), 'peak_db': round(db(np.abs(x).max()), 1)})
    body = [x for x in secs if not x['tail']]; loud = max(x['rms_db'] for x in body)
    for s in secs: s['below_loudest'] = round(s['rms_db'] - loud, 1)
    rel = lambda p: os.path.relpath(p, PALACE)
    sets = [x for x in sets if x['set'] != rel(als) or os.path.getmtime(os.path.join(PALACE, x['recipe'])) > os.path.getmtime(rp)]   # two recipes, one Set: the newer one made it
    if any(x['set'] == rel(als) for x in sets): continue
    sets.append({'name': r['name'], 'kind': r['kind'], 'tempo': r['tempo'], 'key': r.get('key'), 'set': rel(als), 'recipe': rel(rp), 'bounce': rel(wav),
                 'seconds': round(len(a) / SR, 1), 'sections': secs, 'spread_db': round(loud - min(x['rms_db'] for x in body), 1),
                 'notes': [n for n in notes if n.get('set') == rel(als)]})
json.dump({'made': subprocess.run(['date', '+%Y-%m-%d'], capture_output=True, text=True).stdout.strip(), 'sets': sets}, open(os.path.join(HERE, 'listen.json'), 'w'), indent=1, ensure_ascii=False)

# the picture: one row per Set, one bar per section, its height the section's level against the Set's loudest; a section
# 6 dB or more under its Set's loudest is drawn red, since that is a fall a listener hears as the track going away
PAPER, INK, INK2, INK3, RULE, RED, FILL = '#f0eee5', '#1a1916', '#3a3a35', '#6a6862', '#b8b09a', '#c8261a', '#dcd9ca'
esc = lambda s: str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
W, LEFT, ROW, TOP, SPAN = 1200, 300, 92, 116, 18.0   # SPAN: the dB a full-height bar stands for
o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{TOP + ROW * len(sets) + 70}" viewBox="0 0 {W} {TOP + ROW * len(sets) + 70}" font-family="JetBrains Mono, Menlo, monospace">',
     f'<rect width="{W}" height="{TOP + ROW * len(sets) + 70}" fill="{PAPER}"/>',
     f'<text x="32" y="40" font-size="22" fill="{INK}">What to hear first: each Set\'s level, section by section</text>',
     f'<text x="32" y="66" font-size="13" fill="{INK3}">bar height = a section\'s RMS level against the loudest section of its own Set (top = loudest, floor = {SPAN:.0f} dB under)</text>',
     f'<text x="32" y="86" font-size="13" fill="{INK3}">red = 6 dB or more under: a place to listen, not a fault · dashed = a kit\'s ring-out past its pattern</text>']
for i, s in enumerate(sets):
    y0 = TOP + i * ROW; h = ROW - 34; n = len(s['sections']); bw = (W - LEFT - 40) / n
    o.append(f'<line x1="32" y1="{y0 + h + 6}" x2="{W - 32}" y2="{y0 + h + 6}" stroke="{RULE}" stroke-width="1"/>')
    o.append(f'<text x="32" y="{y0 + 18}" font-size="15" fill="{INK}">{esc(s["name"])}</text>')
    o.append(f'<text x="32" y="{y0 + 38}" font-size="12" fill="{INK3}">{s["kind"]} · {s["tempo"]} bpm{" · " + esc(s["key"]) if s["key"] else ""} · {s["seconds"]} s</text>')
    o.append(f'<text x="32" y="{y0 + 56}" font-size="12" fill="{INK2 if s["notes"] else RED}">{str(len(s["notes"])) + " note" + ("s" if len(s["notes"]) > 1 else "") if s["notes"] else "no note yet"}</text>')
    for j, sec in enumerate(s['sections']):
        f = max(0.04, 1 + sec['below_loudest'] / SPAN); bh = h * f; x = LEFT + j * bw
        o.append(f'<rect x="{x + 3:.1f}" y="{y0 + h + 6 - bh:.1f}" width="{bw - 6:.1f}" height="{bh:.1f}" fill="{PAPER if sec["tail"] else RED if sec["below_loudest"] <= -6 else FILL}" stroke="{INK3}" stroke-width="0.6"{' stroke-dasharray="3 3"' if sec["tail"] else ''}/>')
        lab = sec['name'] if len(sec['name']) * 6.6 < bw - 8 else sec['name'][:max(1, int((bw - 8) / 6.6) - 1)] + '…'
        o.append(f'<text x="{x + bw / 2:.1f}" y="{y0 + h + 22}" font-size="10" fill="{INK3}" text-anchor="middle">{esc(lab)}</text>')
        if sec['below_loudest'] <= -3 and not sec['tail']: o.append(f'<text x="{x + bw / 2:.1f}" y="{y0 + h + 6 - bh - 4:.1f}" font-size="10" fill="{RED if sec["below_loudest"] <= -6 else INK2}" text-anchor="middle">{sec["below_loudest"]:+.1f}</text>')
o.append(f'<text x="32" y="{TOP + ROW * len(sets) + 40}" font-size="11" fill="{INK3}">from listen.py over each Set\'s sketch bounce, {esc(json.load(open(os.path.join(HERE, "listen.json")))["made"])}. RMS of the bounce, not LUFS, not Live: stacks are scaled to -1 dBFS peak with no Limiter.</text>')
o.append('</svg>')
open(os.path.join(HERE, 'Listening sheet — levels.svg'), 'w').write('\n'.join(o))
for s in sets: print(f"{s['name']:<24} {s['kind']:<10} spread {s['spread_db']:>4} dB  " + '  '.join(f"{x['name']} {x['below_loudest']:+.1f}" for x in s['sections']) + f"   notes: {len(s['notes'])}")
