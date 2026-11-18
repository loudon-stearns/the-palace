// Runs the Wave stop's claims in Node, through the same core and the same ltc.js the page runs, and
// fails if a number the page's words rest on moves. Run:  node "Projects/SMPTE LTC/room/check.mjs"
import path from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
const here = path.dirname(fileURLToPath(import.meta.url));
const require = createRequire(import.meta.url);
const L = require(path.join(here, '..', 'SMPTE LTC — rich — ltc.js'));
const W = require(path.join(here, 'wave-core.js'));
const SR = 48000;
let bad = 0;
const run = (s) => W.waveStop(L, { sampleRate: SR, rate: '30', ...s });
const said = (r) => (r.read.length ? r.read[r.read.length - 1].text : 'nothing');
function claim(words, ok, got) { console.log(`${ok ? '✓' : '✗'} ${words}${got !== undefined ? '  (' + got + ')' : ''}`); if (!ok) bad++; }
const near = (a, b, tol) => Math.abs(a - b) <= tol;

// step 1: one bit
const z = run({ bits: new Array(80).fill(0) }), o = run({ bits: new Array(80).fill(1) });
claim('all 0s at 30 fps sound at 1200 Hz', near(z.pitch, 1200, 5), z.pitch.toFixed(1));
claim('all 1s at 30 fps sound at 2400 Hz, an octave up', near(o.pitch, 2400, 5), o.pitch.toFixed(1));
claim('the reader names nothing in either: no sync word', !z.read.length && !o.read.length);
// step 2: a frame
const f = run({});
claim('01:00:00:00 at 30 reads back as itself', said(f) === '01:00:00:00', said(f));
claim('its zeros are even, and every frame starts pointing the same way', f.zeros % 2 === 0 && new Set(f.starts).size === 1, f.zeros + ' zeros, starts ' + f.starts.join(''));
claim('its pitch is fps × (80 + ones) / 2', near(f.pitch, 30 * (80 + f.ones) / 2, 5), f.pitch.toFixed(1) + ' vs ' + 30 * (80 + f.ones) / 2);
const f0 = run({ flips: [0] });
claim('flip bit 0: it reads 01:00:00:01, two fewer 0s, higher', said(f0) === '01:00:00:01' && f0.zeros === f.zeros - 2 && f0.pitch > f.pitch, said(f0) + ', ' + f0.zeros + ' zeros, ' + f0.pitch.toFixed(0) + ' Hz');
const fd = run({ flips: [0], honest: false });
claim('flip bit 0 with the polarity bit left alone: odd 0s, frames start alternately up and down', fd.zeros % 2 === 1 && fd.starts.join('').includes('+-'), fd.starts.join(''));
claim('...and this reader still reads it (it never looks at polarity)', said(fd) === '01:00:00:01', said(fd));
const fs70 = run({ flips: [70] });
claim('flip a bit in the sync word: the reader hears nothing', !fs70.read.length);
// step 3: upside down
const inv = run({ invert: true }), q = run({ level: 0.01 });
claim('upside down: same time, frames start pointing the other way', said(inv) === '01:00:00:00' && inv.starts[0] !== f.starts[0], inv.starts.join(''));
claim('40 dB down: same time', said(q) === '01:00:00:00');
// step 4: six rates
for (const rate of ['23.976', '24', '25', '29.97', '29.97 drop', '30']) {
  const r = run({ rate, frames: 30 }), want = L.RATES[rate].fps * (80 + r.ones) / 2;
  const names = [...new Set(r.read.map((x) => x.rate || '?'))].join(' then ');
  claim(`${rate}: pitch ${want.toFixed(1)} Hz, the reader settles on ${rate}`, near(r.pitch, want, 4) && r.read[r.read.length - 1].rate === rate, r.pitch.toFixed(1) + ' Hz, named ' + names);
}
const r23 = run({ rate: '23.976', frames: 30 });
claim('23.976: the first frame read is named 24, before two sync words can be timed', r23.read[0].rate === '24');
const dr = run({ rate: '29.97 drop', frames: 30 }), nd = run({ rate: '29.97', frames: 30 });
claim('drop-frame sets one flag bit: two fewer 0s, a little higher', dr.zeros === nd.zeros - 2 && dr.pitch > nd.pitch, dr.zeros + ' vs ' + nd.zeros);
// step 5: the edge
const s = run({ soft: true });
claim('softened to 25 µs, it reads the same', said(s) === '01:00:00:00');
console.log(bad ? `\n${bad} claim(s) failed` : '\nevery claim the Wave stop makes holds');
process.exit(bad ? 1 : 0);
