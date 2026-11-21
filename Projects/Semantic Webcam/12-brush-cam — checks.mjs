#!/usr/bin/env node
/*
  title: Semantic Webcam — 12-brush-cam — checks
  born: 2026-11-21
  parent: [[Semantic Webcam]] · card 12, the brush in the cam
  forward_vector: I open card 12 headless on its proof still and answer the two things card 11 left open:
    what the brush costs per frame at the cam's real cell sizes, and how readable each of the seven weights
    is at those sizes. Readability is a machine reader's (tesseract), not an eye's: a floor, not a verdict.

  run:  node "Projects/Semantic Webcam/12-brush-cam — checks.mjs"
  needs: Playwright's Chromium (_ops/stigmergy/app), tesseract on PATH.
*/
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { execFileSync } from 'node:child_process';
import { createRequire } from 'node:module';
import { fileURLToPath, pathToFileURL } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(HERE, '..', '..');
const require = createRequire(path.join(ROOT, '_ops/stigmergy/app/package.json'));
const { chromium } = require('playwright');
const CAM = pathToFileURL(path.join(HERE, '12-brush-cam.html')).href;
const OUT = (n) => path.join(HERE, n);

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1280, height: 800 } });
const shoot = async (hash, file) => {
  await page.goto('about:blank'); await page.goto(CAM + hash); await page.waitForTimeout(1600);
  await page.evaluate(() => { const h = document.querySelector('#hud'); if (h) h.classList.remove('on'); });
  await page.screenshot({ path: file });
};

// 1 — the two proof frames, brush off and on, same words
await shoot('#brush=0', path.join(os.tmpdir(), 'swc-off.png'));
await shoot('#brush=1', OUT('12-brush-cam — proof.png'));

// 2 — the cost: render() timed on the still at three cell sizes
await page.goto('about:blank'); await page.goto(CAM + '#bench'); await page.waitForFunction(() => window.__bench, null, { timeout: 60000 });
const bench = await page.evaluate(() => window.__bench);

// 3 — readability: one line of the cam's own words per weight, drawn from the cam's atlas at each cell size
const lines = ['EACH TRACE TELLS THE NEXT', 'CONNECT THEN WRITE', 'HONOR THY ERROR'];
const legib = [];
for (const cell of [12, 15, 18]) {
  for (let k = 0; k < 7; k++) {
    const png = await page.evaluate(({ cell, k, lines }) => {
      const fs = cell * 1.22, gw = 24 * fs / 26, gh = 32 * fs / 26, cols = 28;
      const c = document.createElement('canvas'); c.width = cols * cell + 40; c.height = lines.length * cell * 1.0 + 40;
      const g = c.getContext('2d'); g.fillStyle = '#08080c'; g.fillRect(0, 0, c.width, c.height);
      lines.forEach((ln, row) => { for (let i = 0; i < ln.length; i++) { const ch = ln[i]; if (ch === ' ' || !window.__atlas[ch]) continue;
        const cx = 20 + i * cell + cell / 2, cy = 20 + row * cell + cell / 2;
        g.drawImage(window.__tinted(ch, k, 243, 200, 121), cx - gw / 2, cy - gh / 2, gw, gh); } });
      return c.toDataURL('image/png');
    }, { cell, k, lines });
    const f = path.join(os.tmpdir(), `swc-w${cell}-${k}.png`);
    fs.writeFileSync(f, Buffer.from(png.split(',')[1], 'base64'));
    let got = '';
    try { got = execFileSync('tesseract', [f, '-', '--psm', '6', '-c', 'tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZ '], { stdio: ['ignore', 'pipe', 'ignore'] }).toString(); } catch {}
    const want = lines.join('').replace(/ /g, ''), read = got.toUpperCase().replace(/[^A-Z]/g, '');
    // letters right, by edit distance
    const d = Array.from({ length: want.length + 1 }, (_, i) => [i]);
    for (let j = 1; j <= read.length; j++) d[0][j] = j;
    for (let i = 1; i <= want.length; i++) for (let j = 1; j <= read.length; j++)
      d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (want[i - 1] === read[j - 1] ? 0 : 1));
    legib.push({ cell, k, acc: Math.max(0, 1 - d[want.length][read.length] / want.length) });
  }
}
// 4 — the trade: card 11's bench re-run on the portrait with the brush's weight range narrowed,
//     so the light it keeps can be set beside what the reader loses at the heavy end
const B11 = pathToFileURL(path.join(HERE, '11-brush-bench.html')).href;
const hopSrc = fs.readFileSync(path.join(HERE, '11-brush-bench.html'), 'utf8').match(/loadImg\('(data:image\/jpeg;base64,[^']+)'\)/)[1];
await page.goto(B11); await page.waitForFunction(() => document.title === 'DONE', null, { timeout: 120000 });
const ranges = [[0, 6], [0, 5], [0, 4], [0, 3], [2, 2]];
const trade = await page.evaluate(async ({ hopSrc, ranges }) => {
  const img = await new Promise(r => { const i = new Image(); i.onload = () => r(i); i.src = hopSrc; });
  DH = Math.round(DW * 600 / 512); rowB = new Float32Array(DW); midRow = new Array(DW).fill(0); whiteRow = new Array(DW).fill(0);
  const B = lumGrid(img, 512, 600), out = [];
  for (const [lo, hi] of ranges) {
    weightFor = t => Math.max(0, Math.min(NW - 1, lo + Math.round(t * (hi - lo))));
    const P = [], D = [];
    for (let t = 0; t < TEXTS.length; t++) { textIdx = t; for (let s = 0; s < 6; s++) { seedOff = s; const r = runOnce(B, 'brush'); P.push(r.patch); D.push(drawnMatch(B, render(B, r))); } }
    out.push({ lo, hi, patch: mean(P), drawn: mean(D) });
  }
  return out;
}, { hopSrc, ranges });

await browser.close();
const report = { ts: new Date().toISOString(), bench, legib, trade };
fs.writeFileSync(OUT('12-brush-cam — checks.json'), JSON.stringify(report, null, 1));
console.log(JSON.stringify(bench));
const W = ['worn 2', 'worn 1', 'regular', 'heavy 1', 'heavy 2', 'heavy 3', 'heavy 4'];
for (let k = 0; k < 7; k++) console.log(W[k].padEnd(8), [12, 15, 18].map(c => (legib.find(r => r.cell === c && r.k === k).acc * 100).toFixed(0).padStart(4) + '%').join(' '));
for (const t of trade) console.log(`weights ${W[t.lo]}–${W[t.hi]}  patch ${t.patch.toFixed(2)}  drawn ${t.drawn.toFixed(2)}`);
