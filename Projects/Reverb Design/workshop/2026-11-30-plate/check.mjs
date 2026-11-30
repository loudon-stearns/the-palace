// title: Reverb Design — the plate — check
// born: 2026-11-30
// links: [[Reverb Design]] · runs the rd-dsp block of "the plate.html" beside it, with no browser, against tie a knot's knot and combs then knots' measures
// forward_vector: I knock on every claim the plate makes: its knots are the page's knot, its measures are combs then knots' own, knots in front leave only a short cloud and no colour, knots inside stop the loop coming round where knots outside could not, the ring time is what the decay predicts, the loop loses nothing at decay 1, and Dattorro's numbers do what the piece says.
//
// run:  node "Projects/Reverb Design/workshop/2026-11-30-plate/check.mjs"
// Exit code 1 if any check fails. What failure would have looked like is printed beside every number.
// Guesses marked "written first" were written before the first run of the plate; where one failed, the number stands and the guess is reported as failed.

import { readFileSync, writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';

const here = dirname(fileURLToPath(import.meta.url));
function block(file, id) {
  const m = readFileSync(file, 'utf8').match(new RegExp('<script id="' + id + '">([\\s\\S]*?)</script>'));
  if (!m) { console.error('no ' + id + ' block in ' + file); process.exit(1); }
  return m[1];
}
const src = block(join(here, 'the plate.html'), 'rd-dsp');
const P = new Function(src + '\nreturn { DP, dpLen, dpLine, dpKnot, dpPlate, dpSetting, dpTrip, dpRtPredicted, dpDd2, dpLoopRepeat, scImpulse, scWash, scRt60, scBands, scRepeat, scKnock, scPhrase };')();
const combsSrc = block(join(here, '..', '2026-11-29-schroeder', 'combs then knots.html'), 'rd-dsp');
const knotSrc = block(join(here, '..', '..', 'Reverb Design — rich — tie a knot.html'), 'rd-dsp');
const T = new Function(knotSrc.split('function rdRig')[0] + '\nreturn { rdKnot };')();
const combsCheck = JSON.parse(readFileSync(join(here, '..', '2026-11-29-schroeder', 'check.json'), 'utf8'));

const SR = 48000, N = Math.round(4.5 * SR);
let failed = 0; const out = { sr: SR, rows: {} };
function say(ok, name, got, failIf) { if (!ok) failed++; console.log((ok ? 'pass' : 'FAIL') + ' · ' + name + '\n       got: ' + got + '\n       failure would have been: ' + failIf); }
function found(name, got, note) { console.log('found · ' + name + '\n       ' + got + (note ? '\n       ' + note : '')); }
const msT = (v) => isNaN(v) ? 'never' : Math.round(v * 1000) + ' ms';
const pc = (v) => Math.round(v * 100) + '%';
function mag(h, f) { let re = 0, im = 0; const w = 2 * Math.PI * f / SR; for (let n = 0; n < h.length; n++) { if (h[n] === 0) continue; re += h[n] * Math.cos(w * n); im -= h[n] * Math.sin(w * n); } return Math.hypot(re, im); }
const pitches = []; for (let i = 0; i < 64; i++) pitches.push(20 * Math.pow(1000, i / 63));
const base = { decay: 0.5, damp: 0, bw: 1, mod: 0, dd2: P.dpDd2(0.5) };
function plate(o, len) { return P.dpPlate(P.scImpulse(8), Object.assign({ diffusers: 4, tank: true, knots: 1 }, base, o), SR, len || N); }
function measure(y) { const w = P.scWash(y.L, SR), b = P.scBands(y.L, SR), r = P.scRepeat(y.L, SR), l = P.dpLoopRepeat(y.L, SR); return { wash: w.at, peak: w.peak, rt: P.scRt60(y.L, SR), lo: b.lo, hi: b.hi, pitch: r.r, loop: l.r, loopMs: l.ms }; }

console.log('the code is the piece\'s own rd-dsp block; the knot is compared with tie a knot\'s, the measures with combs then knots\'\n');

{ // 1 · the measures are combs then knots' own
  const names = ['scWash', 'scRt60', 'scOnePole', 'scBands', 'scRepeat', 'scTeeth', 'scRng', 'scPhrase', 'scKnock'];
  const grab = (s, n) => { const i = s.indexOf('function ' + n + '('); const j = s.indexOf('\n}', i); return i < 0 ? null : s.slice(i, j + 2); };
  const diff = names.filter((n) => grab(src, n) === null || grab(src, n) !== grab(combsSrc, n));
  say(diff.length === 0, 'the wash, ring-time, pitch and sound helpers are combs then knots\' own, text for text', diff.length ? 'differ: ' + diff.join(', ') : names.length + ' functions identical', 'any one differing');
}
{ // 2 · the knot is the page's knot
  let worst = 0; const x = new Float64Array(20000); for (let i = 0; i < x.length; i++) x[i] = Math.sin(i * 0.37) * Math.cos(i * 0.011) + (i % 97 === 0 ? 1 : 0);
  for (const [D, g] of [[229, 0.7], [613, 0.6], [1084, -0.7], [2903, 0.5]]) { const l = P.dpLine(D), a = T.rdKnot(x, D, g); for (let i = 0; i < x.length; i++) worst = Math.max(worst, Math.abs(P.dpKnot(l, x[i], g, D) - a[i])); }
  say(worst < 1e-12, 'the plate\'s knot, at a whole-sample length, is tie a knot\'s, for g of either sign', 'largest difference on 20,000 samples ' + worst.toExponential(1), 'over 1e-12');
}
{ // 3 · knots in front: a cloud, no tail, no colour
  const rows = []; for (let k = 0; k <= 4; k++) { const y = P.dpPlate(P.scImpulse(SR), { diffusers: k, tank: false, bw: 1 }, SR, SR); let lo = 1e9, hi = 0; for (const f of pitches) { const v = mag(y.L, f); lo = Math.min(lo, v); hi = Math.max(hi, v); } let e = 0, t = 0; for (let i = 0; i < SR; i++) { t += y.L[i] ** 2; if (i >= 0.05 * SR) e += y.L[i] ** 2; } rows.push({ k, spread: 20 * Math.log10(hi / lo), left50: 10 * Math.log10(e / t + 1e-30), wash: P.scWash(y.L, SR) }); }
  out.rows.front = rows;
  rows.forEach((r) => console.log('  ' + r.k + ' knots in front · colour ' + r.spread.toExponential(1) + ' dB · left after 50 ms ' + r.left50.toFixed(1) + ' dB · best of noise ' + pc(r.wash.peak)));
  say(rows.every((r) => r.spread < 1e-4), 'up to four knots in front pass all 64 pitches equally', rows.map((r) => r.spread.toExponential(0)).join(' · ') + ' dB', 'more than 1e-4 dB anywhere');
  const cloud = P.scRt60(P.dpPlate(P.scImpulse(8), { diffusers: 4, tank: false, bw: 1 }, SR, SR).L, SR); out.rows.cloudRt = cloud;
  found('written first: "four knots in front make no tail: under 1% of the cloud is left after 50 ms"', rows[4].left50.toFixed(1) + ' dB is left after 50 ms', 'the guess did not hold: knots at 0.75 and 0.625 ring for a while; the piece now says how long');
  say(cloud < 0.3 && cloud < P.scRt60(plate({}).L, SR) / 6, 'the four knots\' cloud dies in under 0.3 s, under a sixth of the loop\'s ring', 'the cloud\'s RT60 ' + cloud.toFixed(2) + ' s', '0.3 s or more');
}
{ // 4 · the loop, knots untied. Written first: "it comes round almost perfectly, and never becomes a wash"
  const r = measure(plate({ knots: 0 }));
  out.rows.untied = r;
  say(r.loop > 0.95, 'with its knots untied, the loop comes round: the tail matches itself one trip later', pc(r.loop) + ' at ' + r.loopMs.toFixed(1) + ' ms (one whole trip is ' + (P.dpTrip(SR) * 1000).toFixed(1) + ' ms)', 'under 95%');
  say(isNaN(r.wash), 'and it never becomes a wash', 'best ' + pc(r.peak) + ' of noise', 'crossing 90%');
}
{ // 5 · tie the knots inside
  const rows = []; for (const k of [0, 0.25, 0.5, 0.75, 1]) { const r = measure(plate({ knots: k })); r.k = k; rows.push(r); }
  out.rows.knots = rows;
  console.log('  knot strength · wash · RT60 · comes round · within 60 ms');
  rows.forEach((r) => console.log('  ' + r.k + ' · ' + msT(r.wash) + ' (' + pc(r.peak) + ') · ' + r.rt.toFixed(2) + ' s · ' + pc(r.loop) + ' · ' + pc(r.pitch)));
  say(rows.every((r, i) => i === 0 || r.loop < rows[i - 1].loop), 'each step of knot strength makes the loop come round less', rows.map((r) => pc(r.loop)).join(' → '), 'any step that did not');
  say(rows[4].loop < 0.35, 'with Dattorro\'s knots tied, the loop comes round faintly at most', pc(rows[4].loop), '35% or more');
  const front = combsCheck.rows.knots_4;
  found('knots outside a loop against knots inside one', 'outside (combs then knots, four combs): the combs\' repeat ' + pc(front[0].rep) + ' → ' + pc(front[4].rep) + ' with four knots · inside (here): the loop\'s ' + pc(rows[0].loop) + ' → ' + pc(rows[4].loop), 'a knot outside the loop cannot stop it repeating; a knot inside is part of what repeats');
  say(rows.every((r) => Math.abs(r.rt / rows[0].rt - 1) < 0.15), 'tying the knots moves the ring time by under 15%', rows.map((r) => r.rt.toFixed(2)).join(' · ') + ' s', '15% or more anywhere');
  found('the guess written first: with the knots tied, a wash in under 100 ms', msT(rows[4].wash), rows[4].wash < 0.1 ? 'the guess held' : 'the guess did not hold: this plate takes longer to blur, by the dish\'s measure, than the dish (175 ms median) or Freeverb (' + msT(combsCheck.rows.freeverb[0].wash) + ')');
}
{ // 6 · the ring time the decay predicts
  const rows = []; for (const d of [0.3, 0.5, 0.7, 0.85]) for (const k of [0, 1]) { const y = P.dpPlate(P.scImpulse(8), Object.assign({ diffusers: 4, tank: true }, base, { decay: d, knots: k, dd2: P.dpDd2(d) }), SR, Math.round((d > 0.8 ? 12 : 6) * SR)); rows.push({ d, k, rt: P.scRt60(y.L, SR), pred: P.dpRtPredicted(d, SR) }); }
  out.rows.rt = rows;
  rows.forEach((r) => console.log('  decay ' + r.d + ', knots ' + (r.k ? 'tied' : 'untied') + ' · RT60 ' + r.rt.toFixed(2) + ' s · predicted ' + r.pred.toFixed(2) + ' s (' + (100 * (r.rt / r.pred - 1)).toFixed(0) + '%)'));
  say(rows.every((r) => Math.abs(r.rt / r.pred - 1) < 0.15), 'the ring time is what four meetings with the decay per trip predict, within 15%', 'worst ' + Math.max(...rows.map((r) => Math.abs(100 * (r.rt / r.pred - 1)))).toFixed(0) + '%', '15% or more anywhere');
}
{ // 7 · at decay 1 the loop loses nothing (Dattorro: "the sound will remain held in the tank indefinitely")
  const secs = (tr) => { const s = []; for (let i = 0; i + 100 <= tr.length; i += 100) s.push(tr.slice(i, i + 100).reduce((a, b) => a + b, 0)); return s; };
  const L20 = 20 * SR;
  const still = secs(P.dpPlate(P.scImpulse(8), { diffusers: 4, tank: true, knots: 1, decay: 1, damp: 0, bw: 1, mod: 0, dd2: 0.5, trace: true }, SR, L20).trace).slice(1);
  const mean = still.reduce((a, b) => a + b, 0) / still.length, dev = Math.max(...still.map((e) => Math.abs(10 * Math.log10(e / mean))));
  say(dev < 0.5, 'at decay 1, no damping and no wobble, the energy going round holds for 20 s: every second within 0.5 dB of the others', 'worst ' + dev.toFixed(3) + ' dB; second 2 to second 20 ' + (10 * Math.log10(still[still.length - 1] / still[0])).toFixed(3) + ' dB', '0.5 dB or more');
  const wob = secs(P.dpPlate(P.scImpulse(8), { diffusers: 4, tank: true, knots: 1, decay: 1, damp: 0, bw: 1, mod: P.DP.exc, dd2: 0.5, trace: true }, SR, L20).trace).slice(1);
  const rise = Math.max(...wob.map((e, i) => i ? 10 * Math.log10(e / wob[i - 1]) : -1e9));
  found('the same with the wobble on, read between samples by a straight line', 'second 2 to second 20: ' + (10 * Math.log10(wob[wob.length - 1] / wob[0])).toFixed(2) + ' dB; the largest rise from one second to the next ' + rise.toFixed(3) + ' dB', 'Dattorro says straight-line reading damps the tank a little; a loss here is that');
  out.rows.lossless = { stillDevDb: dev, wobbleDb: 10 * Math.log10(wob[wob.length - 1] / wob[0]) };
}
{ // 8 · never rises, wobble on, Dattorro's damping
  let worst = -1e9; const at = [];
  for (const d of [0.5, 0.8, 0.95]) { const tr = P.dpPlate(P.scImpulse(8), { diffusers: 4, tank: true, knots: 1, decay: d, damp: P.DP.damp, bw: P.DP.bw, mod: P.DP.exc, dd2: P.dpDd2(d), trace: true }, SR, 20 * SR).trace; const s = []; for (let i = 100; i + 100 <= tr.length; i += 100) s.push(tr.slice(i, i + 100).reduce((a, b) => a + b, 0)); for (let i = 1; i < s.length; i++) { if (!(s[i] > 0 && s[i - 1] > 0)) break; const r = 10 * Math.log10(s[i] / s[i - 1]); if (r > worst) worst = r; } at.push(d); }
  say(worst < 0, 'with the wobble on and Dattorro\'s damping, at decay 0.5, 0.8 and 0.95, the energy going round falls every second from the second second on (20 s each)', 'the smallest fall ' + (-worst).toFixed(3) + ' dB a second', 'any second louder than the one before');
}
{ // 9 · damping takes the highs first
  const rows = []; for (const d of [0, 0.15, 0.3, 0.5]) { const r = measure(plate({ damp: d })); r.damp = d; rows.push(r); }
  out.rows.damp = rows;
  rows.forEach((r) => console.log('  damping ' + r.damp + ' · lows ' + r.lo.toFixed(2) + ' s · highs ' + r.hi.toFixed(2) + ' s · wash ' + msT(r.wash)));
  say(rows.every((r, i) => i === 0 || r.hi / r.lo < rows[i - 1].hi / rows[i - 1].lo), 'each step of damping shortens the highs against the lows', rows.map((r) => r.damp + ': ' + (r.hi / r.lo).toFixed(2)).join(' · ') + ' (highs ÷ lows)', 'a step that did not');
}
{ // 10 · Dattorro's numbers
  const set = P.dpSetting(5, { decay: 0.5, damp5: P.DP.damp, mod: true }), y = P.dpPlate(P.scImpulse(8), set, SR, N), r = measure(y);
  let s = 0, a = 0, b = 0; for (let i = 0; i < N; i++) { s += y.L[i] * y.R[i]; a += y.L[i] ** 2; b += y.R[i] ** 2; } r.lr = s / Math.sqrt(a * b);
  out.rows.dattorro = r;
  console.log('  Dattorro\'s numbers, wobble on · wash ' + msT(r.wash) + ' · RT60 ' + r.rt.toFixed(2) + ' s (lows ' + r.lo.toFixed(2) + ', highs ' + r.hi.toFixed(2) + ') · comes round ' + pc(r.loop) + ' · within 60 ms ' + pc(r.pitch) + ' · left against right ' + r.lr.toFixed(3));
  say(Math.abs(r.lr) < 0.2, 'fourteen taps make the two ears nearly unrelated from one input', 'left against right ' + r.lr.toFixed(3), 'above 0.2');
  say(Math.abs(r.rt / P.dpRtPredicted(0.5, SR) - 1) < 0.15, 'at his decay of 0.50 it rings for what the loop predicts', r.rt.toFixed(2) + ' s against ' + P.dpRtPredicted(0.5, SR).toFixed(2) + ' s', '15% or more off');
}
{ // 11 · what the wobble does. Written first: "on a long tail, the wobble lowers how much the loop comes round, late in the tail"
  const late = (x) => { const a = 3 * SR, b = 4 * SR, T0 = Math.round(P.dpTrip(SR) * SR) + 2; let best = 0; for (let L = T0 - 480; L <= T0 + 480; L++) { let s = 0, e0 = 0, e1 = 0; for (let n = a; n < b; n += 2) { s += x[n] * x[n + L]; e0 += x[n] ** 2; e1 += x[n + L] ** 2; } best = Math.max(best, Math.abs(s / Math.sqrt(e0 * e1))); } return best; };
  const peaky = (x) => { const a = 2 * SR, b = 4 * SR, seg = x.slice(a, b), v = []; for (let f = 100; f <= 400; f += 0.25) v.push(mag(seg, f)); const sorted = [...v].sort((p, q) => p - q); return 20 * Math.log10(sorted[sorted.length - 1] / sorted[Math.floor(sorted.length / 2)]); };
  const rows = []; for (const mod of [0, P.DP.exc]) { const y = P.dpPlate(P.scImpulse(8), { diffusers: 4, tank: true, knots: 1, decay: 0.9, damp: P.DP.damp, bw: P.DP.bw, mod, dd2: P.dpDd2(0.9) }, SR, Math.round(5.5 * SR)); rows.push({ mod, late: late(y.L), peaky: peaky(y.L) }); }
  out.rows.wobble = rows;
  found('decay 0.9: the loop coming round from 3 to 4 s, and the loudest pitch against the middle one, 100–400 Hz, from 2 to 4 s', rows.map((r) => (r.mod ? 'wobble on' : 'wobble off') + ': comes round ' + pc(r.late) + ', loudest pitch ' + r.peaky.toFixed(1) + ' dB over the middle').join(' · '), rows[1].late < rows[0].late ? 'the guess held: the wobble keeps a long tail from coming round' : 'the guess did not hold by this measure');
}

writeFileSync(join(here, 'check.json'), JSON.stringify(out, (k, v) => typeof v === 'number' ? +v.toFixed(5) : v, 1));
console.log('\n' + (failed ? failed + ' FAILED' : 'all checks pass'));
process.exit(failed ? 1 : 0);
