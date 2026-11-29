// check-plugin.mjs — the LTC Reader plugin held to the C++ careful reader it wraps.
//   node check-plugin.mjs        (after reader/plugin.sh build and a built ltc-cli)
// The real processBlock (VST Template's harness, the way a host calls it) reads every hostile
// file at three block sizes, and must name every frame ltc-cli's careful reader names, on the
// same sample, with the same time, time now, rate and fps. Then what a desk adds: the trust
// count, the pass-through, and silence when listen is off.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { readWith } from './cpp-reader.mjs';
import { probe } from './plugin-reader.mjs';
const here = path.dirname(fileURLToPath(import.meta.url));
const FILES = path.join(here, '../hostile/files');

function readWav(file) {   // the gauntlet's own reader, 16-bit, first channel
  const b = fs.readFileSync(file); let p = 12, sr = 0, ch = 1, data = null;
  while (p < b.length - 8) { const id = b.toString('ascii', p, p + 4), len = b.readUInt32LE(p + 4);
    if (id === 'fmt ') { ch = b.readUInt16LE(p + 10); sr = b.readUInt32LE(p + 12); }
    if (id === 'data') data = b.subarray(p + 8, p + 8 + len);
    p += 8 + len + (len & 1); }
  const n = data.length / (2 * ch), y = new Float32Array(n);
  for (let i = 0; i < n; i++) y[i] = data.readInt16LE(i * 2 * ch) / 32768;
  return { y, sr };
}

const RATES = ['23.976', '24', '25', '29.97', '29.97 drop', '30'];
const key = (fr) => [fr.at, fr.h, fr.m, fr.s, fr.f, fr.drop, fr.fps, fr.rate, fr.now.h, fr.now.m, fr.now.s, fr.now.f].join(' ');
let claims = 0, broken = 0;
const claim = (ok, what) => { claims++; if (!ok) { broken++; console.log('BROKEN  ' + what); } };

const answers = JSON.parse(fs.readFileSync(path.join(FILES, 'answers.json'), 'utf8'));
let framesTotal = 0, trustChecks = 0;
for (const a of answers) {
  const { y, sr } = readWav(path.join(FILES, a.name + '.wav'));
  const want = readWith('careful', y, sr).map(key);
  for (const block of [512, 64, 1]) {
    const { at, out, n } = probe(y, sr, { block, listen: 1, trust: 3 });
    const got = [];
    let first = -1, run = 0, runOk = true, trustOk = true;
    for (let i = 0; i < n; i++) {
      if (at('heard', i) === 1) {
        const ri = at('rate', i);
        got.push(key({ at: i, h: at('h', i), m: at('m', i), s: at('s', i), f: at('f', i), drop: at('drop', i) === 1, fps: at('fps', i),
          rate: ri < 0 ? '' : RATES[ri], now: { h: at('now_h', i), m: at('now_m', i), s: at('now_s', i), f: at('now_f', i) } }));
        if (first < 0) first = i;
      }
      // trusted is exactly run >= 3, and run only ever climbs by one, on a heard sample
      const r = at('run', i);
      if (r > run && !(r === run + 1 && at('heard', i) === 1)) runOk = false;
      if ((at('trusted', i) === 1) !== (r >= 3)) trustOk = false;
      run = r;
    }
    const same = got.length === want.length && got.every((g, i) => g === want[i]);
    claim(same, `${a.name} block ${block}: plugin read ${got.length} frames, careful reader ${want.length}`);
    claim(runOk && trustOk, `${a.name} block ${block}: run and trusted follow the heard frames`);
    let passOk = true; for (let i = 0; i < n; i++) if (out[i] !== y[i]) { passOk = false; break; }
    claim(passOk, `${a.name} block ${block}: listen on passes every sample through unchanged`);
    if (block === 512) { framesTotal += got.length; trustChecks++; }
  }
}
// listen off is silence
{ const { y, sr } = readWav(path.join(FILES, answers[0].name + '.wav'));
  const { out } = probe(y, sr, { listen: 0 });
  claim(out.every((v) => v === 0), 'listen off: the output is silent'); }
// broken on purpose: a reader that says it read a frame one sample late must fail the same comparison
{ const { y, sr } = readWav(path.join(FILES, answers[0].name + '.wav'));
  const want = readWith('careful', y, sr).map((fr) => key({ ...fr, at: fr.at + 1 }));
  const { at, n } = probe(y, sr);
  let i0 = -1; for (let i = 0; i < n; i++) if (at('heard', i) === 1) { i0 = i; break; }
  claim(want.length > 0 && !want[0].startsWith(i0 + ' '), 'a frame shifted by one sample is caught'); }

console.log(`${claims - broken} of ${claims} claims hold · ${framesTotal} frames across ${answers.length} files, each the same at blocks of 512, 64 and 1`);
process.exit(broken ? 1 : 0);
