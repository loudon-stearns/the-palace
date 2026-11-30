// Sweep: what does Schroeder's plan need to reach the dish's wash? combs × knots × ring time.
import { readFileSync, writeFileSync } from 'node:fs';
const src = readFileSync(new URL('combs then knots.html', import.meta.url), 'utf8').match(/<script id="rd-dsp">([\s\S]*?)<\/script>/)[1];
const S = new Function(src + '\nreturn { scPlan, scImpulse, scWash, scRt60 };')();
const SR = 48000, N = Math.round(2 * SR), rows = [];
for (const rt of [1, 2.5, 4]) for (const k of [4, 6, 8]) for (const j of [0, 2, 4]) {
  const y = S.scPlan(S.scImpulse(8), { combs: k, knots: j, rt, damp: 0 }, SR, N), w = S.scWash(y, SR);
  rows.push({ rt, combs: k, knots: j, wash_ms: isNaN(w.at) ? null : Math.round(w.at * 1000), best_of_noise: +w.peak.toFixed(2) });
}
console.table(rows); writeFileSync(new URL('sweep.json', import.meta.url), JSON.stringify(rows, null, 1));
