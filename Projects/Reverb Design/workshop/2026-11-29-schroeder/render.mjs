// Renders the walk as one listening file, through the piece's own rd-dsp block: each step a knock, then strings through Schroeder's plan and through Freeverb.
import { readFileSync, writeFileSync } from 'node:fs';
const src = readFileSync(new URL('combs then knots.html', import.meta.url), 'utf8').match(/<script id="rd-dsp">([\s\S]*?)<\/script>/)[1];
const S = new Function(src + '\nreturn { scRender, scKnock, scPhrase };')();
const SR = 48000, ui = { combs: 8, knots: 4, rt: 2.5, damp: 0.3, room: 0.5, damp5: 0.5, trueKnot: false };
const parts = [
  ['knock · 1 · one comb', { combs: 1, knots: 0, rt: 2.5, damp: 0 }, 'knock'],
  ['knock · 2 · eight combs side by side', { combs: 8, knots: 0, rt: 2.5, damp: 0 }, 'knock'],
  ['knock · 3 · eight combs, then four knots', { combs: 8, knots: 4, rt: 2.5, damp: 0 }, 'knock'],
  ['knock · 4 · the same, loops damped 0.3', { combs: 8, knots: 4, rt: 2.5, damp: 0.3 }, 'knock'],
  ['knock · 5 · Freeverb, its own allpass', { fv: true, room: 0.5, damp: 0.5, trueKnot: false }, 'knock'],
  ['knock · 5 · Freeverb, true knots instead', { fv: true, room: 0.5, damp: 0.5, trueKnot: true }, 'knock'],
  ['strings · four combs, four knots, damped 0.3', { combs: 4, knots: 4, rt: 2.5, damp: 0.3 }, 'strings'],
  ['strings · Freeverb, its own numbers', { fv: true, room: 0.5, damp: 0.5, trueKnot: false }, 'strings'],
];
const L = [], R = [], cues = []; let t = 0;
for (const [name, set, what] of parts) {
  const dry = what === 'strings' ? S.scPhrase(6, 3, SR) : S.scKnock(SR), N = dry.length + Math.round(3.0 * SR), wet = S.scRender(dry, set, SR, N);
  let pk = 0; for (let i = 0; i < N; i++) pk = Math.max(pk, Math.abs(wet.L[i]), Math.abs(wet.R[i]));
  const g = 0.5 / pk, dg = what === 'strings' ? 0.6 : 0.5;
  for (let i = 0; i < N; i++) { const d = i < dry.length ? dg * dry[i] : 0; L.push(g * wet.L[i] + d); R.push(g * wet.R[i] + d); }
  for (let i = 0; i < SR * 0.6; i++) { L.push(0); R.push(0); }
  cues.push({ at_s: +t.toFixed(2), name }); t = L.length / SR;
}
let pk = 0; for (let i = 0; i < L.length; i++) pk = Math.max(pk, Math.abs(L[i]), Math.abs(R[i]));
const sc = 0.89 / pk, n = L.length, buf = Buffer.alloc(44 + n * 4);
buf.write('RIFF', 0); buf.writeUInt32LE(36 + n * 4, 4); buf.write('WAVE', 8); buf.write('fmt ', 12); buf.writeUInt32LE(16, 16); buf.writeUInt16LE(1, 20); buf.writeUInt16LE(2, 22); buf.writeUInt32LE(SR, 24); buf.writeUInt32LE(SR * 4, 28); buf.writeUInt16LE(4, 32); buf.writeUInt16LE(16, 34); buf.write('data', 36); buf.writeUInt32LE(n * 4, 40);
for (let i = 0; i < n; i++) { buf.writeInt16LE(Math.round(Math.max(-1, Math.min(1, L[i] * sc)) * 32767), 44 + i * 4); buf.writeInt16LE(Math.round(Math.max(-1, Math.min(1, R[i] * sc)) * 32767), 46 + i * 4); }
writeFileSync(new URL('combs-then-knots-walk.wav', import.meta.url), buf);
writeFileSync(new URL('walk-cues.json', import.meta.url), JSON.stringify({ seconds: +(n / SR).toFixed(2), peak_dbfs: +(20 * Math.log10(0.89)).toFixed(1), cues }, null, 1));
console.log((n / SR).toFixed(1) + ' s'); console.table(cues);
