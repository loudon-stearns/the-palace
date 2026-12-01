// render.mjs — drive the Wavetable Scanner Sketch itself and read numbers out of it.
//   node render.mjs           → out/pos0.png, out/pos1.png (evidence, HUD shown),
//                               out/still.png (the piece's base, HUD hidden, Position 0.5),
//                               out/measure.json (plane z, screen position, distances, cursor vs frames)
// The instrument is not changed: it is served as committed and steered only through its own
// seam, window.__wavetable (state, tableData, VIZ). The Engage overlay is hidden, not clicked,
// so no audio starts. Nothing here is random.
import { chromium } from '../../../../_ops/stigmergy/app/node_modules/playwright/index.mjs';
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path';

const HERE = path.dirname(decodeURIComponent(new URL(import.meta.url).pathname));
const ROOT = path.resolve(HERE, '../../../..');
const OUT = path.join(HERE, 'out'); fs.mkdirSync(OUT, { recursive: true });
const TABLE = 2;            // "AKWF — centroid-sorted (6 frames, dull → bright)"
const POS_PIECE = 0.5;      // between frame 3 (birds_0001) and frame 4 (vgsqu_0008), blend 0.50
const TYPES = { '.css': 'text/css', '.html': 'text/html', '.js': 'text/javascript', '.woff2': 'font/woff2' };
const srv = http.createServer((q, r) => {
  const p = path.join(ROOT, decodeURIComponent(q.url.split('?')[0]));
  if (!fs.existsSync(p) || fs.statSync(p).isDirectory()) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'content-type': TYPES[path.extname(p)] || 'application/octet-stream' }); r.end(fs.readFileSync(p));
}).listen(5931);
const URL0 = 'http://localhost:5931/Projects/Wavetable%20Scanner/wavetable_scanner.html';

const b = await chromium.launch({ channel: 'chrome', args: ['--enable-gpu', '--use-angle=metal', '--ignore-gpu-blocklist'] });
const pg = await (await b.newContext({ viewport: { width: 1180, height: 1400 }, deviceScaleFactor: 1 })).newPage();
const errors = [], failed = [], loaded = [];
pg.on('pageerror', e => errors.push(String(e)));
pg.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
pg.on('requestfailed', q => failed.push(q.url() + ' ' + (q.failure() || {}).errorText));
pg.on('response', r => { if (/three|OrbitControls/.test(r.url())) loaded.push(r.url() + ' ' + r.status()); });
await pg.goto(URL0, { waitUntil: 'load' });
await pg.evaluate(() => document.fonts.ready);
const hasThree = await pg.evaluate(() => typeof THREE !== 'undefined' && typeof THREE.OrbitControls === 'function' && THREE.REVISION);
if (!hasThree) {
  fs.writeFileSync(path.join(OUT, 'measure.json'), JSON.stringify({ stopped: 'three r128 did not load', errors, failed, loaded }, null, 1));
  console.log('STOP: three r128 did not load'); await b.close(); srv.close(); process.exit(2);
}
await pg.evaluate((t) => {
  document.getElementById('gate').classList.add('hidden');
  const s = window.__wavetable.state; s.lfoRate = 0;
  document.getElementById('cTable').value = t;
  document.getElementById('cTable').dispatchEvent(new Event('change'));
}, TABLE);

const frames = () => pg.evaluate(() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(() => requestAnimationFrame(r)))));
const setPos = async (p) => { await pg.evaluate((p) => {
  const el = document.getElementById('cPos'); el.value = String(p); el.dispatchEvent(new Event('input')); }, p); await frames(); };

const measure = () => pg.evaluate(() => {
  const { VIZ, state } = window.__wavetable;
  const cam = VIZ.camera, c = VIZ.canvas, W = c.clientWidth, H = c.clientHeight;
  const toPx = v => { const p = v.clone().project(cam); return [ +( (p.x + 1) / 2 * W).toFixed(1), +((1 - p.y) / 2 * H).toFixed(1) ]; };
  const pl = VIZ.cursorPlane; pl.updateMatrixWorld();
  const g = pl.geometry.attributes.position, corners = [];
  for (let i = 0; i < g.count; i++) corners.push(toPx(new THREE.Vector3().fromBufferAttribute(g, i).applyMatrix4(pl.matrixWorld)));
  // area of the projected quad (PlaneGeometry vertex order 0,1,3,2 goes round the edge)
  const q = [corners[0], corners[1], corners[3], corners[2]];
  let A = 0; for (let i = 0; i < 4; i++) { const [x1, y1] = q[i], [x2, y2] = q[(i + 1) % 4]; A += x1 * y2 - x2 * y1; }
  return { pos: state.pos, plane_z: pl.position.z, plane_centre_px: toPx(pl.position.clone()),
           plane_area_px: Math.round(Math.abs(A) / 2),
           camera_distance: +cam.position.distanceTo(pl.position).toFixed(3),
           camera: cam.position.toArray(), canvas: [W, H] };
});

const out = { instrument: 'Projects/Wavetable Scanner/wavetable_scanner.html', three_revision: hasThree, table: TABLE, loaded, errors, failed };
await pg.evaluate(() => { document.getElementById('hud').style.visibility = 'visible'; });
await setPos(0); out.pos0 = await measure(); await pg.locator('.stage').screenshot({ path: path.join(OUT, 'pos0.png') });
await setPos(1); out.pos1 = await measure(); await pg.locator('.stage').screenshot({ path: path.join(OUT, 'pos1.png') });

// per-frame ridges: index, z, colour, distance from the opening camera
out.ridges = await pg.evaluate(() => {
  const { VIZ, tableData, state } = window.__wavetable; const t = tableData[state.tableIdx];
  return VIZ.frameLines.map((fl, i) => ({ index: i, name: t.frameNames[i], z: fl.z,
    colour: '#' + fl.line.material.color.getHexString(),
    luminance: +(0.2126 * fl.line.material.color.r + 0.7152 * fl.line.material.color.g + 0.0722 * fl.line.material.color.b).toFixed(4),
    camera_distance: +VIZ.camera.position.distanceTo(new THREE.Vector3(0, 0, fl.z)).toFixed(3) }));
});

// the piece's still: Position 0.5, HUD hidden
await setPos(POS_PIECE);
out.piece = await measure();
out.piece.cursor_vs_blend = await pg.evaluate(() => {
  const { VIZ, tableData, state, FRAME_LEN } = window.__wavetable; const t = tableData[state.tableIdx];
  const F = t.frames, fIdx = state.pos * (F - 1), f0 = fIdx | 0, fr = fIdx - f0, f1 = f0 < F - 1 ? f0 + 1 : f0;
  const y = VIZ.cursorLine.geometry.attributes.position.array; let maxd = 0;
  for (let i = 0; i < FRAME_LEN; i++) { const a = t.samples[f0 * FRAME_LEN + i], b = t.samples[f1 * FRAME_LEN + i];
    maxd = Math.max(maxd, Math.abs(y[i * 3 + 1] - (a + fr * (b - a)))); }
  return { f0, f1, blend: +fr.toFixed(4), names: [t.frameNames[f0], t.frameNames[f1]], max_abs_diff: maxd };
});
// the cursor line's vertices, for the worklet check
const cur = await pg.evaluate(() => Array.from(window.__wavetable.VIZ.cursorLine.geometry.attributes.position.array.filter((_, i) => i % 3 === 1)));
fs.writeFileSync(path.join(OUT, 'cursor-pos050.json'), JSON.stringify(cur));
// the table exactly as the page decoded it (its Float32Array), for the worklet check and the flat panel
const tab = await pg.evaluate(() => { const { tableData, state } = window.__wavetable; const t = tableData[state.tableIdx];
  return { label: t.label, frames: t.frames, frameNames: t.frameNames, samples: Array.from(t.samples) }; });
fs.writeFileSync(path.join(OUT, 'table.json'), JSON.stringify(tab));
// the canvas's own box, so labels can be placed on it
out.piece.ridge_label_px = await pg.evaluate(() => {
  const { VIZ } = window.__wavetable; const cam = VIZ.camera, c = VIZ.canvas, W = c.clientWidth, H = c.clientHeight;
  const toPx = v => { const p = v.clone().project(cam); return [+((p.x + 1) / 2 * W).toFixed(1), +((1 - p.y) / 2 * H).toFixed(1)]; };
  return VIZ.frameLines.map(fl => ({ z: fl.z, left_end: toPx(new THREE.Vector3(-3, 0, fl.z)), right_end: toPx(new THREE.Vector3(3, 0, fl.z)) }));
});
out.piece.ridge_points_px = await pg.evaluate(() => {
  const { VIZ } = window.__wavetable; const cam = VIZ.camera, c = VIZ.canvas, W = c.clientWidth, H = c.clientHeight;
  return VIZ.frameLines.map(fl => { const a = fl.line.geometry.attributes.position.array;
    return [0, 128, 256, 512, 768, 896, 1023].map(i => { const p = new THREE.Vector3(a[i*3], a[i*3+1], a[i*3+2]).project(cam);
      return { i, px: [+((p.x + 1) / 2 * W).toFixed(1), +((1 - p.y) / 2 * H).toFixed(1)] }; }); });
});
out.piece.cursor_points_px = await pg.evaluate(() => {
  const { VIZ } = window.__wavetable; const cam = VIZ.camera, c = VIZ.canvas, W = c.clientWidth, H = c.clientHeight;
  const a = VIZ.cursorLine.geometry.attributes.position.array;
  return [0, 128, 256, 384, 512, 640, 768, 896, 1023].map(i => { const p = new THREE.Vector3(a[i*3], a[i*3+1], a[i*3+2]).project(cam);
    return { i, px: [+((p.x + 1) / 2 * W).toFixed(1), +((1 - p.y) / 2 * H).toFixed(1)] }; });
});
await pg.evaluate(() => { document.getElementById('hud').style.visibility = 'hidden'; });
await frames();
await pg.locator('#viz').screenshot({ path: path.join(OUT, 'still.png') });
// a phone-width look at the same instrument, as it draws itself at 375 px
await pg.setViewportSize({ width: 375, height: 900 }); await frames(); await frames();
await pg.locator('#viz').screenshot({ path: path.join(OUT, 'still-375-native.png') });

fs.writeFileSync(path.join(OUT, 'measure.json'), JSON.stringify(out, null, 1));
console.log(JSON.stringify({ three: hasThree, errors, failed, pos0: out.pos0, pos1: out.pos1, piece: out.piece.cursor_vs_blend }, null, 1));
await b.close(); srv.close();
