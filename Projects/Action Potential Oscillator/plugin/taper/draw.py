"""draw.py — coupling-before-after.svg from grid.tsv (before: K in 0..0.04) and
knob.tsv (now: the knob in 0..1). Crowd of 32, spread 0.1, other knobs at default."""
def load(f):
    g = {}
    for l in open(f):
        r = l.split('\t')
        if r[0] == '44100' and r[1] == '3' and r[2] == '0.1' and r[4] == '5' and r[5] == '1' and r[6] == '1.5':
            g.setdefault(r[3], []).append((float(r[8]), float(r[9])))
    return g
old, new = load('grid.tsv'), load('knob.tsv')
notes = [('33', 'A1 · 55 Hz', '#e0a040'), ('45', 'A2 · 110 Hz', '#e06a3a'), ('57', 'A3 · 220 Hz', '#5a9be0')]
W, H = 1200, 540; pw, ph = 500, 330; py = 120; px = [90, 650]
o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Helvetica, Arial, sans-serif">',
     f'<rect width="{W}" height="{H}" fill="#101418"/>',
     '<text x="30" y="40" fill="#ecebe4" font-size="21">The Coupling knob, before and now: how far the crowd agrees as you turn it</text>',
     '<text x="30" y="66" fill="#9a9a92" font-size="14">Crowd of 32 · Rate spread 0.1 · other knobs at default · measured in the engine: each point held 3 s, then read for 2 s</text>']
for i, t in enumerate(['before: 0 to 0.04 in even steps', 'now: 0 to 1, scaled to where this crowd locks']):
    x0 = px[i]
    o.append(f'<text x="{x0}" y="{py-14}" fill="#ecebe4" font-size="16">{t}</text>')
    o.append(f'<rect x="{x0}" y="{py}" width="{pw}" height="{ph}" fill="none" stroke="#444"/>')
    for k in range(0, 11, 2):
        X = x0 + pw * k / 10
        o.append(f'<line x1="{X}" y1="{py+ph}" x2="{X}" y2="{py+ph+5}" stroke="#666"/><text x="{X}" y="{py+ph+22}" fill="#aaa" font-size="12" text-anchor="middle">{k/10:.1f}</text>')
    for k in (0, 0.5, 1):
        o.append(f'<text x="{x0-8}" y="{py+ph*(1-k)+4}" fill="#aaa" font-size="12" text-anchor="end">{k:g}</text>')
    Y = py + ph * (1 - 0.85)
    o.append(f'<line x1="{x0}" y1="{Y}" x2="{x0+pw}" y2="{Y}" stroke="#777" stroke-dasharray="2 4"/><text x="{x0+6}" y="{Y-6}" fill="#999" font-size="12">locked</text>')
    o.append(f'<text x="{x0+pw/2}" y="{py+ph+46}" fill="#bbb" font-size="13" text-anchor="middle">how far the knob is turned</text>')
o.append(f'<text x="34" y="{py+ph/2}" fill="#bbb" font-size="13" transform="rotate(-90 34 {py+ph/2})" text-anchor="middle">agreement (0 scattered · 1 one tone)</text>')
X = px[1] + pw * 0.5
o.append(f'<line x1="{X}" y1="{py}" x2="{X}" y2="{py+ph}" stroke="#888" stroke-dasharray="5 4"/><text x="{X+6}" y="{py+ph-10}" fill="#aaa" font-size="12">0.5 · the edge of the lock</text>')
for n, lab, c in notes:
    for i, (src, scale) in enumerate(((old, 0.04), (new, 1.0))):
        v = sorted((K / scale, R) for K, R in src[n] if K / scale <= 1.0001)
        pts = ' '.join(f'{px[i]+pw*x:.1f},{py+ph*(1-R):.1f}' for x, R in v)
        o.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="2.6" stroke-linejoin="round"/>')
for j, (n, lab, c) in enumerate(notes):
    o.append(f'<rect x="{px[0]+340}" y="{py+228+j*24}" width="18" height="4" fill="{c}"/><text x="{px[0]+366}" y="{py+234+j*24}" fill="#ddd" font-size="13">{lab}</text>')
o.append(f'<text x="30" y="{H-20}" fill="#9a9a92" font-size="13">Before, A1 was locked a tenth of the way round, A2 a quarter, A3 most of the way, and A4 never. Now each one climbs through the middle of the knob.</text>')
o.append('</svg>')
open('coupling-before-after.svg', 'w').write('\n'.join(o))
