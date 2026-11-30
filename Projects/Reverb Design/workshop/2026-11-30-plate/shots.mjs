// Opens the piece in Chrome, walks its five steps, clicks knock, photographs, and logs page errors.
import { chromium } from '../../../../_ops/stigmergy/app/node_modules/playwright/index.mjs';
import { writeFileSync } from 'node:fs';
const url = new URL('the plate.html', import.meta.url).href;
const b = await chromium.launch({ channel: 'chrome', args: ['--autoplay-policy=no-user-gesture-required'] }), errors = [], states = [];
for (const [w, h, tag] of [[1100, 1500, '1100'], [390, 2300, '390']]) {
  const p = await b.newPage({ viewport: { width: w, height: h } }); p.on('pageerror', (e) => errors.push(tag + ': ' + e.message)); p.on('console', (m) => { if (m.type() === 'error') errors.push(tag + ' console: ' + m.text()); });
  await p.goto(url); await p.waitForTimeout(500);
  for (const s of [1, 2, 3, 4, 5]) {
    await p.click('[data-step="' + s + '"]'); await p.waitForTimeout(700); await p.click('#bKnock'); await p.waitForTimeout(300);
    const st = await p.evaluate(() => { const s = window.__dp.state(); const t = (id) => document.getElementById(id).textContent; return { step: s.step, wash: t('mWash'), washWords: t('wWash'), rt: t('mRt'), rtWords: t('wRt'), repKey: t('kRep'), rep: t('mRep'), repWords: t('wRep'), off: [...document.querySelectorAll('#dia g.off')].map((g) => g.id) }; });
    states.push({ width: w, ...st });
    if (w === 1100 && (s === 2 || s === 3 || s === 5)) await p.screenshot({ path: 'step-' + s + '-1100.png', fullPage: true });
    if (w === 390 && s === 3) await p.screenshot({ path: 'step-3-390.png', fullPage: true });
  }
  await p.close();
}
await b.close();
writeFileSync('shots.json', JSON.stringify({ errors, states }, null, 1)); console.log(JSON.stringify({ errors, states: states.filter((s) => s.width === 1100) }, null, 1));
