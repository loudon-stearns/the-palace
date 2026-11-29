const E = require('./engine.js'); const fs = require('fs');
const SR = 48000, F1 = 220, T = 4;
const BELL = { L: 215, d: 1.7, secs: [[0.9995, 0.06895267704774057], [0.9995, 0.15315920738203367]] };
function bellSpec(rScale) { // rScale in 0..1 walks the two sections from flat to the designed sharpness
  return { L: BELL.L, interp: { kind: 'ap', d: BELL.d }, avg: false, bright: { kind: 'fir3', v: 0.03 }, rho: 0.9992,
    sections: BELL.secs.map(([r, th]) => ({ o: 2, r: r * rScale, th })) };
}
function stringSpec() { return E.specFor(SR, F1, { interp: { kind: 'ap', d: 0.5 }, bright: { kind: 'fir3', v: 0.03 }, rho: 0.9992 }); }
function strike(n) { const x = new Float64Array(n); for (let i = 0; i < n; i++) x[i] = 0.9 * Math.sin(Math.PI * i / n) ** 2; return x; }
function norm(y) { let m = 1e-9; for (const v of y) m = Math.max(m, Math.abs(v)); return y.map((v) => 0.8 * v / m); }
function wav(path, y) { const b = Buffer.alloc(44 + y.length * 2); b.write('RIFF', 0); b.writeUInt32LE(36 + y.length * 2, 4); b.write('WAVEfmt ', 8);
  b.writeUInt32LE(16, 16); b.writeUInt16LE(1, 20); b.writeUInt16LE(1, 22); b.writeUInt32LE(SR, 24); b.writeUInt32LE(SR * 2, 28); b.writeUInt16LE(2, 32); b.writeUInt16LE(16, 34);
  b.write('data', 36); b.writeUInt32LE(y.length * 2, 40); y.forEach((v, i) => b.writeInt16LE(Math.round(Math.max(-1, Math.min(1, v)) * 32767), 44 + 2 * i)); fs.writeFileSync(path, b); }
module.exports = { bellSpec, stringSpec, strike };
if (require.main === module) {
  const n = SR * T;
  const s = bellSpec(1), pred = E.predictPartials(s, 10, SR);
  const y = E.runLoop(s, strike(48), n);
  const meas = E.measurePartials(y, Math.round(0.3 * SR), 32768, SR, pred, F1);
  console.log('predicted ratios', pred.map((f) => (f / F1).toFixed(3)).join(' '));
  console.log('measured ratios ', meas.map(([f]) => (f / F1).toFixed(3)).join(' '));
  console.log('pred vs meas cents', pred.map((f, k) => E.cents(meas[k][0], f).toFixed(2)).join(' '));
  console.log('level dB at 0.3s ', meas.map(([, db]) => db.toFixed(1)).join(' '));
  console.log('predicted decay dB/s', pred.map((f) => E.predictDecay(s, f, SR).toFixed(1)).join(' '));
  let pk = 0; for (const v of y) pk = Math.max(pk, Math.abs(v)); console.log('peak', pk.toFixed(2));
  wav('loop-bell.wav', norm(y));
  const st = stringSpec(); wav('loop-string.wav', norm(E.runLoop(st, strike(48), n)));
}
