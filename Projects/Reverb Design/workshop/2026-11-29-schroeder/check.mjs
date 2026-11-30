// title: Reverb Design — combs then knots — check
// born: 2026-11-29
// links: [[Reverb Design]] · runs the rd-dsp block of "combs then knots.html" beside it, and tie a knot's knot from the rich face, with no browser
// forward_vector: I knock on every claim the piece makes: a comb is what its line says, its knot is tie a knot's knot, combs alone never wash, knots bring them nearer one and leave both the ring time and the comb's repeat, damping takes the highs first, and Freeverb's numbers do what its source says, its allpass included.
//
// run:  node "Projects/Reverb Design/workshop/2026-11-29-schroeder/check.mjs"
// Exit code 1 if any check fails. What failure would have looked like is printed beside every number.

import { readFileSync, writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';

const here = dirname(fileURLToPath(import.meta.url));
function block(file, id) {
  const m = readFileSync(file, 'utf8').match(new RegExp('<script id="' + id + '">([\\s\\S]*?)</script>'));
  if (!m) { console.error('no ' + id + ' block in ' + file); process.exit(1); }
  return m[1];
}
const S = new Function(block(join(here, 'combs then knots.html'), 'rd-dsp') + '\nreturn { RD_KNOTS, SC_COMBS, FV, scLen, scImpulse, scGainFor, scComb, scKnot, fvAllpass, scPlan, fvPlan, scWash, scRt60, scBands, scRepeat, scTeeth, scSetting, scRender };')();
const knotSrc = block(join(here, '..', '..', 'Reverb Design — rich — tie a knot.html'), 'rd-dsp');
const T = new Function(knotSrc.split('function rdRig')[0] + '\nreturn { RD_KNOTS, rdKnot };')();

const SR = 48000, N = Math.round(3.5 * SR);
let failed = 0; const out = { sr: SR, rows: {} };
function say(ok, name, got, failIf) { if (!ok) failed++; console.log((ok ? 'pass' : 'FAIL') + ' · ' + name + '\n       got: ' + got + '\n       failure would have been: ' + failIf); }
function found(name, got, note) { console.log('found · ' + name + '\n       ' + got + (note ? '\n       ' + note : '')); }
function measure(y) { const w = S.scWash(y, SR), b = S.scBands(y, SR), r = S.scRepeat(y, SR); let e = 0; for (let i = 0; i < 0.1 * SR; i++) if (Math.abs(y[i]) > 1e-6) e++; return { wash: w.at, peak: w.peak, rt: S.scRt60(y, SR), lo: b.lo, hi: b.hi, rep: r.r, repMs: r.ms, echoes100: e }; }
const msT = (v) => isNaN(v) ? 'never' : Math.round(v * 1000) + ' ms';
function mag(h, f) { let re = 0, im = 0; const w = 2 * Math.PI * f / SR; for (let n = 0; n < h.length; n++) { if (h[n] === 0) continue; re += h[n] * Math.cos(w * n); im -= h[n] * Math.sin(w * n); } return Math.hypot(re, im); }
const pitches = []; for (let i = 0; i < 64; i++) pitches.push(20 * Math.pow(1000, i / 63));

console.log('the code is the piece\'s own rd-dsp block; the knot is compared with tie a knot\'s\n');

{ // 1 · one comb is its line
  const D = S.SC_COMBS[0], g = S.scGainFor(D, 2.5, SR), h = S.scComb(S.scImpulse(8), D, g, 0, 6 * D + 1);
  let stray = 0; for (let i = 0; i < h.length; i++) if (i % D !== 0) stray = Math.max(stray, Math.abs(h[i]));
  const want = [0, 1, g, g * g, g * g * g], err = Math.max(...want.map((w, k) => Math.abs(h[k * D] - w)));
  say(err < 1e-12 && stray === 0, 'one comb, one knock: nothing at once, then 1, g, g², g³ one trip apart', [0, 1, 2, 3, 4].map((k) => h[k * D].toFixed(4)).join(', ') + ' (g = ' + g.toFixed(4) + '); between the trips ' + stray, 'any off by 1e-12, or sound between trips');
  const rt = S.scRt60(S.scComb(S.scImpulse(8), D, g, 0, N), SR);
  say(Math.abs(rt - 2.5) < 0.05, 'g set from the ring time asked for (2.5 s) gives that ring time', 'RT60 ' + rt.toFixed(3) + ' s', 'more than 0.05 s off');
}
{ // 2 · the knot is tie a knot's knot
  let worst = 0; const x = new Float64Array(20000); for (let i = 0; i < x.length; i++) x[i] = Math.sin(i * 0.37) * Math.cos(i * 0.011) + (i % 97 === 0 ? 1 : 0);
  const same = JSON.stringify(S.RD_KNOTS) === JSON.stringify(T.RD_KNOTS);
  for (const [D, g] of S.RD_KNOTS) { const a = S.scKnot(x, D, g), b = T.rdKnot(x, D, g); for (let i = 0; i < a.length; i++) worst = Math.max(worst, Math.abs(a[i] - b[i])); }
  say(same && worst === 0, 'the four knots here are tie a knot\'s four, sample for sample', 'same lengths and gains: ' + same + '; largest difference on 20,000 samples ' + worst, 'any other knot, or any difference at all');
}
{ // 3 · combs side by side
  const rows = [];
  for (let k = 1; k <= 8; k++) { const r = measure(S.scPlan(S.scImpulse(8), { combs: k, knots: 0, rt: 2.5, damp: 0 }, SR, N)); rows.push(r); }
  out.rows.combs = rows;
  console.log('  combs side by side, no knots, ring 2.5 s · combs: echoes in 100 ms · wash · best of noise · RT60 · repeats');
  rows.forEach((r, i) => console.log('  ' + (i + 1) + ' · ' + r.echoes100 + ' · ' + msT(r.wash) + ' · ' + Math.round(r.peak * 100) + '% · ' + r.rt.toFixed(2) + ' s · ' + Math.round(r.rep * 100) + '% at ' + r.repMs.toFixed(1) + ' ms'));
  say(rows.every((r) => isNaN(r.wash)), 'combs alone, one to eight, never become a wash', rows.map((r) => msT(r.wash)).join(' · '), 'any count of combs reaching 0.9 of noise');
  say(rows[7].rep < rows[0].rep - 0.3, 'eight combs repeat themselves far less than one', 'one ' + Math.round(rows[0].rep * 100) + '%, eight ' + Math.round(rows[7].rep * 100) + '%', 'eight within 30 points of one');
}
{ // 4 · then knots. The guess, written before the first run: "with four combs, four knots bring the wash under 100 ms, and move RT60 by under 5%."
  for (const k of [4, 8]) {
    const rows = []; for (let j = 0; j <= 4; j++) rows.push(measure(S.scPlan(S.scImpulse(8), { combs: k, knots: j, rt: 2.5, damp: 0 }, SR, N)));
    out.rows['knots_' + k] = rows;
    console.log('  ' + k + ' combs, then knots · knots: echoes in 100 ms · wash · RT60 · repeats');
    rows.forEach((r, j) => console.log('  ' + j + ' · ' + r.echoes100 + ' · ' + msT(r.wash) + ' · ' + r.rt.toFixed(2) + ' s · ' + Math.round(r.rep * 100) + '%'));
    say(rows.every((r, j) => j === 0 || r.peak > rows[j - 1].peak), 'each knot brings ' + k + ' combs nearer a wash', rows.map((r) => Math.round(r.peak * 100) + '%').join(' → ') + ' of noise (a wash is 90%)', 'any knot leaving it no nearer');
    say(rows[4].rep > rows[0].rep - 0.05, 'knots after the combs leave the tail repeating itself as much as before (' + k + ' combs)', Math.round(rows[0].rep * 100) + '% → ' + Math.round(rows[4].rep * 100) + '%', 'a fall of more than 5 points');
    found(k + ' combs and four knots: do they become a wash (written first: yes, for 4 and for 8)?', msT(rows[4].wash) + ', at best ' + Math.round(rows[4].peak * 100) + '% of noise', isNaN(rows[4].wash) ? 'no: the guess did not hold' : 'yes, at ' + msT(rows[4].wash));
    if (k === 4) found('the guess written first: under 100 ms, RT60 moved under 5%', 'wash ' + msT(rows[4].wash) + ', RT60 ' + rows[0].rt.toFixed(3) + ' → ' + rows[4].rt.toFixed(3) + ' s (' + (100 * (rows[4].rt / rows[0].rt - 1)).toFixed(1) + '%)', rows[4].wash < 0.1 && Math.abs(rows[4].rt / rows[0].rt - 1) < 0.05 ? 'the guess held' : 'the guess did not hold whole; the numbers above stand');
    say(Math.abs(rows[4].rt / rows[0].rt - 1) < 0.1, 'knots leave the ring time nearly alone (' + k + ' combs)', rows[0].rt.toFixed(2) + ' s → ' + rows[4].rt.toFixed(2) + ' s', 'a change of 10% or more');
  }
}
{ // 5 · damping takes the highs first
  const rows = []; for (const d of [0, 0.15, 0.3, 0.5]) { const r = measure(S.scPlan(S.scImpulse(8), { combs: 4, knots: 4, rt: 2.5, damp: d }, SR, N)); r.damp = d; rows.push(r); }
  out.rows.damp = rows;
  rows.forEach((r) => console.log('  damping ' + r.damp + ' · lows ' + r.lo.toFixed(2) + ' s · highs ' + r.hi.toFixed(2) + ' s · whole ' + r.rt.toFixed(2) + ' s'));
  say(Math.abs(rows[0].hi / rows[0].lo - 1) < 0.05 && rows.every((r, i) => i === 0 || r.hi / r.lo < rows[i - 1].hi / rows[i - 1].lo), 'with no damping the highs ring as long as the lows; each step of damping shortens the highs against the lows', rows.map((r) => r.damp + ': ' + (r.hi / r.lo).toFixed(2)).join(' · ') + ' (highs ÷ lows)', 'a gap with none, or a step that did not widen it');
  found('damping and the wash measure (four combs, four knots)', rows.map((r) => r.damp + ': ' + msT(r.wash) + ', ' + Math.round(r.peak * 100) + '%').join(' · '), 'a lowpass smears each echo over a few samples, and the dish\'s measure counts smear as density: part thickening, part the measure being fooled. Mycelial Reverb\'s steward saw the same on 2026-11-29. Read the wash box with damping on as the earliest the wash could be.');
  found('the guess written first: at 0.3 the highs ring under half as long as the lows', 'they ring ' + (rows[2].hi / rows[2].lo).toFixed(2) + ' as long', rows[2].hi < 0.5 * rows[2].lo ? 'the guess held' : 'the guess did not hold: a one-pole lowpass at 0.3 is gentler than I wrote');
}
{ // 6 · Freeverb, by its numbers
  const D = S.scLen(S.FV.aps[0], S.FV.from, SR), Nh = SR * 3;
  function spread(h) { let lo = 1e9, hi = 0; for (const f of pitches) { const v = mag(h, f); lo = Math.min(lo, v); hi = Math.max(hi, v); } return 20 * Math.log10(hi / lo); }
  const fv05 = spread(S.fvAllpass(S.scImpulse(Nh), D, 0.5)), tr05 = spread(S.scKnot(S.scImpulse(Nh), D, 0.5)), gold = (Math.sqrt(5) - 1) / 2, fv618 = spread(S.fvAllpass(S.scImpulse(Nh), D, gold));
  say(tr05 < 1e-4, 'a true knot at Freeverb\'s 0.5 passes every pitch equally (64 pitches)', 'spread ' + tr05.toExponential(1) + ' dB', 'more than 1e-4 dB');
  say(fv05 > 1, 'Freeverb\'s own allpass at 0.5 does not: it colours', 'loudest pitch against quietest ' + fv05.toFixed(2) + ' dB', 'under 1 dB, which would mean it is an allpass after all');
  found('J. O. Smith: Freeverb\'s allpass is a true allpass only at g = (√5 − 1)/2 ≈ 0.618', 'its spread at 0.618: ' + fv618.toExponential(1) + ' dB', fv618 < 1e-3 ? 'his statement holds, knocked on here' : 'his statement did NOT hold here: look again');
  out.fvAllpass = { spreadAt05dB: fv05, trueAt05dB: tr05, at0618dB: fv618 };
  const rows = []; for (const tk of [false, true]) { const L = S.fvPlan(S.scImpulse(8), { room: 0.5, damp: 0.5, trueKnot: tk }, SR, N, false), R = S.fvPlan(S.scImpulse(8), { room: 0.5, damp: 0.5, trueKnot: tk }, SR, N, true), r = measure(L); let s = 0, a = 0, b = 0; for (let i = 0; i < N; i++) { s += L[i] * R[i]; a += L[i] * L[i]; b += R[i] * R[i]; } r.lr = s / Math.sqrt(a * b); r.trueKnot = tk; rows.push(r); }
  out.rows.freeverb = rows;
  rows.forEach((r) => console.log('  Freeverb room 0.5, damp 0.5, ' + (r.trueKnot ? 'true knots' : 'its own allpass') + ' · wash ' + msT(r.wash) + ' · RT60 ' + r.rt.toFixed(2) + ' s (lows ' + r.lo.toFixed(2) + ', highs ' + r.hi.toFixed(2) + ') · repeats ' + Math.round(r.rep * 100) + '% · left against right ' + r.lr.toFixed(3)));
  say(!isNaN(rows[0].wash) && rows[0].hi < rows[0].lo, 'Freeverb at its starting settings becomes a wash and loses its highs first', 'wash ' + msT(rows[0].wash) + ', lows ' + rows[0].lo.toFixed(2) + ' s, highs ' + rows[0].hi.toFixed(2) + ' s', 'never a wash, or highs ringing as long as lows');
  say(Math.abs(rows[0].lr) < 0.2, 'the 23-sample spread makes the two ears nearly unrelated', 'left against right ' + rows[0].lr.toFixed(3) + ' (1 = the same sound)', 'above 0.2');
}

writeFileSync(join(here, 'check.json'), JSON.stringify(out, (k, v) => typeof v === 'number' ? +v.toFixed(5) : v, 1));
console.log('\n' + (failed ? failed + ' FAILED' : 'all checks pass'));
process.exit(failed ? 1 : 0);
