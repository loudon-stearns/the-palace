// check-gen.mjs — holds GoButton's two gen~ codeboxes to ltc.js, sample for sample, with no Max in the loop.
//
//   node check-gen.mjs
//
// The codebox text is run as written (genexpr.mjs rewrites it into JavaScript at load; nothing is ported
// by hand). Then:
// 1. The encoder codebox against ltc.js's encoder: every sample and the end state, over the same 38 runs
//    the C++ check uses (six rates, five sample rates, three speeds, a start below zero, from/to, a nudge
//    and a set). The codebox has no speed Param; a speed is given to it as fps × speed, which is the
//    same inc.
// 2. The reader codebox against ltc.js's reader: every frame it names in all 26 hostile files, on the
//    same sample, with the same time, time now, fps and drop flag; and its "hearing timecode" outlet
//    against ltc.js's locked() at every sample.
// 3. Broken on purpose: a copy of the encoder codebox with TINY at 1e-12, and one with the polarity bit
//    always at 27, must fail.
// Exits 1 if any claim fails.
import { createRequire } from 'node:module';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { load } from './genexpr.mjs';
import { read as genRead, GEN } from './gen-reader.mjs';

const here = path.dirname(fileURLToPath(import.meta.url));
const L = createRequire(import.meta.url)(path.join(here, '..', '..', 'SMPTE LTC — rich — ltc.js'));
const ENC = path.join(GEN, 'ltc-encoder.genexpr'), DEC = path.join(GEN, 'ltc-decoder.genexpr');
let failed = 0, passed = 0;
const claim = (ok, text) => { if (ok) passed++; else failed++; console.log(`${ok ? 'ok  ' : 'FAIL'}  ${text}`); };

// ---------- 1. the encoder ----------
function jsEncode(c) {
  const rate = L.RATES[c.rate], e = L.newEncoder(rate, c.sr, c.start, c.phase || 0);
  e.speed = c.speed || 1;
  if (c.from) e.from = { frame: c.from[0], phase: c.from[1] };
  if (c.to) e.to = { frame: c.to[0], phase: c.to[1] };
  const y = new Float64Array(c.n);
  for (let i = 0; i < c.n; i++) {
    if (c.nudge && i === c.nudge[0]) L.nudgeEncoder(e, c.nudge[1], c.nudge[2]);
    if (c.set && i === c.set[0]) L.setEncoder(e, c.set[1], c.set[2]);
    y[i] = L.encodeSample(e);
  }
  return { y, end: [e.frame, e.phase, e.level] };
}
function genEncode(c, file = ENC) {
  const rate = L.RATES[c.rate], box = load(file, c.sr);
  box.set('fps', rate.fps * (c.speed || 1)); box.set('count', rate.count); box.set('drop', rate.drop ? 1 : 0);
  box.set('run', 1); box.set('level', 1);
  if (c.from) { box.set('fromframe', c.from[0]); box.set('fromphase', c.from[1]); }
  if (c.to) { box.set('toframe', c.to[0]); box.set('tophase', c.to[1]); }
  // Where to start: a set, which lands before the first sample as newEncoder's start does.
  box.set('setframe', c.start); box.set('setphase', c.phase || 0); box.set('settrig', 1);
  const y = new Float64Array(c.n);
  for (let i = 0; i < c.n; i++) {
    if (c.nudge && i === c.nudge[0]) { box.set('nudgeframes', c.nudge[1]); box.set('nudgephase', c.nudge[2]); box.set('nudgetrig', 1); }
    if (c.set && i === c.set[0]) { box.set('setframe', c.set[1]); box.set('setphase', c.set[2]); box.set('settrig', 2); }
    y[i] = box.tick()[0];
  }
  return { y, end: [box.state.frame, box.state.phase, box.state.lvl] };
}
const cases = [];
for (const rate of Object.keys(L.RATES)) for (const sr of [8000, 22050, 44100, 48000, 96000]) {
  const start = rate === '29.97 drop' ? L.toFrames(L.parse('00:00:59:20'), L.RATES[rate]) : L.toFrames(L.parse('01:00:00:00'), L.RATES[rate]);
  cases.push({ label: `${rate} at ${sr} Hz`, rate, sr, start, n: sr * 3 });
}
for (const speed of [0.999, 1.5, 0.25]) cases.push({ label: `30 at speed ${speed} (fps × speed to the codebox)`, rate: '30', sr: 48000, start: 108000, n: 96000, speed });
cases.push({ label: '29.97 drop across 00:09:59;29, ten seconds at 48 kHz', rate: '29.97 drop', sr: 48000, start: L.toFrames(L.parse('00:09:55:00'), L.RATES['29.97 drop']), n: 480000 });
cases.push({ label: 'a start below 00:00:00:00, silent until it', rate: '25', sr: 48000, start: -12, phase: 33.3, n: 48000 });
cases.push({ label: 'from and to: sounding only from one place to another', rate: '24', sr: 44100, start: 86400, n: 88200, from: [86410, 17.5], to: [86440, 61.25] });
cases.push({ label: 'a nudge of 3 frames and 12.5 bits mid-frame', rate: '29.97', sr: 48000, start: 107892, n: 72000, nudge: [30011, 3, 12.5] });
cases.push({ label: 'a set to another frame mid-frame', rate: '30', sr: 48000, start: 108000, n: 72000, set: [25007, 216000, 40] });
function compare(c, file) {
  const a = jsEncode(c), b = genEncode(c, file);
  let diff = 0, first = -1;
  for (let i = 0; i < a.y.length; i++) if (a.y[i] !== b.y[i]) { diff++; if (first < 0) first = i; }
  const endSame = a.end.every((v, i) => v === b.end[i]);
  return { ok: diff === 0 && endSame, text: `${a.y.length} samples${diff ? `, ${diff} differ from sample ${first}` : ' the same'}, end state ${endSame ? 'the same' : `${a.end} vs ${b.end}`}` };
}
let t0 = Date.now();
for (const c of cases) { const r = compare(c); claim(r.ok, `encoder codebox, ${c.label}: ${r.text}`); }
const encMs = Date.now() - t0;

// ---------- 2. the reader ----------
function readWav(file) {
  const b = fs.readFileSync(file); let p = 12, sr = 0, ch = 1, data = null;
  while (p < b.length - 8) { const id = b.toString('ascii', p, p + 4), len = b.readUInt32LE(p + 4);
    if (id === 'fmt ') { ch = b.readUInt16LE(p + 10); sr = b.readUInt32LE(p + 12); }
    if (id === 'data') data = b.subarray(p + 8, p + 8 + len);
    p += 8 + len + (len & 1); }
  const n = data.length / (2 * ch), y = new Float32Array(n);
  for (let i = 0; i < n; i++) y[i] = data.readInt16LE(i * 2 * ch) / 32768;
  return { y, sr };
}
const line = (t) => `${t.at} ${L.text(t)} ${t.drop ? 'drop' : ''} ${t.fps} ${t.rate} ${L.text(t.now)}`;
const files = path.join(here, '..', '..', 'hostile', 'files');
const answers = JSON.parse(fs.readFileSync(path.join(files, 'answers.json'), 'utf8'));
let frames = 0, bad = 0, lockBad = 0, lockSamples = 0, packedBad = 0; const where = [];
t0 = Date.now();
for (const a of answers) {
  const { y, sr } = readWav(path.join(files, a.name + '.wav'));
  const A = L.decode(L.newDecoder(sr), y).map(line), B = genRead(y, sr);
  for (const t of B) if (t.packed !== L.packTime(t.now)) packedBad++;
  const Bl = B.map(line);
  frames += A.length;
  const n = Math.max(A.length, Bl.length); let d = 0;
  for (let i = 0; i < n; i++) if (A[i] !== Bl[i]) d++;
  if (d) { bad += d; where.push(`${a.name} (${d})`); }
  // The hearing-timecode outlet against locked(), every sample.
  const dec = L.newDecoder(sr), box = load(DEC, sr);
  for (let i = 0; i < y.length; i++) { L.decodeSample(dec, y[i]); const o = box.tick(y[i]); lockSamples++; if ((o[6] === 1) !== L.locked(dec)) lockBad++; }
}
const decMs = Date.now() - t0;
claim(bad === 0, `reader codebox, all ${answers.length} hostile files: ${frames} frames, sample, time, fps and time now the same${bad ? `; ${bad} differ: ${where.join(', ')}` : ''}`);
claim(packedBad === 0, `reader codebox, out8 is packTime(the time now) on every frame${packedBad ? `; ${packedBad} differ` : ''}`);
claim(lockBad === 0, `reader codebox, out7 is locked() on all ${lockSamples} samples of the 26 files${lockBad ? `; ${lockBad} differ` : ''}`);

// ---------- 3. broken on purpose ----------
const src = fs.readFileSync(ENC, 'utf8'), tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'genexpr-'));
const breaks = [
  ['TINY 1e-9 → 1e-12', src.replace('TINY = 0.000000001;', 'TINY = 0.000000000001;')],
  ['the polarity bit always at 27', src.replace('if (count == 25) { poke(bits, 1, 59); } else { poke(bits, 1, 27); }', 'poke(bits, 1, 27);')],
  ['the half-bit flip dropped', src.replace('if (peek(bits, bit) == 1 && before >= half && before - inc < half) {', 'if (0) {')],
];
for (const [label, broken] of breaks) {
  if (broken === src) { claim(false, `broken on purpose, ${label}: the text to break was not found`); continue; }
  const f = path.join(tmp, 'broken.genexpr'); fs.writeFileSync(f, broken);
  const failing = cases.filter((c) => !compare(c, f).ok).length;
  claim(failing > 0, `broken on purpose, ${label}: ${failing} of ${cases.length} encoder runs part from ltc.js`);
}
fs.rmSync(tmp, { recursive: true });

console.log(`\n${passed} of ${passed + failed} claims hold · encoder ${encMs} ms for ${cases.length} runs · reader ${decMs} ms for 26 files twice`);
process.exit(failed ? 1 : 0);
