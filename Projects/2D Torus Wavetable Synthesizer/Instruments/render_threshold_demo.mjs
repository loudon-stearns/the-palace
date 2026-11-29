// render_threshold_demo.mjs — run the Threshold offline with the exact
// script the browser plays (extracted from threshold.html), ridden as a
// player would ride it: a few notes and a hand on the knobs, moved in
// straight lines and read once per 512-sample block, like a knob.
//   the guardian   Chladni Ghost on the 2:1 | 5:2 door at edge −0.73 (the
//                  étude's height 0.346), B1; stir and shear ridden as the
//                  étude ridden them, by hand.
//   the shadow     Fisher Ridge on the same door, C#2; stir rising, the
//                  churn turning bend and shear, the pitch wheel sinking
//                  and the edge drifting toward 2:1.
//   the crossing   Chladni on the 1:1 | 5:4 door, A1 and E2 held with pull
//                  2 Hz and the rumble up; the edge rides onto 1:1 and back.
//                  The low note is grabbed first.
//
//   node render_threshold_demo.mjs -> threshold_demo.wav, threshold_demo_sections.json,
//                                     threshold_demo_rides.json, threshold_demo_checks.json
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const here = path.dirname(fileURLToPath(import.meta.url));
const html = fs.readFileSync(path.join(here, 'threshold.html'), 'utf8');
const part = (id) => html.match(new RegExp(`<script id="${id}">([\\s\\S]*?)<\\/script>`))[1];
const HTE = new Function(part('engine') + '\nreturn HTE;')();
const THRESH = new Function('HTE', part('threshold') + '\nreturn THRESH;')(HTE);
const SR = 48000, BLK = 512;

function writeFloatWav(p, x) {
  const n = x.length, h = Buffer.alloc(58);
  h.write('RIFF', 0); h.writeUInt32LE(50 + 4 * n, 4); h.write('WAVE', 8);
  h.write('fmt ', 12); h.writeUInt32LE(18, 16); h.writeUInt16LE(3, 20); h.writeUInt16LE(1, 22);
  h.writeUInt32LE(SR, 24); h.writeUInt32LE(SR * 4, 28); h.writeUInt16LE(4, 32); h.writeUInt16LE(32, 34); h.writeUInt16LE(0, 36);
  h.write('fact', 38); h.writeUInt32LE(4, 42); h.writeUInt32LE(n, 46);
  h.write('data', 50); h.writeUInt32LE(4 * n, 54);
  fs.writeFileSync(p, Buffer.concat([h, Buffer.from(x.buffer)]));
}

const th = new THRESH.Threshold(SR);
const doorIx = (name) => THRESH.DOORS.findIndex((d) => d.name === name);
// a hand on a knob: [t, value] points, straight lines between, held after the last
const ride = (pts) => (t) => { if (t <= pts[0][0]) return pts[0][1]; for (let i = 1; i < pts.length; i++) if (t <= pts[i][0]) { const [a, va] = pts[i - 1], [b, vb] = pts[i]; return va + (vb - va) * (t - a) / (b - a); } return pts[pts.length - 1][1]; };
const SEC = [[0.3, 'THE GUARDIAN · Chladni'], [14, 'THE SHADOW · Fisher Ridge'], [33, 'THE CROSSING · Chladni, A1 + E2']];
const RIDES = {
  edge:   ride([[0, -0.73], [13.9, -0.73], [14, 0], [19, 0], [30, -0.6], [32.9, -0.6], [33, 0], [35, 0], [43, -1], [45, -1], [49, 0]]),
  pull:   ride([[0, 0], [32.9, 0], [33, 2], [60, 2]]),
  rumble: ride([[0, 0], [32.9, 0], [33, 0.6], [60, 0.6]]),
  stir:   ride([[0, 0], [0.5, 0], [4, 1], [8, 0.4], [13, 0.4], [14, 0], [14.5, 0], [26, 1], [31, 0.3], [32.9, 0.3], [33, 0]]),
  shear:  ride([[0, 0], [2, 0], [4, 0.4], [6, -0.3], [8, 0.45], [10, 0], [60, 0]]),
  depth:  ride([[0, 0], [14.5, 0], [18, 0.85], [30, 0.85], [32, 0], [60, 0]]),
  wheel:  ride([[0, 0], [16, 0], [27, -1], [32.9, -1], [33, 0]])
};
const EVENTS = [
  [0, () => { th.setSurface('11 · Chladni Ghost'); th.p.door = doorIx('2:1 | 5:2'); th.p.att = 1.6; th.p.rel = 2.5; th.p.rate = 0.25; }],
  [0.5, () => th.noteOn(35, 1)],             // B1, 61.7 Hz — the étude's guardian was 61
  [9.5, () => th.noteOff(35)],
  [13.5, () => th.setSurface('18 · Fisher Ridge')],
  [14.5, () => { th.p.att = 3; th.noteOn(37, 1); }],   // C#2, 69.3 Hz — the étude's shadow was 70
  [29, () => th.noteOff(37)],
  [32.8, () => { th.setSurface('11 · Chladni Ghost'); th.p.door = doorIx('1:1 | 5:4'); th.p.att = 1.0; th.p.rel = 2; }],
  [33.5, () => { th.noteOn(33, 0.9); th.noteOn(40, 0.8); }],   // A1 55 Hz and E2 82.4 Hz
  [49.5, () => { th.noteOff(33); th.noteOff(40); }]
];
const END = 53;

const out = [], V = [[], [], [], []], ctl = [], ridesLog = [];
let ev = 0;
for (let n = 0; n < END * SR; n += BLK) {
  const t = n / SR;
  while (ev < EVENTS.length && EVENTS[ev][0] <= t) EVENTS[ev++][1]();
  for (const k in RIDES) th.p[k] = RIDES[k](t);
  const o = new Float32Array(BLK), pv = [0, 1, 2, 3].map(() => new Float32Array(BLK));
  th.process(o, BLK, pv);
  out.push(o); pv.forEach((x, k) => V[k].push(x));
  ctl.push({ t, h: th.height(), edge: th.p.edge, pull: th.p.pull, st: th.status() });
  if (n % (BLK * 4) === 0) ridesLog.push([+t.toFixed(3), +th.p.stir.toFixed(3), +th.p.edge.toFixed(3)]);
}
const cat = (cs) => { const y = new Float32Array(cs.length * BLK); cs.forEach((c, i) => y.set(c, i * BLK)); return y; };
const y = cat(out), PV = V.map(cat);
let pk = 0; for (const v of y) pk = Math.max(pk, Math.abs(v));
const gain = 0.89 / pk; for (let i = 0; i < y.length; i++) y[i] *= gain;
writeFloatWav(path.join(here, 'threshold_demo.wav'), y);
fs.writeFileSync(path.join(here, 'threshold_demo_sections.json'), JSON.stringify(SEC));
fs.writeFileSync(path.join(here, 'threshold_demo_rides.json'), JSON.stringify(ridesLog));

// ---- the FFT (radix-2, in place) for the comb checks
function fft(re, im) {
  const n = re.length;
  for (let i = 1, j = 0; i < n; i++) { let b = n >> 1; for (; j & b; b >>= 1) j ^= b; j ^= b; if (i < j) { [re[i], re[j]] = [re[j], re[i]]; [im[i], im[j]] = [im[j], im[i]]; } }
  for (let len = 2; len <= n; len <<= 1) { const a = -2 * Math.PI / len, wr = Math.cos(a), wi = Math.sin(a);
    for (let i = 0; i < n; i += len) { let cr = 1, ci = 0;
      for (let j = 0; j < len / 2; j++) { const ur = re[i + j], ui = im[i + j], xr = re[i + j + len / 2] * cr - im[i + j + len / 2] * ci, xi = re[i + j + len / 2] * ci + im[i + j + len / 2] * cr;
        re[i + j] = ur + xr; im[i + j] = ui + xi; re[i + j + len / 2] = ur - xr; im[i + j + len / 2] = ui - xi; const t2 = cr * wr - ci * wi; ci = cr * wi + ci * wr; cr = t2; } } }
}
const NF = 65536;
function power(x, t0) {
  const re = new Float64Array(NF), im = new Float64Array(NF), i0 = Math.round(t0 * SR);
  for (let i = 0; i < NF; i++) re[i] = (x[i0 + i] || 0) * (0.5 - 0.5 * Math.cos(2 * Math.PI * i / NF));
  fft(re, im); const P = new Float64Array(NF / 2); for (let i = 0; i < NF / 2; i++) P[i] = re[i] * re[i] + im[i] * im[i]; return P;
}
// energy (20 Hz – 8 kHz) within ±tol Hz of a harmonic of f0, and the share of that band the comb covers
function comb(P, f0, tol = 1.5) {
  const df = SR / NF; let on = 0, all = 0, cov = 0, bins = 0;
  for (let i = Math.ceil(20 / df); i < 8000 / df; i++) { const f = i * df, k = Math.round(f / f0), inC = k >= 1 && Math.abs(f - k * f0) <= tol;
    all += P[i]; bins++; if (inC) { on += P[i]; cov++; } }
  return { on: +(on / all).toFixed(3), chance: +(cov / bins).toFixed(3) };
}
const stAt = (t, k) => ctl[Math.min(ctl.length - 1, Math.floor(t * SR / BLK))].st[k];
const voiceOf = (t) => { const s = ctl[Math.floor(t * SR / BLK)].st; let b = 0; s.forEach((x, k) => { if (x.env > s[b].env) b = k; }); return b; };

// ---- check 1: off every ratio. Through the guardian and the shadow, at every block the voice sounds, is it ever locked?
const sounding = ctl.filter((c) => c.t < 32.8 && c.st.some((s) => s.env > 0.05));
const offLocked = sounding.filter((c) => c.st.some((s) => s.env > 0.05 && s.locked)).length;
const beats = sounding.map((c) => c.st.filter((s) => s.env > 0.05).map((s) => s.beat)).flat();
const slip = { blocks: sounding.length, locked: offLocked, beat_min_hz: +Math.min(...beats).toFixed(2), beat_max_hz: +Math.max(...beats).toFixed(2) };
console.log(`off every ratio: ${slip.blocks} blocks sounding, ${slip.locked} locked; slipping ${slip.beat_min_hz}–${slip.beat_max_hz} Hz`);

// ---- check 2: how much of the sound sits on one harmonic series, the nearest lock's (f0 = 2·base/(a+b))
const WIN = [['guardian, stir rising', 2.0], ['guardian, stir 1, sheared', 4.6], ['shadow, churning', 22.0],
             ['crossing, in the doorway', 35.0], ['crossing, both locked', 44.0]];
const combs = WIN.map(([name, t0]) => {
  const rows = [];
  ctl[Math.floor((t0 + 0.68) * SR / BLK)].st.forEach((s, k) => { if (s.env < 0.05) return;
    const c = comb(power(PV[k], t0), s.f0); rows.push({ voice: s.base.toFixed(1) + ' Hz', lock: s.a + ':' + s.b, f0: +s.f0.toFixed(2), locked: s.locked, ...c }); });
  return { window: name, t: t0, voices: rows };
});
for (const w of combs) for (const r of w.voices) console.log(`  ${w.window.padEnd(28)} ${r.voice.padStart(8)} on ${r.lock} (f0 ${r.f0}) ${r.locked ? 'locked' : 'slipping'}: ${(100 * r.on).toFixed(1)}% on its series (chance ${(100 * r.chance).toFixed(1)}%)`);

// ---- check 3: the snap. Where each crossing voice was grabbed, against K* = base·|h − h(1:1)| = pull
const d0 = THRESH.DOORS[doorIx('1:1 | 5:4')], snaps = [];
for (const k of [0, 1, 2, 3]) {
  let tOn = -1, tOff = -1, base = 0;
  for (const c of ctl) { const s = c.st[k]; if (c.t < 33.5 || s.env < 0.02 || s.note < 0) continue; base = s.base;
    if (tOn < 0 && s.locked) tOn = c.t; if (tOn > 0 && tOff < 0 && c.t > 45 && !s.locked) tOff = c.t; }
  if (!base) continue;
  const eStar = 2 / (base * d0.h) - 1;                     // edge where base·h = pull (h = door·(1 + edge) on this side)
  const tIn = 35 + (0 - eStar) / 1 * 8, tOut = 45 + (eStar + 1) * 4;   // the edge rides 0 → −1 over 35–43, back over 45–49
  snaps.push({ voice: base.toFixed(1) + ' Hz', edge_predicted: +eStar.toFixed(3), grabbed_at: +tOn.toFixed(3), predicted: +tIn.toFixed(3), let_go_at: +tOff.toFixed(3), predicted_let_go: +tOut.toFixed(3) });
}
for (const s of snaps) console.log(`snap ${s.voice}: grabbed at ${s.grabbed_at} s (predicted ${s.predicted}), let go at ${s.let_go_at} s (predicted ${s.predicted_let_go})`);

// ---- check 4: does stir push energy up toward aliasing? share above 12 kHz, guardian, stir ~0.1 vs stir 1
function hiShare(x, t0) { const P = power(x, t0), df = SR / NF; let hi = 0, all = 0; for (let i = 1; i < NF / 2; i++) { all += P[i]; if (i * df > 12000) hi += P[i]; } return +(hi / all).toExponential(2); }
const vg = voiceOf(4);
const hi = { stir_low: hiShare(PV[vg], 0.9), stir_1: hiShare(PV[vg], 3.6) };
console.log(`energy above 12 kHz, guardian: stir low ${hi.stir_low}, stir 1 ${hi.stir_1}`);

fs.writeFileSync(path.join(here, 'threshold_demo_checks.json'), JSON.stringify({ off_every_ratio: slip, on_one_series: combs, snaps, above_12k: hi, peak_before_gain: pk, gain }, null, 1));
console.log(`peak ${pk.toFixed(3)} → gain ${gain.toFixed(3)}; wrote threshold_demo.wav (${(y.length / SR).toFixed(1)} s)`);
