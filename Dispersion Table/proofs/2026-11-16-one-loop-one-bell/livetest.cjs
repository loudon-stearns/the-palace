// Does the streamed loop ring where the round-trip condition says, at rest and after a sweep?
const fs = require('fs'), E = require('./engine.js');
const LoopCore = eval(fs.readFileSync(__dirname + '/live-core.js', 'utf8') + ';(new Function(CORE + "; return LoopCore;"))()');
const SR = 48000, F1 = 220;
const SECS = [0.06895267704774057 * 48000 / (2 * Math.PI), 0.15315920738203367 * 48000 / (2 * Math.PI)];
const rOf = (s) => (s <= 0 ? 0 : 1 - Math.pow(0.0005, s));
function bellSpec(s) {
  const r = rOf(s), spec = { L: 0, interp: { kind: 'ap', d: 1.7 }, avg: false, bright: { kind: 'fir3', v: 0.03 }, rho: 0.9992, sections: SECS.map((hz) => ({ o: 2, r, th: 2 * Math.PI * hz / SR })) };
  let best = null;
  for (let L = 120; L <= Math.round(SR / F1) + 2; L++) { spec.L = L; const p = E.predictPartials(spec, 1, SR)[0]; if (p && (!best || Math.abs(E.cents(p, F1)) < Math.abs(best.c))) best = { L, c: E.cents(p, F1) }; }
  spec.L = best.L; let lo = 0.3, hi = 1.7;
  for (let it = 0; it < 40; it++) { const m = (lo + hi) / 2; spec.interp.d = m; const p = E.predictPartials(spec, 1, SR)[0]; if (p > F1) lo = m; else hi = m; }
  spec.interp.d = (lo + hi) / 2; return spec;
}
const tgt = (s) => { const sp = bellSpec(s); return { t: 'target', D: sp.L + sp.interp.d, r: rOf(s) }; };
const strike = () => Float32Array.from({ length: 48 }, (_, i) => 0.9 * Math.sin(Math.PI * i / 48) ** 2);
function make(s) { const t = tgt(s); return new LoopCore({ sr: SR, D: t.D, r: t.r, cth: SECS.map((hz) => Math.cos(2 * Math.PI * hz / SR)), g: 0.03, rho: 0.9992 }); }
function run(core, secs, plan) {                     // plan(tSeconds) → knob or null; sends targets per 128-sample block like the page would
  const y = new Float64Array(Math.round(secs * SR)), blk = new Float32Array(128);
  for (let i = 0; i < y.length; i += 128) { const s = plan && plan(i / SR); if (s != null) core.msg(tgt(s)); core.run(blk); for (let j = 0; j < 128 && i + j < y.length; j++) y[i + j] = blk[j]; }
  return y;
}
function report(name, y, s) {
  const pred = E.predictPartials(bellSpec(s), 10, SR), meas = E.measurePartials(y, y.length - 32768, 32768, SR, pred, 220);
  let pk = 0, bad = 0; for (const v of y) { if (!isFinite(v)) bad++; pk = Math.max(pk, Math.abs(v)); }
  console.log(name, '| peak', pk.toFixed(3), 'nan', bad, '| cents off prediction:', pred.map((f, k) => E.cents(meas[k][0], f).toFixed(1)).join(' '));
}
for (const s of [0, 0.5, 1]) { const c = make(s); c.msg({ t: 'strike', x: strike() }); report(`rest at ${s}`, run(c, 2.5), s); }
{ const c = make(0); c.msg({ t: 'strike', x: strike() }); report('swept 0→1 over 2 s, then held', run(c, 4.5, (t) => Math.min(1, t / 2)), 1); }
{ const c = make(1); c.msg({ t: 'strike', x: strike() }); report('swept 1→0 over 2 s, then held', run(c, 4.5, (t) => Math.max(0, 1 - t / 2)), 0); }
// a click check: the largest sample-to-sample jump during a fast sweep, against the same at rest
function jump(y, a, b) { let m = 0; for (let i = a + 1; i < b; i++) m = Math.max(m, Math.abs(y[i] - y[i - 1])); return m; }
{ const c = make(0); c.msg({ t: 'strike', x: strike() }); const y = run(c, 2, (t) => (t < 1 ? 0 : Math.min(1, (t - 1) / 0.3)));
  console.log('largest step, at rest:', jump(y, 0.5 * SR, SR).toFixed(4), '| during a 0.3 s sweep:', jump(y, SR, 1.3 * SR).toFixed(4)); }
