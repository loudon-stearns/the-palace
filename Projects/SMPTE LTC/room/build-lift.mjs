// Lifts the Build stop's material at build time, so the page shows the copies as they stand and never a
// transcription: the encoder's functions cut out of GoButton's ltc.js (the specification), out of
// build/ltc.hpp (the C++ copy) and out of GoButton's gen~ codebox (ltc-encoder.genexpr); and a record of
// what the compiled C++ encoder (build/ltc-cli) puts out for a set of runs, as block checksums and end
// states, so the browser can hold ltc.js to it live. Nothing about LTC is written here.
import fs from 'node:fs';
import path from 'node:path';
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
const here = path.dirname(fileURLToPath(import.meta.url));
const JS = path.join(here, '..', 'SMPTE LTC — rich — ltc.js');
const HPP = path.join(here, '..', 'build', 'ltc.hpp');
const CLI = path.join(here, '..', 'build', 'ltc-cli');
const GEN = process.env.LTC_GENEXPR || '/Users/loudonstearns/Documents/GoButton Local/v2/timecode/ltc-encoder.genexpr';

// one function of ltc.js: its leading comment lines and its body, by indent
function jsFn(src, name) {
  const lines = src.split('\n');
  const at = lines.findIndex((l) => l.startsWith('  function ' + name + '('));
  if (at < 0) throw new Error('ltc.js has no ' + name);
  let a = at; while (a > 0 && lines[a - 1].startsWith('  //')) a--;
  let b = at; while (lines[b] !== '  }') b++;
  return lines.slice(a, b + 1).map((l) => l.replace(/^  /, '')).join('\n');
}
function cppFn(src, name) {
  const lines = src.split('\n');
  const at = lines.findIndex((l) => /^    inline .*\b/.test(l) && l.includes(' ' + name + ' ('));
  if (at < 0) throw new Error('ltc.hpp has no ' + name);
  let b = at; while (lines[b] !== '    }') b++;
  return lines.slice(at, b + 1).map((l) => l.replace(/^    /, '')).join('\n');
}
// one block of the codebox: from its "// ---- … ----" header to the next header (or the write-back)
function genBlock(src, startsWith, endAt) {
  const lines = src.split('\n');
  const at = lines.findIndex((l) => l.startsWith(startsWith));
  if (at < 0) throw new Error('genexpr has no block ' + startsWith);
  let b = at + 1; while (b < lines.length && !(endAt ? lines[b].startsWith(endAt) : lines[b].startsWith('// ----'))) b++;
  return lines.slice(at, b).join('\n').replace(/\n+$/, '');
}
function constLine(src, re) { const m = src.match(re); return m ? m[0] : ''; }

export function sources() {
  const js = fs.readFileSync(JS, 'utf8'), hpp = fs.readFileSync(HPP, 'utf8');
  const gen = fs.existsSync(GEN) ? fs.readFileSync(GEN, 'utf8') : null;
  const parts = {
    frameBits: { js: jsFn(js, 'frameBits'), cpp: cppFn(hpp, 'frameBits'), gen: gen && genBlock(gen, '// ---- the 80 bits of this frame') },
    nudgeEncoder: { js: jsFn(js, 'nudgeEncoder'), cpp: cppFn(hpp, 'nudgeEncoder'), gen: gen && genBlock(gen, '// ---- nudge:') },
    setEncoder: { js: jsFn(js, 'setEncoder'), cpp: cppFn(hpp, 'setEncoder'), gen: gen && genBlock(gen, '// ---- set:') },
    sounding: { js: jsFn(js, 'sounding'), cpp: cppFn(hpp, 'sounding'), gen: gen && genBlock(gen, '// Does it sound?', 'out1 =') },
    encodeSample: { js: jsFn(js, 'encodeSample'), cpp: cppFn(hpp, 'encodeSample'), gen: gen && genBlock(gen, '// ---- one sample', 'frame = fr;') },
  };
  const constants = {
    js: constLine(js, /^  const TINY = .*$/m).trim(), cpp: constLine(hpp, /^    inline constexpr double TINY = .*$/m).trim(),
    gen: gen ? constLine(gen, /^TINY = .*$/m).trim() : '',
  };
  const lines = { js: js.split('\n').length, cpp: hpp.split('\n').length, gen: gen ? gen.split('\n').length : 0 };
  const genHeader = gen ? gen.split('\n').slice(0, 8).join('\n') : '';
  return { parts, constants, lines, genFound: !!gen, genHeader, genPath: GEN.replace(/^\/Users\/[^/]+\/Documents\//, '~/Documents/') };
}

// ---- the C++ record ----
export const BLOCK = 1000;
// a checksum a browser can repeat exactly: samples are -1, 0 or 1, so sum (k+1)·(y+2) is a whole number
export function blockSums(y, block = BLOCK) {
  const out = [];
  for (let a = 0; a < y.length; a += block) {
    let s = 0; const b = Math.min(y.length, a + block);
    for (let i = a; i < b; i++) s += (i - a + 1) * (y[i] + 2);
    out.push(s);
  }
  return out;
}
// the runs the browser holds ltc.js to: each is ltc-cli encode's arguments, and the same thing in ltc.js's words
export const RUNS = [
  { name: '30 fps · 48 kHz · 01:00:00:00', rate: '30', sr: 48000, tc: '01:00:00:00', n: 48000 },
  { name: '25 fps · 48 kHz · 01:00:00:00', rate: '25', sr: 48000, tc: '01:00:00:00', n: 48000 },
  { name: '24 fps · 48 kHz · 01:00:00:00', rate: '24', sr: 48000, tc: '01:00:00:00', n: 48000 },
  { name: '23.976 fps · 48 kHz · 01:00:00:00', rate: '23.976', sr: 48000, tc: '01:00:00:00', n: 48000 },
  { name: '29.97 fps · 48 kHz · 01:00:00:00', rate: '29.97', sr: 48000, tc: '01:00:00:00', n: 48000 },
  { name: '29.97 drop · 44.1 kHz · 00:00:59;20 (across the drop)', rate: '29.97 drop', sr: 44100, tc: '00:00:59:20', n: 44100 },
  { name: '30 fps · 48 kHz · a nudge of +1 frame 7 bits at sample 20000', rate: '30', sr: 48000, tc: '01:00:00:00', n: 48000, nudge: [20000, 1, 7] },
  { name: '30 fps · 48 kHz · from frame 4 bit 10 to frame 20 bit 0', rate: '30', sr: 48000, tc: '00:00:00:00', n: 48000, from: [4, 10], to: [20, 0] },
  { name: '30 fps · 96 kHz · 1.002× fast, from below zero', rate: '30', sr: 96000, tc: '00:00:00:00', n: 48000, startFrame: -5, speed: 1.002 },
];
export function record(L) {
  return RUNS.map((r) => {
    const start = r.startFrame !== undefined ? r.startFrame : L.toFrames(L.parse(r.tc), L.RATES[r.rate]);
    const args = ['encode', r.rate, String(r.sr), String(start), '0', String(r.n), String(r.speed || 1)];
    if (r.from) args.push('from', ...r.from.map(String));
    if (r.to) args.push('to', ...r.to.map(String));
    if (r.nudge) args.push('nudge', ...r.nudge.map(String));
    const run = spawnSync(CLI, args, { maxBuffer: 1 << 26 });
    if (run.status !== 0) throw new Error('ltc-cli failed: ' + run.stderr);
    const out = run.stdout, err = run.stderr.toString();
    const y = new Float32Array(out.buffer, out.byteOffset, out.length / 4);
    const head = Array.from(y.subarray(0, 600), (v) => Math.round(v));
    return { ...r, start, sums: blockSums(y), head, end: err.trim() };
  });
}
