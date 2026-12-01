// Drives ceiling-test.html in Playwright's Firefox or WebKit (Safari's engine), the same way
// drive_ceiling.mjs drives Chrome: press Start, let the climb run, save the page's own report.
// Serve the bundle first: python3 -m http.server 8765 (from the bundle). Run: node ceiling/drive_ceiling_cross.mjs firefox|webkit
// Headless, no sound card, and neither engine reports underruns, so a rung here is judged on the
// worklet's mean load alone. It proves the page runs and measures in these engines; it is not the
// ear test, and Playwright's WebKit is Safari's engine, not Safari itself.
import { firefox, webkit } from '../../../_ops/stigmergy/app/node_modules/playwright-core/index.mjs';
import path from 'path'; import fs from 'fs'; import { fileURLToPath } from 'url';
const which = process.argv[2] || 'firefox', engine = { firefox, webkit }[which];
const here = path.dirname(fileURLToPath(import.meta.url)), url = 'http://localhost:8765/ceiling-test.html';
const opts = which === 'firefox' ? { headless: true, firefoxUserPrefs: { 'media.autoplay.default': 0, 'media.autoplay.blocking_policy': 0 } } : { headless: true };
const browser = await engine.launch(opts);
const page = await browser.newPage({ viewport: { width: 1280, height: 760 } });
const errs = []; page.on('pageerror', e => errs.push(String(e))); page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
await page.goto(url); await page.waitForTimeout(800);
await page.click('#go');
await page.waitForTimeout(27000);
await page.screenshot({ path: path.join(here, `ceiling-midclimb-${which}.png`) });
await page.waitForFunction(() => document.getElementById('report').value.length > 0, null, { timeout: 120000 }).catch(() => errs.push('climb did not finish in time'));
await page.screenshot({ path: path.join(here, `ceiling-done-${which}.png`) });
const rep = await page.evaluate(() => document.getElementById('report').value);
const state = await page.evaluate(() => (typeof ac !== 'undefined' && ac) ? ac.state : 'none').catch(() => '?');
fs.writeFileSync(path.join(here, `ceiling-headless-${which}.json`), JSON.stringify({ engine: which, version: browser.version(), audioState: state, report: rep ? JSON.parse(rep) : null, errors: errs }, null, 1));
console.log(which, browser.version(), state, rep ? JSON.parse(rep).cleanUpTo : null, '\nerrors:', errs);
await browser.close();
