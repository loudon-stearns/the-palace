// title: Reverb Design — knots inside the threads — check
// born: 2026-11-30
// links: [[Reverb Design]] · runs the ki-dsp block of "knots inside the threads.html" beside it on the dish's own engine, read from "Projects/Biomechanical Synthesis/Biomechanical Synthesis — rich — mycelial reverb.html", and tie a knot's knots from the rich face
// forward_vector: I knock on the page's untested claim, that knots inside the threads keep the dish from blowing up, and then measure what they buy: how soon the wash comes, how long it rings, and whether it rings at a pitch.
//
// run:  node "Projects/Reverb Design/workshop/2026-11-30-knots-inside/check.mjs" [--quick]
// Exit code 1 if any check fails. What failure would have looked like is printed beside every number.
//
// The guesses, written before the first run:
//   A · no setting of knots, at any strength from −0.9 to 0.9, lets the stored energy rise, at the dish's most lossless settings.
//   B · knots inside bring the wash sooner than the four knots in front, in most colonies, with damping off.
//   C · counting the knot's length in the thread's loss keeps the ring time within a tenth of the dish's own.

import { readFileSync, writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';

const here = dirname(fileURLToPath(import.meta.url));
const quick = process.argv.includes('--quick');
function block(file, id) {
  const m = readFileSync(file, 'utf8').match(new RegExp('<script id="' + id + '">([\\s\\S]*?)</script>'));
  if (!m) { console.error('no ' + id + ' block in ' + file); process.exit(1); }
  return m[1];
}
const face = join(here, '..', '..');
const engine = block(join(face, '..', 'Biomechanical Synthesis', 'Biomechanical Synthesis — rich — mycelial reverb.html'), 'mycel-engine');
const knotSrc = block(join(face, 'Reverb Design — rich — tie a knot.html'), 'rd-dsp');
const dsp = block(join(here, 'knots inside the threads.html'), 'ki-dsp');
const X = new Function(engine + knotSrc + dsp + '\nreturn { MycelNet, MycelColony, mycelRng, rdRig, rdClone, rdRun, rdPhrase, rdFeed, rdMixing, rdTie, rdImpulse, KnotNet, kiClone, kiLen, KI_MIN, KI_MAX };')();

const SR = 48000, MAXS = 170;
const HOUSE = { rt: 3, damp: 0.25, tip: 0.8 }, DRY = { rt: 3, damp: 0, tip: 0.8 }, STILL = { rt: 12, damp: 0, tip: 1 };
let failed = 0; const out = { sr: SR, guesses: {}, rows: [] };
function say(ok, name, got, failIf) { if (!ok) failed++; console.log((ok ? 'pass' : 'FAIL') + ' · ' + name + '\n       got: ' + got + '\n       failure would have been: ' + failIf); }
function found(name, got, note) { console.log('found · ' + name + '\n       ' + got + (note ? '\n       ' + note : '')); }
const median = (a) => { const b = a.filter((v) => !isNaN(v)).sort((x, y) => x - y); return b.length ? (b.length % 2 ? b[(b.length - 1) / 2] : (b[b.length / 2 - 1] + b[b.length / 2]) / 2) : NaN; };
const msT = (v) => isNaN(v) ? 'never' : Math.round(v * 1000) + ' ms';
function rt60(x) { const N = x.length, e = new Float64Array(N + 1); for (let i = N - 1; i >= 0; i--) e[i] = e[i + 1] + x[i] * x[i]; let a = -1, b = -1; for (let i = 0; i < N; i++) { const db = 10 * Math.log10(e[i] / e[0] + 1e-30); if (a < 0 && db <= -5) a = i; if (db <= -35) { b = i; break; } } return a < 0 || b < 0 ? NaN : 2 * (b - a) / SR; }
// Does the tail ring at a pitch? The loudest of 240 narrow pitch bands (50 Hz–8 kHz, twentieth-tones) in the late tail against their median, in dB.
function ringing(x, t0, t1) {
  const a = Math.round(t0 * SR), b = Math.round(t1 * SR), m = [];
  for (let k = 0; k < 240; k++) { const f = 50 * Math.pow(160, k / 239), w = 2 * Math.PI * f / SR; let re = 0, im = 0; for (let n = a; n < b; n += 1) { const win = 0.5 - 0.5 * Math.cos(2 * Math.PI * (n - a) / (b - a)); re += x[n] * win * Math.cos(w * n); im -= x[n] * win * Math.sin(w * n); } m.push(Math.hypot(re, im)); }
  const s = [...m].sort((p, q) => p - q); return 20 * Math.log10(s[s.length - 1] / s[s.length >> 1]);
}
function grow(seed, target) { const rg = X.rdRig(SR, seed, MAXS), st = { o: 0, t: 0 }; while (!X.rdFeed(rg, food, st, 200, target) && st.t < 400); return rg; }
const food = X.rdPhrase(40, 3, SR);
const seeds = quick ? [11, 12, 13] : [11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22];
const colonies = seeds.map((s) => grow(s, MAXS));
console.log('the engine is the dish\'s, read from its page; ' + seeds.length + ' colonies grown to ' + MAXS + ' threads on the dish\'s own food\n');

// 1 · with no knots the knotted network is the dish, sample for sample
{
  let worst = 0;
  for (const rg of colonies.slice(0, 3)) {
    const x = X.rdImpulse(SR), a = X.rdRun(X.rdClone(rg.col, HOUSE, SR, MAXS), x, SR), b = X.rdRun(X.kiClone(rg.col, HOUSE, { g: 0 }, SR, MAXS), x, SR);
    for (let i = 0; i < SR; i++) worst = Math.max(worst, Math.abs(a.L[i] - b.L[i]), Math.abs(a.R[i] - b.R[i]));
  }
  say(worst === 0, 'with no knots, the knotted network is the dish: a knock through each, three grown colonies, one second', 'largest difference ' + worst, 'any difference at all: the copied loop would not be the engine\'s');
}
// 2 · one knot keeps the books: out² + (1−g²)·kept² = in² + (1−g²)·held², sample by sample, on noise
{
  const r = X.mycelRng(9); let worst = 0;
  for (const g of [-0.9, -0.5, 0.3, 0.6, 0.9]) { const D = 97, m = new Float64Array(D); let p = 0;
    for (let n = 0; n < 20000; n++) { const x = r() * 2 - 1, held = m[p], v = x + g * held, y = held - g * v; m[p] = v; p = (p + 1) % D; worst = Math.max(worst, Math.abs(y * y + (1 - g * g) * v * v - x * x - (1 - g * g) * held * held)); } }
  say(worst < 1e-12, 'one knot, written the way the piece writes it, gives back exactly what it holds (g from −0.9 to 0.9, 20 000 samples of noise each)', 'largest imbalance in one sample ' + worst.toExponential(1), 'any sample off by more than 1e-12');
}
// 3 · the claim the page could not check: the dish full of knots cannot blow up (guess A)
{
  const gs = [-0.9, -0.6, 0.3, 0.6, 0.85, 0.9], N = Math.round((quick ? 6 : 20) * SR), B = 512, rows = []; let worstRise = 0, worstEnd = 0;
  const l = new Float32Array(B), rr = new Float32Array(B);
  for (const par of [STILL, HOUSE]) for (const g of gs) for (const rg of colonies.slice(0, quick ? 2 : 4)) {
    const net = X.kiClone(rg.col, par, { g: g, fair: true }, SR, MAXS), xb = new Float32Array(B); xb[0] = 1;
    net.process(xb, l, rr, B); let E = net.storedAll(), E0 = E; const z = new Float32Array(B);
    for (let o = B; o < N; o += B) { net.process(z, l, rr, B); const E1 = net.storedAll(); if (E === 0) { if (E1 > 0) worstRise = Infinity; break; } worstRise = Math.max(worstRise, E1 / E - 1); E = E1; }   // at the house settings the dish falls to exactly nothing inside 20 s; nothing cannot rise
    worstEnd = Math.max(worstEnd, E / E0);
  }
  say(worstRise <= 1e-9, 'with knots in every thread, from −0.9 to 0.9, the energy the dish holds never rises once the knock has gone in (4 colonies, two settings, ' + (N / SR) + ' s each, read every 512 samples)', 'largest rise from one reading to the next ' + (worstRise > 0 ? worstRise.toExponential(1) : '0') + '; the most any run kept to the end ' + worstEnd.toExponential(1) + ' of what it held at first (carry 12 s, no damping, tips giving all back)', 'any rise above a billionth: something in the loop would be adding sound');
  out.guesses.A = worstRise <= 1e-9;
  found('guess A: no strength of knot lets the energy rise, at the dish\'s most lossless settings (carry 12 s, no damping, tips give all back)', out.guesses.A ? 'the guess held' : 'the guess did not hold', 'this is the page\'s "not checked" line about stability; it is now knocked on, by running, for these colonies');
}
// 4 · what they buy (guess B, C): wash, ring time, and whether it rings at a pitch
{
  const N = Math.round(4 * SR), W = Math.round(1.5 * SR);
  const ways = [
    { key: 'none', name: 'no knots', run: (rg, p) => X.rdRun(X.rdClone(rg.col, p, SR, MAXS), X.rdImpulse(N), N).L },
    { key: 'front', name: 'four knots in front', run: (rg, p) => X.rdRun(X.rdClone(rg.col, p, SR, MAXS), X.rdTie(X.rdImpulse(N), 4, SR), N).L },
    { key: 'in3', name: 'knots inside at 0.3', run: (rg, p) => X.rdRun(X.kiClone(rg.col, p, { g: 0.3 }, SR, MAXS), X.rdImpulse(N), N).L },
    { key: 'in6', name: 'knots inside at 0.6', run: (rg, p) => X.rdRun(X.kiClone(rg.col, p, { g: 0.6 }, SR, MAXS), X.rdImpulse(N), N).L },
    { key: 'in6u', name: 'inside at 0.6, loss not counted', run: (rg, p) => X.rdRun(X.kiClone(rg.col, p, { g: 0.6, fair: false }, SR, MAXS), X.rdImpulse(N), N).L },
    { key: 'both', name: 'inside at 0.6 and four in front', run: (rg, p) => X.rdRun(X.kiClone(rg.col, p, { g: 0.6 }, SR, MAXS), X.rdTie(X.rdImpulse(N), 4, SR), N).L },
  ];
  for (const [label, par] of [['damping off', DRY], ['the dish\'s house settings, damping 0.25', HOUSE]]) {
    const R = {}; ways.forEach((w) => { R[w.key] = { wash: [], rt: [], ring: [] }; });
    for (const rg of colonies) for (const w of ways) { const ir = w.run(rg, par); R[w.key].wash.push(X.rdMixing(ir.subarray(0, W), SR).at); R[w.key].rt.push(rt60(ir)); R[w.key].ring.push(ringing(ir, 0.6, 1.6)); }
    console.log('  ' + label + ' · median over ' + colonies.length + ' colonies (wash · RT60 · loudest pitch in the late tail over the median)');
    for (const w of ways) { const r = R[w.key], nev = r.wash.filter((v) => isNaN(v)).length; console.log('  ' + w.name.padEnd(34) + msT(median(r.wash)).padStart(8) + (nev ? ' (never in ' + nev + ')' : '') + ' · ' + median(r.rt).toFixed(2) + ' s · ' + median(r.ring).toFixed(1) + ' dB'); out.rows.push({ settings: label, way: w.name, wash_ms: Math.round(median(r.wash) * 1000), never: nev, rt60: +median(r.rt).toFixed(2), ring_db: +median(r.ring).toFixed(1), wash_each_ms: r.wash.map((v) => isNaN(v) ? null : Math.round(v * 1000)) }); }
    if (par === DRY) {
      let sooner = 0; for (let i = 0; i < colonies.length; i++) { const a = R.in6.wash[i], b = R.front.wash[i]; if (!isNaN(a) && (isNaN(b) || a < b)) sooner++; }
      let soonerNone = 0; for (let i = 0; i < colonies.length; i++) { const a = R.in6.wash[i], b = R.none.wash[i]; if (!isNaN(a) && (isNaN(b) || a < b)) soonerNone++; }
      say(soonerNone > colonies.length / 2, 'knots inside at 0.6 bring the wash sooner than no knots, damping off', 'sooner in ' + soonerNone + ' of ' + colonies.length, 'sooner in half the colonies or fewer');
      out.guesses.B = sooner > colonies.length / 2;
      found('guess B: knots inside at 0.6 bring the wash sooner than four knots in front, in most colonies, damping off', 'sooner in ' + sooner + ' of ' + colonies.length + (out.guesses.B ? ': the guess held' : ': the guess did not hold'));
      const ratio = median(R.in6.rt) / median(R.none.rt), ratioU = median(R.in6u.rt) / median(R.none.rt);
      out.guesses.C = Math.abs(ratio - 1) < 0.1;
      found('guess C: counting the knot\'s length in the loss keeps the ring time within a tenth', 'counted ' + ratio.toFixed(3) + ' of the dish\'s, not counted ' + ratioU.toFixed(3) + (out.guesses.C ? ': the guess held' : ': the guess did not hold'));
    }
  }
}
// the yardstick for the last column: decaying noise, which rings at no pitch at all
{ const r = X.mycelRng(4), n = new Float32Array(4 * SR), v = []; for (let k = 0; k < 5; k++) { for (let i = 0; i < n.length; i++) n[i] = (r() * 2 - 1) * Math.exp(-i / SR * 2.3); v.push(ringing(n, 0.6, 1.6)); }
  out.noise_ring_db = +median(v).toFixed(1); found('the last column\'s yardstick: noise dying away, which has no pitch', 'loudest band over the median ' + median(v).toFixed(1) + ' dB (median of five)', 'a tail near this has no pitch of its own; one well above it rings'); }
// 5 · the knot lengths, for the page
{ const L = []; for (let s = 0; s < MAXS; s++) L.push(X.kiLen(s, SR)); found('the knot lengths', 'shortest ' + Math.min(...L) + ', longest ' + Math.max(...L) + ' samples at 48 kHz (' + (Math.min(...L) / 48).toFixed(1) + '–' + (Math.max(...L) / 48).toFixed(1) + ' ms), one per thread, ' + new Set(L).size + ' different among ' + MAXS); }

writeFileSync(join(here, 'check.json'), JSON.stringify(out, null, 1));
console.log(failed ? '\n' + failed + ' check' + (failed > 1 ? 's' : '') + ' FAILED' : '\nall checks pass');
process.exit(failed ? 1 : 0);
