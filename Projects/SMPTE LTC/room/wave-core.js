// The Wave stop's core: any eighty bits, sent by GoButton's own encoder, and read back by GoButton's own
// reader. Pure: give it the LTC library and a few settings, it gives back the samples, where every flip
// fell, how high the wave sounds, and what the reader named. The page runs it in the browser; check.mjs
// runs the same text in Node.
//
// Everything about LTC is ltc.js. The only thing this file adds is a way to send bits that no timecode
// would make (all 0s, all 1s, a frame with a bit flipped by hand): it hands the encoder those bits at
// the start of every frame, in place of the ones it would have built from the count.

// The bits for a time at a rate, as ltc.js builds them, with some flipped by hand. When honest is true
// the polarity bit is put right after the flips, as an encoder would; when false it is left as it falls.
function waveBits(L, tc, rateName, flips, honest) {
  const rate = L.RATES[rateName];
  const bits = L.frameBits(tc, rate).slice();
  const pol = rate.count === 25 ? 59 : 27;
  for (const i of flips || []) bits[i] ^= 1;
  if (honest) {
    bits[pol] = 0;
    if (bits.filter((b) => b === 0).length % 2 === 1) bits[pol] = 1;
  }
  return { bits, pol };
}

// n frames of the given bits through ltc.js's encoder. Each sample is +level or -level; with soft on,
// the standard's 25 µs edge (a one-pole low-pass whose 10-90% rise is 25 µs).
function sendBits(L, bits, rateName, sampleRate, frames, o) {
  o = o || {};
  const rate = L.RATES[rateName];
  const e = L.newEncoder(rate, sampleRate, 0, 0);
  e.bits = bits.slice();
  const n = Math.round((frames * sampleRate) / rate.fps);
  const y = new Float32Array(n), frameStarts = [0];
  let frame = e.frame;
  for (let i = 0; i < n; i++) {
    y[i] = L.encodeSample(e);
    if (e.frame !== frame) { frame = e.frame; e.bits = bits.slice(); frameStarts.push(i + 1); }
  }
  const gain = (o.invert ? -1 : 1) * (o.level == null ? 1 : o.level);
  if (o.soft) {
    const k = 1 - Math.exp(-2.2 / (25e-6 * sampleRate));
    let z = y[0];
    for (let i = 0; i < n; i++) y[i] = (z += k * (y[i] - z));
  }
  for (let i = 0; i < n; i++) y[i] *= gain;
  return { y, frameStarts };
}

// Where the wave crosses zero, how many times a second, and what that sounds like: a square wave flips
// twice a cycle, so the pitch is half the flips. Also which way the wave points at each frame's start.
function measure(y, sampleRate, frameStarts) {
  let flips = 0, last = Math.sign(y[0]) || 1;
  for (let i = 1; i < y.length; i++) {
    const s = y[i] >= 0 ? 1 : -1;
    if (s !== last) { flips++; last = s; }
  }
  const seconds = y.length / sampleRate;
  const starts = (frameStarts || []).filter((i) => i < y.length).map((i) => (y[i] >= 0 ? '+' : '-'));
  return { flipsPerSecond: flips / seconds, pitch: flips / seconds / 2, starts };
}

// The reader: GoButton's, told nothing. The times it names, in order.
function readBack(L, y, sampleRate) {
  const d = L.newDecoder(sampleRate);
  return L.decode(d, y).map((f) => ({ at: f.at, text: L.text(f), rate: f.rate, drop: f.drop }));
}

// One call for the page: bits, wave, measure and reading.
function waveStop(L, s) {
  const tc = L.parse(s.time || '01:00:00:00');
  const { bits, pol } = s.bits ? { bits: s.bits, pol: -1 } : waveBits(L, tc, s.rate, s.flips, s.honest !== false);
  const sent = sendBits(L, bits, s.rate, s.sampleRate, s.frames || 6, s);
  const m = measure(sent.y, s.sampleRate, sent.frameStarts);
  const read = readBack(L, sent.y, s.sampleRate);
  const zeros = bits.filter((b) => b === 0).length;
  return { bits, pol, zeros, ones: 80 - zeros, y: sent.y, frameStarts: sent.frameStarts, ...m, read };
}

if (typeof module === 'object' && module.exports) module.exports = { waveBits, sendBits, measure, readBack, waveStop };
