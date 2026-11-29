// render.mjs — run engine.js over a path in Node, the way the plugin's harness runs Algorithm.h.
//   node render.mjs <steps> <sr> <params.f64> <out.f64> [notes.f64]
// params.f64: every parameter's value per sample, PARAMS order, row after row (verify.py's layout).
// notes.f64:  rows of (sample, on, note, velocity 0..127). out.f64: the output, then sync, per sample.
import { readFileSync, writeFileSync } from "node:fs";
import { createRequire } from "node:module";
const f64 = p => { const b = readFileSync(p); return new Float64Array(b.buffer.slice(b.byteOffset, b.byteOffset + b.length)); };
const E = createRequire(import.meta.url)("./engine.js");
const [steps, sr, pf, of, nf] = process.argv.slice(2);
const N = +steps, rows = f64(pf), np = E.PARAMS.length;
const notes = nf ? f64(nf) : new Float64Array(0);
const eng = E.create(+sr), v = new Float64Array(np), out = new Float64Array(2 * N);
for (let j = 0; j < np; ++j) v[j] = rows[j * N];
eng.reset(v);
let e = 0;
for (let i = 0; i < N; ++i) {
  for (let j = 0; j < np; ++j) v[j] = rows[j * N + i];
  while (e < notes.length && notes[e] <= i) {
    if (notes[e + 1] > 0.5) eng.noteOn(notes[e + 2], notes[e + 3] / 127); else eng.noteOff(notes[e + 2]);
    e += 4;
  }
  out[i] = eng.step(v);
  out[N + i] = eng.state.probes[0];
}
writeFileSync(of, Buffer.from(out.buffer));
