// check-edge.mjs — holds the output stage (edge.hpp, through edge-cli) to the standard, to the plain
// encoder and to the readers.
//
//   node build/edge/check-edge.mjs      builds edge-cli and ltc-cli if stale, then checks; writes out/edge.json
//
// 1. The edge, as a converter would play it: the rendered samples are sinc-interpolated 64× and the
//    10–90 % rise is measured. Asked for 25 µs, the stage gives 25 µs at 96 kHz and above, within 5 %;
//    at 48 and 44.1 kHz the rendered edge is wider than asked and rings, because a 25 µs edge is not
//    something those rates can carry: the error against the ideal erf edge is measured.
// 2. The clean rise (40 dB down at Nyquist) renders true at every rate, within 5 %, and the error
//    against the ideal is under 1 %.
// 3. The square wave the encoder writes rises in under a sample and rings; its energy above 10 kHz is
//    measured against the shaped edges'.
// 4. Every edge's time is right: the stage's reported edge times are the bit boundaries, spaced by the
//    bit (half-bit) to within TINY, and the first flip of each frame falls where the frame begins.
// 5. The readers hear the same tape: GoButton's and the careful reader name the same frames, with the
//    same times, from the shaped output as from the square, `delay` samples later, at four sample rates.
// 6. A chaser times the edges finer: a crossing timer that interpolates between the two samples around a
//    zero crossing is off by 7 to 10 µs RMS on the square (the edge is only known to the sample) and
//    under 2 µs on the shaped output; at 48 kHz and 30 fps every boundary sits on a sample, so 44.1 kHz
//    is the honest case.
// 7. Broken on purpose (-DEDGE_BREAK: the one-pole's 2.2 instead of the erf's 2.5631), the 96 kHz rise
//    measures wrong.
// Exits 1 if any claim fails.
import { execFileSync, spawnSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const up = path.join(here, '..');
const ecli = path.join(here, 'edge-cli'), bcli = path.join(here, 'edge-cli-broken'), lcli = path.join(up, 'ltc-cli');
const stale = (bin, ...src) => !fs.existsSync(bin) || fs.statSync(bin).mtimeMs < Math.max(...src.map((f) => fs.statSync(f).mtimeMs));
const srcs = [path.join(here, 'edge.hpp'), path.join(here, 'edge-cli.cpp'), path.join(up, 'ltc.hpp')];
if (stale(ecli, ...srcs)) execFileSync('clang++', ['-std=c++17', '-O2', '-Wall', '-Wextra', '-o', ecli, path.join(here, 'edge-cli.cpp')], { stdio: 'inherit' });
if (stale(bcli, ...srcs)) execFileSync('clang++', ['-std=c++17', '-O2', '-Wall', '-Wextra', '-DEDGE_BREAK', '-o', bcli, path.join(here, 'edge-cli.cpp')], { stdio: 'inherit' });
if (stale(lcli, path.join(up, 'ltc.hpp'), path.join(up, 'ltc-cli.cpp')))
  execFileSync('clang++', ['-std=c++17', '-O2', '-Wall', '-Wextra', '-o', lcli, path.join(up, 'ltc-cli.cpp')], { stdio: 'inherit' });

let passed = 0, failed = 0;
const claim = (ok, text) => { if (ok) passed++; else failed++; console.log(`${ok ? 'ok  ' : 'FAIL'}  ${text}`); };
const f32 = (buf) => new Float32Array(buf.buffer, buf.byteOffset, buf.length / 4);

function shaped(cli, rate, sr, startFrame, n, riseMicros, speed = 1) {
  const r = spawnSync(cli, [rate, String(sr), String(startFrame), String(n), String(riseMicros), String(speed)], { maxBuffer: 1 << 30 });
  if (r.status !== 0) throw new Error(r.stderr.toString());
  const lines = r.stderr.toString().trim().split('\n');
  const [, d, , s] = lines[0].split(' ');
  const steps = lines.slice(1).map((l) => l.split(' ').map(Number)).map(([t, dv]) => ({ t, dv }));
  return { y: f32(r.stdout), delay: Number(d), sigma: Number(s), steps };
}
function square(rate, sr, startFrame, n, speed = 1) {
  const r = spawnSync(lcli, ['encode', rate, String(sr), String(startFrame), '0', String(n), String(speed)], { maxBuffer: 1 << 30 });
  if (r.status !== 0) throw new Error(r.stderr.toString());
  return f32(r.stdout);
}
function decode(y, sr, which) {
  const r = spawnSync(lcli, ['decode', String(sr), which], { input: Buffer.from(y.buffer, y.byteOffset, y.byteLength), maxBuffer: 1 << 30 });
  if (r.status !== 0) throw new Error(r.stderr.toString());
  return r.stdout.toString().trim().split('\n').filter(Boolean).map((l) => { const w = l.split(/\s+/); return { at: +w[0], time: w.slice(1, 5).join(':'), rest: [w[5], (+w[6]).toFixed(1), ...w.slice(7)].join(' ') }; });
}

// --- the converter: sinc interpolation, Blackman-windowed, ±W samples
const W = 48;
function interp(y, t) {
  const n0 = Math.floor(t); let acc = 0;
  for (let k = n0 - W + 1; k <= n0 + W; k++) {
    if (k < 0 || k >= y.length) continue;
    const x = t - k; if (x === 0) { acc += y[k]; continue; }
    const px = Math.PI * x, s = Math.sin(px) / px, w = 0.42 + 0.5 * Math.cos(px / W) + 0.08 * Math.cos(2 * px / W);
    acc += y[k] * s * w;
  }
  return acc;
}
const erfEdge = (x, sigma) => 0.5 * (1 + erf(x / (sigma * Math.SQRT2)));
function erf(x) { // Abramowitz–Stegun 7.1.26, |error| < 1.5e-7: plenty for a 1 % claim
  const s = Math.sign(x), a = Math.abs(x), t = 1 / (1 + 0.3275911 * a);
  const p = t * (0.254829592 + t * (-0.284496736 + t * (1.421413741 + t * (-1.453152027 + t * 1.061405429))));
  return s * (1 - p * Math.exp(-a * a));
}
// one rendered edge: its 10–90 % rise, and its peak error against the ideal erf, over ±R samples at 64×
function measureEdge(y, centre, lo, hi, sigmaSamples, R) {
  const amp = hi - lo, step = 1 / 64, sgn = Math.sign(amp);
  let t10 = null, t90 = null, peakErr = 0, prev = null;
  for (let t = centre - R; t <= centre + R; t += step) {
    const v = interp(y, t), f = (v - lo) / amp;              // 0 at lo, 1 at hi
    const ideal = sigmaSamples > 0 ? erfEdge(t - centre, sigmaSamples) : (t >= centre ? 1 : 0);
    peakErr = Math.max(peakErr, Math.abs(f - ideal));
    if (prev !== null) {
      if (t10 === null && prev < 0.1 && f >= 0.1) t10 = t - step + step * (0.1 - prev) / (f - prev);
      if (t10 !== null && t90 === null && prev < 0.9 && f >= 0.9) t90 = t - step + step * (0.9 - prev) / (f - prev);
    }
    prev = f;
  }
  void sgn;
  return { rise: t90 === null || t10 === null ? NaN : t90 - t10, peakErr };
}
// the rise of a 30 fps tape at a sample rate, averaged over the flips in its second frame
function riseAt(cli, sr, riseMicros) {
  const n = Math.round(sr * 0.2);
  const s = shaped(cli, '30', sr, 108000, n, riseMicros);
  const bitS = sr / 2400, R = Math.min(bitS / 2 - 1, 12);   // stay inside the bit around this edge
  const all = s.steps.filter((p) => Math.abs(p.dv) === 2).map((p) => p.t);
  const flips = [];                                          // flips a whole bit from both neighbours: inside a run of 0s
  for (let i = 1; i < all.length - 1 && flips.length < 24; i++) if (all[i] > sr / 30 && all[i] - all[i - 1] > bitS * 0.99 && all[i + 1] - all[i] > bitS * 0.99) flips.push({ t: all[i], dv: s.steps.find((p) => p.t === all[i]).dv });
  let rise = 0, err = 0;
  for (const p of flips) {
    const lo = -p.dv / 2, hi = p.dv / 2;                     // from -1 to +1 or back
    const m = measureEdge(s.y, p.t + s.delay, lo, hi, s.sigma, R);
    rise += m.rise; err = Math.max(err, m.peakErr);
  }
  return { riseMicros: rise / flips.length / sr * 1e6, peakErr: err, delay: s.delay, sigma: s.sigma, n: flips.length };
}
function squareRiseAt(sr) {
  const y = square('30', sr, 108000, Math.round(sr * 0.2));
  const bitS = sr / 2400, R = Math.min(bitS / 2 - 1, 12);
  const all = []; for (let i = Math.round(sr / 30); i < y.length; i++) if (y[i] !== y[i - 1] && y[i] && y[i - 1]) all.push(i);
  const flips = []; for (let i = 1; i < all.length - 1 && flips.length < 24; i++) if (all[i] - all[i - 1] > bitS * 0.95 && all[i + 1] - all[i] > bitS * 0.95) flips.push(all[i]);
  let rise = 0, err = 0;
  for (const i of flips) { const m = measureEdge(y, i, y[i - 1], y[i], 0, R); rise += m.rise; err = Math.max(err, m.peakErr); }
  return { riseMicros: rise / flips.length / sr * 1e6, peakErr: err };
}

// --- the spectrum: share of energy above `above` Hz, in dB, over a Hann-windowed 2^15
function fft(re, im) {
  const n = re.length;
  for (let i = 1, j = 0; i < n; i++) { let bit = n >> 1; for (; j & bit; bit >>= 1) j ^= bit; j ^= bit; if (i < j) { [re[i], re[j]] = [re[j], re[i]]; [im[i], im[j]] = [im[j], im[i]]; } }
  for (let len = 2; len <= n; len <<= 1) {
    const ang = -2 * Math.PI / len, wr = Math.cos(ang), wi = Math.sin(ang);
    for (let i = 0; i < n; i += len) {
      let cr = 1, ci = 0;
      for (let j = 0; j < len / 2; j++) {
        const ur = re[i + j], ui = im[i + j], vr = re[i + j + len / 2] * cr - im[i + j + len / 2] * ci, vi = re[i + j + len / 2] * ci + im[i + j + len / 2] * cr;
        re[i + j] = ur + vr; im[i + j] = ui + vi; re[i + j + len / 2] = ur - vr; im[i + j + len / 2] = ui - vi;
        const t = cr * wr - ci * wi; ci = cr * wi + ci * wr; cr = t;
      }
    }
  }
}
function shareAbove(y, sr, above, start = 0) {
  const N = 1 << 15, re = new Float64Array(N), im = new Float64Array(N);
  for (let i = 0; i < N; i++) re[i] = y[start + i] * (0.5 - 0.5 * Math.cos(2 * Math.PI * i / N));
  fft(re, im);
  let tot = 0, hi = 0;
  for (let k = 1; k < N / 2; k++) { const p = re[k] * re[k] + im[k] * im[k]; tot += p; if (k * sr / N > above) hi += p; }
  return 10 * Math.log10(hi / tot);
}

const record = { made: new Date().toISOString().slice(0, 10), rates: {}, square: {}, readers: [], timing: {} };

// 1 and 2: the rise at five sample rates, asked for 25 µs and for the clean rise
for (const sr of [44100, 48000, 88200, 96000, 192000]) {
  const clean = +execFileSync(ecli, ['clean', String(sr)]).toString();
  const a = riseAt(ecli, sr, 25), c = riseAt(ecli, sr, clean);
  const sq = squareRiseAt(sr);
  record.rates[sr] = { asked25: a, clean: { askedMicros: clean, ...c }, square: sq };
  console.log(`      ${sr} Hz: asked 25 µs → ${a.riseMicros.toFixed(1)} µs, peak error ${(a.peakErr * 100).toFixed(1)} % (delay ${a.delay}) · clean ${clean.toFixed(1)} µs → ${c.riseMicros.toFixed(1)} µs, error ${(c.peakErr * 100).toFixed(2)} % · square ${sq.riseMicros.toFixed(1)} µs, error ${(sq.peakErr * 100).toFixed(0)} %`);
  if (sr >= 88200) claim(Math.abs(a.riseMicros - 25) / 25 < 0.05 && a.peakErr < 0.03, `${sr} Hz: asked for 25 µs, the converter plays a ${a.riseMicros.toFixed(1)} µs edge, within 5 %, ${(a.peakErr * 100).toFixed(1)} % from the ideal at its worst`);
  else claim(a.riseMicros > 25 * 1.05 && a.peakErr > 0.05, `${sr} Hz: asked for 25 µs, the converter plays ${a.riseMicros.toFixed(1)} µs and the edge is ${(a.peakErr * 100).toFixed(0)} % off the ideal at its worst: this rate cannot carry the standard's edge`);
  claim(Math.abs(c.riseMicros - clean) / clean < 0.05 && c.peakErr < 0.01, `${sr} Hz: the clean rise is ${clean.toFixed(1)} µs, renders as ${c.riseMicros.toFixed(1)} µs, ${(c.peakErr * 100).toFixed(2)} % off the ideal at its worst`);
  claim(sq.riseMicros < 1e6 / sr && sq.peakErr > 0.08, `${sr} Hz: the encoder's own square rises in ${sq.riseMicros.toFixed(1)} µs, under a sample, and rings ${(sq.peakErr * 100).toFixed(0)} % past the step`);
}

// 3: energy above 10 kHz at 48 kHz, square against shaped
{
  const sr = 48000, n = 1 << 16;
  const sq = square('30', sr, 108000, n), s25 = shaped(ecli, '30', sr, 108000, n, 25), sc = shaped(ecli, '30', sr, 108000, n, 0);
  const d = { square: shareAbove(sq, sr, 10000, 1000), asked25: shareAbove(s25.y, sr, 10000, 1000), clean: shareAbove(sc.y, sr, 10000, 1000) };
  record.square.above10k = d;
  claim(d.square > d.asked25 + 3 && d.asked25 > d.clean + 3, `48 kHz, energy above 10 kHz: the square ${d.square.toFixed(1)} dB of the whole, the 25 µs edge ${d.asked25.toFixed(1)} dB, the clean edge ${d.clean.toFixed(1)} dB`);
}

// 4: the edge times are the bit boundaries
{
  const sr = 48000, s = shaped(ecli, '30', sr, 108000, sr, 25);
  const flips = s.steps.filter((p) => Math.abs(p.dv) === 2).map((p) => p.t);
  const half = sr / 4800; let bad = 0;
  for (let i = 1; i < flips.length; i++) { const d = flips[i] - flips[i - 1], k = Math.round(d / half); if (k < 1 || k > 2 || Math.abs(d - k * half) > 1e-6) bad++; }
  const frameStarts = flips.filter((t) => Math.abs(t / (sr / 30) - Math.round(t / (sr / 30))) < 1e-6).length;
  claim(bad === 0 && frameStarts === 29 && s.steps[0].t === 0, `48 kHz, one second at 30 fps: ${flips.length} flips, every gap a half-bit or a bit to within a millionth of a sample, ${frameStarts} of them exactly on a frame's start (the first frame's start is the gate opening, on sample 0)`);
  // at 48 kHz and 30 fps a bit is exactly 20 samples, so the square's flips land on the boundaries; at
  // 44.1 kHz a bit is 18.375 samples, and the square's edges are late by anything up to a sample
  { const sr = 44100, s = shaped(ecli, '30', sr, 108000, sr, 25), fl = s.steps.filter((p) => Math.abs(p.dv) === 2).map((p) => p.t);
    const sq = square('30', sr, 108000, sr); let late = 0, maxLate = 0, minLate = 9, k = 0;
    for (let i = 1; i < sr && k < fl.length; i++) if (sq[i] !== sq[i - 1] && sq[i] && sq[i - 1]) { const l = i - fl[k++]; late += l; maxLate = Math.max(maxLate, l); minLate = Math.min(minLate, l); }
    record.timing.squareLateMean = late / k; record.timing.squareLateMax = maxLate;
    claim(minLate > -1e-6 && maxLate <= 1 + 1e-6 && late / k > 0.3 && late / k < 0.7, `44.1 kHz, 30 fps (18.375 samples a bit): the square flips on the sample after each boundary, late by ${(late / k).toFixed(3)} samples on average, ${maxLate.toFixed(3)} at most, never early; the stage's edges are on the boundary`); }
}

// 5: the readers name the same frames from the shaped tape
for (const sr of [44100, 48000, 96000, 192000]) for (const rate of ['30', '29.97 drop', '25']) {
  const n = Math.round(sr * 4), s = shaped(ecli, rate, sr, 3600 * +rate.slice(0, 2) || 108000, n, 25), sq = square(rate, sr, 3600 * +rate.slice(0, 2) || 108000, n);
  for (const which of ['careful', 'gobutton']) {
    const a = decode(sq, sr, which), b = decode(s.y, sr, which);
    let same = a.length === b.length && a.length > 90, worst = 0;
    for (let i = 0; same && i < a.length; i++) { if (a[i].time !== b[i].time || a[i].rest !== b[i].rest) same = false; worst = Math.max(worst, Math.abs(b[i].at - a[i].at - s.delay)); }
    record.readers.push({ sr, rate, which, frames: a.length, same, worstSampleOff: worst });
    claim(same && worst <= 1, `${sr} Hz, ${rate}, ${which}: ${a.length} frames from the square and ${b.length} from the shaped tape, every time the same, named ${s.delay} samples later (±${worst})`);
  }
}

// 6: a chaser's crossing timer
for (const sr of [48000, 44100]) {
  const n = sr * 2;
  const s = shaped(ecli, '30', sr, 108000, n, 25), sq = square('30', sr, 108000, n);
  const flips = s.steps.filter((p) => Math.abs(p.dv) === 2).map((p) => p.t);
  const timer = (y, offset) => {
    const est = []; for (let i = 1; i < y.length; i++) if ((y[i - 1] < 0 && y[i] >= 0) || (y[i - 1] > 0 && y[i] <= 0)) est.push(i - 1 + y[i - 1] / (y[i - 1] - y[i]) - offset);
    let k = 0, sum = 0, max = 0, m = 0;
    for (const t of est) { while (k < flips.length - 1 && Math.abs(flips[k + 1] - t) < Math.abs(flips[k] - t)) k++; if (Math.abs(flips[k] - t) < 2) { const e = t - flips[k]; sum += e * e; max = Math.max(max, Math.abs(e)); m++; } }
    return { rmsMicros: Math.sqrt(sum / m) / sr * 1e6, maxMicros: max / sr * 1e6, counted: m };
  };
  const a = timer(sq, 0), b = timer(s.y, s.delay);
  record.timing[sr] = { square: a, shaped: b };
  claim(a.rmsMicros > 4 && a.rmsMicros < 12 && b.rmsMicros < 2 && b.rmsMicros < a.rmsMicros / 4 && b.counted === a.counted, `${sr} Hz: a crossing timer that interpolates between two samples is ${a.rmsMicros.toFixed(2)} µs RMS (${a.maxMicros.toFixed(1)} µs at worst) from the true edge on the square, ${b.rmsMicros.toFixed(3)} µs RMS (${b.maxMicros.toFixed(3)} µs) on the shaped tape, over ${b.counted} edges`);
}

// 7: broken on purpose
{
  const b = riseAt(bcli, 96000, 25);
  claim(Math.abs(b.riseMicros - 25) / 25 > 0.1, `broken on purpose (2.2 for the erf's 2.5631): asked for 25 µs at 96 kHz, the broken stage plays ${b.riseMicros.toFixed(1)} µs, and the claim above would fail`);
}

fs.mkdirSync(path.join(here, 'out'), { recursive: true });
fs.writeFileSync(path.join(here, 'out', 'edge.json'), JSON.stringify(record, null, 1));
console.log(`\n${passed} claims hold, ${failed} fail`);
process.exit(failed ? 1 : 0);
