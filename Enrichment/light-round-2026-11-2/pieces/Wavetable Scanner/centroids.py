# centroids.py: spectral centroid of each frame of the table as the page decoded it (out/table.json),
# in harmonics (bin k of a 1024-sample cycle is harmonic k), to test the table label's "dull → bright".
#   python3 centroids.py   → out/centroids.json
import json, numpy as np
t = json.load(open('out/table.json')); s = np.array(t['samples'], dtype=np.float64).reshape(t['frames'], 1024)
rows = []
for i, f in enumerate(s):
    mag = np.abs(np.fft.rfft(f - f.mean()))[1:]; k = np.arange(1, len(mag) + 1)
    rows.append({'frame': i + 1, 'name': t['frameNames'][i], 'centroid_harmonic': round(float((k * mag).sum() / mag.sum()), 3)})
c = [r['centroid_harmonic'] for r in rows]
out = {'source': 'out/table.json (the Sketch, table index 2)', 'weighting': 'FFT magnitude, DC removed', 'frames': rows,
       'rising_every_step': all(b > a for a, b in zip(c, c[1:]))}
json.dump(out, open('out/centroids.json', 'w'), indent=1); print(json.dumps(out, indent=1))
