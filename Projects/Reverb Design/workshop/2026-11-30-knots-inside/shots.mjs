// Serves the palace on a local port, opens the piece in Chrome, waits for the colony to grow, tries every way, photographs, logs page errors.
import { chromium } from '../../../../_ops/stigmergy/app/node_modules/playwright/index.mjs';
import { writeFileSync } from 'node:fs';
import { createServer } from 'node:http';
import { fileURLToPath } from 'node:url';
import { readFile } from 'node:fs/promises';
import { join, extname } from 'node:path';
const root = fileURLToPath(new URL('../../../../', import.meta.url)), port = 8000 + Math.floor(Math.random() * 900);
const srv = createServer(async (q, r) => { try { const f = join(root, decodeURIComponent(new URL(q.url, 'http://x').pathname)); const body = await readFile(f); r.writeHead(200, { 'content-type': extname(f) === '.html' ? 'text/html; charset=utf-8' : 'application/octet-stream' }); r.end(body); } catch { r.writeHead(404); r.end(); } });
await new Promise((r) => srv.listen(port, '127.0.0.1', r));
const url = 'http://127.0.0.1:' + port + '/Projects/Reverb%20Design/workshop/2026-11-30-knots-inside/knots%20inside%20the%20threads.html';
const b = await chromium.launch({ channel: 'chrome' }), errors = [], states = [];
try {
  for (const [w, h, tag] of [[1100, 1150, '1100'], [390, 1700, '390']]) {
    const p = await b.newPage({ viewport: { width: w, height: h } }); p.on('response', (r) => { if (r.status() >= 400) errors.push(tag + ' ' + r.status() + ' ' + r.url()); }); p.on('pageerror', (e) => errors.push(tag + ': ' + e.message)); p.on('console', (m) => { if (m.type() === 'error') errors.push(tag + ' console: ' + m.text()); });
    await p.goto(url); await p.waitForFunction(() => window.__ki && window.__ki.state().grown && window.__ki.state().m, null, { timeout: 240000 });
    for (const way of ['none', 'front', 'inside', 'both']) {
      const t = Date.now(); await p.click('[data-w="' + way + '"]'); await p.waitForTimeout(300);
      const st = await p.evaluate(() => window.__ki.state()); states.push({ width: w, way, ms_to_build: Date.now() - t, threads: st.threads, wash: st.wash, rt: st.rt, e: st.e });
      if (w === 1100 && way === 'inside') await p.screenshot({ path: 'inside-1100.png', fullPage: true });
    }
    if (w === 390) await p.screenshot({ path: 'inside-and-front-390.png', fullPage: true });
    await p.close();
  }
} finally { await b.close(); srv.close(); }
writeFileSync('shots.json', JSON.stringify({ errors, states }, null, 1)); console.log(JSON.stringify({ errors, states }, null, 1));
