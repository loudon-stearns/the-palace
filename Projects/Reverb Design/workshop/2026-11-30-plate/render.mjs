// Renders the walk as one listening file, through the piece's own rd-dsp block: each step a knock, then strings through the plate with the wobble off and on.
import { readFileSync, writeFileSync } from 'node:fs';
const src = readFileSync(new URL('the plate.html', import.meta.url), 'utf8').match(/<script id="rd-dsp">([\s\S]*?)<\/script>/)[1];
const S = new Function(src + '\nreturn { dpRender, dpSetting, scKnock, scPhrase };')();
const SR = 48000, D = (step, o) => S.dpSetting(step, Object.assign({ diff: 4, knots: 1, decay: 0.5, damp: 0.3, damp5: 0.0005, mod: true }, o));
const parts = [
  ['knock · 1 · four knots in front, no loop', D(1, {}), 'knock'],
  ['knock · 2 · the loop, knots untied', D(2, {}), 'knock'],
  ['knock · 3 · knots tied inside', D(3, {}), 'knock'],
  ['knock · 4 · the loop damped 0.3', D(4, {}), 'knock'],
  ['knock · 5 · Dattorro\'s numbers, wobble on', D(5, {}), 'knock'],
  ['strings · 2 · the loop, knots untied', D(2, {}), 'strings'],
  ['strings · 5 · Dattorro\'s numbers, decay 0.85, wobble off', D(5, { decay: 0.85, mod: false }), 'strings'],
  ['strings · 5 · Dattorro\'s numbers, decay 0.85, wobble on', D(5, { decay: 0.85, mod: true }), 'strings'],
];
const L = [], R = [], cues = []; let t = 0;
for (const [name, set, what] of parts) {
  const dry = what === 'strings' ? S.scPhrase(6, 3, SR) : S.scKnock(SR), N = dry.length + Math.round((set.tank ? 3.0 : 0.6) * SR), wet = S.dpRender(dry, set, SR, N);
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
writeFileSync(new URL('the-plate-walk.wav', import.meta.url), buf);
writeFileSync(new URL('walk-cues.json', import.meta.url), JSON.stringify({ seconds: +(n / SR).toFixed(2), peak_dbfs: +(20 * Math.log10(0.89)).toFixed(1), cues }, null, 1));
console.log((n / SR).toFixed(1) + ' s'); console.table(cues);
