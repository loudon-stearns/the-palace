// genexpr.mjs — runs a gen~ codebox in Node, with no Max in the loop.
//
// A small translator for the part of GenExpr GoButton's two codeboxes use (ltc-encoder.genexpr,
// ltc-decoder.genexpr): Param, History and Data declarations; plain assignment; if / else; for;
// floor, pow, max, min, abs; peek and poke; the ternary; in1, out1..outN and samplerate. The codebox
// text is read from disk and rewritten into one JavaScript function that runs one sample, so the
// copy being held to ltc.js is the file itself, not a hand port of it. Not a GenExpr implementation:
// anything outside that subset throws, by name, rather than guessing.
//
//   import { load } from './genexpr.mjs';
//   const box = load('/path/to/ltc-encoder.genexpr', 48000);
//   box.set('fps', 30);        // a message to a Param
//   const outs = box.tick(0);  // one sample in (ignored when the box has no in1); [out1, out2, ...]
//   box.state                  // the Historys, by name, as they stand after the last sample
//   box.data.bits              // a Data, as a Float64Array
//
// gen~ runs the codebox in 64-bit floating point, so every number here is a JavaScript double, as in
// ltc.js and ltc.hpp. peek outside a Data gives 0 and poke outside is dropped, as gen~ does.
import fs from 'node:fs';

const CALLS = { floor: 'Math.floor', pow: 'Math.pow', max: 'Math.max', min: 'Math.min', abs: 'Math.abs' };
const KEYWORDS = new Set(['if', 'else', 'for', 'while', 'return']);

export function translate(src) {
  src = src.replace(/\/\/.*$/gm, '').replace(/\/\*[\s\S]*?\*\//g, '');
  const params = {}, histories = {}, datas = {};
  src = src.replace(/^\s*Param\s+(\w+)\s*\(\s*([-\d.eE+]+)\s*\)\s*;/gm, (_, n, v) => { params[n] = +v; return ''; });
  src = src.replace(/^\s*History\s+(\w+)\s*\(\s*([-\d.eE+]+)\s*\)\s*;/gm, (_, n, v) => { histories[n] = +v; return ''; });
  src = src.replace(/^\s*Data\s+(\w+)\s*\(\s*(\d+)\s*\)\s*;/gm, (_, n, v) => { datas[n] = +v; return ''; });
  let maxOut = 0, hasIn = false;
  const locals = new Set();
  // Identifiers, one at a time; a name followed by ( is a call.
  let body = src.replace(/\b([A-Za-z_]\w*)\b(\s*\()?/g, (m, name, call, at) => {
    if (/^\d/.test(name)) return m;
    if (call) {
      if (name === 'peek') return 'peek(D.';
      if (name === 'poke') return 'poke(D.';
      if (CALLS[name]) return CALLS[name] + call;
      if (KEYWORDS.has(name)) return m;
      throw new Error('genexpr: unknown function ' + name);
    }
    if (KEYWORDS.has(name)) return m;
    if (name === 'samplerate') return 'SR';
    if (/^in\d+$/.test(name)) { hasIn = true; return 'IN[' + (+name.slice(2) - 1) + ']'; }
    if (/^out\d+$/.test(name)) { maxOut = Math.max(maxOut, +name.slice(3)); return 'OUT[' + (+name.slice(3) - 1) + ']'; }
    if (name in params) return 'P.' + name;
    if (name in histories) return 'H.' + name;
    if (name in datas) return name;      // only ever the first argument of peek/poke, already prefixed
    // A plain variable: declared at the top of the sample, as the codebox does implicitly.
    if (/^(true|false|Math|null)$/.test(name)) return m;
    locals.add(name);
    return name;
  });
  // In gen~, a Data is a buffer: peek(d, i) and poke(d, value, i).
  const fn = new Function('P', 'H', 'D', 'SR', 'IN', 'OUT', 'peek', 'poke',
    `"use strict"; let ${[...locals].join(', ') || '_'};\n${body}`);
  return { fn, params, histories, datas, outs: maxOut, hasIn, locals: [...locals], body };
}

export function load(file, sampleRate) {
  const t = translate(fs.readFileSync(file, 'utf8'));
  const P = { ...t.params }, H = { ...t.histories }, D = {};
  for (const [n, size] of Object.entries(t.datas)) D[n] = new Float64Array(size);
  const peek = (d, i) => { i = Math.floor(i); return i >= 0 && i < d.length ? d[i] : 0; };
  const poke = (d, v, i) => { i = Math.floor(i); if (i >= 0 && i < d.length) d[i] = v; };
  const IN = [0], OUT = new Array(t.outs).fill(0);
  return {
    file, sampleRate, params: P, state: H, data: D, translated: t,
    set(name, value) { if (!(name in P)) throw new Error('no Param ' + name); P[name] = value; },
    tick(x = 0) { IN[0] = x; t.fn(P, H, D, sampleRate, IN, OUT, peek, poke); return OUT; },
  };
}
