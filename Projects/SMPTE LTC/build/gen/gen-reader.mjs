// The gen~ reader codebox (ltc-decoder.genexpr), run through genexpr.mjs, as a gauntlet reader:
//   node ../hostile/gauntlet.mjs run ../build/gen/gen-reader.mjs
// A frame is named at every sample where the codebox's frames History goes up; its time is the
// codebox's "time now" (out1..out4), which is one frame after the frame read, so the frame read is
// counted back with ltc.js's own arithmetic (the gauntlet scores the frame read, as for every reader).
import path from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
import { load } from './genexpr.mjs';
const here = path.dirname(fileURLToPath(import.meta.url));
const L = createRequire(import.meta.url)(path.join(here, '..', '..', 'SMPTE LTC — rich — ltc.js'));
export const GEN = process.env.LTC_GENEXPR_DIR || '/Users/loudonstearns/Documents/GoButton Local/v2/timecode';

export function read(samples, sampleRate) {
  const box = load(path.join(GEN, 'ltc-decoder.genexpr'), sampleRate);
  const out = [];
  let frames = 0;
  for (let i = 0; i < samples.length; i++) {
    const o = box.tick(samples[i]);
    if (box.state.frames !== frames) {
      frames = box.state.frames;
      const now = { h: o[0], m: o[1], s: o[2], f: o[3] }, drop = o[5] === 1, fps = o[4];
      // The frame read is the one the codebox read before stepping to the time now: the register itself.
      const tc = L.readBits(Array.from(box.data.bits));
      out.push({ at: i, h: tc.h, m: tc.m, s: tc.s, f: tc.f, drop, fps, rate: L.nameRate(fps, drop), now, locked: o[6] === 1, packed: o[7] });
    }
  }
  return out;
}
