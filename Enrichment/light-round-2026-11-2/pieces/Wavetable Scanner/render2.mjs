// render2.mjs — the remake's render: the Sketch at deviceScaleFactor 2 (its own pixel-ratio cap),
// opening camera, table 2, Position 0.5, HUD hidden, drawn twice: current waveform line on, then off.
//   node render2.mjs   → v2/on.png, v2/off.png, v2/render2.json
// Same instrument, same seam as render.mjs; nothing in the scene is changed except
// VIZ.cursorLine.visible for the second frame. No audio starts. Nothing is random.
import { chromium } from '../../../../_ops/stigmergy/app/node_modules/playwright/index.mjs';
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path';

const HERE = path.dirname(decodeURIComponent(new URL(import.meta.url).pathname));
const ROOT = path.resolve(HERE, '../../../..');
const OUT = path.join(HERE, 'v2'); fs.mkdirSync(OUT, { recursive: true });
const TABLE = 2, POS = 0.5, DSF = 2;
const TYPES = { '.css': 'text/css', '.html': 'text/html', '.js': 'text/javascript', '.woff2': 'font/woff2' };
const srv = http.createServer((q, r) => {
  const p = path.join(ROOT, decodeURIComponent(q.url.split('?')[0]));
  if (!fs.existsSync(p) || fs.statSync(p).isDirectory()) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'content-type': TYPES[path.extname(p)] || 'application/octet-stream' }); r.end(fs.readFileSync(p));
}).listen(5932);
const b = await chromium.launch({ channel: 'chrome', args: ['--enable-gpu', '--use-angle=metal', '--ignore-gpu-blocklist'] });
const pg = await (await b.newContext({ viewport: { width: 1180, height: 1400 }, deviceScaleFactor: DSF })).newPage();
const errors = [], failed = [];
pg.on('pageerror', e => errors.push(String(e))); pg.on('requestfailed', q => failed.push(q.url()));
await pg.goto('http://localhost:5932/Projects/Wavetable%20Scanner/wavetable_scanner.html', { waitUntil: 'load' });
const rev = await pg.evaluate(() => typeof THREE !== 'undefined' && typeof THREE.OrbitControls === 'function' && THREE.REVISION);
if (!rev) { console.log('STOP: three r128 did not load'); await b.close(); srv.close(); process.exit(2); }
await pg.evaluate(({ t, p }) => {
  document.getElementById('gate').classList.add('hidden');
  document.getElementById('hud').style.visibility = 'hidden';
  const sel = document.getElementById('cTable'); sel.value = t; sel.dispatchEvent(new Event('change'));
  const el = document.getElementById('cPos'); el.value = String(p); el.dispatchEvent(new Event('input'));
}, { t: TABLE, p: POS });
const frames = () => pg.evaluate(() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(() => requestAnimationFrame(r)))));
await frames();
await pg.locator('#viz').screenshot({ path: path.join(OUT, 'on.png') });
await pg.evaluate(() => { window.__wavetable.VIZ.cursorLine.visible = false; }); await frames();
await pg.locator('#viz').screenshot({ path: path.join(OUT, 'off.png') });
const info = await pg.evaluate(() => {
  const { VIZ, state } = window.__wavetable; const m = VIZ.cursorLine.material; const f6 = VIZ.frameLines[5].line.material;
  return { pos: state.pos, pixelRatio: VIZ.renderer.getPixelRatio(), canvas_css: [VIZ.canvas.clientWidth, VIZ.canvas.clientHeight],
    cursor: { colour: '#' + m.color.getHexString(), opacity: m.opacity, transparent: m.transparent, linewidth_declared: m.linewidth },
    frame6: { colour: '#' + f6.color.getHexString(), opacity: f6.opacity } };
});
fs.writeFileSync(path.join(OUT, 'render2.json'), JSON.stringify({ three_revision: rev, dsf: DSF, errors, failed, ...info }, null, 1));
console.log(JSON.stringify({ rev, errors, failed, ...info }));
await b.close(); srv.close();
