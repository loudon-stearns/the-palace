// render_live.mjs — stills and the video of tour_live.html, in Chrome on this Mac's GPU.
//   node render_live.mjs stills         → shot-live-*.png at four moments, live_check.json
//   node render_live.mjs video [fps]    → tour_live.mp4: every frame drawn at its own t, piped to
//                                         ffmpeg, tour.wav laid under it untouched (AAC 320k, 44.1 kHz)
// The page is drawn at a held t for every frame, so the picture can't drift from the sound:
// frame n is the moment n / fps, whatever the render's speed.
import { chromium } from '../../../_ops/stigmergy/app/node_modules/playwright/index.mjs';
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import { spawn } from 'node:child_process';
const HERE = path.dirname(decodeURIComponent(new URL(import.meta.url).pathname));
const ROOT = path.resolve(HERE, '../../..');
const TYPES = { '.css': 'text/css', '.html': 'text/html', '.wav': 'audio/wav', '.js': 'text/javascript' };
const srv = http.createServer((q, r) => {
  const p = path.join(ROOT, decodeURIComponent(q.url.split('?')[0]));
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'content-type': TYPES[path.extname(p)] || 'application/octet-stream' }); r.end(fs.readFileSync(p));
}).listen(5917);
const URL0 = 'http://localhost:5917/Projects/Wavetable%20Scanner/piece/tour_live.html';
const mode = process.argv[2] || 'stills';

const b = await chromium.launch({ channel: 'chrome', args: ['--enable-gpu', '--use-angle=metal', '--ignore-gpu-blocklist'] });
const pg = await (await b.newContext({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 })).newPage();
const errors = [];
pg.on('pageerror', e => errors.push(String(e))); pg.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
await pg.goto(URL0 + '?t=0', { waitUntil: 'load' });
await pg.evaluate(() => document.fonts.ready);

if (mode === 'stills') {
  const moments = [[2.0, 'classics'], [15.4, 'cello'], [26.4, 'organ'], [37.6, 'fm']];
  const out = { errors, moments: [] };
  for (const [t, n] of moments) {
    await pg.evaluate(t => window.__tour.at(t), t);
    await pg.screenshot({ path: path.join(HERE, `shot-live-${n}.png`) });
    out.moments.push(await pg.evaluate(() => ({ count: document.getElementById('count').textContent, name: document.getElementById('name').textContent,
      plays: document.getElementById('plays').textContent, wheel: document.getElementById('wheel').textContent, frame: document.getElementById('frame').textContent })));
  }
  // the played page, not a held moment: does the gate show, and does ?play=1 start the clock?
  const p2 = await (await b.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
  p2.on('pageerror', e => errors.push('play: ' + e));
  await p2.goto(URL0, { waitUntil: 'load' });
  out.gate_shown_without_play = await p2.evaluate(() => !document.getElementById('gate').hidden);
  await p2.click('#go'); await p2.waitForTimeout(1500);
  out.clock_after_click_s = await p2.evaluate(() => +document.getElementById('snd').currentTime.toFixed(2));
  await p2.screenshot({ path: path.join(HERE, 'shot-live-1280-playing.png') });
  fs.writeFileSync(path.join(HERE, 'live_check.json'), JSON.stringify(out, null, 1));
  console.log(JSON.stringify(out, null, 1));
} else {
  const fps = +(process.argv[3] || 30), seconds = await pg.evaluate(() => window.__tour.data.seconds), N = Math.round(seconds * fps);
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'png', '-i', '-',
    '-i', path.join(HERE, 'tour.wav'), '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-pix_fmt', 'yuv420p',
    '-c:a', 'aac', '-b:a', '320k', '-ar', '44100', '-shortest', '-movflags', '+faststart', path.join(HERE, 'tour_live.mp4')], { stdio: ['pipe', 'inherit', 'inherit'] });
  const t0 = Date.now();
  for (let n = 0; n < N; n++) {
    await pg.evaluate(t => window.__tour.at(t), n / fps);
    const png = await pg.screenshot({ type: 'png' });
    if (!ff.stdin.write(png)) await new Promise(r => ff.stdin.once('drain', r));
    if (n % 150 === 0) console.log(`frame ${n} / ${N}  ${((Date.now() - t0) / 1000).toFixed(0)} s`);
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r));
  console.log(JSON.stringify({ frames: N, fps, render_s: (Date.now() - t0) / 1000, errors }));
}
await b.close(); srv.close();
