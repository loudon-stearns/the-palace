# Particle Synthesis · 2026-11-30 · the figure for core-check.mjs: the plugin core over the GPU page, and how far apart they are
import json, wave, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
r = json.load(open('core-check-2026-11-30.json'))
def rd(f):
    w = wave.open(f); x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float).reshape(-1, 2) / 32767; return x[:, 0]
g, c = rd('core-check-busy-gpu.wav'), rd('core-check-busy-plugin-core.wav')
c *= np.dot(g, c) / np.dot(c, c)   # the two files were each scaled to their own peak; put them back on one scale
fig, ax = plt.subplots(1, 2, figsize=(12, 4.2), gridspec_kw={'width_ratios': [1.2, 1]})
s = int(np.argmax(np.abs(g[48000:]))) + 48000 - 400; t = np.arange(1600) / 48
ax[0].plot(t, g[s:s+1600], color='#2b6cb0', lw=2.2, label='GPU page')
ax[0].plot(t, c[s:s+1600], color='#e07a2e', lw=0.9, label='plugin core (split chirp)')
ax[0].plot(t, g[s:s+1600] - c[s:s+1600] - 0.6 * np.abs(g).max(), color='#555', lw=0.8, label='difference (shifted down)')
ax[0].set_xlabel('ms'); ax[0].set_yticks([]); ax[0].legend(loc='upper right', fontsize=8, frameon=False)
ax[0].set_title('busy score, 256 grains, meetings on — left pickup, 33 ms', fontsize=10)
rows = [x for x in r['runs'] if x['copy'] in ('page CPU mirror (JS, 32-bit motion)', 'plugin core, split chirp (inline log, cosine)')]
lab = [f"{x['score']} · {'meet' if x['meetings_on'] else 'pass'}\n{'JS mirror' if 'JS' in x['copy'] else 'plugin core'}" for x in rows]
v = [-(x['resid_db_L'] + x['resid_db_R']) / 2 for x in rows]
ax[1].barh(range(len(v)), v, color=['#9aa' if 'JS' in l else '#e07a2e' for l in lab])
for i, x in enumerate(v): ax[1].text(x + 1, i, f'{x:.1f} dB below', va='center', fontsize=8)
ax[1].set_yticks(range(len(v))); ax[1].set_yticklabels(lab, fontsize=7.5); ax[1].invert_yaxis(); ax[1].set_xlim(0, 95)
ax[1].set_title('how far below the GPU sound the difference sits', fontsize=10)
for a in ax: [a.spines[k].set_visible(False) for k in ('top', 'right')]
fig.suptitle('The plugin core is the GPU page, to within float rounding — the gap with meetings on is every CPU copy, not the port', fontsize=11)
fig.tight_layout(); fig.savefig('core-check-2026-11-30.png', dpi=110)
