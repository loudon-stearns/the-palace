// The C++ copy of GoButton's reader (ltc.hpp's decodeSample), as a gauntlet reader:
//   node ../hostile/gauntlet.mjs run ../build/cpp-reader.mjs
// READER=careful in the environment runs the C++ careful reader instead; cpp-careful-reader.mjs
// says so in its name, so the gauntlet files its results apart.
import { spawnSync } from 'node:child_process';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const cli = path.join(path.dirname(fileURLToPath(import.meta.url)), 'ltc-cli');

export function readWith(which, samples, sampleRate) {
  const y = samples instanceof Float32Array ? samples : Float32Array.from(samples);
  const r = spawnSync(cli, ['decode', String(sampleRate), which], { input: Buffer.from(y.buffer, y.byteOffset, y.byteLength), maxBuffer: 1 << 28 });
  if (r.status !== 0) throw new Error('ltc-cli: ' + r.stderr);
  return r.stdout.toString().trim().split('\n').filter(Boolean).map((line) => {
    const v = line.split(' ');
    return { at: +v[0], h: +v[1], m: +v[2], s: +v[3], f: +v[4], drop: v[5] === '1', fps: +v[6], rate: v[7] === '-' ? '' : v[7].replace('_', ' '),
      now: { h: +v[8], m: +v[9], s: +v[10], f: +v[11] } };
  });
}

export function read(samples, sampleRate) { return readWith(process.env.READER || 'gobutton', samples, sampleRate); }
