// Renders one listening file through the piece's own ki-dsp block on the dish's engine: a knock, then strings, through no knots, four in front, knots inside, and both, on one colony (seed 11, 170 threads).
import { readFileSync, writeFileSync } from 'node:fs';
const blk = (f, id) => readFileSync(new URL(f, import.meta.url), 'utf8').match(new RegExp('<script id="' + id + '">([\\s\\S]*?)</script>'))[1];
const X = new Function(blk('../../../Biomechanical Synthesis/Biomechanical Synthesis — rich — mycelial reverb.html', 'mycel-engine') + blk('../../Reverb Design — rich — tie a knot.html', 'rd-dsp') + blk('knots inside the threads.html', 'ki-dsp') + '\nreturn { mycelRng, rdRig, rdClone, rdRun, rdPhrase, rdFeed, rdTie, kiClone };')();
const SR = 48000, MAXS = 170, PAR = { rt: 3, damp: 0, tip: 0.8 };
const rg = X.rdRig(SR, 11, MAXS), st = { o: 0, t: 0 }, food = X.rdPhrase(40, 3, SR); while (!X.rdFeed(rg, food, st, 200, MAXS) && st.t < 400);
function knock() { const n = Math.round(0.09 * SR), d = new Float64Array(n), r = X.mycelRng(3); for (let i = 0; i < n; i++) { const t = i / SR; d[i] = 0.55 * Math.sin(6.283 * 640 * t) * Math.exp(-t * 70) + 0.3 * Math.sin(6.283 * 1510 * t) * Math.exp(-t * 110) + (i < 96 ? (r() * 2 - 1) * 0.5 * (1 - i / 96) : 0); } return d; }
const ways = [['no knots', 0, false], ['four knots in front', 0, true], ['knots inside every thread, 0.6', 0.6, false], ['inside, and four in front', 0.6, true]];
const L = [], R = [], cues = []; let t = 0;
for (const what of ['knock', 'strings']) for (const [name, g, fr] of ways) {
  const dry = what === 'strings' ? X.rdPhrase(6, 3, SR) : knock(), N = dry.length + Math.round(3.0 * SR), x = new Float64Array(N); x.set(dry); const xin = fr ? X.rdTie(x, 4, SR) : x;
  const wet = X.rdRun(X.kiClone(rg.col, PAR, { g, fair: true }, SR, MAXS), xin, N);
  let pk = 0; for (let i = 0; i < N; i++) pk = Math.max(pk, Math.abs(wet.L[i]), Math.abs(wet.R[i]));
  const k = 0.5 / pk, dg = what === 'strings' ? 0.6 : 0.5;
  for (let i = 0; i < N; i++) { const d = i < dry.length ? dg * dry[i] : 0; L.push(k * wet.L[i] + d); R.push(k * wet.R[i] + d); }
  for (let i = 0; i < SR * 0.6; i++) { L.push(0); R.push(0); }
  cues.push({ at_s: +t.toFixed(2), name: what + ' · ' + name }); t = L.length / SR;
}
let pk = 0; for (let i = 0; i < L.length; i++) pk = Math.max(pk, Math.abs(L[i]), Math.abs(R[i]));
const sc = 0.89 / pk, n = L.length, buf = Buffer.alloc(44 + n * 4);
buf.write('RIFF', 0); buf.writeUInt32LE(36 + n * 4, 4); buf.write('WAVE', 8); buf.write('fmt ', 12); buf.writeUInt32LE(16, 16); buf.writeUInt16LE(1, 20); buf.writeUInt16LE(2, 22); buf.writeUInt32LE(SR, 24); buf.writeUInt32LE(SR * 4, 28); buf.writeUInt16LE(4, 32); buf.writeUInt16LE(16, 34); buf.write('data', 36); buf.writeUInt32LE(n * 4, 40);
for (let i = 0; i < n; i++) { buf.writeInt16LE(Math.round(Math.max(-1, Math.min(1, L[i] * sc)) * 32767), 44 + i * 4); buf.writeInt16LE(Math.round(Math.max(-1, Math.min(1, R[i] * sc)) * 32767), 46 + i * 4); }
writeFileSync(new URL('knots-inside-walk.wav', import.meta.url), buf);
writeFileSync(new URL('walk-cues.json', import.meta.url), JSON.stringify({ seconds: +(n / SR).toFixed(2), colony: { seed: 11, threads: rg.col.nseg }, settings: 'carry 3 s, no damping, tips keep 20%, knot loss counted', cues }, null, 1));
console.log((n / SR).toFixed(1) + ' s, ' + rg.col.nseg + ' threads'); console.table(cues);
