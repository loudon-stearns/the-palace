# figure.py — the wash picture, from curves.jsonl and summary.json. Run from the palace root or here.
import json, os, numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.abspath(os.path.join(here, '../../../..'))
plt.style.use(os.path.join(root, 'Shop/Matplotlib/palace.mplstyle'))
cur = [json.loads(l) for l in open(os.path.join(here, 'curves.jsonl'))]
summ = json.load(open(os.path.join(here, 'summary.json')))
stages = ['3', '10', '25', '60', '170', 'frosted']
names = {'3': 'newborn, 3', '10': '10 threads, no loop', '25': '25, loops forming', '60': '60', '170': '170, full', 'frosted': 'frosted, 123'}
fig, (a, b) = plt.subplots(1, 2, figsize=(12, 4.8), gridspec_kw={'width_ratios': [1.6, 1]})
t = np.arange(60) * 10 + 5
for s in stages:
    D = np.array([c['dens'][:60] for c in cur if c['stage'] == s], float)
    a.plot(t, np.median(D, 0) / 1000, label=names[s], lw=2 if s in ('10', '25', '170') else 1.2)
a.axhline(24, ls='--', lw=0.8, color='0.5'); a.text(598, 25, 'half the samples carry an echo', ha='right', va='bottom', fontsize=8, color='0.5')
a.annotate('no loop yet: every echo is an out-and-back trip,\nso it lands on an even sample. Half the slots stay empty.', xy=(330, 24), xytext=(250, 31), fontsize=8, color='0.75', arrowprops=dict(arrowstyle='->', color='0.6', lw=0.8))
a.set_xlabel('ms after the click'); a.set_ylabel('echoes a second (thousands)'); a.set_xlim(0, 600); a.set_ylim(0, 50)
a.set_title('How fast the echoes thicken (median of 12 colonies, damping off)', fontsize=10, loc='left'); a.legend(fontsize=8, loc='lower right')
rt = {'3': 0.40, '10': 0.92, '25': 1.34, '60': 1.79, '110': 2.06, '170': 2.22, 'frosted': 2.66}   # the piece check's medians
st = [d for d in summ['stages'] if d['stage'] != '3']
x = np.arange(len(st)); lab = [d['stage'] for d in st]
b.bar(x - 0.2, [d['built_t24k'] for d in st], 0.4, label='time to half-dense, s')
b.bar(x + 0.2, [rt[d['stage']] for d in st], 0.4, label='RT60, s (piece check)')
b.set_xticks(x, lab); b.set_xlabel('threads'); b.set_title('The tail grows; its start stops thickening', fontsize=10, loc='left'); b.legend(fontsize=8, loc='upper left')
for i, d in enumerate(st): b.text(i - 0.2, d['built_t24k'] + 0.04, f"{d['built_t24k']*1000:.0f}", ha='center', fontsize=7)
fig.tight_layout(); fig.savefig(os.path.join(here, 'wash.png'), dpi=150); fig.savefig(os.path.join(here, 'wash.svg'))
