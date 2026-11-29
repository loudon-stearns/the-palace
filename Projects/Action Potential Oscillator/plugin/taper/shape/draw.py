"""draw.py — coupling-edge-by-shape.svg from edge.tsv (before the rise-share term)
and edge-after.tsv (with it): the knob where the crowd half-locks, by spike shape."""
def load(f):
    d = {}
    for l in open(f):
        n, p, v, e = l.split('\t')[:4]
        d.setdefault(p, {}).setdefault(n, []).append((float(v), float(e)))
    return d
b, a = load('edge.tsv'), load('edge-after.tsv')
notes = [('33', 'A1 · 55 Hz', '#e0a040'), ('45', 'A2 · 110 Hz', '#e06a3a'), ('57', 'A3 · 220 Hz', '#5a9be0')]
W, H = 1260, 500; pw, ph, py = 340, 300, 110; px = [80, 490, 900]
def Y(e): return py + ph * (0.7 - e) / 0.5
o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Helvetica, Arial, sans-serif">',
     f'<rect width="{W}" height="{H}" fill="#101418"/>',
     '<text x="30" y="40" fill="#ecebe4" font-size="21">Where Coupling locks the crowd, as the spike changes shape</text>',
     '<text x="30" y="66" fill="#9a9a92" font-size="14">The knob is meant to reach the edge of the lock at 0.5. The green band is 0.4 to 0.6.</text>']
titles = ['Na rise share, before', 'Na rise share, now', 'the other four, now']
for k, x0 in enumerate(px):
    o.append(f'<rect x="{x0}" y="{Y(0.6):.1f}" width="{pw}" height="{Y(0.4)-Y(0.6):.1f}" fill="#2a6a3a" opacity="0.35"/>')
    o.append(f'<line x1="{x0}" x2="{x0+pw}" y1="{Y(0.5):.1f}" y2="{Y(0.5):.1f}" stroke="#5c6" stroke-dasharray="4 4"/>')
    o.append(f'<rect x="{x0}" y="{py}" width="{pw}" height="{ph}" fill="none" stroke="#444"/>')
    o.append(f'<text x="{x0}" y="{py-12}" fill="#ecebe4" font-size="16">{titles[k]}</text>')
    for e in (0.2, 0.3, 0.4, 0.5, 0.6, 0.7):
        o.append(f'<text x="{x0-8}" y="{Y(e)+4:.1f}" fill="#9a9a92" font-size="11" text-anchor="end">{e:.1f}</text>')
    if k < 2:
        d = b if k == 0 else a
        for n, lab, c in notes:
            pts = sorted(d['rise'][n] + [(0.3, d['none'][n][0][1])])
            P = [(x0 + pw * (v - 0.0) / 1.0, Y(e)) for v, e in pts]
            o.append('<polyline fill="none" stroke="%s" stroke-width="2" points="%s"/>' % (c, ' '.join(f'{x:.1f},{y:.1f}' for x, y in P)))
            o += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.5" fill="{c}"/>' for x, y in P]
        for v in (0.05, 0.3, 0.5, 0.8, 0.95):
            o.append(f'<text x="{x0+pw*v:.1f}" y="{py+ph+18}" fill="#9a9a92" font-size="11" text-anchor="middle">{v:g}</text>')
    else:
        for i, (q, lab) in enumerate([('peak', 'Spike peak'), ('gating', 'Gating'), ('hyp', 'Undershoot'), ('damp', 'Recovery damping')]):
            cx = x0 + pw * (i + 0.5) / 4
            for j, (n, _, c) in enumerate(notes):
                for _, e in a[q][n]:
                    o.append(f'<circle cx="{cx+(j-1)*12:.1f}" cy="{Y(e):.1f}" r="3.5" fill="{c}"/>')
            o.append(f'<text x="{cx:.1f}" y="{py+ph+18}" fill="#9a9a92" font-size="11" text-anchor="middle">{lab}</text>')
for j, (n, lab, c) in enumerate(notes):
    o.append(f'<rect x="{px[0]+10+j*120}" y="{py+ph+36}" width="18" height="4" fill="{c}"/><text x="{px[0]+34+j*120}" y="{py+ph+42}" fill="#ddd" font-size="13">{lab}</text>')
o.append(f'<text x="30" y="{H-20}" fill="#9a9a92" font-size="13">Before, a short sodium rise locked the crowd at a quarter turn and a long one past two thirds. Now every shape crosses between 0.40 and 0.53.</text>')
o.append('</svg>')
open('coupling-edge-by-shape.svg', 'w').write('\n'.join(o))
