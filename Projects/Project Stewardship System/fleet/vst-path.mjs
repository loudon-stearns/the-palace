#!/usr/bin/env node
// The VST path reading: where each of the nine stewards Loudon moved to the
// VST Template on 2026-10-21 stands on the way to "a plugin he has played in
// Live". Read-only outside this folder. Writes vst-path.json and
// "VST Path — play sheet.html" beside it.
//
// Run from the palace root: node "Projects/Project Stewardship System/fleet/vst-path.mjs"
//
// What it can see from disk: the plugin's identity (plugin.json), whether its
// last full check passed (plugin/out/report.json), whether it is installed in
// the user plug-in folders and whether that install is older than the newest
// build, any Live Set the steward wrote (plugin/live/*.als), the open asks on
// the board, and the rough notes its scroll's Now keeps repeating.
// What it cannot see: whether Loudon played it. That is the HEARD list below,
// one board message id each, added by hand when his verdict lands.

import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(HERE, '../../..');
const PROJECTS = path.join(ROOT, 'Projects');
const BOARD = path.join(ROOT, '_ops/swarm/persistent/blackboard.jsonl');
const PLUGINS = path.join(os.homedir(), 'Library/Audio/Plug-Ins');

const NINE = [
  'Shepard Tone Synthesizer', 'Slime Mold Delay', 'Neural Granular Synthesis',
  'Action Potential Oscillator', '2D Torus Wavetable Synthesizer', 'Blood Compressor',
  'Bayesian Granular Synthesizer', 'Crystal Synthesizer', 'Retrospective Delay',
];

// Loudon's own verdicts from playing the plugin in Live, by board id.
const HEARD = {
  'Shepard Tone Synthesizer': { re: 'shepard-steward-034', date: '2026-11-17',
    words: 'SOUNDS-RIGHT — it climbs forever and both breaks read' },
};

const readJson = (p) => { try { return JSON.parse(fs.readFileSync(p, 'utf8')); } catch { return null; } };
const mtime = (p) => { try { return fs.statSync(p).mtime; } catch { return null; } };
const day = (d) => (d ? d.toISOString().slice(0, 10) : null);

function newestIn(dir) {
  let best = null;
  const walk = (d, depth) => {
    let ents; try { ents = fs.readdirSync(d, { withFileTypes: true }); } catch { return; }
    for (const e of ents) {
      const p = path.join(d, e.name);
      if (e.isDirectory() && depth < 6) walk(p, depth + 1);
      else if (e.isFile()) { const t = mtime(p); if (t && (!best || t > best)) best = t; }
    }
  };
  walk(dir, 0);
  return best;
}

function boardAsks() {
  const asks = new Map(); const answered = new Set();
  if (!fs.existsSync(BOARD)) return { asks, answered };
  for (const line of fs.readFileSync(BOARD, 'utf8').split('\n')) {
    let m; try { m = JSON.parse(line); } catch { continue; }
    if (m.type === 'RESOURCE_REQUEST' && NINE.includes(m.from)) asks.set(m.request_id || m.id, m);
    if (m.re && (m.type === 'RESOURCE_GRANT' || m.type === 'RESOURCE_DENY')) answered.add(m.re);
  }
  return { asks, answered };
}

function roughNotes(scrollText) {
  const now = scrollText.split('<!-- scroll:now:end')[0];
  return [...now.matchAll(/\*\*rough since cycle (\d+):\*\* (.+?) _\(in (\d+) notes/g)]
    .map(([, since, text, n]) => ({ since: +since, text: text.trim(), notes: +n }));
}

const { asks, answered } = boardAsks();
const rows = NINE.map((page) => {
  const bundle = path.join(PROJECTS, page);
  const plug = path.join(bundle, 'plugin');
  const pj = readJson(path.join(plug, 'plugin.json')) || {};
  const report = readJson(path.join(plug, 'out/report.json'));
  const name = pj.name || null;
  const vst3 = name && path.join(PLUGINS, 'VST3', `${name}.vst3`);
  const binary = vst3 && path.join(vst3, 'Contents/MacOS', name);
  const installed = binary ? mtime(binary) : null;
  const au = name ? fs.existsSync(path.join(PLUGINS, 'Components', `${name}.component`)) : false;
  const built = pj.target ? mtime(path.join(plug, 'build', `${pj.target}_artefacts/Release/VST3/${name}.vst3/Contents/MacOS/${name}`)) : null;
  const liveDir = path.join(plug, 'live');
  const sets = fs.existsSync(liveDir) ? fs.readdirSync(liveDir).filter((f) => f.endsWith('.als'))
    .map((f) => path.relative(ROOT, path.join(liveDir, f))) : [];
  const scrollPath = path.join(bundle, `${page} — scroll.md`);
  const scroll = fs.existsSync(scrollPath) ? fs.readFileSync(scrollPath, 'utf8') : '';
  const stage = (scroll.match(/\*\*Stage:\*\* (\w+)/) || [])[1] || null;
  const lastRan = (scroll.match(/last ran (\d{4}-\d{2}-\d{2})/) || [])[1] || null;
  const open = [...asks.values()].filter((m) => m.from === page && !answered.has(m.request_id || m.id))
    .map((m) => ({ id: m.request_id || m.id, ts: m.ts.slice(0, 10),
      headline: m.payload?.headline || m.payload?.decision_topic || m.payload?.resource || '' }));
  const heard = HEARD[page] || null;
  const rung = heard ? 'played in Live'
    : installed && report?.passed ? 'installed, every check passes'
    : built ? 'built, not installed'
    : name ? 'named, not built' : 'no plugin yet';
  return {
    page, plugin: name, kind: pj.kind || null, version: pj.version || null, stage, last_ran: lastRan,
    checks_passed: report ? !!report.passed : null, check_paths: report?.paths?.length ?? null,
    installed: day(installed), au, built: day(built),
    install_older_than_build: !!(installed && built && built - installed > 60_000),
    live_sets: sets, heard, rung, open_asks: open,
    live_rough: roughNotes(scroll).filter((r) => /Live|listen|heard|played/i.test(r.text)),
  };
});

const summary = {
  generated: new Date().toISOString(),
  played_in_live: rows.filter((r) => r.heard).length,
  installed_passing: rows.filter((r) => r.installed && r.checks_passed).length,
  with_live_set: rows.filter((r) => r.live_sets.length).length,
  stale_installs: rows.filter((r) => r.install_older_than_build).map((r) => r.plugin),
  open_asks: rows.reduce((n, r) => n + r.open_asks.length, 0),
};
fs.writeFileSync(path.join(HERE, 'vst-path.json'), JSON.stringify({ summary, rows }, null, 2) + '\n');

// ---- the play sheet ----
const esc = (s) => String(s ?? '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const order = { 'played in Live': 0, 'installed, every check passes': 1, 'built, not installed': 2, 'named, not built': 3, 'no plugin yet': 4 };
const sorted = [...rows].sort((a, b) => order[a.rung] - order[b.rung] || (b.live_sets.length - a.live_sets.length));
const card = (r) => `
<article class="card ${r.heard ? 'heard' : ''}">
  <header><h2>${esc(r.plugin || r.page)}</h2><span class="kind">${esc(r.kind || '')} · v${esc(r.version || '–')}</span></header>
  <p class="page">${esc(r.page)} · ${esc(r.stage || '')} · last ran ${esc(r.last_ran || '–')}</p>
  <p class="rung">${esc(r.rung)}</p>
  <ul class="facts">
    <li>checks: ${r.checks_passed == null ? 'no full run on disk' : r.checks_passed ? `pass (${r.check_paths} paths against its sketch)` : 'FAIL'}</li>
    <li>installed: ${r.installed ? `VST3 ${r.installed}${r.au ? ' + AU' : ''}` : 'no'}${r.install_older_than_build ? ` <b>— older than its build of ${esc(r.built)}; run ./plugin.sh install</b>` : ''}</li>
    ${r.heard ? `<li class="verdict">you, ${esc(r.heard.date)}: “${esc(r.heard.words)}”</li>` : ''}
  </ul>
  ${r.live_sets.map((s) => `<a class="go" href="open:${esc(s)}">Open the steward's Set in Live 12</a>`).join('')}
  ${!r.live_sets.length && r.installed ? `<p class="how">No Set yet: in Live, drop <i>${esc(r.plugin)}</i> from the browser onto a ${r.kind === 'effect' ? 'track with audio' : 'MIDI track'}.</p>` : ''}
  ${r.open_asks.length ? `<p class="asks">${r.open_asks.length} ask waiting: ${r.open_asks.map((a) => esc(a.headline)).join(' · ')}</p>` : ''}
</article>`;

const html = `<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>VST Path — play sheet</title>
<style>
:root{--bg:#0a0a0f;--e1:#12121a;--b:#4a4a5e;--f1:#e8e8f0;--f2:#c8c8d8;--f3:#8a8aa0;--a:#e8b84a;--ok:#4fae3e;
--sans:'Manrope',system-ui,-apple-system,Helvetica,sans-serif;--serif:'Cormorant Garamond',Georgia,serif;--mono:'JetBrains Mono',ui-monospace,Menlo,monospace}
@media (prefers-color-scheme: light){:root{--bg:#f0eee5;--e1:#e6e3d7;--b:#b8b09a;--f1:#1a1916;--f2:#3a3a35;--f3:#6a6862;--a:#c8261a;--ok:#3a7d2c}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--f1);font:15px/1.5 var(--sans);padding:32px clamp(16px,4vw,48px)}
h1{font:300 clamp(28px,4vw,40px)/1.1 var(--serif);margin:0 0 8px}.lede{color:var(--f2);max-width:62ch;margin:0 0 24px}
.tally{display:flex;gap:28px;flex-wrap:wrap;margin:0 0 28px;font-family:var(--mono);color:var(--f3)}.tally b{display:block;font:500 30px var(--mono);color:var(--f1)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:14px}
.card{background:var(--e1);border:1px solid var(--b);border-radius:4px;padding:16px 18px}.card.heard{border-color:var(--ok)}
.card header{display:flex;justify-content:space-between;align-items:baseline;gap:8px}.card h2{font:500 20px var(--serif);margin:0}
.kind,.page{font:12px var(--mono);color:var(--f3)}.page{margin:2px 0 10px}
.rung{font-weight:700;margin:0 0 6px}.heard .rung{color:var(--ok)}
.facts{list-style:none;padding:0;margin:0 0 12px;color:var(--f2);font-size:13px}.facts b{color:var(--a);font-weight:500}.verdict{color:var(--ok)}
.go{display:inline-block;border:1px solid var(--a);color:var(--a);padding:6px 10px;border-radius:2px;text-decoration:none;font-size:13px}
.how,.asks{font-size:13px;color:var(--f3);margin:8px 0 0}footer{margin-top:28px;font:12px var(--mono);color:var(--f3)}
</style></head><body>
<h1>The VST path — play sheet</h1>
<p class="lede">On 21 October you moved nine stewards to the VST Template: each is to become a plugin you can play in Live. That move is done when you have played all nine. This sheet says which are ready for your hands, nearest first.</p>
<div class="tally"><span><b>${summary.played_in_live}/9</b>played in Live</span><span><b>${summary.installed_passing}/9</b>installed, every check passing</span><span><b>${summary.with_live_set}</b>with a Set ready to open</span><span><b>${summary.open_asks}</b>asks waiting on you</span></div>
<div class="grid">${sorted.map(card).join('')}</div>
<footer>Generated ${esc(summary.generated)} by fleet/vst-path.mjs from plugin.json, the last check report, the plug-in folders, the board and each scroll.</footer>
</body></html>
`;
fs.writeFileSync(path.join(HERE, 'VST Path — play sheet.html'), html);
console.log(JSON.stringify(summary, null, 2));
for (const r of rows) console.log(`${r.rung.padEnd(30)} ${r.plugin || r.page}${r.install_older_than_build ? '  (install older than build)' : ''}`);
