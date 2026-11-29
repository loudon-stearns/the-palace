// bench.mjs — play the four browser instruments the way a hand would, in
// headless Chromium, and time them. Two questions the trail kept leaving open:
//   do the keys and MIDI paths actually make sound?   (computer keys pressed
//       for real; MIDI as note bytes from a stand-in input, since headless
//       Chrome has no MIDI device — this tests the page's handling of the
//       bytes, not a driver)
//   does the main thread keep up?   every audio callback is timed against its
//       budget (512 samples at the context's rate); the Hands page, with the
//       Conductor running all four lanes at once, is the heavy case.
//
//   node bench.mjs  -> bench.json (and a PASS/FAIL line per claim)
//
// It writes only bench.json beside itself.
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
const here = path.dirname(fileURLToPath(import.meta.url));
const palace = path.resolve(here, '../../..');
const require = createRequire(path.join(palace, '_ops/stigmergy/app/package.json'));
const { chromium } = require('playwright');

// Runs before the page: every script processor's callback is timed and its
// output measured; Web MIDI is a stand-in with one input the bench can play.
const INIT = `(() => {
  window.__blocks = []; window.__phase = 'idle';
  const mk = AudioContext.prototype.createScriptProcessor;
  AudioContext.prototype.createScriptProcessor = function (...a) {
    const node = mk.apply(this, a), ctx = this; let fn = null;
    Object.defineProperty(node, 'onaudioprocess', {
      get() { return fn; },
      set(f) { fn = f; node.addEventListener('audioprocess', (e) => {
        const t0 = performance.now(); f.call(node, e); const ms = performance.now() - t0;
        const x = e.outputBuffer.getChannelData(0); let s = 0, pk = 0, bad = 0;
        for (let i = 0; i < x.length; i++) { const v = x[i]; if (!Number.isFinite(v)) { bad++; continue; } s += v * v; const a = Math.abs(v); if (a > pk) pk = a; }
        window.__blocks.push([window.__phase, ms, Math.sqrt(s / x.length), pk, bad, x.length, ctx.sampleRate]);
      }); },
    });
    return node;
  };
  const input = { onmidimessage: null };
  window.__midi = (bytes) => input.onmidimessage && input.onmidimessage({ data: new Uint8Array(bytes) });
  navigator.requestMIDIAccess = () => Promise.resolve({ inputs: new Map([['bench', input]]), outputs: new Map() });
})();`;

// a script per instrument: [phase, action, seconds to wait after]
const K = (k) => ['key', k], U = (k) => ['up', k], M = (b) => ['midi', b];
const PLAYS = {
  singer: [
    ['keys', K('a'), 1.2], ['keys', U('a'), 0.1], ['keys', K('g'), 1.0], ['keys', U('g'), 1.0],
    ['midi', M([0x90, 60, 100]), 1.2], ['midi', M([0x80, 60, 0]), 1.5],
  ],
  atlas: [
    ['keys', K('1'), 0.8], ['keys', K('w'), 0.8], ['keys', K(' '), 1.5], ['keys', K(' '), 1.5],
    ['midi', M([0x90, 57, 100]), 1.2], ['midi', M([0x80, 57, 0]), 1.5],
  ],
  threshold: [
    ['keys', K('a'), 1.5], ['keys', U('a'), 1.5],
    ['midi', M([0x90, 40, 100]), 1.5], ['midi', M([0x80, 40, 0]), 1.5],
  ],
  hands: [
    ['keys', K('z'), 0.6], ['keys', K('x'), 0.6], ['keys', K('c'), 0.6],
    ['lanes', K(' '), 6.0], ['lanes', K(' '), 1.0],
    ['midi', M([0x99, 36, 110]), 0.6], ['midi', M([0x99, 38, 110]), 0.8],
  ],
};

const browser = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] });
const out = { ran: new Date().toISOString(), note: 'headless Chromium on this Mac; budget = block length / sample rate; MIDI from a stand-in input', instruments: {} };
let fails = 0;
const check = (name, ok, detail) => { console.log(`${ok ? 'PASS' : 'FAIL'}  ${name}  (${detail})`); if (!ok) fails++; };
const db = (r) => (r > 0 ? (20 * Math.log10(r)).toFixed(1) : '-inf');

for (const [name, play] of Object.entries(PLAYS)) {
  const page = await browser.newPage();
  await page.addInitScript(INIT);
  const errs = []; page.on('pageerror', (e) => errs.push(String(e)));
  await page.goto('file://' + path.join(here, name + '.html'));
  await page.waitForTimeout(400);
  for (const [phase, [kind, arg], wait] of play) {
    await page.evaluate((p) => { window.__phase = p; }, phase);
    if (kind === 'key') await page.keyboard.down(arg);
    else if (kind === 'up') await page.keyboard.up(arg);
    else await page.evaluate((b) => window.__midi(b), arg);
    if (kind === 'key' && arg === ' ') await page.keyboard.up(' ');
    await page.waitForTimeout(wait * 1000);
  }
  const blocks = await page.evaluate(() => window.__blocks);
  const midiLabel = await page.evaluate(() => (document.getElementById('midi') || {}).textContent || '(no label)');
  await page.close();

  const sr = blocks.length ? blocks[0][6] : 0, len = blocks.length ? blocks[0][5] : 0, budget = (1000 * len) / sr;
  const by = {};
  for (const [ph, ms, rms, pk, bad] of blocks) { const b = (by[ph] ||= { n: 0, peakRms: 0, peak: 0, bad: 0, ms: [] }); b.n++; b.peakRms = Math.max(b.peakRms, rms); b.peak = Math.max(b.peak, pk); b.bad += bad; b.ms.push(ms); }
  const all = blocks.map((b) => b[1]).sort((a, b) => a - b);
  const q = (a, f) => a[Math.min(a.length - 1, Math.floor(f * a.length))] || 0;
  const r = { sampleRate: sr, block: len, budget_ms: +budget.toFixed(2), blocks: blocks.length, midi_label: midiLabel, page_errors: errs, phases: {} };
  for (const [ph, b] of Object.entries(by)) {
    const s = b.ms.sort((a, c) => a - c);
    r.phases[ph] = { blocks: b.n, loudest_block_dBFS: +db(b.peakRms), peak: +b.peak.toFixed(3), nonfinite: b.bad, median_ms: +q(s, 0.5).toFixed(3), p99_ms: +q(s, 0.99).toFixed(3), max_ms: +s[s.length - 1].toFixed(3), max_share_of_budget: +(s[s.length - 1] / budget).toFixed(3) };
  }
  r.max_ms = +(all[all.length - 1] || 0).toFixed(3);
  // the first callbacks pay for the engines' first compile; a hiccup there is
  // a one-time stutter on the first note, not a page that can't keep up
  const warm = Math.ceil((0.25 * sr) / len), worstAt = blocks.findIndex((b) => b[1] === all[all.length - 1]);
  r.worst_block_index = worstAt;
  r.first_callbacks_ms = blocks.slice(0, 4).map((b) => +b[1].toFixed(2));
  r.max_ms_after_warmup = +Math.max(0, ...blocks.slice(warm).map((b) => b[1])).toFixed(3);
  out.instruments[name] = r;

  check(`${name}: no page errors`, errs.length === 0, errs[0] || 'none');
  for (const ph of ['keys', 'midi', 'lanes']) if (r.phases[ph]) check(`${name}: ${ph} make sound`, r.phases[ph].loudest_block_dBFS > -50, `loudest block ${r.phases[ph].loudest_block_dBFS} dBFS`);
  check(`${name}: nothing clips or goes non-finite`, Object.values(r.phases).every((p) => p.peak <= 1 && p.nonfinite === 0), `peak ${Math.max(...Object.values(r.phases).map((p) => p.peak)).toFixed(3)}`);
  check(`${name}: after the first quarter second, every callback under half its budget`, r.max_ms_after_warmup < budget / 2, `worst ${r.max_ms_after_warmup} ms of ${budget.toFixed(2)} ms`);
  check(`${name}: even the first callbacks fit the budget`, r.max_ms < budget, `worst ${r.max_ms} ms at block ${r.worst_block_index}; first four ${r.first_callbacks_ms.join(', ')} ms`);
}
await browser.close();
fs.writeFileSync(path.join(here, 'bench.json'), JSON.stringify(out, null, 2) + '\n');
console.log(fails ? `${fails} FAIL` : 'all PASS');
process.exit(fails ? 1 : 0);
