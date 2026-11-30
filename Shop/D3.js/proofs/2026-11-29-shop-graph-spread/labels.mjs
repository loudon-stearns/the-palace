#!/usr/bin/env node
// labels.mjs — 2026-11-29. Counts pairs of node names that land on each other once the graph has
// settled, in the 2026-11-15 layout and in this folder's, by the names' own boxes in the page.
// Run: node Shop/D3.js/proofs/2026-11-29-shop-graph-spread/labels.mjs
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
const HERE = path.dirname(fileURLToPath(import.meta.url));
const PALACE = path.resolve(HERE, '../../../..');
const { chromium } = await import(pathToFileURL(path.join(PALACE, '_ops/stigmergy/app/node_modules/playwright/index.mjs')).href);
const T = { '.html': 'text/html', '.json': 'application/json', '.js': 'text/javascript', '.css': 'text/css', '.woff2': 'font/woff2' };
const server = http.createServer((req, res) => {
  const p = path.join(PALACE, decodeURIComponent(new URL(req.url, 'http://x').pathname));
  if (!p.startsWith(PALACE) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { 'content-type': T[path.extname(p)] ?? 'application/octet-stream' }); fs.createReadStream(p).pipe(res);
});
await new Promise((r) => server.listen(0, '127.0.0.1', r));
const base = `http://127.0.0.1:${server.address().port}/`;
const browser = await chromium.launch(); const out = {};
for (const [name, dir] of [['2026-11-15', path.join(HERE, '../2026-11-15-shop-graph')], ['2026-11-29-spread', HERE]]) {
  const page = await browser.newPage({ viewport: { width: 1130, height: 1100 } });
  await page.goto(base + path.relative(PALACE, path.join(dir, 'shop-graph.html')).split(path.sep).map(encodeURIComponent).join('/'));
  await page.waitForSelector('g.node');
  await page.click('#relax');
  // the status line, not the page's prose: the question on the page itself says "once it has settled"
  await page.waitForFunction(() => /^settled/.test(document.getElementById('status').textContent), null, { timeout: 60000 });
  out[name] = await page.evaluate(() => {
    const svg = document.getElementById('graph').getBoundingClientRect();
    const boxes = [...document.querySelectorAll('g.node text.label')].filter((t) => t.textContent.trim() && getComputedStyle(t).display !== 'none' && +getComputedStyle(t).opacity > 0)
      .map((t) => ({ n: t.textContent, b: t.getBoundingClientRect() })).filter((x) => x.b.width > 0);
    let pairs = 0, cut = 0; const hit = [];
    for (let i = 0; i < boxes.length; i++) {
      const a = boxes[i].b; if (a.right > svg.right + 0.5 || a.left < svg.left - 0.5) cut++;
      for (let j = i + 1; j < boxes.length; j++) { const b = boxes[j].b;
        if (a.left < b.right && b.left < a.right && a.top < b.bottom && b.top < a.bottom) { pairs++; if (hit.length < 12) hit.push(boxes[i].n + ' × ' + boxes[j].n); } }
    }
    return { names_shown: boxes.length, name_pairs_overlapping: pairs, names_cut_by_the_frame: cut, examples: hit };
  });
  await page.close();
}
await browser.close(); server.close();
fs.writeFileSync(path.join(HERE, 'labels.json'), JSON.stringify({ checked: new Date().toISOString(), ...out }, null, 1) + '\n');
console.log(JSON.stringify(out, null, 1));
