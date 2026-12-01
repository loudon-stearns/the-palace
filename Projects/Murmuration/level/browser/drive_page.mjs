// Opens Murmuration.html in real Chrome, starts the sound, plays both readings for a few seconds
// each, and reports page errors and the worklet's level gains. Run: node level/browser/drive_page.mjs
import { chromium } from '../../../../_ops/stigmergy/app/node_modules/playwright-core/index.mjs';
import path from 'path'; import fs from 'fs'; import { fileURLToPath } from 'url';
// needs the bundle served over http (Chrome won't load a blob worklet from file://): python3 -m http.server 8765
const here = path.dirname(fileURLToPath(import.meta.url)), url = 'http://localhost:8765/Murmuration.html';
const browser = await chromium.launch({ channel: 'chrome', headless: true, args: ['--autoplay-policy=no-user-gesture-required'] });
const page = await browser.newPage({ viewport: { width: 1280, height: 800 } });
const errs = []; page.on('pageerror', e => errs.push(String(e))); page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
await page.goto(url); await page.waitForTimeout(800);
await page.click('#engage'); await page.waitForTimeout(2500);
const rec = await page.evaluate(() => new Promise(res => { const an = audioCtx.createAnalyser(); an.fftSize = 32768; node.connect(an); setTimeout(() => { const d = new Float32Array(an.fftSize); an.getFloatTimeDomainData(d); let ms = 0, bad = 0; for (const x of d) { if (!isFinite(x)) bad++; ms += x * x; } res({ rms_dbfs: 10 * Math.log10(ms / d.length + 1e-20), nonfinite: bad }); }, 1200); }));
const a = await page.evaluate(() => ({ state: typeof audioCtx !== 'undefined' && audioCtx ? audioCtx.state : 'none', map: P.map }));
await page.evaluate(() => { P.map = 'density'; }); await page.waitForTimeout(2500);
const b = await page.evaluate(() => ({ state: audioCtx ? audioCtx.state : 'none', map: P.map }));
await page.screenshot({ path: path.join(here, 'page-after-fix.png') });
const rec2 = await page.evaluate(() => new Promise(res => { const an = audioCtx.createAnalyser(); an.fftSize = 32768; node.connect(an); setTimeout(() => { const d = new Float32Array(an.fftSize); an.getFloatTimeDomainData(d); let ms = 0, bad = 0; for (const x of d) { if (!isFinite(x)) bad++; ms += x * x; } res({ rms_dbfs: 10 * Math.log10(ms / d.length + 1e-20), nonfinite: bad }); }, 1200); }));
const rep = { grains: { ...a, ...rec }, density: { ...b, ...rec2 }, errors: errs };
fs.writeFileSync(path.join(here, 'drive-page.json'), JSON.stringify(rep, null, 1)); console.log(JSON.stringify(rep));
await browser.close();
