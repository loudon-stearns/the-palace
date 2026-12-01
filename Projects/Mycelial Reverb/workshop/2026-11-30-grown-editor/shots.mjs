// Shows the plugin's editor page grown dishes, the way the processor would: frames.cpp's frames,
// handed to the page's own onFrame (window.__mycelFrame). Photographs it at the editor's two
// sizes, times each frame's parse and draw, and reads whether the status line fits.
// This is Chrome drawing the page, not the plugin's WebView inside a host.
import { chromium } from '../../../../_ops/stigmergy/app/node_modules/playwright/index.mjs';
import { readFileSync, writeFileSync } from 'node:fs';
const url = new URL('../../plugin/ui/index.html', import.meta.url).href;
const seeds = [41, 42, 43], out = { errors: [], rows: [] };
const b = await chromium.launch({ channel: 'chrome' });
for (const [w, h] of [[720, 560], [1000, 760]]) {
  for (const seed of seeds) {
    const stages = readFileSync(`frames-${seed}.jsonl`, 'utf8').trim().split('\n').map((l) => JSON.parse(l));
    const p = await b.newPage({ viewport: { width: w, height: h } });
    p.on('pageerror', (e) => out.errors.push(`${w} ${seed}: ${e.message}`));
    p.on('console', (m) => { if (m.type() === 'error') out.errors.push(`${w} ${seed} console: ${m.text()}`); });
    await p.goto(url); await p.waitForTimeout(200);
    for (const st of stages) {
      const text = JSON.stringify(st.frame);
      // The page draws only when a frame arrives, so it is fed the way the processor feeds it:
      // 30 frames a second, here for 2.5 s, long enough for new threads and fruiting bodies to finish drawing in.
      const r = await p.evaluate(async (t) => {
        const ms = [];
        for (let i = 0; i < 75; i++) { const a = performance.now(); window.__mycelFrame(t); ms.push(performance.now() - a); await new Promise((r) => setTimeout(r, 33)); }
        ms.sort((x, y) => x - y);
        const s = document.getElementById('status'), cv = document.getElementById('dish').getBoundingClientRect();
        return { status: s.textContent, statusFits: [...s.querySelectorAll("span")].every((e) => e.getBoundingClientRect().right <= s.getBoundingClientRect().right + 0.5) && s.scrollWidth <= s.clientWidth, statusLines: Math.round(s.getBoundingClientRect().height), median: ms[37], worst: ms[74], dish: [Math.round(cv.width), Math.round(cv.height)], page: [document.documentElement.scrollWidth, document.documentElement.scrollHeight] };
      }, text);
      out.rows.push({ width: w, seed, stage: st.stage, bytes: text.length, ...r });
      if (seed === 41 || (w === 1000 && st.stage === '170')) await p.screenshot({ path: `editor-${w}-seed${seed}-${st.stage}.png` });
    }
    await p.close();
    // A session reopened: a fresh page whose first frame is already the full dish. It should be drawn grown at once.
    const q = await b.newPage({ viewport: { width: w, height: h } }); q.on('pageerror', (e) => out.errors.push(`${w} ${seed} reopened: ${e.message}`));
    await q.goto(url); await q.waitForTimeout(200);
    await q.evaluate((t) => window.__mycelFrame(t), JSON.stringify(stages.find((x) => x.stage === '170').frame));
    if (seed === 41) await q.screenshot({ path: `editor-${w}-seed${seed}-reopened.png` });
    await q.close();
  }
}
await b.close();
writeFileSync('shots.json', JSON.stringify(out, null, 1));
for (const r of out.rows) console.log(r.width, r.seed, r.stage.padEnd(12), String(r.bytes).padStart(6), 'B', r.median.toFixed(2), r.worst.toFixed(2), 'ms', r.statusFits ? 'fits' : 'CUT', r.dish.join('x'), '|', r.status);
console.log('errors:', out.errors);
