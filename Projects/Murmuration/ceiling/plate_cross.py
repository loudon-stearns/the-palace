# One picture of the voice-ceiling climb in three browser engines: the worklet's mean audio load
# per rung, from each engine's own report. Run: python3 ceiling/plate_cross.py
import json, os
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
here = os.path.dirname(os.path.abspath(__file__))
runs = [('Chrome 156', 'ceiling-headless-chrome.json', '#e8a23a'), ('WebKit 26.4 (Safari engine)', 'ceiling-headless-webkit.json', '#5fb7e8'), ('Firefox 148', 'ceiling-headless-firefox.json', '#e8604a')]
fig, ax = plt.subplots(figsize=(10, 5.6), dpi=144); fig.patch.set_facecolor('#0d0f12'); ax.set_facecolor('#0d0f12')
for name, f, c in runs:
    r = json.load(open(os.path.join(here, f)))['report']
    N = [g['N'] for g in r['rungs']]; m = [100 * g['mean'] for g in r['rungs']]
    ax.plot(N, m, '-o', color=c, lw=2, ms=5, label=f"{name} — clean to {r['cleanUpTo']} birds")
    over = [g for g in r['rungs'] if g['reads'] == 'over']
    if over: ax.plot([over[0]['N']], [100 * over[0]['mean']], 'x', color=c, ms=12, mew=2.5)
ax.axhline(60, color='#888', ls='--', lw=1); ax.text(70, 62, 'clean line: mean load under 60%', color='#aaa', fontsize=9)
ax.axhline(100, color='#555', ls=':', lw=1); ax.text(70, 102, 'the whole audio budget', color='#777', fontsize=9)
ax.set_xlabel('birds in the flock (one grain voice each)', color='#ccc'); ax.set_ylabel('worklet mean load, % of each block', color='#ccc')
ax.set_title('Murmuration’s voice ceiling, three browser engines on one M1 Max (headless)', color='#eee', fontsize=12)
ax.tick_params(colors='#aaa'); [s.set_color('#444') for s in ax.spines.values()]
ax.legend(facecolor='#16191e', edgecolor='#333', labelcolor='#ddd', loc='upper left'); ax.set_ylim(0, 125)
fig.tight_layout(); fig.savefig(os.path.join(here, 'ceiling-three-engines.png'), facecolor=fig.get_facecolor())
