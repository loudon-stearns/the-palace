// render_atlas_demo.mjs — run the Atlas offline with the exact scripts the
// browser plays (extracted from atlas.html), check both modes, print the
// scale each surface makes, and render a short demo.
//
//   node render_atlas_demo.mjs   -> atlas_demo.wav, atlas_demo_track.txt, atlas_demo_sections.json, atlas_scales.json
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const here = path.dirname(fileURLToPath(import.meta.url));
const html = fs.readFileSync(path.join(here, 'atlas.html'), 'utf8');
const part = (id) => html.match(new RegExp(`<script id="${id}">([\\s\\S]*?)<\\/script>`))[1];
const HTE = new Function(part('engine') + '\nreturn HTE;')();
const SINGER = new Function(part('singer') + '\nreturn SINGER;')();
const ATLAS = new Function('SINGER', part('atlas') + '\nreturn ATLAS;')(SINGER);
const SR = 48000;

function writeFloatWav(p, x) {
  const n = x.length, h = Buffer.alloc(58);
  h.write('RIFF', 0); h.writeUInt32LE(50 + 4 * n, 4); h.write('WAVE', 8);
  h.write('fmt ', 12); h.writeUInt32LE(18, 16); h.writeUInt16LE(3, 20); h.writeUInt16LE(1, 22);
  h.writeUInt32LE(SR, 24); h.writeUInt32LE(SR * 4, 28); h.writeUInt16LE(4, 32); h.writeUInt16LE(32, 34); h.writeUInt16LE(0, 36);
  h.write('fact', 38); h.writeUInt32LE(4, 42); h.writeUInt32LE(n, 46);
  h.write('data', 50); h.writeUInt32LE(4 * n, 54);
  fs.writeFileSync(p, Buffer.concat([h, Buffer.from(x.buffer)]));
}
const name = (hz) => { const m = 69 + 12 * Math.log2(hz / 440), r = Math.round(m), c = Math.round(100 * (m - r));
  return ['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'][((r % 12) + 12) % 12] + (Math.floor(r / 12) - 1) + (c ? (c > 0 ? '+' : '') + c : ''); };
const surfs = {}; const W = (n) => (surfs[n] ||= HTE.makeSurface(n));

// 1. the scale each surface makes in "its own scale" at base = A3 (220 Hz): pitch = k*·2·base/(a+b)
console.log('\nits own scale, base 220 Hz, low to high (pad → note):');
const scales = {};
for (const n of Object.keys(HTE.SURFACES)) {
  const at = new ATLAS.Atlas(new HTE.Engine(SR)); at.setSurface(W(n)); at.p.mode = 'scale'; at.p.note = 57;
  const rows = ATLAS.PADS.filter((L) => L[0]).map((L) => ({ pad: L.join(':'), k: at.kOf(L[0], L[1]), hz: at.padHz(L[0], L[1]) })).sort((p, q) => p.hz - q.hz);
  const distinct = new Set(rows.map((r) => r.hz.toFixed(3))).size;
  scales[n] = { distinct, rows };
  console.log(`  ${n.padEnd(22)} ${distinct} distinct of 19 · ` + rows.map((r) => `${r.pad}=${name(r.hz)}`).join(' '));
}
fs.writeFileSync(path.join(here, 'atlas_scales.json'), JSON.stringify(scales, null, 1));

// 2. the demo
const ev = [], sec = [], meas = [];
let at, eng, cur;
const use = (t, n) => ev.push([t, () => { at.setSurface(W(n)); cur = n; }]);
const hit = (t, a, b, v) => ev.push([t, () => at.hit(a, b, v)]);
const set = (t, o) => ev.push([t, () => Object.assign(at.p, o)]);
const hold = (t, v) => ev.push([t, () => at.setHold(v)]);
const seq = (t, v, o) => ev.push([t, () => { if (o) Object.assign(at.seq, o); at.setSeq(v); }]);
eng = new HTE.Engine(SR); at = new ATLAS.Atlas(eng);

// I · same note, new face: Kuramoto Bloom holds A4 while the pads change under it
const FACES = [[1, 1], [2, 3], [3, 1], [4, 5], [1, 4], [5, 2], [3, 4], [2, 1], [0, 1]];
let t = 0.2;
sec.push([0, 'SAME NOTE']); use(0, '16 · Kuramoto Bloom'); set(0, { mode: 'face', note: 69, decay: 0, dip: 0.5, level: 0.4 });
hit(t, 1, 1); hold(t, true);
FACES.forEach((L, i) => { const ti = t + i * 0.9; if (i) hit(ti, L[0], L[1]); meas.push({ kind: 'face', t: ti + 0.35, L, want: 440, surf: '16 · Kuramoto Bloom' }); });
t += FACES.length * 0.9; hold(t, false); t += 0.5;

// II · its own scale: Knot Shadow plucked, one pad a beat, down its scale then up (base A3)
sec.push([t, 'OWN SCALE']);
const SN = '14 · Knot Shadow';
use(t, SN); set(t, { mode: 'scale', note: 57, decay: 0.45, dip: 0.3, level: 0.45 });
const scaleRows = scales[SN].rows.filter((r, i, A) => i === 0 || Math.abs(r.hz - A[i - 1].hz) > 1e-6);
const top = scaleRows.slice(-10), run = top.slice().reverse().concat(top.slice(1));   // down ten rungs, back up
run.forEach((r, i) => { const L = r.pad.split(':').map(Number), ti = t + i * 0.42; hit(ti, L[0], L[1], i % 3 ? 0.8 : 1); meas.push({ kind: 'scale', t: ti + 0.06, L, want: r.hz, surf: SN }); });
t += run.length * 0.42 + 0.8;

// III · two loops: the trickster's five against a 12/8 bar, then a cycle of four, same note
sec.push([t, 'FIVE vs BAR']);
use(t, '16 · Kuramoto Bloom'); set(t, { mode: 'face', note: 64, decay: 0, dip: 0.45, level: 0.38, bpm: 84, feel: 'jembe' });
hit(t, 1, 3); hold(t, true);
seq(t + 0.01, true, { hits: [0, 1, 3, 6, 8, 10], cycle: ATLAS.Atlas.TRICK.map((x) => x.slice()) });
const bar = 12 * 30 / 84; t += 3 * bar;
sec.push([t, 'FOUR, DRIFTING']);
seq(t, true, { cycle: [[1, 2], [5, 3], [1, 5], [4, 1]], hits: [0, 3, 4, 6, 9] });
t += 3 * bar; seq(t, false); hold(t, false); t += 0.4;

// IV · the flicker: the sweep slowed to 450 ms, Theta, torn a little, the long way round the atlas
sec.push([t, 'FLICKER']);
use(t, '12 · Theta Surface'); set(t, { mode: 'face', note: 57, decay: 0, sweep: 0.45, dip: 0.2, tear: 0.25, level: 0.42 });
hit(t, 1, 5); hold(t, true);
[[5, 1], [1, 4], [4, 1], [1, 1]].forEach((L, i) => hit(t + 0.4 + i * 1.1, L[0], L[1]));
t += 0.4 + 4 * 1.1 + 0.6; hold(t, false); t += 0.8;
const DUR = t;

ev.sort((p, q) => p[0] - q[0]);
const y = new Float32Array(Math.ceil(SR * DUR)), BLK = 64, track = ['t\tpad\tk\tbase\theard\tengine\tlocked'];
let e = 0;
for (let i = 0; i < y.length; i += BLK) {
  const tt = i / SR; while (e < ev.length && ev[e][0] <= tt) ev[e++][1]();
  at.process(y.subarray(i, i + BLK), Math.min(BLK, y.length - i));
  if ((i / BLK) % 75 === 0) { const s = at.status(); track.push([tt.toFixed(3), s.pad, s.k, s.base.toFixed(3), s.heard.toFixed(2), s.engLock, s.locked].join('\t')); }
}
writeFloatWav(path.join(here, 'atlas_demo.wav'), y);
fs.writeFileSync(path.join(here, 'atlas_demo_track.txt'), track.join('\n') + '\n');
fs.writeFileSync(path.join(here, 'atlas_demo_sections.json'), JSON.stringify(sec));

// 3. measure: strongest peak within ±60 cents of the wanted pitch, and its share of the
//    energy in the window (so a weak peak in a cluster shows as weak)
function peak(t0, want, NF = 8192) {
  const i0 = Math.floor(t0 * SR), x = y.subarray(i0, i0 + NF);
  const pw = (f) => { let re = 0, im = 0; for (let n = 0; n < NF; n++) { const w = 0.5 - 0.5 * Math.cos(2 * Math.PI * n / NF), ph = 2 * Math.PI * f * n / SR; re += x[n] * w * Math.cos(ph); im -= x[n] * w * Math.sin(ph); } return re * re + im * im; };
  let best = 0, bf = 0;
  for (let c = -60; c <= 60; c += 2) { const f = want * Math.pow(2, c / 1200), m = pw(f); if (m > best) { best = m; bf = f; } }
  // strongest partial anywhere from 40 Hz to 4 kHz, on a coarse log grid
  let top = 0, tf = 0; for (let c = 0; c <= 12 * 100 * Math.log2(4000 / 40); c += 25) { const f = 40 * Math.pow(2, c / 1200), m = pw(f); if (m > top) { top = m; tf = f; } }
  return { bf, cents: 1200 * Math.log2(bf / want), rel: 10 * Math.log10(best / top), tf };
}
const rows = [];
console.log('\nmeasured (peak within ±60 ¢ of the wanted pitch; level against the strongest partial):');
for (const m of meas) {
  const r = peak(m.t, m.want), pad = m.L[0] ? m.L.join(':') : 'pole';
  rows.push([m.kind, pad, m.want.toFixed(1), r.bf.toFixed(1), r.cents.toFixed(1), r.rel.toFixed(1), r.tf.toFixed(0)]);
  console.log(`  ${m.kind.padEnd(5)} ${pad.padEnd(5)} want ${m.want.toFixed(1).padStart(7)} Hz  got ${r.bf.toFixed(1).padStart(7)} (${r.cents.toFixed(1).padStart(5)} ¢)  ${r.rel.toFixed(1).padStart(6)} dB vs loudest (at ${r.tf.toFixed(0)} Hz)`);
}
fs.writeFileSync(path.join(here, 'atlas_demo_checks.json'), JSON.stringify({ columns: ['mode', 'pad', 'want Hz', 'got Hz', 'cents', 'dB vs loudest', 'loudest at Hz'], rows }, null, 1));
let pk = 0; for (const v of y) pk = Math.max(pk, Math.abs(v));
console.log(`\nwrote atlas_demo.wav (${DUR.toFixed(1)} s, peak ${pk.toFixed(3)})`);
