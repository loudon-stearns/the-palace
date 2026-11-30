#!/usr/bin/env python3
"""Draw the Deep-Structure index as one page: a prism, fourteen beams out of it."""
import html, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, 'deep-structure-index.json')))
H = os.path.join(HERE, 'harvest.json'); harvest = json.load(open(H))
fams = json.load(open(os.path.join(HERE, 'families.json')))['families']
esc = html.escape

rows = []
for f, src in zip(d['families'], fams):
    best = max((harvest[r] for r in src['rows']), key=lambda h: h['spark'] or 0)
    rows.append(f'''
<section class="fam">
  <div class="beam" style="--w:{min(100, 12 + 11*f['finds'])}%"></div>
  <h2>{esc(f['id'])}{' <small>continues July’s <i>' + esc(f['seed']) + '</i></small>' if f['seed'] else ' <small class="new">new since July</small>'}</h2>
  <p class="gloss">{esc(f['gloss'])}</p>
  <p class="ents">{' · '.join(esc(e) for e in f['entries'])}</p>
  <p class="meta">{f['finds']} find{'s' if f['finds'] != 1 else ''} · {len(f['types'])} kinds of page ({', '.join(f['types'])}) · <b>{len(f['unsung_cross_community_pairs'])}</b> unlinked pairs to test</p>
  <blockquote>{esc(best['pattern'])} <cite>— {esc(' ↔ '.join(e.split(' — ')[0].split('/')[-1].removesuffix('.md') for e in best['entries']))}, spark {best['spark']}</cite></blockquote>
</section>''')

total = sum(len(f['unsung_cross_community_pairs']) for f in d['families'])
page = f'''<!doctype html><html data-theme="paper"><head><meta charset="utf-8">
<meta name="piece:size" content="auto">
<title>Swarm Weave — the Deep-Structure index, first cut</title>
<style>
:root{{--paper:#f0eee5;--ink:#1a1916;--fill:#dcd9ca;--red:#c8261a;--blue:#2a5c8a;--amber:#b7791f}}
body{{background:var(--paper);color:var(--ink);font:14px/1.5 ui-monospace,Menlo,monospace;margin:0;padding:32px;max-width:980px}}
h1{{font-size:20px;margin:0 0 4px}} .sub{{margin:0 0 24px;max-width:72ch}}
svg{{display:block;margin:8px 0 24px}}
.fam{{border-top:1px solid var(--ink);padding:12px 0 14px;position:relative}}
.beam{{height:3px;width:var(--w);background:var(--red);margin-bottom:8px}}
h2{{font-size:15px;margin:0}} small{{font-weight:normal;color:var(--blue)}} small.new{{color:var(--red)}}
.gloss{{margin:2px 0 6px}} .ents{{margin:0;color:#444}} .meta{{margin:4px 0;font-size:12px;color:var(--amber)}}
blockquote{{margin:6px 0 0 0;padding-left:12px;border-left:1px solid var(--fill);font-size:12px}} cite{{color:#555}}
.legend{{font-size:12px;border:1px solid var(--ink);padding:10px 12px;margin:18px 0}}
</style></head><body>
<h1>The Deep-Structure index — first cut</h1>
<p class="sub">Every pattern tag the September Weave’s workers left ({d['tags']} finds), read by Swarm Weave into {len(d['families'])} families. A family is one shape the palace keeps finding in different materials. Each holds pages of different kinds, so a room built from one family is cross-domain by construction. None of the {d['tags']} tags used July’s eight pattern names; the workers named their own.</p>
<svg viewBox="0 0 900 150" width="100%" aria-label="one light into a prism, fourteen beams out">
<line x1="0" y1="75" x2="300" y2="75" stroke="#1a1916" stroke-width="2"/>
<polygon points="300,20 380,130 220,130" fill="none" stroke="#1a1916" stroke-width="1.5" transform="translate(40,0)"/>
{''.join(f'<line x1="372" y1="75" x2="880" y2="{8+i*10}" stroke="{"#c8261a" if not s["seed"] else "#2a5c8a"}" stroke-width="{0.6+0.35*f["finds"]}"/>' for i,(f,s) in enumerate(zip(d['families'],fams)))}
<text x="0" y="66" font-family="monospace" font-size="11">one page, read whole</text>
<text x="900" y="146" text-anchor="end" font-family="monospace" font-size="11">red = new since July · blue = continues a July pattern · width = finds</text>
</svg>
{''.join(rows)}
<div class="legend">{total} unlinked pairs sit inside these families across graph communities. They are <b>candidates, not finds</b>: two pages that each rhymed with a third in the same shape. A Deep-Structure room would get one family and its pairs and test them with the bridge’s fidelity check (swap in another partner; if the reading holds, it was never this pair). Map: {esc(d['map'])}.</div>
</body></html>'''
open(os.path.join(HERE, 'Swarm Weave — Deep-Structure index.html'), 'w').write(page)
print('wrote the page')
