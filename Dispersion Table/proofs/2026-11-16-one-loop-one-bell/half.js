const E = require('./engine.js'); const SR = 48000, F1 = 220;
const HZ = [0.06895267704774057 * SR / (2 * Math.PI), 0.15315920738203367 * SR / (2 * Math.PI)];
const rOf = (s) => (s <= 0 ? 0 : 1 - Math.pow(0.0005, s));
function bellSpec(s) {
  const r = rOf(s), spec = { L: 0, interp: { kind: 'ap', d: 1.7 }, avg: false, bright: { kind: 'fir3', v: 0.03 }, rho: 0.9992, sections: HZ.map((hz) => ({ o: 2, r, th: 2 * Math.PI * hz / SR })) };
  let best = null; for (let L = 120; L <= 222; L++) { spec.L = L; const p = E.predictPartials(spec, 1, SR)[0]; if (p && (!best || Math.abs(E.cents(p, F1)) < Math.abs(best.c))) best = { L, c: E.cents(p, F1) }; } spec.L = best.L;
  let lo = 0.3, hi = 1.7; for (let i = 0; i < 40; i++) { const m = (lo + hi) / 2; spec.interp.d = m; if (E.predictPartials(spec, 1, SR)[0] > F1) lo = m; else hi = m; } spec.interp.d = (lo + hi) / 2; return spec;
}
const REF = [[1, 0.6, 8], [2, 0.8, 5], [2.4, 1.0, 4], [3, 0.4, 3], [4, 1.0, 3], [5, 0.5, 2], [5.33, 0.4, 2], [6, 0.3, 1.5], [8, 0.3, 1.2]];
function additive(len) { const y = new Float64Array(len); for (let i = 0; i < len; i++) { const t = i / SR, a = Math.min(1, i / 48); for (const [r, g, t60] of REF) y[i] += a * g * Math.exp(-6.91 * t / t60) * Math.sin(2 * Math.PI * r * F1 * t); } return y; }
const v = additive(Math.round(0.03 * SR)).map((x, i, a) => x * 0.15 * Math.cos(Math.PI / 2 * i / a.length));
for (const s of [0.5, 1]) {
  const sp = bellSpec(s), p = E.predictPartials(sp, 10, SR), y = E.runLoop(sp, v, SR * 4);
  const a = E.measurePartials(y, Math.round(0.2 * SR), 8192, SR, p, F1), b = E.measurePartials(y, Math.round(2.0 * SR), 8192, SR, p, F1);
  console.log(`knob ${s} r=${rOf(s).toFixed(4)}`);
  console.log('  ratios     ', p.map((f) => (f / F1).toFixed(2)).join(' '));
  console.log('  dB @0.2s   ', a.map(([, d]) => d.toFixed(0)).join(' '));
  console.log('  dB @2.0s   ', b.map(([, d]) => d.toFixed(0)).join(' '));
  console.log('  T60 s (pred)', p.map((f) => (60 / -E.predictDecay(sp, f, SR)).toFixed(0)).join(' '));
}
