// Record what instrument.html actually sends to the speakers, in a real Chromium.
//
// Opens the page, taps every connection to ctx.destination with a raw-float
// recorder (no codec, nothing lossy), clicks each of the seven presets like a
// player would, and writes:
//   browser-capture.wav          the seven strikes as the browser played them
//   browser-capture-raw.json     each capture beside the page's own render() output
//                                for the same setting, scaled the way play() scales it
// browser_capture_check.py then compares the two sample by sample.
//
// Run: node browser_capture.mjs   (uses the STIGMERGY app's playwright)
import { createRequire } from 'node:module';
import { writeFileSync } from 'node:fs';
import { fileURLToPath, pathToFileURL } from 'node:url';
import path from 'node:path';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const require = createRequire(path.join(HERE, '../../../_ops/stigmergy/app/package.json'));
const { chromium } = require('playwright');

const TAP = `
(() => {
  window.__cap = { chunks: [], sr: 0, on: false };
  const orig = AudioNode.prototype.connect;
  AudioNode.prototype.connect = function (dest, ...rest) {
    if (dest instanceof AudioDestinationNode && !this.__tapped) {
      this.__tapped = true;
      const ctx = this.context;
      const sp = ctx.createScriptProcessor(4096, 1, 1);
      window.__cap.sr = ctx.sampleRate;
      sp.onaudioprocess = e => {
        const x = e.inputBuffer.getChannelData(0);
        if (window.__cap.on) window.__cap.chunks.push(Array.from(x));
        e.outputBuffer.getChannelData(0).fill(0);
      };
      orig.call(this, sp); orig.call(sp, dest);
    }
    return orig.call(this, dest, ...rest);
  };
})();`;

const browser = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] });
const page = await browser.newPage();
const errors = [];
page.on('pageerror', e => errors.push(String(e)));
await page.addInitScript(TAP);
await page.goto(pathToFileURL(path.join(HERE, 'instrument.html')).href);
await page.waitForTimeout(500);

const labels = await page.$$eval('#presets button', bs => bs.map(b => b.textContent));
const strikes = [];
for (const label of labels) {
  await page.evaluate(() => { window.__cap.chunks = []; window.__cap.on = true; });
  await page.click(`#presets button:text-is("${label}")`);
  await page.waitForTimeout(4600);              // render() caps a strike at 4.0 s
  const got = await page.evaluate(() => { window.__cap.on = false; return { sr: window.__cap.sr, x: window.__cap.chunks.flat() }; });
  // The reference: the page's own render() for the setting now on screen, scaled as play() scales it.
  const ref = await page.evaluate(() => {
    const y = render(st.cur.partials, F1, st.theta, ctx.sampleRate);
    let pk = 0; for (const v of y) pk = Math.max(pk, Math.abs(v));
    return { setting: setting(), y: Array.from(y, v => 0.9 * 0.45 * v / (pk || 1)) };
  });
  strikes.push({ label, sr: got.sr, captured: got.x, reference: ref.y, setting: ref.setting });
  console.log(`${label}: captured ${got.x.length} samples at ${got.sr} Hz, reference ${ref.y.length}`);
}
await browser.close();

// one WAV: every captured strike back to back (16-bit, mono)
const sr = strikes[0].sr;
const all = strikes.flatMap(s => s.captured);
const buf = Buffer.alloc(44 + all.length * 2);
buf.write('RIFF', 0); buf.writeUInt32LE(36 + all.length * 2, 4); buf.write('WAVEfmt ', 8);
buf.writeUInt32LE(16, 16); buf.writeUInt16LE(1, 20); buf.writeUInt16LE(1, 22);
buf.writeUInt32LE(sr, 24); buf.writeUInt32LE(sr * 2, 28); buf.writeUInt16LE(2, 32); buf.writeUInt16LE(16, 34);
buf.write('data', 36); buf.writeUInt32LE(all.length * 2, 40);
all.forEach((v, i) => buf.writeInt16LE(Math.max(-32768, Math.min(32767, Math.round(v * 32767))), 44 + 2 * i));
writeFileSync(path.join(HERE, 'browser-capture.wav'), buf);
writeFileSync(path.join(HERE, 'browser-capture-raw.json'), JSON.stringify({ errors, strikes }));
console.log(errors.length ? 'page errors: ' + errors.join(' | ') : 'no page errors');
