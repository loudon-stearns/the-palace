// The LTC Reader plugin as a gauntlet reader: the real processBlock, through VST Template's
// harness, reads the samples, and every sample its heard probe is 1 is a frame.
//   node ../hostile/gauntlet.mjs run ../build/plugin-reader.mjs
// BLOCK in the environment sets the host's block size (default 512).
import { spawnSync } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const here = path.dirname(fileURLToPath(import.meta.url));
const harness = path.join(here, 'reader/build/LTCReaderHarness_artefacts/Release/LTCReaderHarness');
const RATES = ['23.976', '24', '25', '29.97', '29.97 drop', '30'];   // ltc.hpp's RATES, in order
const P = { heard: 0, h: 1, m: 2, s: 3, f: 4, now_h: 5, now_m: 6, now_s: 7, now_f: 8, drop: 9, fps: 10, rate: 11, run: 12, trusted: 13, bit: 14 };
const NPARAMS = 3, NPROBES = 15;

export function probe(samples, sampleRate, { listen = 0, show = 0, trust = 3, block = +(process.env.BLOCK || 512) } = {}) {
  const y = samples instanceof Float32Array ? samples : Float32Array.from(samples);
  const n = y.length, dir = fs.mkdtempSync(path.join(os.tmpdir(), 'ltc-plugin-'));
  const paths = new Float64Array(NPARAMS * n);
  paths.fill(listen, 0, n); paths.fill(show, n, 2 * n); paths.fill(trust, 2 * n, 3 * n);
  const [pf, inf, outf] = ['paths.f64', 'in.f32', 'out.bin'].map((f) => path.join(dir, f));
  fs.writeFileSync(pf, Buffer.from(paths.buffer)); fs.writeFileSync(inf, Buffer.from(y.buffer, y.byteOffset, y.byteLength));
  const r = spawnSync(harness, ['plugin', String(n), String(sampleRate), pf, outf, inf, '--block', String(block)]);
  if (r.status !== 0) throw new Error('harness: ' + r.stderr);
  const b = fs.readFileSync(outf);
  fs.rmSync(dir, { recursive: true, force: true });
  const out = new Float32Array(b.buffer.slice(b.byteOffset, b.byteOffset + 4 * n));
  const probes = new Float64Array(b.buffer.slice(b.byteOffset + 4 * n, b.byteOffset + 4 * n + 8 * NPROBES * n));
  const at = (name, i) => probes[P[name] * n + i];
  return { out, at, n };
}

export function read(samples, sampleRate) {
  const { at, n } = probe(samples, sampleRate);
  const frames = [];
  for (let i = 0; i < n; i++) {
    if (at('heard', i) !== 1) continue;
    const ri = at('rate', i);
    frames.push({ at: i, h: at('h', i), m: at('m', i), s: at('s', i), f: at('f', i), drop: at('drop', i) === 1, fps: at('fps', i),
      rate: ri < 0 ? '' : RATES[ri], now: { h: at('now_h', i), m: at('now_m', i), s: at('now_s', i), f: at('now_f', i) } });
  }
  return frames;
}
