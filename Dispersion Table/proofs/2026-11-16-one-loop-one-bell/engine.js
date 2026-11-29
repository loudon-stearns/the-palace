// ---- engine: one loop, one filter slot (pure; run by the page and by its check) ----
// Every phase here is a LAG: how far behind a frequency comes out, in radians, positive for a delay.
// w is radians per sample, 0 to pi.
function lagAP1(w, a) { return w - 2 * Math.atan2(a * Math.sin(w), 1 + a * Math.cos(w)); }          // (a + z⁻¹) ⁄ (1 + a z⁻¹)
function lagAP2(w, r, th) {                                                                          // poles r·e^{±jθ}
  return 2 * w + 2 * Math.atan2(r * Math.sin(w - th), 1 - r * Math.cos(w - th)) + 2 * Math.atan2(r * Math.sin(w + th), 1 - r * Math.cos(w + th));
}
function gdAP1(w, a) { return (1 - a * a) / (1 + 2 * a * Math.cos(w) + a * a); }
function gdAP2(w, r, th) { const g = (x) => (1 - r * r) / (1 - 2 * r * Math.cos(x) + r * r); return g(w - th) + g(w + th); }
function magAP2(w, r, th) {                                                                          // |H| of the second-order allpass, computed, not assumed
  const c = Math.cos(th);
  const nr = r * r - 2 * r * c * Math.cos(w) + Math.cos(2 * w), ni = 2 * r * c * Math.sin(w) - Math.sin(2 * w);
  const dr = 1 - 2 * r * c * Math.cos(w) + r * r * Math.cos(2 * w), di = 2 * r * c * Math.sin(w) - r * r * Math.sin(2 * w);
  return Math.hypot(nr, ni) / Math.hypot(dr, di);
}
function lagLin(w, d) { return Math.atan2(d * Math.sin(w), (1 - d) + d * Math.cos(w)); }               // (1 − d) + d z⁻¹, read between samples
function lagOnePole(w, p) { return Math.atan2(p * Math.sin(w), 1 - p * Math.cos(w)); }                  // (1 − p) ⁄ (1 − p z⁻¹)
function magOnePole(w, p) { return (1 - p) / Math.hypot(1 - p * Math.cos(w), p * Math.sin(w)); }
function magFir3(w, g) { return Math.abs(1 - 2 * g + 2 * g * Math.cos(w)); }                            // g + (1 − 2g) z⁻¹ + g z⁻², lag exactly w
// the coefficient that gives a first-order allpass a low-frequency delay of D samples
function apCoefFor(D) { return (1 - D) / (1 + D); }
// the page's recipe: M second-order sections, centres log-spaced from lo to hi Hz, one pole radius for all
function logSections(M, lo, hi, r, sr) {
  const out = [];
  for (let i = 0; i < M; i++) out.push({ o: 2, r, th: 2 * Math.PI * lo * Math.pow(hi / lo, M > 1 ? i / (M - 1) : 0) / sr });
  return out;
}
// the stiff string's recipe: M identical first-order sections
function stiffSections(M, D) { const a = apCoefFor(D), out = []; for (let i = 0; i < M; i++) out.push({ o: 1, a }); return out; }

// A loop: a bare delay of L whole samples, then what reads between samples (interp), then the loop filter.
// spec = { L, interp: null | { kind: 'lin'|'ap', d }, avg: bool, bright: null | { kind: 'fir3'|'onepole', v }, sections: [...], rho }
function loopLag(spec, w) {
  let s = w * spec.L;
  if (spec.interp) s += spec.interp.kind === 'lin' ? lagLin(w, spec.interp.d) : lagAP1(w, apCoefFor(spec.interp.d));
  if (spec.avg) s += w / 2;
  if (spec.bright) s += spec.bright.kind === 'fir3' ? w : lagOnePole(w, spec.bright.v);
  for (const q of spec.sections || []) s += q.o === 1 ? lagAP1(w, q.a) : lagAP2(w, q.r, q.th);
  return s;
}
// the filter's own lag, everything but the bare delay: θ(f) on the page
function filterLag(spec, w) { return loopLag(spec, w) - w * spec.L; }
// the loop's whole delay at low frequency, in samples (the fundamental's trip)
function loopDcDelay(spec) { const e = 1e-6; return loopLag(spec, e) / e; }
// the round-trip condition, ω·L + θ(ω) = 2πk, solved for each k (the lag only ever grows, so bisection finds the one root)
function predictPartials(spec, K, sr) {
  const out = [];
  for (let k = 1; k <= K; k++) {
    const t = 2 * Math.PI * k; let lo = 0, hi = Math.PI;
    if (loopLag(spec, hi) < t) break;
    for (let it = 0; it < 64; it++) { const m = (lo + hi) / 2; if (loopLag(spec, m) < t) lo = m; else hi = m; }
    out.push((lo + hi) / 2 * sr / (2 * Math.PI));
  }
  return out;
}
// shorten the bare delay so the fundamental keeps its pitch: the filter's low-frequency delay comes out of L
function specFor(sr, f0, parts) {
  const spec = Object.assign({ L: 0, interp: null, avg: false, bright: null, sections: [], rho: 1 }, parts);
  spec.L = 0; const dc = loopDcDelay(spec);
  spec.L = Math.max(2, Math.round(sr / f0 - dc));
  return spec;
}
// Run the loop. Its first samples are `init` leaving the tap; after that every sample is the output one trip ago,
// through the loop's filter. Filter state runs from the start, so the loop is one causal system throughout.
function runLoop(spec, init, n) {
  const y = new Float64Array(n), L = spec.L, secs = spec.sections || [], S = secs.length, rho = spec.rho == null ? 1 : spec.rho;
  const x1 = new Float64Array(S), x2 = new Float64Array(S), y1 = new Float64Array(S), y2 = new Float64Array(S);
  let ip = 0, iq = 0, ap = 0, bp = 0, bq = 0, bo = 0;
  const ia = spec.interp && spec.interp.kind === 'ap' ? apCoefFor(spec.interp.d) : 0;
  for (let i = 0; i < n; i++) {
    let u = i - L >= 0 ? y[i - L] : 0;
    if (spec.interp) {
      if (spec.interp.kind === 'lin') { const v = (1 - spec.interp.d) * u + spec.interp.d * ip; ip = u; u = v; }
      else { const v = ia * u + ip - ia * iq; ip = u; iq = v; u = v; }
    }
    if (spec.avg) { const v = 0.5 * (u + ap); ap = u; u = v; }
    if (spec.bright) {
      if (spec.bright.kind === 'fir3') { const g = spec.bright.v, v = g * u + (1 - 2 * g) * bp + g * bq; bq = bp; bp = u; u = v; }
      else { const p = spec.bright.v; bo = (1 - p) * u + p * bo; u = bo; }
    }
    for (let s = 0; s < S; s++) {
      const q = secs[s]; let v;
      if (q.o === 1) v = q.a * u + x1[s] - q.a * y1[s];
      else { const c = 2 * q.r * Math.cos(q.th), r2 = q.r * q.r; v = r2 * u - c * x1[s] + x2[s] + c * y1[s] - r2 * y2[s]; }
      x2[s] = x1[s]; x1[s] = u; y2[s] = y1[s]; y1[s] = v; u = v;
    }
    y[i] = i < init.length ? init[i] : rho * u;
  }
  return y;
}
// a stored cycle of P samples, zero mean, peak 1
function makeCycle(kind, P) {
  const y = new Float64Array(P);
  for (let i = 0; i < P; i++) {
    const t = i / P;
    if (kind === 'saw') y[i] = 1 - 2 * t;
    else if (kind === 'pulse') y[i] = t < 0.2 ? 1 : 0;
    else { y[i] = 0; for (let k = 1; k <= 6; k++) y[i] += Math.sin(2 * Math.PI * k * t) / (k * k); }
  }
  let m = 0; for (let i = 0; i < P; i++) m += y[i]; m /= P;
  let pk = 1e-9; for (let i = 0; i < P; i++) { y[i] -= m; pk = Math.max(pk, Math.abs(y[i])); }
  for (let i = 0; i < P; i++) y[i] /= pk;
  return y;
}
// a pluck: N samples of noise, zero mean, peak 0.8 (seeded, so a check can repeat it)
function noiseBurst(N, seed) {
  let s = seed >>> 0 || 1; const b = new Float64Array(N);
  for (let i = 0; i < N; i++) { s ^= s << 13; s >>>= 0; s ^= s >>> 17; s ^= s << 5; s >>>= 0; b[i] = (s / 4294967296) * 2 - 1; }
  let m = 0; for (let i = 0; i < N; i++) m += b[i]; m /= N;
  let pk = 1e-9; for (let i = 0; i < N; i++) { b[i] -= m; pk = Math.max(pk, Math.abs(b[i])); }
  for (let i = 0; i < N; i++) b[i] *= 0.8 / pk;
  return b;
}
// a reader sweeping the stored cycle once per period (the period may be fractional; it reads between samples by a straight line)
function readTable(cyc, period, n) {
  const P = cyc.length, out = new Float64Array(n), step = P / period;
  for (let i = 0; i < n; i++) { const pos = (i * step) % P, i0 = Math.floor(pos), f = pos - i0; out[i] = cyc[i0] + f * (cyc[(i0 + 1) % P] - cyc[i0]); }
  return out;
}
function maxDiff(a, b, n) { let m = 0; for (let i = 0; i < n; i++) m = Math.max(m, Math.abs(a[i] - b[i])); return m; }
// radix-2 FFT, in place
function fft(re, im) {
  const n = re.length; let j = 0;
  for (let i = 1; i < n; i++) { let bit = n >> 1; for (; j & bit; bit >>= 1) j ^= bit; j ^= bit; if (i < j) { let t = re[i]; re[i] = re[j]; re[j] = t; t = im[i]; im[i] = im[j]; im[j] = t; } }
  for (let len = 2; len <= n; len <<= 1) {
    const half = len >> 1, ang = -2 * Math.PI / len;
    for (let k = 0; k < half; k++) {
      const wr = Math.cos(ang * k), wi = Math.sin(ang * k);
      for (let i = k; i < n; i += len) {
        const r2 = re[i + half] * wr - im[i + half] * wi, i2 = re[i + half] * wi + im[i + half] * wr;
        re[i + half] = re[i] - r2; im[i + half] = im[i] - i2; re[i] += r2; im[i] += i2;
      }
    }
  }
}
// Hann-windowed spectrum (dB) of N samples from start, zero-padded pad times (so its bins are pad times finer)
function spectrumDb(x, start, N, pad) {
  const F = N * (pad || 1), re = new Float64Array(F), im = new Float64Array(F);
  for (let i = 0; i < N; i++) re[i] = (x[start + i] || 0) * (0.5 - 0.5 * Math.cos(2 * Math.PI * i / N));
  fft(re, im);
  const out = new Float64Array(F / 2);
  for (let i = 0; i < F / 2; i++) out[i] = 10 * Math.log10(re[i] * re[i] + im[i] * im[i] + 1e-300);
  return out;
}
// the strongest peak within ±half Hz of f, refined by a parabola through three bins; returns [Hz, dB]
function peakNear(db, binHz, f, half) {
  const a = Math.max(1, Math.floor((f - half) / binHz)), b = Math.min(db.length - 2, Math.ceil((f + half) / binHz)); let m = a;
  for (let i = a; i <= b; i++) if (db[i] > db[m]) m = i;
  const l = db[m - 1], c = db[m], r = db[m + 1], d = l - 2 * c + r, off = d < 0 ? 0.5 * (l - r) / d : 0;
  return [(m + off) * binHz, c - 0.25 * (l - r) * off];
}
// where the sound's partials really are: each predicted partial, looked for in the measured spectrum (N samples, padded eight times)
function measurePartials(y, start, N, sr, guesses, spacing) {
  const db = spectrumDb(y, start, N, 8), bin = sr / (8 * N);
  return guesses.map((f) => peakNear(db, bin, f, 0.3 * spacing));
}
// the longest window, 4096 to 32768 samples, over which the loop's first partials lose no more than 60 dB
function windowFor(spec, guesses, sr) {
  let worst = 0; for (const f of guesses.slice(0, 6)) worst = Math.max(worst, -predictDecay(spec, f, sr));
  let N = 32768; while (N > 4096 && worst * N / sr > 60) N /= 2;
  return N;
}
function cents(a, b) { return 1200 * Math.log2(a / b); }
// how far each partial sits from n times the first, in cents
function deviations(fs) { return fs.map((f, i) => cents(f, (i + 1) * fs[0])); }
// the piano's law, f_n = n·f₀·√(1 + B n²), fitted to the partials by least squares over B (f₀ follows from partial 1);
// returns the B, and the worst miss of the law in cents
function fitPiano(fs) {
  const dev = deviations(fs), K = fs.length;
  const law = (B, n) => 1200 * Math.log2(n * Math.sqrt(1 + B * n * n) / (n * Math.sqrt(1 + B)));
  let lo = -1e-5, hi = 0.05;
  const err = (B) => { let s = 0; for (let n = 2; n <= K; n++) { const e = dev[n - 1] - law(B, n); s += e * e; } return s; };
  for (let it = 0; it < 200; it++) { const a = lo + (hi - lo) / 3, b = hi - (hi - lo) / 3; if (err(a) < err(b)) hi = b; else lo = a; }
  const B = (lo + hi) / 2; let worst = 0;
  for (let n = 2; n <= K; n++) worst = Math.max(worst, Math.abs(dev[n - 1] - law(B, n)));
  return { B, worst, spread: Math.max(...dev.map(Math.abs)) };
}
// the loop's gain per trip at w: everything but the allpasses takes some level
function loopGain(spec, w) {
  let g = spec.rho == null ? 1 : spec.rho;
  if (spec.interp && spec.interp.kind === 'lin') g *= Math.hypot((1 - spec.interp.d) + spec.interp.d * Math.cos(w), spec.interp.d * Math.sin(w));
  if (spec.avg) g *= Math.abs(Math.cos(w / 2));
  if (spec.bright) g *= spec.bright.kind === 'fir3' ? magFir3(w, spec.bright.v) : magOnePole(w, spec.bright.v);
  return g;
}
// how long one trip takes at w, in samples (the slope of the lag)
function loopGroupDelay(spec, w) { const e = 1e-5; return (loopLag(spec, w + e) - loopLag(spec, w - e)) / (2 * e); }
// how fast the partial at f dies, in dB a second: the trip's loss, times the trips a second at that frequency
function predictDecay(spec, f, sr) { const w = 2 * Math.PI * f / sr; return 20 * Math.log10(loopGain(spec, w)) * sr / loopGroupDelay(spec, w); }
// a signal through the filter sections alone, no loop
function runChain(sections, x) {
  const S = sections.length, x1 = new Float64Array(S), x2 = new Float64Array(S), y1 = new Float64Array(S), y2 = new Float64Array(S), out = new Float64Array(x.length);
  for (let i = 0; i < x.length; i++) {
    let u = x[i];
    for (let s = 0; s < S; s++) {
      const q = sections[s]; let v;
      if (q.o === 1) v = q.a * u + x1[s] - q.a * y1[s];
      else { const c = 2 * q.r * Math.cos(q.th), r2 = q.r * q.r; v = r2 * u - c * x1[s] + x2[s] + c * y1[s] - r2 * y2[s]; }
      x2[s] = x1[s]; x1[s] = u; y2[s] = y1[s]; y1[s] = v; u = v;
    }
    out[i] = u;
  }
  return out;
}
// a level at f, from two windows dt seconds apart: how many dB a second it lost
function measureDecay(y, sr, f, t0, dt, N) {
  const a = Math.round(t0 * sr), b = Math.round((t0 + dt) * sr), bin = sr / N;
  const la = peakNear(spectrumDb(y, a, N), bin, f, 3 * bin)[1], lb = peakNear(spectrumDb(y, b, N), bin, f, 3 * bin)[1];
  return (lb - la) / dt;
}

module.exports={lagAP2,loopLag,predictPartials,specFor,runLoop,noiseBurst,measurePartials,spectrumDb,peakNear,cents,deviations,loopDcDelay,predictDecay,loopGroupDelay,loopGain};
