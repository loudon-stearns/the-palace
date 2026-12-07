// The stage probe for v1.19: the performance view and MIDI in.
//   1. at four screen sizes (two projectors, a laptop, a phone on its side), press P and check
//      that nothing that teaches is left on screen, nothing covers the string, and how wide it draws;
//   2. play the page MIDI from a stand-in keyboard and check what reaches the engine:
//      the pitch, the pluck and its velocity, the pedal's bow, legato under the bow, bend, knobs;
//   3. check that on stage L and W do nothing, and that in the lesson P still means 'back'.
// On the stand-in speaker clock (fake_audio_clock.js), so the page's own engine runs on the main thread.
// usage: node stage_probe.mjs <study-folder> <tag>
import { chromium } from '../../../_ops/stigmergy/app/node_modules/playwright/index.mjs';
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path';
const HERE = path.dirname(decodeURIComponent(new URL(import.meta.url).pathname));
const PAGE = path.join(HERE, '..', process.argv[2], 'index.html'); const TAG = process.argv[3];
const srv = http.createServer((q, r) => { r.writeHead(200, { 'content-type': 'text/html' }); r.end(fs.readFileSync(PAGE)); }).listen(5967);
const b = await chromium.launch({ channel: 'chrome', args: ['--autoplay-policy=no-user-gesture-required'] });
fs.mkdirSync(path.join(HERE, 'frames'), { recursive: true });
const res = { errors: [], sizes: [], midi: null, keys: null };
const FAKE_MIDI = () => {
  const input = { name: 'stand-in keyboard', onmidimessage: null };
  window.__midi = (...data) => input.onmidimessage && input.onmidimessage({ data: Uint8Array.from(data) });
  navigator.requestMIDIAccess = () => Promise.resolve({ inputs: new Map([['k', input]]), onstatechange: null });
};
const look = () => {
  const R = (el) => { if (!el) return null; const s = getComputedStyle(el); if (s.display === 'none' || s.visibility === 'hidden' || +s.opacity === 0) return null; const r = el.getBoundingClientRect(); return r.width ? r : null; };
  const pts = [0, 0.05, 0.25, 0.5, 0.75, 0.95, 1].map(u => { const v = new THREE.Vector3(-STRING_LEN / 2 + u * STRING_LEN, 0, 0).project(camera);
    return { x: (v.x + 1) / 2 * innerWidth, y: (1 - v.y) / 2 * innerHeight }; });
  const inR = (p, r) => r && p.x > r.left && p.x < r.right && p.y > r.top && p.y < r.bottom;
  const teaching = ['ui', 'ladder', 'grip', 'lesson', 'hint', 'walkCap', 'lead'].filter(id => R(document.getElementById(id)));
  const panels = ['ui', 'ladder', 'grip', 'lesson', 'hint', 'walkCap', 'perf'].map(id => [id, R(document.getElementById(id))]).filter(x => x[1]);
  const covered = pts.map(p => panels.filter(([, r]) => inR(p, r)).map(([id]) => id).join('+') || '-');
  const strip = R($('perf'));
  return { perform: document.body.classList.contains('perform'), teaching_visible: teaching, covered,
    offscreen: pts.filter(p => p.x < 0 || p.x > innerWidth || p.y < 0 || p.y > innerHeight).length,
    span_px: Math.round(Math.abs(pts[6].x - pts[0].x)), span_of_width: +(Math.abs(pts[6].x - pts[0].x) / innerWidth).toFixed(2),
    string_y_of_height: +(pts[3].y / innerHeight).toFixed(2), strip_text_px: strip ? parseFloat(getComputedStyle($('pfNote')).fontSize) : null,
    strip: strip ? $('perf').innerText.replace(/\s+/g, ' ') : null };
};
const SIZES = [['projector-1080p', 1920, 1080, false], ['projector-4x3', 1024, 768, false], ['laptop', 1440, 900, false], ['phone-flat', 844, 390, true]];
for (const [name, w, h, touch] of SIZES) {
  const ctx = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: touch ? 3 : 1, isMobile: touch, hasTouch: touch });
  const pg = await ctx.newPage();
  await pg.addInitScript({ path: path.join(HERE, 'fake_audio_clock.js') }); await pg.addInitScript(FAKE_MIDI);
  pg.on('pageerror', e => res.errors.push(name + ': ' + e.message));
  await pg.goto('http://localhost:5967/'); await pg.waitForTimeout(1000);
  await pg.click('#gateBtn'); await pg.waitForTimeout(400);
  const m = { size: `${name} ${w}x${h}`, before: await pg.evaluate(look) };
  await pg.keyboard.press('p'); await pg.waitForTimeout(300);
  await pg.evaluate(() => { __midi(0xb0, 64, 127); __midi(0xb0, 1, 90); }); await pg.waitForTimeout(1400);   // bow, so the picture is the singing string
  m.perform = await pg.evaluate(look);
  await pg.screenshot({ path: path.join(HERE, 'frames', `${TAG}-${name}-perform.png`) });
  await pg.evaluate(() => __midi(0xb0, 64, 0)); await pg.keyboard.press('Escape'); await pg.waitForTimeout(300);
  m.after_escape = await pg.evaluate(look);
  res.sizes.push(m); await ctx.close();
}
// MIDI, at the laptop size
{
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } });
  const pg = await ctx.newPage();
  await pg.addInitScript({ path: path.join(HERE, 'fake_audio_clock.js') }); await pg.addInitScript(FAKE_MIDI);
  pg.on('pageerror', e => res.errors.push('midi: ' + e.message));
  await pg.goto('http://localhost:5967/'); await pg.waitForTimeout(1000);
  await pg.click('#gateBtn'); await pg.waitForTimeout(1500);
  await pg.evaluate(() => { window.__sent = []; const P = wgNode.port.postMessage.bind(wgNode.port);
    wgNode.port.postMessage = (m) => { __sent.push(JSON.parse(JSON.stringify(m))); return P(m); }; });
  const step = async (label, fn, wait = 150) => { await pg.evaluate(() => { __sent.length = 0; }); await pg.evaluate(fn); await pg.waitForTimeout(wait);
    return pg.evaluate((label) => ({ step: label, freq: +params.freq.toFixed(2), slider: +$('freq').value, bowing,
      force: bowState.force, speed: bowState.speed, bright: params.bright,
      plucks: __sent.filter(s => s.type === 'pluck').map(s => ({ amp: +(s.amp ?? 1).toFixed(3), position: s.position })),
      params_sent: __sent.filter(s => s.type === 'params').length, bows_sent: __sent.filter(s => s.type === 'bow').length,
      midi_line: $('pfMidi').textContent, note: $('pfNote').textContent }), label); };
  // velocity against loudness: the meter's peak 120 ms after a pluck, from silence
  const loud = async (vel) => { await pg.evaluate(() => { setDamp(true); }); await pg.waitForTimeout(500); await pg.evaluate(() => { setDamp(false); meterPeak = 0; });
    await pg.evaluate((v) => __midi(0x90, 57, v), vel); await pg.waitForTimeout(120); const pk = await pg.evaluate(() => meterPeak);
    await pg.evaluate(() => __midi(0x80, 57, 0)); return +(20 * Math.log10(pk + 1e-9)).toFixed(1); };
  const r = [];
  r.push(await step('key C4 (60), velocity 100', () => __midi(0x90, 60, 100)));
  r.push(await step('release C4', () => __midi(0x80, 60, 0)));
  r.push(await step('key 30 (below the string), folds up an octave', () => __midi(0x90, 30, 64)));
  r.push(await step('key 100 (above), folds down', () => __midi(0x90, 100, 64)));
  r.push(await step('key A3 (57), then bend all the way up', () => { __midi(0x90, 57, 80); for (let v = 8192; v <= 16383; v += 256) __midi(0xe0, v & 127, v >> 7); __midi(0xe0, 127, 127); }, 200));
  r.push(await step('bend back to centre', () => __midi(0xe0, 0, 64), 200));
  r.push(await step('sustain pedal down: the bow sings', () => __midi(0xb0, 64, 127), 300));
  r.push(await step('under the bow, press E4 (64): pitch moves, no pluck', () => { __midi(0x90, 57, 90); __midi(0x90, 64, 90); }));
  r.push(await step('lift E4 with A3 still held: back to A3', () => __midi(0x80, 64, 0)));
  r.push(await step('mod wheel 0 to 127 in 64 steps: bow force', () => { for (let v = 0; v <= 127; v += 2) __midi(0xb0, 1, v); __midi(0xb0, 1, 127); }, 200));
  r.push(await step('expression (CC 11) 32: bow speed', () => __midi(0xb0, 11, 32)));
  r.push(await step('CC 74 at 20: brightness', () => __midi(0xb0, 74, 20)));
  r.push(await step('pedal up: the bow lifts', () => { __midi(0xb0, 64, 0); __midi(0x80, 57, 0); }, 300));
  // each pluck from a damped, quiet string at A3; the page's own pluck first and last, as the yardstick
  const quiet = async () => { await pg.evaluate(() => setDamp(true)); await pg.waitForTimeout(1000); await pg.evaluate(() => { setDamp(false); meterPeak = 0; __sent.length = 0; }); };
  const peakDb = async () => { await pg.waitForTimeout(150); return +(20 * Math.log10(await pg.evaluate(() => meterPeak) + 1e-9)).toFixed(1); };
  await pg.evaluate(() => __midi(0x90, 57, 1)); await pg.evaluate(() => __midi(0x80, 57, 0));   // A3, so the page pluck shares the pitch
  const vel = {};
  await quiet(); await pg.evaluate(() => pluck(0.3)); vel.page_pluck_first = await peakDb();
  vel.page_pluck_amp_field = await pg.evaluate(() => __sent.find(s => s.type === 'pluck').amp ?? 'absent (sounds as v1.18)');
  for (const v of [127, 100, 64, 20]) { await quiet(); await pg.evaluate((v) => { __midi(0x90, 57, v); __midi(0x80, 57, 0); }, v); vel['velocity_' + v] = await peakDb(); }
  await quiet(); await pg.evaluate(() => pluck(0.3)); vel.page_pluck_last = await peakDb();
  res.midi = { steps: r, velocity_peak_dbfs_at_A3: vel };
  // keys: on stage L and W do nothing; in the lesson P is still 'back'
  await pg.keyboard.press('p'); await pg.keyboard.press('l'); await pg.keyboard.press('w');
  const k1 = await pg.evaluate(() => ({ perform: document.body.classList.contains('perform'), lesson: !!lesson, walk: !!walk }));
  await pg.keyboard.press('p'); await pg.keyboard.press('l'); await pg.keyboard.press('ArrowRight'); await pg.keyboard.press('ArrowRight'); await pg.keyboard.press('p');
  const k2 = await pg.evaluate(() => ({ perform: document.body.classList.contains('perform'), lesson_stop: lesson ? lesson.i : null }));
  res.keys = { on_stage_after_L_and_W: k1, in_lesson_right_right_then_P: k2 };
  await ctx.close();
}
await b.close(); srv.close();
fs.writeFileSync(path.join(HERE, `stage-${TAG}.json`), JSON.stringify(res, null, 1));
console.log(JSON.stringify(res, null, 1));
