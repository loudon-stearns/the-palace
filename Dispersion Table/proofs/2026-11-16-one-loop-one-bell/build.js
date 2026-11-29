// Constructive: a harmonic loop at 220 Hz, plus sharp second-order sections that each insert one partial where they sit.
const E = require('./engine.js');
const SR = 48000, F1 = 220;
function spec(inserts, r, extra) {
  const sections = inserts.map((f) => ({ o: 2, r, th: 2 * Math.PI * f / SR }));
  return E.specFor(SR, F1, Object.assign({ interp: { kind: 'ap', d: 0.5 }, sections, rho: 1 }, extra || {}));
}
module.exports = { spec, SR, F1 };
if (require.main === module) {
  for (const r of [0, 0.5, 0.8, 0.9, 0.95, 0.98, 0.99]) {
    const s = spec([528, 1172.6], r);
    const p = E.predictPartials(s, 11, SR);
    console.log('r', r, 'L', s.L, p.map((f) => (f / F1).toFixed(3)).join(' '));
  }
}
