// Compressor Design — rich — check.mjs
// born: 2026-11-03 · checks [[Compressor Design]]'s four rich-face pieces: "the window you can hear",
// "one ring two clocks", "the knee in the spectrum" and "the curve alone" (the knee is built on the curve: it carries
// that lesson's core word for word, and the block "the knee, built on the curve" holds the two together)
// forward_vector: I re-run, headless, every claim the four pieces make about their own engines and about
// the sections they serve: that the ring's running sum is the window's sum and lets go of the first sample in;
// that 100, 500 and 1000 samples sort from twitchy to sluggish on the two measures the piece shows; that the
// window's attack and release are one straight shape and slide~'s never arrive; that the ring's exit is the
// sample the sum subtracts and a comb at 500 slots; and that the quadratic knee's harmonics fall faster than
// the corner's but do not stop, while a cubic's do; and, for the first lesson of the sequence, that the curve alone
// is the page's rule, a wire at 1:1 and a clipper at ∞, remembers nothing, makes odd harmonics and changes the
// dynamics too, that the knee piece comes back to it at W = 0, and that the worklet that plays it is the core
// itself. The checks pile up: a later lesson's change that breaks an earlier one fails here. What a listener
// hears I cannot check.
//
//   node "Projects/Compressor Design/Compressor Design — rich — check.mjs"
//
// It pulls each page's core <script id="…-core"> out of the HTML, runs it in a Node sandbox, and compares
// against equations written here on their own. PASS/FAIL per claim, INFO for numbers worth reading; exits 1
// on any FAIL. Reads only; writes nothing.
// What it does not reach: the pages' audio graphs beyond the lines named below, their pictures, and their words. Those
// are seen in a browser (conform.mjs --browser, and a maker's or challenger's drive), and heard by a person.

import { readFileSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import vm from 'node:vm';

const HERE = dirname(fileURLToPath(import.meta.url));
const core = (file, id, name) => {
  const html = readFileSync(join(HERE, `Compressor Design — rich — ${file}.html`), 'utf8');
  const m = html.match(new RegExp(`<script id="${id}">([\\s\\S]*?)</script>`));
  if (!m) throw new Error(`no <script id="${id}"> in ${file}`);
  const E = { Math, Float64Array, Float32Array, Int32Array, JSON, Number, String, Object, Array, isFinite };
  vm.createContext(E); vm.runInContext(m[1] + `\nthis.${name} = ${name};`, E);
  return E[name];
};
const CD = core('the window you can hear', 'cd-core', 'CD');
const RB = core('one ring two clocks', 'rb-core', 'RB');
// the knee lesson is built on the first lesson's core, so its two core scripts run together, in the page's order
const cores = (file, ids, names) => {
  const html = readFileSync(join(HERE, `Compressor Design — rich — ${file}.html`), 'utf8');
  const src = ids.map((id) => { const m = html.match(new RegExp(`<script id="${id}">([\\s\\S]*?)</script>`)); if (!m) throw new Error(`no <script id="${id}"> in ${file}`); return m[1]; }).join('\n');
  const E = { Math, Float64Array, Float32Array, Int32Array, JSON, Number, String, Object, Array, isFinite };
  vm.createContext(E); vm.runInContext(src + names.map((n) => `\nthis.${n} = ${n};`).join(''), E);
  return E;
};
const { KN, KN_CORE } = cores('the knee in the spectrum', ['cv-core', 'kn-core'], ['KN', 'KN_CORE']);
const CV = core('the curve alone', 'cv-core', 'CV');
const CV_CORE = core('the curve alone', 'cv-core', 'CV_CORE');

let fails = 0;
const check = (name, ok, detail) => { console.log(`${ok ? 'PASS' : 'FAIL'}  ${name}  (${detail})`); if (!ok) fails++; };
const info = (name, detail) => console.log(`INFO  ${name}  (${detail})`);
const SR = 44100;

// ── the page's curve, written here on its own (Compressor Design § The curve and § The knee, levels in dB) ──
function own(x, T, R, W) {
  if (x < T - W / 2) return x;                                       // below: output = input
  if (x > T + W / 2) return T + (x - T) / R;                         // above: output = T + (in − T)/R
  return x + (1 / R - 1) * (x - T + W / 2) ** 2 / (2 * W);           // in the knee
}

console.log('— the window you can hear —');
// 1 · the ring lets go of the first sample in, and its running sum is the window's sum
{
  const N = 16, ring = new Float64Array(N); let w = 0, S = 0, order = true, worst = 0; const x = [];
  for (let n = 0; n < 400; n++) {
    const v = Math.sin(n * 0.37) + 0.1 * (n % 7); x.push(v); const q = v * v, out = ring[w];
    if (n >= N && Math.abs(out - x[n - N] ** 2) > 0) order = false;   // what leaves is x[n−N]², the oldest
    S += q - out; ring[w] = q; w = (w + 1) % N;
    let direct = 0; for (let k = Math.max(0, n - N + 1); k <= n; k++) direct += x[k] ** 2; worst = Math.max(worst, Math.abs(S - direct));
  }
  check('the slot that leaves is the first one in (FIFO), x[n−N]²', order, '384 samples through a 16-slot ring, every exit compared with the input N back');
  check('add the newest, subtract the oldest = the sum of the last N squares', worst < 1e-12, `worst gap ${worst.toExponential(2)}`);
}
// 2 · the piece's own compressor uses that ring: its level equals √(mean of the last N squares)
{
  const x = CD.makeLoop(), N = 500, r = CD.compress(x, N, { loop: false }); let worst = 0;
  for (const n of [600, 12345, 44100, 70000, 88199]) { let a = 0; for (let k = n - N + 1; k <= n; k++) a += x[k] * x[k]; worst = Math.max(worst, Math.abs(r.lev[n] - 10 * Math.log10(a / N + 1e-24))); }
  check('the piece’s detector level is the RMS of the last 500 samples', worst < 1e-6, `worst gap ${worst.toExponential(2)} dB at five points of the loop`);
}
// 3 · the page's numbers in time
check('500 samples at 44.1 kHz is 11 ms', Math.abs(500 / SR * 1000 - 11.34) < 0.01, `${(500 / SR * 1000).toFixed(2)} ms; 100 → ${(100 / SR * 1000).toFixed(2)}, 1000 → ${(1000 / SR * 1000).toFixed(2)}`);
// 4 · twitchy and sluggish, as the piece measures them
{
  const m = [100, 500, 1000].map((N) => ({ N, wob: CD.wobble(N), grab: CD.grab(N) }));
  check('gain wobble on a 55 Hz note falls 100 → 500 → 1000 (twitchy end at 100)', m[0].wob > m[1].wob && m[1].wob > m[2].wob, m.map((v) => `${v.N}: ${v.wob.toFixed(2)} dB`).join(', '));
  check('time to grab a sudden tone grows 100 → 500 → 1000 (sluggish end at 1000)', m[0].grab < m[1].grab && m[1].grab < m[2].grab, m.map((v) => `${v.N}: ${v.grab.toFixed(2)} ms`).join(', '));
}
// 5 · the hint: windows that hold a whole cycle of the wobble
{
  const w = (N, f) => CD.wobble(N, f);
  check('401 and 802 all but cancel the 55 Hz wobble; 300 and 601 the 73 Hz one', w(401, 55) < 0.05 && w(802, 55) < 0.05 && w(300, 73.42) < 0.1 && w(601, 73.42) < 0.1,
    `55 Hz: 401 → ${w(401, 55).toFixed(3)}, 802 → ${w(802, 55).toFixed(3)} dB; 73.42 Hz: 300 → ${w(300, 73.42).toFixed(3)}, 601 → ${w(601, 73.42).toFixed(3)} dB; against 500 → ${w(500, 55).toFixed(2)} dB`);
}
// 6 · attack and release: one straight shape for the window, a tail for slide~
{
  const N = 500, s = CD.stepShape(N), at = (arr, n) => arr[n - s.from];
  let straight = 0; for (let n = 0; n < N; n++) straight = Math.max(straight, Math.abs(at(s.box, n) - (n + 1) / N));
  check('the window climbs in a straight line and is full at exactly N', straight < 1e-12 && at(s.box, N - 1) === 1 && at(s.box, N - 2) < 1, `worst gap from (n+1)/N ${straight.toExponential(1)}`);
  check('the window lets go in a straight line and is empty exactly N after the tone stops', at(s.box, 3 * N - 1) === 0 && at(s.box, 3 * N - 2) > 0, `at +${N}: ${at(s.box, 3 * N - 1)}`);
  const n90 = s.exp.findIndex((v) => v >= 0.9) + s.from, after1 = 10 * Math.log10(at(s.exp, 3 * N - 1)), after2 = 10 * Math.log10(at(s.exp, 4 * N - 1));
  check('slide~ is tuned to reach 90% at the same sample (0.9 N), s = 196 for N = 500', Math.abs(n90 - (0.9 * N - 1)) <= 1 && Math.round(CD.slideFor(N)) === 196, `90% at sample ${n90}; s = ${CD.slideFor(N).toFixed(2)}`);
  check('slide~ never arrives or forgets: −11 dB at +500 and −22 dB at +1000 after the tone stops', Math.abs(after1 + 11.1) < 0.2 && Math.abs(after2 + 22.2) < 0.2 && at(s.exp, 2 * N - 1) < 1, `${after1.toFixed(2)} dB, ${after2.toFixed(2)} dB; at the window's full point ${at(s.exp, N - 1).toFixed(4)}`);
}
// 7 · every version is matched in level
{
  const x = CD.makeLoop(); let worst = 0, capped = 0;
  for (const N of [100, 500, 1000, 16, 4096]) { const m = CD.matched(CD.compress(x, N).y); const st = CD.stats(m.buf); if (m.capped) capped++; else worst = Math.max(worst, Math.abs(20 * Math.log10(st.rms) + 20)); }
  check('the three test windows and the knob’s ends play at −20 dB RMS', worst < 0.01 && capped === 0, `worst ${worst.toFixed(4)} dB off, ${capped} held down by the peak cap`);
}
// 8 · the curve the compressor uses is the page's
{
  let worst = 0; for (const R of [1.5, 2, 4, 8, 20]) for (const W of [1, 6, 12]) for (let x = -60; x <= 0; x += 0.1) worst = Math.max(worst, Math.abs(CD.curve(x, -30, R, W) - own(x, -30, R, W)));
  check('the window piece’s curve is the page’s three regions', worst < 1e-9, `worst gap ${worst.toExponential(2)} dB`);
}
// INFO · what the running sum's round-off costs over ten minutes, in 64-bit (Gen~) and 32-bit
{
  const r = CD.rng(3), N = 500, n = 10 * 60 * SR; const ring64 = new Float64Array(N), ring32 = new Float32Array(N); let S64 = 0, S32 = Math.fround(0), w = 0, exact = 0; const last = new Float64Array(N);
  for (let i = 0; i < n; i++) { const v = r() * 2 - 1, q = v * v; S64 += q - ring64[w]; ring64[w] = q; const q32 = Math.fround(q); S32 = Math.fround(Math.fround(S32 + q32) - ring32[w]); ring32[w] = q32; last[w] = q; w = (w + 1) % N; }
  for (let i = 0; i < N; i++) exact += last[i];
  info('round-off in the running sum after ten minutes of full-scale noise, 500 slots', `64-bit: ${(Math.abs(S64 - exact) / exact).toExponential(1)} of the sum; 32-bit: ${(Math.abs(S32 - exact) / exact).toExponential(1)}`);
}

console.log('— one ring two clocks —');
{
  const x = RB.makePhrase(), N = 500, r = RB.ring(x, N); let bad = 0, worst = 0;
  for (let i = N; i < x.length; i++) if (r.exit[i] !== x[i - N]) bad++;
  for (const n of [600, 22050, 44100, 100000]) { let a = 0; for (let k = n - N + 1; k <= n; k++) a += x[k] * x[k]; worst = Math.max(worst, Math.abs(r.lev[n] - Math.sqrt(a / N))); }
  check('what leaves the ring is x[n − N], the slot the sum subtracts', bad === 0, `${bad} mismatches over ${x.length - N} samples`);
  check('the same ring’s sum is the detector’s RMS', worst < 1e-6, `worst gap ${worst.toExponential(2)}, the running sum’s round-off read through a square root in the phrase’s rests`);
  // the comb, from its impulse response 0.5 δ[n] + 0.5 δ[n − N], written here on its own
  const H = (f) => Math.hypot(0.5 + 0.5 * Math.cos(2 * Math.PI * f * N / SR), 0.5 * Math.sin(2 * Math.PI * f * N / SR));
  check('at 500 slots, half and half is a comb: notches at 44.1 Hz and every 88.2 Hz', H(44.1) < 1e-9 && H(132.3) < 1e-9 && Math.abs(H(88.2) - 1) < 1e-9 && Math.abs(RB.combGain(300, N) - H(300)) < 1e-9,
    `|H| at 44.1 → ${H(44.1).toExponential(1)}, 132.3 → ${H(132.3).toExponential(1)}, 88.2 → ${H(88.2).toFixed(3)}; the piece draws |cos(π f N / SR)|`);
  check('44 100 slots is one second, a half note at 120 bpm', 44100 / SR === 1 && 2 * 60 / 120 === 1, '1 s; two beats of 0.5 s');
  let worstL = 0; const lv = [];
  for (const [n, wet] of [[64, 1], [500, 0], [500, 1], [2329, 1], [22050, 1], [44100, 1]]) { const m = RB.mix(x, RB.ring(x, n).exit, wet); let a = 0; for (const v of m) a += v * v; const L = 10 * Math.log10(a / m.length); lv.push(L.toFixed(2)); worstL = Math.max(worstL, Math.abs(L + 24)); }
  check('the phrase, alone or with what leaves the ring, plays at −24 dB RMS at every length', worstL < 0.01, `six renders: ${lv.join(', ')} dB`);
}

console.log('— the knee in the spectrum —');
const T = -18;
{
  let worst = 0; for (const R of [0.5, 1, 2, 4, 20]) for (const W of [0, 1, 6, 24]) for (let x = -60; x <= 6; x += 0.05) if (W > 0 || Math.abs(x - T) > 1e-9) worst = Math.max(worst, Math.abs(KN.curve(x, T, R, W) - own(x, T, R, W === 0 ? 1e-12 : W)));
  check('the knee piece’s curve is the page’s three regions', worst < 1e-6, `worst gap ${worst.toExponential(2)} dB, ratios 0.5 to 20, widths 0 to 24`);
  let jump = 0, kink = 0; const d = 1e-6;
  for (const R of [0.5, 2, 4, 8]) for (const W of [1, 6, 12]) for (const e of [T - W / 2, T + W / 2]) {
    jump = Math.max(jump, Math.abs(own(e + d, T, R, W) - own(e - d, T, R, W)));
    const sl = (x) => (own(x + d, T, R, W) - own(x - d, T, R, W)) / (2 * d); kink = Math.max(kink, Math.abs(sl(e + 10 * d) - sl(e - 10 * d)));
  }
  check('the knee meets both lines with no jump and no kink: slope 1 in, 1/R out', jump < 1e-5 && kink < 1e-3, `worst jump ${jump.toExponential(1)} dB, worst slope change ${kink.toExponential(1)}`);
  // the drawing program's rounded corner: a quadratic Bézier whose control point is the hard corner
  let bz = 0; for (const R of [2, 4, 8]) for (const W of [2, 6, 12]) for (let t = 0; t <= 1; t += 0.01) {
    const P0 = [T - W / 2, T - W / 2], P1 = [T, T], P2 = [T + W / 2, T + W / (2 * R)];
    const bx = (1 - t) ** 2 * P0[0] + 2 * t * (1 - t) * P1[0] + t * t * P2[0], by = (1 - t) ** 2 * P0[1] + 2 * t * (1 - t) * P1[1] + t * t * P2[1];
    bz = Math.max(bz, Math.abs(own(bx, T, R, W) - by));
  }
  check('the knee is the quadratic Bézier with the hard corner as control point', bz < 1e-9, `worst gap ${bz.toExponential(2)} dB`);
}
{
  const row = (o) => { const b = KN.harmonics(o); return { f: KN.fall(b), top: KN.reach(b), h255: KN.dB(b[255]) }; };
  const hard = [-6, -12, -17].map((P) => row({ T, R: 4, W: 0, P })), soft = [];
  for (const P of [-6, -12]) for (const W of [3, 6, 12, 24]) soft.push({ P, W, ...row({ T, R: 4, W, P }) });
  check('a hard corner: harmonics fall about 12 dB per octave (1/k²)', hard.every((r) => r.f < -10.5 && r.f > -12.5), hard.map((r) => r.f.toFixed(2)).join(', ') + ' dB/oct at peaks −6, −12, −17 dB');
  check('the quadratic knee: harmonics fall faster, 15 to 20 dB per octave (1/k³ is 18)', soft.every((r) => r.f < -15 && r.f > -20), soft.map((r) => `W ${r.W}, peak ${r.P}: ${r.f.toFixed(1)}`).join('; '));
  check('the knee’s harmonics do not stop: a harmonic above −140 dB near the 255th, every width', soft.every((r) => r.top >= 237), soft.map((r) => `W ${r.W}: harmonic ${r.top}, the 255th at ${r.h255.toFixed(0)} dB`).join('; '));
  { const b0 = KN.harmonics({ T, R: 4, W: 0, P: -6 }), b1 = KN.harmonics({ T, R: 4, W: 1, P: -6 }), d31 = KN.dB(b1[31]) - KN.dB(b0[31]), d255 = KN.dB(b1[255]) - KN.dB(b0[255]);
    check('a 1 dB knee hardly moves the low harmonics; the steeper fall shows near the top', Math.abs(d31) < 1 && d255 < -10, `against the corner: 31st ${d31.toFixed(1)} dB, 255th ${d255.toFixed(1)} dB`); }
  { const y = KN.tone(), n = y.length; let inside = 0;
    for (let i = 1; i < n - 1; i++) inside = Math.max(inside, Math.abs(y[i + 1] - 2 * y[i] + y[i - 1]));
    const seam = Math.abs(y[0] - 2 * y[n - 1] + y[n - 2]);
    check('the looped tone is whole cycles, so its seam has no corner of its own', n % 400 === 0 && seam <= inside * 1.01, `${n} samples = ${n / 400} cycles; second difference at the seam ${seam.toExponential(2)}, largest inside ${inside.toExponential(2)}`); }
  const cub = row({ kind: 'cubic', P: -6 });
  check('a cubic stops: nothing above the 3rd harmonic', cub.top === 3, `highest above −140 dB: ${cub.top}`);
  const below = row({ T, R: 4, W: 6, P: -24 });
  check('a tone under the threshold comes out pure', below.top === 1, `highest above −140 dB: ${below.top}`);
  info('the hard corner beside the knee at the 255th harmonic, peak −6 dB, R = 4', `corner ${hard[0].h255.toFixed(0)} dB; knee W 6: ${soft[1].h255.toFixed(0)} dB`);
}
{
  // the edges
  const inf = KN.curve(-6, T, Infinity, 0), sl = (x, R) => (KN.curve(x + 1e-6, T, R, 0) - KN.curve(x - 1e-6, T, R, 0)) / 2e-6;
  check('R = ∞: the curve is flat above the threshold (a clamp), and its slope is the step, 1 then 0', inf === T && Math.abs(sl(T - 1, Infinity) - 1) < 1e-6 && Math.abs(sl(T + 1, Infinity)) < 1e-6, `out at −6 dB in: ${inf} dB; slope ${sl(T - 1, Infinity).toFixed(3)} below, ${sl(T + 1, Infinity).toFixed(3)} above`);
  check('R = 0: 1 ÷ R is infinite, and the curve has no finite value above the knee', !isFinite(KN.curve(-6, T, 0, 6)) && KN.curve(-30, T, 0, 6) === -30, `curve at −6 dB in: ${KN.curve(-6, T, 0, 6)}; at −30 dB in: ${KN.curve(-30, T, 0, 6)}`);
  const up = KN.curve(-6, T, 0.5, 6) - -6, under = KN.curve(-30, T, 0.5, 6) - -30;
  check('R < 1: louder out than in above the threshold, untouched below it (upward expansion)', up > 0 && under === 0, `at −6 dB in: +${up.toFixed(2)} dB; at −30 dB in: ${under} dB`);
  const raw = (x, W) => x + (1 / 4 - 1) * (x - T + W / 2) ** 2 / (2 * W);
  check('W = 0: the knee term alone is 0 ÷ 0, so the hard corner needs a branch', Number.isNaN(raw(T, 0)), `knee term at the threshold with W = 0: ${raw(T, 0)}`);
}

console.log('— the knee, built on the curve —');
{
  const T = -18, R4 = 4, dBv = (v) => 20 * Math.log10(Math.max(v, 1e-30));
  const script = (file, id) => { const html = readFileSync(join(HERE, `Compressor Design — rich — ${file}.html`), 'utf8'); const m = html.match(new RegExp(`<script id="${id}">([\\s\\S]*?)</script>`)); return m ? m[1] : null; };
  // 1 · one compressor: the knee lesson carries the first lesson's core, and calls it
  {
    const a = script('the curve alone', 'cv-core'), b = script('the knee in the spectrum', 'cv-core'), kn = script('the knee in the spectrum', 'kn-core') || '';
    check('the knee lesson carries the first lesson’s core word for word', !!a && a === b, `${a ? a.length : 0} characters, ${a === b ? 'identical' : 'DIFFERENT'}`);
    check('outside the knee, and at W = 0, the knee lesson calls the first lesson’s rule, gain and shape, and keeps no copy of them', kn.includes('CV.curve(L, T, R)') && kn.includes('CV.gainDb(L, T, R)') && kn.includes('CV.shape(x, o.T, o.R)') && !kn.includes('(L - T) / R'), 'three calls into CV, and no second T + (in − T)/R');
  }
  // 2 · the gain, and where the knee sits against the corner
  {
    let gap = 0, pos = -Infinity, wire = 0;
    for (const R of [1, 1.5, 2, 4, 8, Infinity]) for (const W of [0, 1, 6, 12, 24]) for (let x = -60; x <= 0; x += 0.05) { const g = KN.gainDb(x, T, R, W); gap = Math.max(gap, Math.abs(g - (own(x, T, R, W || 1e-12) - x))); pos = Math.max(pos, g); if (R === 1) wire = Math.max(wire, Math.abs(g)); }
    check('the knee lesson’s gain is out − in on the page’s three regions, never above 0 dB while R ≥ 1, and 0 at 1:1 whatever the width', gap < 1e-9 && pos <= 0 && wire === 0, `worst gap ${gap.toExponential(2)} dB; largest gain ${pos} dB; at 1:1, ${wire}`);
    let above = -Infinity, where = 0, form = 0;
    for (const R of [2, 4, 8, Infinity]) for (const W of [1, 6, 12, 24]) {
      let deep = 0, at = 0;
      for (let k = 0; k <= 400; k++) { const x = T - W / 2 + k * W / 400, d = KN.gainDb(x, T, R, W) - CV.gainDb(x, T, R); above = Math.max(above, d); if (d < deep) { deep = d; at = x; } }
      where = Math.max(where, Math.abs(at - T)); form = Math.max(form, Math.abs(deep - (1 / R - 1) * W / 8));
    }
    check('inside the knee the curve lies under the corner’s, most at the threshold, and there by (1 − 1/R) × W ÷ 8', above < 1e-9 && where < 1e-9 && form < 1e-9, `the knee is never above the corner (largest ${above.toExponential(1)} dB); deepest ${where.toExponential(1)} dB from the threshold; worst gap from the formula ${form.toExponential(1)} dB; at 4:1 and 6 dB wide, ${(KN.gainDb(T, T, R4, 6) - CV.gainDb(T, T, R4)).toFixed(4)} dB`);
  }
  // 3 · a note dying away under the threshold
  {
    const top = (o) => KN.reach(KN.harmonics(o));
    const c = top({ T, R: R4, W: 0, P: T - 1 }), k = top({ T, R: R4, W: 6, P: T - 1 }), u = top({ T, R: R4, W: 6, P: T - 3.01 });
    check('a tone 1 dB under the threshold comes clean through the corner and bent through a 6 dB knee; half the knee’s width under, it is clean again', c === 1 && k > 1 && u === 1, `highest harmonic above −140 dB: the corner ${c}, the knee ${k}, the knee 3 dB under ${u}`);
  }
  // 4 · the phrase's notes
  {
    const extra = (P, W) => KN.gainDb(P, T, R4, W) - CV.gainDb(P, T, R4), Ps = CV.NOTES.map((n) => n[1]);
    const touched = (W) => [...new Set(Ps.filter((P) => extra(P, W) < -1e-9))].sort((a, b) => a - b);
    check('of the phrase’s notes a 6 dB knee turns down only the one on the threshold more than the corner does, by 0.56 dB; a 24 dB knee reaches the quiet ones', touched(6).join() === '-18' && Math.abs(extra(-18, 6) + 0.5625) < 1e-12 && touched(24).includes(-24) && Math.abs(extra(-24, 24) + 0.5625) < 1e-12, `W 6: ${touched(6).map((P) => `${P}: ${extra(P, 6).toFixed(2)}`).join(', ')} dB; W 24: ${touched(24).map((P) => `${P}: ${extra(P, 24).toFixed(2)}`).join(', ')} dB`);
  }
  // 5 · what plays: both lessons' worklets, run here with a stub for the audio thread
  {
    const load = (file, fills) => {
      const html = readFileSync(join(HERE, `Compressor Design — rich — ${file}.html`), 'utf8'), w = html.match(/const WORKLET = `([\s\S]*?)`;/);
      let src = w ? w[1] : '', bare = src; for (const [hole, text] of fills) { src = src.replace(hole, () => text); bare = bare.replace(hole, () => ''); }
      const posts = [], reg = {};
      const W = { Math, Float64Array, Float32Array, AudioWorkletProcessor: class { constructor() { this.port = { postMessage: (m) => posts.push(m), onmessage: null }; } }, registerProcessor: (name, cls) => { reg[name] = cls; } };
      vm.createContext(W); vm.runInContext(src, W);
      return { reg, posts, bare, holes: !!w && fills.every(([hole]) => w[1].includes(hole)) };
    };
    const run = (p, x) => { const n = x.length - (x.length % 128), yL = new Float32Array(n), yR = new Float32Array(n); for (let i = 0; i < n; i += 128) { const o = [new Float32Array(128), new Float32Array(128)]; p.process([[x.subarray(i, i + 128)]], [o]); yL.set(o[0], i); yR.set(o[1], i); } return { yL, yR, n }; };
    const first = load('the curve alone', [['${CV_CORE.toString()}', CV_CORE.toString()]]);
    const knee = load('the knee in the spectrum', [['${CV_CORE.toString()}', CV_CORE.toString()], ['${KN_CORE.toString()}', KN_CORE.toString()]]);
    const P1 = first.reg['curve-alone'], PK = knee.reg['knee-on-the-curve'], x = CV.phrase().x;
    const msg = (o) => ({ kind: 'knee', T, R: R4, W: 0, A: 1, lvl: 1, trim: 1, ...o });
    const mk = (o) => { const p = new PK(); p.port.onmessage({ data: msg(o) }); return p; };
    check('the knee lesson’s worklet is built from the two cores’ own source, with nothing copied by hand', knee.holes && !/Math\.pow|log10/.test(knee.bare), 'its compressor is the one line KN.shape(v, o)');
    const p1 = new P1(); p1.port.onmessage({ data: { T, R: R4 } });
    const a = run(p1, x), b = run(mk({}), x); let same = 0, lr = 0;
    for (let i = 0; i < a.n; i++) { same = Math.max(same, Math.abs(a.yL[i] - b.yL[i])); lr = Math.max(lr, Math.abs(b.yL[i] - b.yR[i])); }
    check('back a section, in sound: at W = 0 the knee lesson plays what the first lesson plays, sample for sample, on the whole phrase', a.n === b.n && same === 0 && lr === 0, `${a.n} samples through both lessons’ worklets; worst gap ${same}, left against right ${lr}`);
    const c = run(mk({ W: 6 }), x); let gap = 0, diff = 0;
    for (let i = 0; i < c.n; i++) { gap = Math.max(gap, Math.abs(c.yL[i] - Math.fround(KN.shape(x[i], { T, R: R4, W: 6 })))); diff = Math.max(diff, Math.abs(c.yL[i] - b.yL[i])); }
    check('with a 6 dB knee what plays is the core’s knee, sample for sample, and it is no longer the corner’s', gap === 0 && diff > 1e-4, `worst gap from the core ${gap}; furthest from the corner’s output ${diff.toExponential(2)}`);
    const t = KN.tone().subarray(0, 4096), lvl = Math.pow(10, -6 / 20);
    const z = run(mk({ R: 0, W: 6, lvl }), t);
    check('R = 0: nothing plays', z.yL.every((v) => v === 0) && z.yR.every((v) => v === 0), `${z.n} samples of a −6 dB tone in, all zero out`);
    const pkOut = Math.pow(10, KN.curve(-6, T, 0.5, 6) / 20), trim = KN.trim({ T, R: 0.5, W: 6, P: -6 }), before = knee.posts.length, e = run(mk({ R: 0.5, W: 6, lvl, trim }), t); let top = 0, eg = 0;
    for (let i = 0; i < e.n; i++) { top = Math.max(top, Math.abs(e.yL[i])); eg = Math.max(eg, Math.abs(e.yL[i] - Math.fround(KN.shape(t[i] * lvl, { T, R: 0.5, W: 6 }) * trim))); }
    const rep = knee.posts[knee.posts.length - 1];
    check('R under 1: out is louder than in, the page’s own trim plays it at the level of the tone going in, and the peaks reported are the compressor’s own, before the trim', pkOut > 1 && Math.abs(top - lvl) < 1e-4 && eg === 0 && knee.posts.length === before + 1 && Math.abs(rep.po - pkOut) < 1e-3 && Math.abs(rep.pi - lvl) < 1e-6, `the compressor’s peak ${dBv(pkOut).toFixed(2)} dB; played at ${dBv(top).toFixed(2)} dB; reported in ${dBv(rep.pi).toFixed(2)} dB, out ${dBv(rep.po).toFixed(2)} dB`);
    let one = true; for (const R of [1, 2, 4, Infinity]) for (const W of [0, 6, 24]) for (const P of [-30, -6, 0]) if (KN.trim({ T, R, W, P }) !== 1) one = false;
    const ct = KN.trim({ kind: 'cubic', T, R: R4, W: 6, P: -6 }), cpk = (2 / 3) * lvl * ct;
    check('with R at 1 or more nothing is trimmed, whatever the level; the cubic is played at the knee’s peak level', one && Math.abs(dBv(cpk) - KN.curve(-6, T, R4, 6)) < 1e-9, `the cubic’s trim ${dBv(ct).toFixed(2)} dB puts its peak at ${dBv(cpk).toFixed(2)} dB, the knee’s at ${KN.curve(-6, T, R4, 6).toFixed(2)} dB`);
    // a change of setting while the tone plays: no step of its own, and after 256 samples it is the new setting exactly
    const long = KN.tone().subarray(0, 8192), step = (y, a, b) => { let m = 0; for (let i = Math.max(1, a); i < b; i++) m = Math.max(m, Math.abs(y[i] - y[i - 1])); return m; };
    const sw = (from, to) => { const p = mk({ lvl, ...from }), y = new Float32Array(8192); for (let i = 0; i < 8192; i += 128) { if (i === 4096) p.port.onmessage({ data: msg({ lvl, ...to }) }); const o = [new Float32Array(128), new Float32Array(128)]; p.process([[long.subarray(i, i + 128)]], [o]); y.set(o[0], i); }
      const fresh = run(mk({ lvl, ...to }), long).yL; let after = 0; for (let i = 4096 + 256; i < 8192; i++) after = Math.max(after, Math.abs(y[i] - fresh[i]));
      return { ratio: step(y, 4096, 4096 + 257) / Math.max(step(y, 2048, 4096), step(fresh, 4096 + 256, 8192)), after }; };
    const t5 = KN.trim({ T, R: 0.5, W: 6, P: -6 }), cases = [['4 → 0.5', { W: 6 }, { W: 6, R: 0.5, trim: t5 }], ['0.5 → 0', { W: 6, R: 0.5, trim: t5 }, { W: 6, R: 0 }], ['0 → 4', { W: 6, R: 0 }, { W: 6 }], ['∞ → 0.5', { W: 6, R: Infinity }, { W: 6, R: 0.5, trim: t5 }], ['the knee → the cubic', { W: 6 }, { kind: 'cubic', W: 6, A: lvl, trim: ct }], ['the corner → the knee', {}, { W: 6 }]].map(([name, a, b]) => ({ name, ...sw(a, b) }));
    check('a button pressed while the tone plays makes no sound of its own: the change is crossfaded, and 256 samples later what plays is the new setting exactly', cases.every((r) => r.ratio < 1.5 && r.after === 0), cases.map((r) => `${r.name}: largest step ${r.ratio.toFixed(2)}× the steady tone’s`).join('; '));
  }
  // 6 · past the chart's top, and the test's verdict worked out at the setting
  {
    const ownShape = (x, R, W) => { const a = Math.abs(x); if (a < 1e-15) return x; const Lv = 20 * Math.log10(a); return Math.sign(x) * Math.pow(10, own(Lv, T, R, W) / 20); };
    const N = 65536, A = Math.pow(10, -6 / 20), y = new Float64Array(N); for (let i = 0; i < N; i++) y[i] = ownShape(A * Math.sin(2 * Math.PI * i / N), R4, 6);
    const dft = (k) => { let s = 0, c = 0; for (let i = 0; i < N; i++) { s += y[i] * Math.sin(2 * Math.PI * k * i / N); c += y[i] * Math.cos(2 * Math.PI * k * i / N); } return 2 * Math.hypot(s, c) / N; };
    const f = KN.far({ T, R: R4, W: 6, P: -6 }), b1 = dft(1), g1 = Math.abs(dBv(f.probe[0]) - dBv(dft(1025) / b1)), g4 = Math.abs(dBv(f.probe[1]) - dBv(dft(4097) / b1));
    check('the look past the chart is right: the piece’s 1025th and 4097th harmonics are the ones a plain Fourier sum of the page’s curve finds', g1 < 0.01 && g4 < 0.01, `1025th ${dBv(f.probe[0]).toFixed(2)} dB, 4097th ${dBv(f.probe[1]).toFixed(2)} dB under the first; gaps ${g1.toExponential(1)} and ${g4.toExponential(1)} dB`);
    const rows = []; for (const P of [-17, -12, -6, 0]) for (const W of [0.25, 1, 3, 6, 12, 24]) rows.push({ P, W, ...KN.verdict({ T, R: R4, W, P }) });
    const wide = rows.filter((r) => r.W >= 1), fmt = (r) => `W ${r.W}, peak ${r.P}: ${r.slope === null ? 'lost' : (-r.slope).toFixed(1)}`;
    check('the knee’s harmonics do not stop: between the 512th and the 8191st they are still falling about 18 dB per octave, where the corner’s fall about 12, at every width from 1 to 24 dB', rows.every((r) => r.is === 'both') && wide.every((r) => r.slope !== null && r.slope < -17 && r.slope > -19.5 && r.coSlope < -11.5 && r.coSlope > -12.5), `${wide.filter((r) => r.P === -6).map(fmt).join('; ')}; all 16: ${Math.min(...wide.map((r) => -r.slope)).toFixed(2)} to ${Math.max(...wide.map((r) => -r.slope)).toFixed(2)}; the corner ${Math.min(...wide.map((r) => -r.coSlope)).toFixed(2)} to ${Math.max(...wide.map((r) => -r.coSlope)).toFixed(2)}`);
    info('a knee a quarter of a dB wide, between the 512th and the 8191st', rows.filter((r) => r.W === 0.25).map(fmt).join('; ') + ' dB per octave');
    info('where the knee’s last harmonic above −140 dB is, by setting', rows.filter((r) => r.W >= 3).map((r) => `W ${r.W}, peak ${r.P}: ${r.reach}`).join('; '));
    const v0 = KN.verdict({ T, R: R4, W: 0, P: -6 }), vp = KN.verdict({ T, R: R4, W: 6, P: -30 }), vc = KN.verdict({ T, R: R4, W: 6, P: -19 }), vb = KN.verdict({ T, R: R4, W: 6, P: -6 });
    check('the test’s verdict is worked out at the setting: no width, a tone under the knee, and a tone under the threshold each say there is nothing to compare; over the threshold it gives the numbers', v0.is === 'no width' && vp.is === 'pure' && vc.is === 'corner pure' && vc.knTop === 185 && vb.is === 'both' && vb.faster && !vb.lost && vb.reach > 255, `W 0: ${v0.is}; peak −30: ${vp.is}; peak −19: ${vc.is}, the knee reaching the ${vc.knTop}th; peak −6: ${vb.is}, the knee ${(-vb.knFall).toFixed(1)} against the corner ${(-vb.coFall).toFixed(1)} dB per octave on the chart, last above −140 dB the ${vb.reach}th`);
    const sl = (x, W) => (KN.curve(x + 1e-6, T, Infinity, W) - KN.curve(x - 1e-6, T, Infinity, W)) / 2e-6;
    check('R = ∞ with a 6 dB knee: the slope runs from 1 down to 0 across the knee, and is a step only at W = 0', Math.abs(sl(T - 2.9, 6) - 0.983) < 0.01 && Math.abs(sl(T, 6) - 0.5) < 1e-6 && Math.abs(sl(T + 2.9, 6) - 0.017) < 0.01 && Math.abs(sl(T - 0.01, 0) - 1) < 1e-6 && Math.abs(sl(T + 0.01, 0)) < 1e-6, `W 6: ${sl(T - 2.9, 6).toFixed(2)}, ${sl(T, 6).toFixed(2)}, ${sl(T + 2.9, 6).toFixed(2)}; W 0: ${sl(T - 0.01, 0).toFixed(2)} then ${Math.abs(sl(T + 0.01, 0)).toFixed(2)}`);
  }
}

console.log('— the curve alone —');
{
  const T = -18, R4 = 4, lin = (d) => Math.pow(10, d / 20), dBv = (v) => 20 * Math.log10(Math.max(v, 1e-30));
  // a sine through the page's own curve, sample by sample, and its harmonics by a plain Fourier sum: written here on its own
  const ownShape = (x, T, R) => { const a = Math.abs(x); if (a < 1e-15) return x; const L = 20 * Math.log10(a); return Math.sign(x) * lin(own(L, T, R, 1e-12)); };
  const ownMeasure = (P, T, R, f = ownShape) => {
    const N = 4096, A = lin(P), y = new Float64Array(N); let pk = 0, sq = 0;
    for (let i = 0; i < N; i++) { y[i] = f(A * Math.sin(2 * Math.PI * i / N), T, R); pk = Math.max(pk, Math.abs(y[i])); sq += y[i] * y[i]; }
    const h = [0]; for (let k = 1; k <= 9; k++) { let s = 0, c = 0; for (let i = 0; i < N; i++) { s += y[i] * Math.sin(2 * Math.PI * k * i / N); c += y[i] * Math.cos(2 * Math.PI * k * i / N); } h.push(Math.hypot(2 * s / N, 2 * c / N)); }
    const rms = Math.sqrt(sq / N);
    return { peak: dBv(pk), rms: dBv(rms), h, thd: Math.sqrt(Math.max(0, rms * rms - h[1] * h[1] / 2)) / (h[1] / Math.SQRT2) };
  };

  // 1 · the rule is the page's, and the knee piece comes back to it
  {
    let worst = 0; for (const R of [1, 1.5, 2, 4, 8, 20]) for (let x = -60; x <= 0; x += 0.05) worst = Math.max(worst, Math.abs(CV.curve(x, T, R) - own(x, T, R, 1e-12)));
    check('the lesson’s rule is the page’s curve: out = in under T, T + (in − T)/R over it', worst < 1e-9, `worst gap ${worst.toExponential(2)} dB, ratios 1 to 20`);
    let back = 0, backS = 0;
    for (const R of [1, 2, 4, 8, Infinity]) { for (let x = -60; x <= 0; x += 0.05) back = Math.max(back, Math.abs(KN.curve(x, T, R, 0) - CV.curve(x, T, R))); for (let v = -1; v <= 1; v += 0.001) backS = Math.max(backS, Math.abs(KN.shape(v, { T, R, W: 0 }) - CV.shape(v, T, R))); }
    check('back a section: the knee piece with W = 0 is this lesson’s curve, and bends a sample the same way', back === 0 && backS === 0, `curve gap ${back}, sample gap ${backS.toExponential(1)}, ratios 1 to ∞`);
    let up = -Infinity, under = 0, diff = 0; for (const R of [1, 1.5, 4, 20, Infinity]) for (let x = -60; x <= 0; x += 0.05) { const g = CV.gainDb(x, T, R); up = Math.max(up, g); if (x <= T) under = Math.max(under, Math.abs(g)); diff = Math.max(diff, Math.abs(g - (own(x, T, R, 1e-12) - x))); }
    check('the gain is out − in, never above 0 dB while R ≥ 1, and exactly 0 under the threshold', up <= 0 && under === 0 && diff < 1e-9, `largest gain ${up} dB; largest under T ${under} dB; worst gap from the page’s out − in ${diff.toExponential(1)} dB`);
  }
  // 2 · the two ends of the ratio
  {
    let wire = 0, clip = 0; const th = lin(T);
    for (let v = -1; v <= 1; v += 0.0005) { wire = Math.max(wire, Math.abs(CV.shape(v, T, 1) - v)); clip = Math.max(clip, Math.abs(CV.shape(v, T, Infinity) - Math.sign(v) * Math.min(Math.abs(v), th))); }
    const m1 = CV.measure(-6, T, 1);
    check('a ratio of 1:1 is a wire: every sample comes out as it went in, and the spectrum is one line', wire === 0 && m1.thd < 1e-6 && Math.abs(m1.peak + 6) < 1e-9, `worst sample gap ${wire.toExponential(1)}; everything but the first harmonic ${m1.thd.toExponential(1)} of it`);
    check('a ratio of ∞ is a clipper: every sample over the threshold comes out at the threshold', clip < 1e-12, `worst gap from a hard clip at ${th.toFixed(4)}: ${clip.toExponential(1)}`);
  }
  // 3 · nothing remembers
  {
    const x = CV.phrase().x, n = x.length; let rev = 0;
    for (let i = 0; i < n; i += 7) rev = Math.max(rev, Math.abs(CV.shape(x[n - 1 - i], T, R4) - CV.shape(Array.from(x).reverse()[i], T, R4)));
    const a = CV.shape(0.4, T, R4), b = CV.shape(0.4, T, R4); CV.shape(1, T, R4); const c = CV.shape(0.4, T, R4);
    check('nothing remembers: a sample comes out the same whatever came before it', rev === 0 && a === b && b === c, `0.4 → ${a.toFixed(6)} before and after a full-scale sample`);
    const A = lin(-6); let zero = CV.gainDb(dBv(Math.abs(A * Math.sin(1e-9))), T, R4), deep = CV.gainDb(-6, T, R4), cnt = 0; const N = 200000;
    for (let i = 0; i < N; i++) if (Math.abs(A * Math.sin(2 * Math.PI * (i + 0.5) / N)) > lin(T)) cnt++;
    check('inside one cycle the gain goes from 0 dB at the crossing to the rule’s gain at the peak', zero === 0 && Math.abs(deep + 9) < 1e-12, `at the crossing ${zero} dB, at a −6 dB peak ${deep.toFixed(2)} dB`);
    check('a −6 dB tone is over a −18 dB threshold for 84% of each cycle', Math.abs(CV.over(-6, T) - cnt / N) < 1e-4 && Math.abs(CV.over(-6, T) - 0.838) < 0.001 && CV.over(-24, T) === 0, `the piece says ${(100 * CV.over(-6, T)).toFixed(2)}%, counted ${(100 * cnt / N).toFixed(2)}%`);
  }
  // 4 · the bend is harmonics, odd ones
  {
    const m = CV.measure(-6, T, R4), o = ownMeasure(-6, T, R4), rel = (h, k) => dBv(h[k] / h[1]);
    let even = 0; for (let k = 2; k <= 62; k += 2) even = Math.max(even, m.h[k] / m.h[1]);
    check('the harmonics are the odd ones: no even harmonic above −200 dB', dBv(even) < -200, `largest even harmonic ${dBv(even).toFixed(0)} dB against the first`);
    check('the piece’s harmonics are the ones a plain Fourier sum finds: 3rd, 5th, 7th', [3, 5, 7].every((k) => Math.abs(rel(m.h, k) - rel(o.h, k)) < 0.01), [3, 5, 7].map((k) => `${k}: ${rel(m.h, k).toFixed(2)} / ${rel(o.h, k).toFixed(2)} dB`).join(', '));
    const quiet = CV.measure(-24, T, R4), inf = CV.measure(-6, T, Infinity);
    check('a tone under the threshold comes out pure, and the harmonics grow with the ratio', quiet.thd < 1e-6 && inf.thd > m.thd && m.thd > CV.measure(-6, T, 2).thd, `everything but the first, as a share of it: 2:1 ${(100 * CV.measure(-6, T, 2).thd).toFixed(1)}%, 4:1 ${(100 * m.thd).toFixed(1)}%, ∞:1 ${(100 * inf.thd).toFixed(1)}%`);
  }
  // 5 · the test, as the piece measures it: the claim is "still turns the loud down, and pays for it in harmonics"
  {
    const q = CV.measure(-24, T, R4), l = CV.measure(-6, T, R4), oq = ownMeasure(-24, T, R4), ol = ownMeasure(-6, T, R4);
    const gapPk = l.peak - q.peak, gapRms = l.rms - q.rms;
    check('the harmonics are there: a −6 dB note’s 3rd harmonic is 13 dB under its first, and all of them are 24% of it', Math.abs(dBv(ol.h[3] / ol.h[1]) + 13.3) < 0.1 && Math.abs(ol.thd - 0.243) < 0.005 && Math.abs(l.thd - ol.thd) < 0.001, `3rd ${dBv(ol.h[3] / ol.h[1]).toFixed(2)} dB; share ${(100 * ol.thd).toFixed(1)}% here, ${(100 * l.thd).toFixed(1)}% in the piece`);
    check('the loud comes down, as the page claims: peaks 18 dB apart come out 9 dB apart, where the rule puts them', Math.abs(l.peak - CV.curve(-6, T, R4)) < 1e-9 && Math.abs(q.peak + 24) < 1e-9 && Math.abs(gapPk - 9) < 1e-9 && Math.abs((ol.peak - oq.peak) - 9) < 1e-6, `loud note out at ${l.peak.toFixed(2)} dB, quiet at ${q.peak.toFixed(2)} dB; apart ${gapPk.toFixed(2)} dB in the piece, ${(ol.peak - oq.peak).toFixed(2)} dB here`);
    check('by average level they come out 10.7 dB apart: the curve leaves the loud note 1.7 dB louder than a fader would', Math.abs(gapRms - 10.68) < 0.05 && Math.abs(gapRms - (ol.rms - oq.rms)) < 0.01, `${gapRms.toFixed(2)} dB in the piece, ${(ol.rms - oq.rms).toFixed(2)} dB here; the fader’s gap is the peaks’, 9 dB`);
    const g = CV.faderGain(-6, T, R4), fad = ownMeasure(-6, T, R4, (x) => g * x);
    { const html = readFileSync(join(HERE, 'Compressor Design — rich — the curve alone.html'), 'utf8');
      check('the fader the page plays is the core’s: one multiplier a note, the rule’s gain at the note’s peak, and 1 for a note under the threshold', Math.abs(g - lin(own(-6, T, R4, 1e-12) + 6)) < 1e-12 && CV.faderGain(-24, T, R4) === 1 && html.includes('G.fq.gain.setTargetAtTime(CV.faderGain(CV.PAIR.quiet, S.T, r)') && html.includes('G.fl.gain.setTargetAtTime(CV.faderGain(CV.PAIR.loud, S.T, r)'), `the loud note’s fader ${dBv(g).toFixed(2)} dB, the quiet note’s ${dBv(CV.faderGain(-24, T, R4)).toFixed(2)} dB; the page’s two fader gains are set from CV.faderGain`); }
    check('a fader moved once a note puts the peak in the same place and adds no harmonics', Math.abs(fad.peak - l.peak) < 1e-9 && fad.thd < 1e-6, `peak ${fad.peak.toFixed(2)} dB; everything but the first ${fad.thd.toExponential(1)} of it`);
  }
  // 6 · what plays is the core: the worklet, run here with a stub for the audio thread
  {
    const html = readFileSync(join(HERE, 'Compressor Design — rich — the curve alone.html'), 'utf8');
    const w = html.match(/const WORKLET = `([\s\S]*?)`;/);
    const hole = '${CV_CORE.toString()}', src = w ? w[1] : '';
    const posts = [], reg = {};
    const W = { Math, Float64Array, Float32Array, AudioWorkletProcessor: class { constructor() { this.port = { postMessage: (m) => posts.push(m), onmessage: null }; } }, registerProcessor: (name, cls) => { reg[name] = cls; } };
    vm.createContext(W); vm.runInContext(src.replace(hole, CV_CORE.toString()), W);
    const P = reg['curve-alone'], p = new P(); p.port.onmessage({ data: { T, R: R4 } });
    const x = CV.phrase().x, n = x.length - (x.length % 128), yL = new Float32Array(n), yR = new Float32Array(n);
    for (let i = 0; i < n; i += 128) { const o = [new Float32Array(128), new Float32Array(128)]; p.process([[x.subarray(i, i + 128)]], [o]); yL.set(o[0], i); yR.set(o[1], i); }
    let gap = 0, lr = 0, pk = 0; for (let i = 0; i < n; i++) { gap = Math.max(gap, Math.abs(yL[i] - Math.fround(CV.shape(x[i], T, R4)))); lr = Math.max(lr, Math.abs(yL[i] - yR[i])); if (i < 4096) pk = Math.max(pk, Math.abs(x[i])); }
    check('the worklet is built from the core’s own source, with nothing copied by hand', !!w && src.includes(hole) && !/Math\.pow|log10/.test(src.replace(hole, '')), 'its compressor is the one line CV.shape(v, T, R)');
    check('what plays is what is drawn: the worklet’s output is the core’s, sample for sample, on the whole phrase', gap === 0 && lr === 0, `${n} samples in blocks of 128; worst gap ${gap}, left against right ${lr}`);
    check('the worklet reports the peaks it saw, and with nothing connected it is silent', posts.length === Math.floor(n / 4096) && Math.abs(posts[0].pi - pk) === 0 && posts[0].po <= posts[0].pi && (() => { const o = [new Float32Array(128), new Float32Array(128)]; new P().process([[]], [o]); return o[0].every((v) => v === 0); })(), `${posts.length} reports; the first: in ${dBv(posts[0].pi).toFixed(2)} dB, out ${dBv(posts[0].po).toFixed(2)} dB`);
    { // a control moved while the tone plays: crossfaded, no step of its own, and 256 samples later the new setting exactly
      const tn = CV.tone().subarray(0, 8192).map((v) => v * lin(-6)), stepOf = (y, a, b) => { let m = 0; for (let i = Math.max(1, a); i < b; i++) m = Math.max(m, Math.abs(y[i] - y[i - 1])); return m; };
      const go = (from, to) => { const q = new P(); q.port.onmessage({ data: from }); const y = new Float32Array(8192); for (let i = 0; i < 8192; i += 128) { if (i === 4096) q.port.onmessage({ data: to }); const o = [new Float32Array(128), new Float32Array(128)]; q.process([[tn.subarray(i, i + 128)]], [o]); y.set(o[0], i); }
        const f = new P(); f.port.onmessage({ data: to }); const fy = new Float32Array(8192); for (let i = 0; i < 8192; i += 128) { const o = [new Float32Array(128), new Float32Array(128)]; f.process([[tn.subarray(i, i + 128)]], [o]); fy.set(o[0], i); }
        let after = 0; for (let i = 4096 + 256; i < 8192; i++) after = Math.max(after, Math.abs(y[i] - fy[i])); return { ratio: stepOf(y, 4096, 4096 + 257) / Math.max(stepOf(y, 2048, 4096), stepOf(fy, 4096 + 256, 8192)), after }; };
      const mv = [['ratio 1 → 1.5', { T, R: 1 }, { T, R: 1.5 }], ['ratio 4 → ∞', { T, R: 4 }, { T, R: Infinity }], ['threshold −18 → −30', { T, R: 4 }, { T: -30, R: 4 }], ['threshold −30 → 0', { T: -30, R: 4 }, { T: 0, R: 4 }]].map(([name, a, b]) => ({ name, ...go(a, b) }));
      check('a control moved while the tone plays makes no sound of its own: the change is crossfaded, and 256 samples later what plays is the new setting exactly', mv.every((r) => r.ratio < 1.5 && r.after === 0), mv.map((r) => `${r.name}: largest step ${r.ratio.toFixed(2)}× the steady tone’s`).join('; ')); }
    check('no second compressor follows either lesson’s worklet', !html.includes('createDynamicsCompressor') && !readFileSync(join(HERE, 'Compressor Design — rich — the knee in the spectrum.html'), 'utf8').includes('createDynamicsCompressor'), 'neither page makes a DynamicsCompressor');
  }
  // 7 · the sounds are what the piece says they are
  {
    const t = CV.tone(), ph = CV.phrase(), pr = CV.pair(); let inside = 0;
    for (let i = 1; i < t.length - 1; i++) inside = Math.max(inside, Math.abs(t[i + 1] - 2 * t[i] + t[i - 1]));
    const seam = Math.abs(t[0] - 2 * t[t.length - 1] + t[t.length - 2]);
    check('the tone is 220 whole cycles of 200 samples, 220.5 Hz, so its loop has no seam', t.length === 44000 && seam <= inside * 1.01 && CV.SR / 200 === 220.5, `second difference at the seam ${seam.toExponential(2)}, largest inside ${inside.toExponential(2)}`);
    const pks = ph.notes.map((nt) => { let m = 0; for (let i = nt.start; i < nt.start + nt.len; i++) m = Math.max(m, Math.abs(ph.x[i])); return dBv(m); });
    check('each of the phrase’s eight notes peaks within 0.3 dB of the level the piece prints over it', ph.notes.length === 8 && pks.every((v, i) => Math.abs(v - ph.notes[i].P) < 0.3), pks.map((v, i) => `${ph.notes[i].P}: ${v.toFixed(2)}`).join(', '));
    const held = (buf, nt) => { let m = 0; for (let i = nt.start; i < nt.start + nt.len; i++) m = Math.max(m, Math.abs(buf[i])); return dBv(m); };
    let sum = 0; for (let i = 0; i < pr.both.length; i++) sum = Math.max(sum, Math.abs(pr.both[i] - (pr.quiet[i] + pr.loud[i])));
    check('the test pair is a −24 dB note and a −6 dB note, 18 dB apart, and the two faders’ notes add up to it', Math.abs(held(pr.quiet, pr.notes[0]) + 24) < 0.01 && Math.abs(held(pr.loud, pr.notes[1]) + 6) < 0.01 && sum === 0, `${held(pr.quiet, pr.notes[0]).toFixed(3)} and ${held(pr.loud, pr.notes[1]).toFixed(3)} dB`);
  }
}

console.log(fails ? `\n${fails} FAIL` : '\nall PASS');
process.exit(fails ? 1 : 0);
