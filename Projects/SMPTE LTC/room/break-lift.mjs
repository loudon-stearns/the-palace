// Lifts the gauntlet and its readers out of ../hostile/ as they stand (not copied), into one script the
// Break it stop can run in a browser: the recipes that made the 26 files, the damage, the scorer, the
// sweeps, and three readers. Nothing about LTC or the damage is written here; this file only cuts and wraps.
// make.mjs calls lift(); break-check.mjs runs the result in Node and holds it to the files and the scores.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const here = path.dirname(fileURLToPath(import.meta.url));
const H = (p) => fs.readFileSync(path.join(here, '..', 'hostile', p), 'utf8');

function between(src, from, to, file) {
  const a = src.indexOf(from), b = src.indexOf(to, a + 1);
  if (a < 0 || b < 0) throw new Error(file + ': lost the marker ' + JSON.stringify(a < 0 ? from : to));
  return src.slice(a, b);
}
// a reader module, its Node imports cut and its exports made plain, wrapped so it sees the page's ltc.js
function reader(file) {
  const src = H(file).split('\n')
    .filter((l) => !/^import /.test(l) && !/^const require = /.test(l) && !/^const L = require\(/.test(l))
    .join('\n').replace(/^export function /gm, 'function ');
  return '(function (L) {\n' + src + '\nreturn { read };\n})(self.Ltc)';
}

export function lift() {
  const g = H('gauntlet.mjs');
  const sweeps = [...between(g, 'async function sweep(', 'fs.writeFileSync(', 'gauntlet.mjs').matchAll(/^  out\.(\w+) = (.*);$/gm)]
    .map(([, k, body]) => '  ' + k + ': (trial, row) => ' + body + ',').join('\n');
  return [
    '// lifted by break-lift.mjs from ../hostile/gauntlet.mjs, careful-reader.mjs and matched-reader.mjs',
    'self.Gauntlet = (function (L) {',
    // fx.mp3 and the WAV helpers name Node's fs and lame. Only the two MP3 recipes call them; the page fetches those files instead.
    'const fs = null, path = null, execFileSync = null, FILES = null;',
    'function writeWav() { throw new Error("needs a real MP3 codec"); }',
    'function readWav() { throw new Error("needs a real MP3 codec"); }',
    between(g, 'function rng(seed)', '// ---------- WAV', 'gauntlet.mjs'),
    between(g, '// ---------- the reader under test', '// ---------- the gauntlet', 'gauntlet.mjs'),
    between(g, 'const SR = 48000;', 'function make()', 'gauntlet.mjs'),
    'const SWEEPS = {\n' + sweeps + '\n};',
    'return { render, fx, softEdges, score, passed, cases, SWEEPS, SR, readers: {',
    '  gobutton: { name: "GoButton\'s", read },',
    '  careful: { name: "the careful one", read: ' + reader('careful-reader.mjs') + '.read },',
    '  matched: { name: "the matched one", read: ' + reader('matched-reader.mjs') + '.read },',
    '} };',
    '})(self.Ltc);',
  ].join('\n');
}
