// probe.mjs - the tool question, settled by measuring: can Tone.js play this flute (at once, looped, filtered),
// or does it take plain Web Audio? Serves this workshop over http, opens probe.html in headless Chromium,
// and writes probe.measured.json.   node probe/probe.mjs
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http';
import { fileURLToPath, pathToFileURL } from 'node:url';
const HERE = path.dirname(fileURLToPath(import.meta.url)), W = path.dirname(HERE);
const ROOT = process.env.SHOP_PALACE || path.resolve(W, '../../../..');
const { chromium } = await import(pathToFileURL(path.join(ROOT, '_ops/stigmergy/app/node_modules/playwright/index.mjs')));
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.flac': 'audio/flac', '.mp3': 'audio/mpeg' };
const srv = http.createServer((req, res) => { const p = path.join(W, decodeURIComponent(req.url.split('?')[0])); if (!p.startsWith(W) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { res.writeHead(404); return res.end(); } res.writeHead(200, { 'Content-Type': TYPES[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(res); });
await new Promise((ok) => srv.listen(0, '127.0.0.1', ok));
const browser = await chromium.launch(); const page = await browser.newPage(); const errs = [];
page.on('pageerror', (e) => errs.push(e.message)); page.on('console', (m) => { if (m.type() === 'error') errs.push(m.text()); });
await page.goto(`http://127.0.0.1:${srv.address().port}/probe/probe.html`); await page.click('#go');
const out = { checked: new Date().toISOString(), chromium: browser.version(), how: 'headless Chromium; latency on the audio clock from the call to the first sample above -80 dBFS, 8 presses each, A4; loops from 10 s holds rendered offline at full breath' };
out.context = await page.evaluate(() => setup());
out.latency_ms = await page.evaluate(() => allLatency());
const L = await page.evaluate(() => loops());
out.loops = L;
const worst = (k, f) => L.reduce((a, b) => Math.abs(b[k][f]) > Math.abs(a[k][f]) ? b : a);
out.loops_summary = Object.fromEntries(['plain', 'tone', 'mp3_plain'].map((k) => [k, {
  worst_level_step_db: worst(k, 'worst_level_step_db')[k].worst_level_step_db, at: worst(k, 'worst_level_step_db').midi,
  worst_step_over_own_movement_db: Math.max(...L.map((r) => r[k].step_over_own_movement_db)), step_over_at: L.reduce((a, b) => b[k].step_over_own_movement_db > a[k].step_over_own_movement_db ? b : a).midi,
  worst_click_db: Math.max(...L.map((r) => r[k].worst_click_db)), click_at: L.reduce((a, b) => b[k].worst_click_db > a[k].worst_click_db ? b : a).midi,
  quietest_at_10s_db: Math.min(...L.map((r) => r[k].level_at_10s_db)), biggest_drop_1s_to_10s_db: Math.max(...L.map((r) => r[k].level_at_1s_db - r[k].level_at_10s_db)).toFixed(2) }]));
out.loops_summary.tone_minus_plain_db_worst = Math.max(...L.map((r) => r.tone_minus_plain_db));
out.chord = await page.evaluate(() => chord());
out.errors = errs;
await browser.close(); srv.close();
fs.writeFileSync(path.join(W, 'probe.measured.json'), JSON.stringify(out, null, 1) + '\n');
console.log(JSON.stringify({ context: out.context, latency_ms: out.latency_ms, loops_summary: out.loops_summary, chord: out.chord, errors: errs }, null, 1));
