// render_hands_demo.mjs — run the Hands and the Conductor offline with the
// exact scripts the browser plays (extracted from hands.html), play the
// étude's threshold → tests → cave → reward → road back as a drummer would
// (pattern changes at bar lines, one let-go), and check the Conductor's time
// against the étude's own Clock, copied here verbatim from
// Etude/render_etude_2e.mjs.
//
//   node render_hands_demo.mjs  -> hands_demo.wav, hands_demo_sections.json, hands_demo_tempo.json, hands_demo_checks.json
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const here = path.dirname(fileURLToPath(import.meta.url));
const html = fs.readFileSync(path.join(here, 'hands.html'), 'utf8');
const part = (id) => html.match(new RegExp(`<script id="${id}">([\\s\\S]*?)<\\/script>`))[1];
const HTE = new Function(part('engine') + '\nreturn HTE;')();
const CONDUCTOR = new Function(part('conductor') + '\nreturn CONDUCTOR;')();
const HANDS = new Function('HTE', part('hands') + '\nreturn HANDS;')(HTE);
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

// ---- the étude's Clock, verbatim
const MICRO = [0, 0.31, 0.645];
const AK = [0, 1, 2, 3, 4, 4 + 2.8 / 3, 4 + 5.6 / 3], AKL = 6.8, HB = 2 * AKL;
class Clock {
  constructor(T0, tempo, types) {
    this.T0 = T0; this.tempo = tempo; this.types = types;
    this.E = [0]; for (const ty of types) this.E.push(this.E[this.E.length - 1] + (ty === 'a' ? HB : 12));
    const DG = 1 / 192, GMIN = tempo[0][0] - 4, GMAX = this.E[this.E.length - 1] / 3 + 8;
    this.DG = DG; this.GMIN = GMIN; this.tab = new Float64Array(Math.round((GMAX - GMIN) / DG) + 1);
    for (let i = 1; i < this.tab.length; i++) { const g = GMIN + i * DG; this.tab[i] = this.tab[i - 1] + DG * 30 * (1 / this.bpm(g - DG) + 1 / this.bpm(g)); }
    this.off = this.tab[Math.round(-GMIN / DG)];
  }
  bpm(g) {
    const T = this.tempo; if (g <= T[0][0]) return T[0][1];
    for (let i = 1; i < T.length; i++) if (g <= T[i][0]) { const [g0, b0] = T[i - 1], [g1, b1] = T[i]; return b0 + (b1 - b0) * (g - g0) / (g1 - g0); }
    return T[T.length - 1][1];
  }
  Tg(g) { const x = (g - this.GMIN) / this.DG, i = Math.min(Math.floor(x), this.tab.length - 2), f = x - i; return this.T0 + this.tab[i] + f * (this.tab[i + 1] - this.tab[i]) - this.off; }
  ty(n) { return this.types[n - 1] ?? 'c'; }
  isAk(n) { return this.ty(n) === 'a'; }
  barE(n) { return n <= 1 ? (n - 1) * 12 : n - 1 <= this.types.length ? this.E[n - 1] : this.E[this.types.length] + (n - 1 - this.types.length) * 12; }
  blen(n) { return this.isAk(n) ? 14 : 12; }
  bar(n, beat = 0) { return this.Tg((this.barE(n) + beat * (this.isAk(n) ? HB : 12) / 4) / 3); }
  be(n, e) {
    while (e >= this.blen(n)) { e -= this.blen(n); n++; }
    while (e < 0) { n--; e += this.blen(n); }
    if (this.isAk(n)) return this.Tg((this.barE(n) + Math.floor(e / 7) * AKL + AK[e % 7]) / 3);
    return this.Tg(this.barE(n) / 3 + Math.floor(e / 3) + MICRO[e % 3]);
  }
}

// ---- the form: the étude's clock A (threshold, tests, cave), then a reward in the aksak and the road back
// my bar 0 = the étude's bar -3. Beats g are mine (étude g + 16).
const AKB = 4 * HB / 3;                       // four aksak bars, in beats
const CURVE = [[0, 46], [16, 80], [64, 80], [72, 56], [80, 40], [80.25, 80], [80 + AKB, 80], [96 + AKB, 96]];
const FORM = [...Array(20).fill('jembe'), ...Array(4).fill('aksak'), ...Array(4).fill('jembe')];
const T0 = 0.3;

const cond = new CONDUCTOR.Conductor(SR), hands = new HANDS.Hands(cond);
cond.curve = CURVE.map((x) => x.slice()); cond.form = FORM;
const P = hands.pats, D = HANDS.DEFAULTS;
const row = (n, list) => { const a = new Array(n).fill(0); list.forEach(([e, v]) => { a[e] = v; }); return a; };
const both = (r) => [r.slice(), r.slice()];
const sec = [];
const LAB = { 0: '5 THRESHOLD', 4: '6 TESTS 12/8', 16: '7 CAVE, LET GO', 20: '9 REWARD 7/8', 24: '10 BACK' };
cond.onBar = (bar) => {
  if (LAB[bar]) sec.push([hands.t, LAB[bar]]);
  const J = P.jembe;
  if (bar === 0) { J.kick = both(row(12, [])); J.bell = both(row(12, [])); J.shaker = both(row(12, [])); }
  if (bar === 2) J.kick = both(row(12, [[0, 0.8]]));                                  // the arriving pulse
  if (bar === 3) J.kick = both(row(12, [[0, 0.9], [6, 0.6]]));
  if (bar === 4) J.kick = D.jembe.kick.map((r) => r.slice());                           // the groove, kick alone
  if (bar === 6) { J.bell = D.jembe.bell.map((r) => r.slice()); J.shaker = D.jembe.shaker.map((r) => r.slice()); }
  if (bar === 16) { J.kick = both(row(12, [[0, 0.8], [3, 0.5], [6, 0.5], [9, 0.5]])); J.bell = both(row(12, [[0, 1], [7, 0.6]]));
    J.shaker = both(row(12, [[0, 0.7], [3, 0.7], [6, 0.7], [9, 0.7]])); cond.letGo(true); }
  if (bar === 18) J.kick = both(row(12, [[0, 0.8], [6, 0.5]]));
  if (bar === 19) { J.kick = both(row(12, [[0, 0.6]])); J.bell = both(row(12, [])); J.shaker = both(row(12, [])); }
  if (bar === 20) cond.letGo(false);
  if (bar === 24) { P.jembe = { kick: D.jembe.kick.map((r) => r.slice()), bell: D.jembe.bell.map((r) => r.slice()), shaker: D.jembe.shaker.map((r) => r.slice()) }; }
  if (bar === 26) { P.jembe.kick = [row(12, [[0, 1], [3, 0.5], [4, 0.55], [6, 0.85], [9, 0.6]]), row(12, [[0, 1], [3, 0.5], [4, 0.55], [6, 0.85], [9, 0.6], [10, 0.6], [11, 0.5]])]; }
  if (bar === 28) { cond.stop(); hands.lanes.drone.on = false; }
};
hands.lanes.drone.on = true;

// log every eighth the Conductor crosses (exact, before humanising) and every strike as played
const evLog = [], strikes = [];
const pat0 = hands._pattern.bind(hands);
hands._pattern = (ev) => { evLog.push([ev[0], ev[1], hands.t + ev[2], ev[3]]); pat0(ev); };
const st0 = hands._start.bind(hands);
hands._start = (lane, h) => { strikes.push([lane, h.t, h.v]); st0(lane, h); };

// run: silence T0, then play until the Conductor stops, then a tail
const lanes = ['kick', 'bell', 'shaker', 'drone'];
const chunks = [], laneChunks = Object.fromEntries(lanes.map((l) => [l, []]));
const BLK = 512; let started = false, tail = -1, tempo = [], tStart = 0;
for (let n = 0; n < SR * 200; n += BLK) {
  const tt = n / SR;
  if (!started && tt >= T0) { tStart = hands.t; cond.start(); started = true; }   // starts on a block edge
  const out = new Float32Array(BLK), lo = Object.fromEntries(lanes.map((l) => [l, new Float32Array(BLK)]));
  hands.process(out, BLK, lo);
  chunks.push(out); lanes.forEach((l) => laneChunks[l].push(lo[l]));
  if (started && n % (BLK * 8) === 0) tempo.push([+tt.toFixed(3), +cond.status().bpm.toFixed(2)]);
  if (started && !cond.playing && tail < 0) tail = tt;
  if (tail >= 0 && tt > tail + 2.0) break;
}
const cat = (cs) => { const y = new Float32Array(cs.length * BLK); cs.forEach((c, i) => y.set(c, i * BLK)); return y; };
const y = cat(chunks), L = Object.fromEntries(lanes.map((l) => [l, cat(laneChunks[l])]));
// sections: the onBar times were hands.t at the bar line
let pk = 0; for (const v of y) pk = Math.max(pk, Math.abs(v));
const g = pk > 0.89 ? 0.89 / pk : 1; for (let i = 0; i < y.length; i++) y[i] *= g;
writeFloatWav(path.join(here, 'hands_demo.wav'), y);
fs.writeFileSync(path.join(here, 'hands_demo_sections.json'), JSON.stringify(sec.map(([t, s]) => [+t.toFixed(3), s])));
fs.writeFileSync(path.join(here, 'hands_demo_tempo.json'), JSON.stringify(tempo));

// ---- check 1: the Conductor against the étude's Clock (same curve, same bars)
const clk0 = new Clock(0, CURVE.map(([gg, b]) => [gg - 16, b]), [...Array(16).fill('c'), ...Array(4).fill('a'), ...Array(4).fill('c')]);
const clk = new Clock(tStart - clk0.bar(-3), CURVE.map(([gg, b]) => [gg - 16, b]), [...Array(16).fill('c'), ...Array(4).fill('a'), ...Array(4).fill('c')]);
let worst = 0, sum = 0;
const byPart = {};
for (const [bar, e, t, feel] of evLog) {
  const want = clk.be(bar - 3, e), d = (t - want) * 1000;
  worst = Math.max(worst, Math.abs(d)); sum += Math.abs(d);
  const k = bar < 4 ? 'threshold 46→80' : bar < 16 ? 'tests, 80' : bar < 20 ? 'cave 80→40' : bar < 24 ? 'reward, 7/8 at 80' : 'road back 80→96';
  (byPart[k] ||= { n: 0, worst: 0 }); byPart[k].n++; byPart[k].worst = Math.max(byPart[k].worst, Math.abs(d));
}
console.log(`\nthe Conductor against the étude's Clock: ${evLog.length} eighths, mean ${(sum / evLog.length).toFixed(3)} ms, worst ${worst.toFixed(3)} ms`);
for (const k in byPart) console.log(`  ${k.padEnd(20)} ${String(byPart[k].n).padStart(4)} eighths, worst ${byPart[k].worst.toFixed(3)} ms`);

// ---- check 2: the sound starts where the strike was scheduled (kick lane, onset = first sample over 0.04)
let late = [], miss = 0;
const ks = strikes.filter((s) => s[0] === 'kick');
for (const [, t, v] of ks) {
  const i0 = Math.round(t * SR) - 48, x = L.kick; let j = -1;
  for (let i = Math.max(0, i0); i < i0 + 0.012 * SR; i++) if (Math.abs(x[i]) > 0.04 * v) { j = i; break; }
  if (j < 0) miss++; else late.push((j / SR - t) * 1000);
}
late.sort((a, b) => a - b);
console.log(`kick onsets: ${ks.length} strikes, ${miss} silent, onset after the strike: median ${late[late.length >> 1].toFixed(2)} ms, worst ${late[late.length - 1].toFixed(2)} ms`);

// ---- check 3: the kick's pitch sweep, one strike measured by zero crossings in three windows
function zcHz(x, a, b) { let c = 0, f = -1, l = -1; for (let i = a + 1; i < b; i++) if (x[i - 1] < 0 && x[i] >= 0) { if (f < 0) f = i; l = i; c++; } return c > 1 ? (c - 1) * SR / (l - f) : 0; }
const k0 = ks.find((s) => s[2] >= 0.99), i0 = Math.round(k0[1] * SR);
const sweep = [[0.003, 0.02], [0.05, 0.12], [0.2, 0.38]].map(([a, b]) => [`${a * 1000}–${b * 1000} ms`, zcHz(L.kick, i0 + a * SR, i0 + b * SR)]);
console.log('kick pitch (zero crossings): ' + sweep.map(([w, f]) => `${w} ${f.toFixed(1)} Hz`).join(' · '));

// ---- check 4: the drone's lock, before and during the let-go (energy at 2·55 = 110 Hz vs nearby)
function band(x, t0, f, NF = 16384) { const i0 = Math.floor(t0 * SR); let re = 0, im = 0; for (let n = 0; n < NF; n++) { const w = 0.5 - 0.5 * Math.cos(2 * Math.PI * n / NF), ph = 2 * Math.PI * f * n / SR; re += x[i0 + n] * w * Math.cos(ph); im -= x[i0 + n] * w * Math.sin(ph); } return re * re + im * im; }
function lockShare(t0) { let on = 0, tot = 0; for (let f = 40; f <= 400; f += 1) { const p = band(L.drone, t0, f); tot += p; if (Math.abs(f / 55 - Math.round(f / 55)) * 55 < 1.6) on += p; } return on / tot; }
const tGroove = sec.find((s) => s[1].startsWith('6'))[0] + 6, tCave = sec.find((s) => s[1].startsWith('7'))[0] + 4, tRew = sec.find((s) => s[1].startsWith('9'))[0] + 3;
const shares = [['tests (locked)', lockShare(tGroove)], ['cave (let go)', lockShare(tCave)], ['reward (grabbed)', lockShare(tRew)]];
console.log('drone energy on the 55 Hz harmonics: ' + shares.map(([k, s]) => `${k} ${(100 * s).toFixed(0)}%`).join(' · '));

// level per lane
const rms = (x) => { let s = 0; for (const v of x) s += v * v; return Math.sqrt(s / x.length); };
console.log('lane rms (before the master gain): ' + lanes.map((l) => `${l} ${rms(L[l]).toFixed(4)}`).join(' · '));
fs.writeFileSync(path.join(here, 'hands_demo_checks.json'), JSON.stringify({
  conductor_vs_etude_clock: { eighths: evLog.length, mean_ms: +(sum / evLog.length).toFixed(4), worst_ms: +worst.toFixed(4), by_part: byPart },
  kick_onsets: { strikes: ks.length, silent: miss, median_ms: +late[late.length >> 1].toFixed(3), worst_ms: +late[late.length - 1].toFixed(3) },
  kick_pitch: sweep, drone_on_harmonics: shares, peak_before_gain: pk, gain: g
}, null, 1));
console.log(`\nwrote hands_demo.wav (${(y.length / SR).toFixed(1)} s, peak before gain ${pk.toFixed(3)})`);
