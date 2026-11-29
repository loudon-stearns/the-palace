const E = require('./engine.js');
const SR = 48000, F1 = 220;
const A = [1, 2, 2.4, 3, 4, 5, 5.33, 6, 7, 8];
function mk(L, d, fs, r) { return { L, interp: { kind: 'ap', d }, avg: false, bright: null, rho: 1, sections: fs.map((f) => ({ o: 2, r, th: 2 * Math.PI * f / SR })) }; }
function cost(L, x, T) {
  const d = 0.3 + 1.4 / (1 + Math.exp(-x[0])), r = 0.9995 / (1 + Math.exp(-x[1]));
  const s = mk(L, d, [x[2], x[3]], r), p = E.predictPartials(s, T.length, SR);
  if (p.length < T.length) return [1e9, s, p];
  let c = 0; for (let k = 0; k < T.length; k++) { const e = E.cents(p[k], T[k] * F1); c += e * e; } return [c, s, p];
}
function nm(f, p0, it) { const n = p0.length; let S = [p0.slice()]; const st=[1,1,30,60]; for (let i = 0; i < n; i++) { const q = p0.slice(); q[i] += st[i]; S.push(q); } let F = S.map(f);
  for (let t = 0; t < it; t++) { const o = F.map((_, i) => i).sort((a, b) => F[a] - F[b]); S = o.map((i) => S[i]); F = o.map((i) => F[i]);
    const c = new Array(n).fill(0); for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) c[j] += S[i][j] / n;
    const xr = c.map((v, j) => 2 * v - S[n][j]), fr = f(xr);
    if (fr < F[0]) { const xe = c.map((v, j) => 3 * v - 2 * S[n][j]), fe = f(xe); if (fe < fr) { S[n] = xe; F[n] = fe; } else { S[n] = xr; F[n] = fr; } }
    else if (fr < F[n - 1]) { S[n] = xr; F[n] = fr; }
    else { const xc = c.map((v, j) => 0.5 * (v + S[n][j])), fc = f(xc); if (fc < F[n]) { S[n] = xc; F[n] = fc; } else for (let i = 1; i <= n; i++) { S[i] = S[i].map((v, j) => 0.5 * (v + S[0][j])); F[i] = f(S[i]); } } }
  return S[0]; }
let best = null;
for (let L = 196; L <= 216; L++) for (const r0 of [4, 6, 8]) {
  const x = nm((x) => cost(L, x, A)[0], [0, r0, 528, 1172.6], 1500);
  const [c, s, p] = cost(L, x, A);
  if (!best || c < best.c) best = { c, L, x, s, p };
}
const p = E.predictPartials(best.s, 14, SR);
console.log(JSON.stringify({ rms: Math.sqrt(best.c / A.length), L: best.L, d: best.s.interp.d, sections: best.s.sections, ratios: p.map((f) => +(f / F1).toFixed(3)), err: A.map((t, k) => +E.cents(p[k], t * F1).toFixed(1)) }));
