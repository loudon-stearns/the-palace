// Opens the piece in Chrome, walks its five steps, clicks knock, photographs, and logs page errors.
import { chromium } from '../../../../_ops/stigmergy/app/node_modules/playwright/index.mjs';
import { writeFileSync } from 'node:fs';
const url = new URL('combs then knots.html', import.meta.url).href;
const b = await chromium.launch({ channel: 'chrome', args: ['--autoplay-policy=no-user-gesture-required'] }), errors = [], states = [];
for (const [w, h, tag] of [[1100, 1250, '1100'], [390, 1900, '390']]) {
  const p = await b.newPage({ viewport: { width: w, height: h } }); p.on('pageerror', (e) => errors.push(tag + ': ' + e.message)); p.on('console', (m) => { if (m.type() === 'error') errors.push(tag + ' console: ' + m.text()); });
  await p.goto(url); await p.waitForTimeout(400);
  for (const s of [1, 2, 3, 4, 5]) {
    await p.click('[data-step="' + s + '"]'); if (s === 2) await p.click('#nCombs [data-n="8"]'); if (s === 3) await p.click('#nKnots [data-n="4"]');
    await p.waitForTimeout(500); await p.click('#bKnock'); await p.waitForTimeout(250);
    const st = await p.evaluate(() => { const s = window.__sc.state(); return { step: s.step, combs: s.ui.combs, knots: s.ui.knots, wash: document.getElementById('mWash').textContent, washWords: document.getElementById('wWash').textContent, rt: document.getElementById('mRt').textContent, rtWords: document.getElementById('wRt').textContent, rep: document.getElementById('mRep').textContent, repWords: document.getElementById('wRep').textContent }; });
    states.push({ width: w, ...st });
    if (w === 1100 && (s === 1 || s === 3 || s === 5)) await p.screenshot({ path: 'step-' + s + '-1100.png', fullPage: true });
    if (w === 390 && s === 3) await p.screenshot({ path: 'step-3-390.png', fullPage: true });
  }
  await p.close();
}
await b.close();
writeFileSync('shots.json', JSON.stringify({ errors, states }, null, 1)); console.log(JSON.stringify({ errors, states: states.filter((s) => s.width === 1100) }, null, 1));
