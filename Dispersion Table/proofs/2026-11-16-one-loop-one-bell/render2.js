const E = require('./engine.js'); const R = require('./render.js'); const fs = require('fs');
const SR = 48000, F1 = 220, n = SR * 4;
// approximate tuned church bell: ratios to the hum, relative levels, T60 seconds (an illustration, not a measured bell)
const REF = [[1, 0.6, 8], [2, 0.8, 5], [2.4, 1.0, 4], [3, 0.4, 3], [4, 1.0, 3], [5, 0.5, 2], [5.33, 0.4, 2], [6, 0.3, 1.5], [8, 0.3, 1.2]];
function additive(len) { const y = new Float64Array(len); for (let i = 0; i < len; i++) { const t = i / SR, a = Math.min(1, i / 48);
  for (const [r, g, t60] of REF) y[i] += a * g * Math.exp(-6.91 * t / t60) * Math.sin(2 * Math.PI * r * F1 * t); } return y; }
function norm(y) { let m = 1e-9; for (const v of y) m = Math.max(m, Math.abs(v)); return y.map((v) => 0.8 * v / m); }
const ref = additive(n);
const voice = ref.slice(0, Math.round(0.03 * SR)).map((v, i, a) => v * 0.15 * Math.cos(Math.PI / 2 * i / a.length));
const s = R.bellSpec(1), pred = E.predictPartials(s, 10, SR);
const yv = E.runLoop(s, voice, n);
for (const t of [0.3, 2.0]) { const m = E.measurePartials(yv, Math.round(t * SR), 16384, SR, pred, F1); console.log('voiced loop @' + t + 's', m.map(([, d]) => d.toFixed(1)).join(' ')); }
let pk = 0; for (const v of yv) pk = Math.max(pk, Math.abs(v)); console.log('peak', pk.toFixed(2));
module.exports = { additive, REF };
