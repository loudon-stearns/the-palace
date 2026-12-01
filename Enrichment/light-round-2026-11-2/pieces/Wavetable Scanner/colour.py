# colour.py: two measures of how bright each ridge's colour is, from the hex the instrument set (out/measure.json).
#   python3 colour.py   → v2/colour.json
# luma_encoded: 0.2126 R' + 0.7152 G' + 0.0722 B' on the sRGB-encoded values (what render.mjs called "luminance").
# relative_luminance: the same weights on linear values (IEC 61966-2-1 decoding), the WCAG / CIE Y sense.
import json
def lin(c): return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
rows = []
for r in json.load(open('out/measure.json'))['ridges']:
    h = r['colour'].lstrip('#'); R, G, B = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    rows.append({'frame': r['index'] + 1, 'colour': r['colour'],
                 'luma_encoded': round(0.2126 * R + 0.7152 * G + 0.0722 * B, 3),
                 'relative_luminance': round(0.2126 * lin(R) + 0.7152 * lin(G) + 0.0722 * lin(B), 3)})
json.dump({'frames': rows}, open('v2/colour.json', 'w'), indent=1); print(json.dumps(rows))
