// check.mjs — holds the C++ copy (ltc.hpp, through ltc-cli) to ltc.js, sample for sample.
//
//   node check.mjs          build ltc-cli if it is missing or older than its sources, then check
//
// 1. Counting: fromFrames for every frame number of a day at 29.97 drop, and every 7th at the others,
//    the same time from both; toFrames back to the same number (the CLI's own round trip).
// 2. The encoder: every sample, and the state it ends in, the same from both, across the six rates,
//    five sample rates, three speeds, a start below 00:00:00:00, from and to, a nudge and a set.
// 3. The readers: every frame GoButton's reader and the careful reader name in all 26 hostile files,
//    with its sample, its measured fps to the last bit, its rate's name and the time now, the same.
// Exits 1 if any claim fails.
import { createRequire } from 'node:module';
import { execFileSync, spawnSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { read as readGo } from './cpp-reader.mjs';
import { read as readCareful } from './cpp-careful-reader.mjs';

const here = path.dirname(fileURLToPath(import.meta.url));
const require = createRequire(import.meta.url);
const L = require(path.join(here, '..', 'SMPTE LTC — rich — ltc.js'));
const careful = await import(path.join(here, '..', 'hostile', 'careful-reader.mjs'));
const cli = path.join(here, 'ltc-cli');

const newest = (...f) => Math.max(...f.map((x) => fs.statSync(path.join(here, x)).mtimeMs));
if (!fs.existsSync(cli) || fs.statSync(cli).mtimeMs < newest('ltc.hpp', 'ltc-cli.cpp')) {
  execFileSync('clang++', ['-std=c++17', '-O2', '-Wall', '-Wextra', '-o', cli, path.join(here, 'ltc-cli.cpp')], { stdio: 'inherit' });
}

let failed = 0, passed = 0;
const claim = (ok, text) => { if (ok) passed++; else failed++; console.log(`${ok ? 'ok  ' : 'FAIL'}  ${text}`); };

// ---------- 1. counting ----------
for (const name of Object.keys(L.RATES)) {
  const rate = L.RATES[name], day = L.dayFrames(rate), step = rate.drop ? 1 : 7;
  const out = execFileSync(cli, ['frames', name, '-50', String(day + 50), String(step)], { maxBuffer: 1 << 28 }).toString().trim().split('\n');
  let bad = 0, i = 0;
  for (let n = -50; n <= day + 50; n += step, i++) { const t = L.fromFrames(n, rate); if (out[i] !== `${t.h} ${t.m} ${t.s} ${t.f}`) bad++; }
  const round = execFileSync(cli, ['count', name, '0', String(day - 1)]).toString().trim().split('\n').pop();
  claim(bad === 0 && i === out.length && / 0 back wrong/.test(round), `counting at ${name}: ${i} frame numbers the same from both, round trip ${round.replace('counted ', '')}`);
}

// ---------- 2. the encoder ----------
function jsEncode(c) {
  const rate = L.RATES[c.rate], e = L.newEncoder(rate, c.sr, c.start, c.phase || 0);
  e.speed = c.speed || 1;
  if (c.from) e.from = { frame: c.from[0], phase: c.from[1] };
  if (c.to) e.to = { frame: c.to[0], phase: c.to[1] };
  const y = new Float32Array(c.n);
  for (let i = 0; i < c.n; i++) {
    if (c.nudge && i === c.nudge[0]) L.nudgeEncoder(e, c.nudge[1], c.nudge[2]);
    if (c.set && i === c.set[0]) L.setEncoder(e, c.set[1], c.set[2]);
    y[i] = L.encodeSample(e);
  }
  return { y, end: [e.frame, e.phase, e.level] };
}
function cppEncode(c) {
  const args = ['encode', c.rate, String(c.sr), String(c.start), String(c.phase || 0), String(c.n), String(c.speed || 1)];
  if (c.from) args.push('from', ...c.from.map(String));
  if (c.to) args.push('to', ...c.to.map(String));
  if (c.nudge) args.push('nudge', ...c.nudge.map(String));
  if (c.set) args.push('set', ...c.set.map(String));
  const r = spawnSync(cli, args, { maxBuffer: 1 << 28 });
  const b = r.stdout;
  return { y: new Float32Array(b.buffer, b.byteOffset, b.byteLength / 4), end: r.stderr.toString().trim().split(' ').map(Number) };
}
const cases = [];
for (const rate of Object.keys(L.RATES)) for (const sr of [8000, 22050, 44100, 48000, 96000]) {
  const start = rate === '29.97 drop' ? L.toFrames(L.parse('00:00:59:20'), L.RATES[rate]) : L.toFrames(L.parse('01:00:00:00'), L.RATES[rate]);
  cases.push({ label: `${rate} at ${sr} Hz`, rate, sr, start, n: sr * 3 });
}
for (const speed of [0.999, 1.5, 0.25]) cases.push({ label: `30 at speed ${speed}`, rate: '30', sr: 48000, start: 108000, n: 96000, speed });
cases.push({ label: '29.97 drop across 00:09:59;29, ten seconds at 48 kHz', rate: '29.97 drop', sr: 48000, start: L.toFrames(L.parse('00:09:55:00'), L.RATES['29.97 drop']), n: 480000 });
cases.push({ label: 'a start below 00:00:00:00, silent until it', rate: '25', sr: 48000, start: -12, phase: 33.3, n: 48000 });
cases.push({ label: 'from and to: sounding only from one place to another', rate: '24', sr: 44100, start: 86400, n: 88200, from: [86410, 17.5], to: [86440, 61.25] });
cases.push({ label: 'a nudge of 3 frames and 12.5 bits mid-frame', rate: '29.97', sr: 48000, start: 107892, n: 72000, nudge: [30011, 3, 12.5] });
cases.push({ label: 'a set to another frame mid-frame', rate: '30', sr: 48000, start: 108000, n: 72000, set: [25007, 216000, 40] });
for (const c of cases) {
  const a = jsEncode(c), b = cppEncode(c);
  let diff = a.y.length === b.y.length ? 0 : -1, first = -1;
  if (diff === 0) for (let i = 0; i < a.y.length; i++) if (a.y[i] !== b.y[i]) { diff++; if (first < 0) first = i; }
  const endSame = a.end.every((v, i) => v === b.end[i]);
  claim(diff === 0 && endSame, `encoder, ${c.label}: ${a.y.length} samples${diff ? `, ${diff} differ from sample ${first}` : ' the same'}, end state ${endSame ? 'the same' : `${a.end} vs ${b.end}`}`);
}

// ---------- 3. the readers, through every hostile file ----------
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
const files = path.join(here, '..', 'hostile', 'files');
const answers = JSON.parse(fs.readFileSync(path.join(files, 'answers.json'), 'utf8'));
for (const [label, js, cpp] of [["GoButton's reader", (y, sr) => L.decode(L.newDecoder(sr), y), readGo], ['the careful reader', careful.read, readCareful]]) {
  let frames = 0, bad = 0; const where = [];
  for (const a of answers) {
    const { y, sr } = readWav(path.join(files, a.name + '.wav'));
    const A = js(y, sr).map(line), B = cpp(y, sr).map(line);
    frames += A.length;
    const n = Math.max(A.length, B.length); let d = 0;
    for (let i = 0; i < n; i++) if (A[i] !== B[i]) d++;
    if (d) { bad += d; where.push(`${a.name} (${d})`); }
  }
  claim(bad === 0, `${label}, all ${answers.length} hostile files: ${frames} frames, sample, time, fps and time now the same${bad ? `; ${bad} differ: ${where.join(', ')}` : ''}`);
}

console.log(`\n${passed} of ${passed + failed} claims hold`);
process.exit(failed ? 1 : 0);
