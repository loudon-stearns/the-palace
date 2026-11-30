// build-core.js — what the Build stop measures, in one place so build-check.mjs can run it in Node and the
// page in the browser. It drives ltc.js's own encoder and reader; the only thing written here about LTC
// is a deliberately broken copy of encodeSample (encodeSampleTiny), so the page can show what one changed
// constant does. Works in Node (module.exports) and in a page (globals).
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory();
  else Object.assign(root, factory());
})(typeof self !== 'undefined' ? self : this, function () {
  const BLOCK = 1000;
  function blockSums(y, block) {
    block = block || BLOCK;
    const out = [];
    for (let a = 0; a < y.length; a += block) {
      let s = 0; const b = Math.min(y.length, a + block);
      for (let i = a; i < b; i++) s += (i - a + 1) * (y[i] + 2);
      out.push(s);
    }
    return out;
  }
  // ltc.js's encoder run the way one of the lifter's RUNS describes (the same arguments ltc-cli got)
  function encodeRun(L, r, opts) {
    opts = opts || {};
    const rate = L.RATES[r.rate];
    const e = L.newEncoder(rate, r.sr, r.start, 0);
    e.speed = r.speed || 1;
    if (r.from) e.from = { frame: r.from[0], phase: r.from[1] };
    if (r.to) e.to = { frame: r.to[0], phase: r.to[1] };
    const y = new Float32Array(r.n);
    const step = opts.tiny === undefined ? (ee) => L.encodeSample(ee) : (ee) => encodeSampleTiny(L, ee, opts.tiny);
    for (let i = 0; i < r.n; i++) {
      if (r.nudge && i === r.nudge[0]) L.nudgeEncoder(e, r.nudge[1], r.nudge[2]);
      y[i] = step(e);
    }
    return { y, end: [e.frame, e.phase, e.level] };
  }
  // ltc.js encodeSample copied, with TINY as a parameter: the one copy here that is not the specification,
  // kept only to show what the constant is for. ltc.js's own is 1e-9.
  function encodeSampleTiny(L, e, TINY) {
    const step = (80 * e.rate.fps * e.speed) / e.sampleRate;
    const before = e.phase + TINY;
    const bit = Math.floor(before);
    if (before - step < bit) e.level = -e.level;
    const half = bit + 0.5;
    if (e.bits[bit] === 1 && before >= half && before - step < half) e.level = -e.level;
    const p = e.phase + TINY;
    const reached = e.frame > e.from.frame || (e.frame === e.from.frame && p >= e.from.phase);
    const ended = e.frame > e.to.frame || (e.frame === e.to.frame && p >= e.to.phase);
    const out = e.run && e.frame >= 0 && reached && !ended ? e.level : 0;
    e.phase += step;
    if (e.phase + TINY >= 80) { e.phase = Math.max(0, e.phase - 80); e.frame += 1; e.bits = L.frameBits(L.fromFrames(e.frame, e.rate), e.rate); }
    return out;
  }
  // hold a run of ltc.js to the C++ record: which blocks agree, the first that does not, and the end states
  function compare(L, rec, opts) {
    const mine = encodeRun(L, rec, opts);
    const sums = blockSums(mine.y);
    const blocks = sums.map((s, i) => s === rec.sums[i]);
    const firstBad = blocks.indexOf(false);
    let firstSample = -1;
    if (firstBad >= 0 && !opts) firstSample = firstBad * BLOCK;   // the block is enough for the page's strip
    const endC = rec.end.split(/\s+/).map(Number);
    const endSame = endC.length === 3 && endC.every((v, i) => Math.abs(v - mine.end[i]) < 1e-9);
    return { blocks, agree: blocks.every(Boolean) && endSame, firstBad, firstSample, end: mine.end, endC, endSame, head: Array.from(mine.y.subarray(0, 600), Math.round), headSame: rec.head.every((v, i) => v === Math.round(mine.y[i])) };
  }
  // the first sample where ltc.js with a changed TINY leaves ltc.js, in one run
  function firstDrift(L, r, tiny) {
    const a = encodeRun(L, r).y, b = encodeRun(L, r, { tiny }).y;
    for (let i = 0; i < a.length; i++) if (a[i] !== b[i]) return i;
    return -1;
  }

  // ---- move by, not to ----
  // Two encoders at the same rate: the host's own count (where the playhead really is) and the device's,
  // which starts `behindBits` behind. At `atSample` the host reads both; `delayMs` later its message lands.
  // SET says "be where I read the host"; NUDGE says "move by the difference I read". The error after is
  // measured in bits of the device's count against the host's.
  function lateMessage(L, o) {
    const rate = L.RATES[o.rate || '30'], sr = o.sr || 48000;
    const host = L.newEncoder(rate, sr, 108000, 0);
    const dev = L.newEncoder(rate, sr, 108000, 0);
    L.nudgeEncoder(dev, -1, 80 - (o.behindBits || 0));   // behind by so many bits
    const pos = (e) => e.frame * 80 + e.phase;
    const at = o.atSample || 10000, land = at + Math.round((o.delayMs || 0) * sr / 1000), n = land + 10000;
    let readHost = 0, readDev = 0;
    for (let i = 0; i < n; i++) {
      if (i === at) { readHost = pos(host); readDev = pos(dev); }
      if (i === land) {
        if (o.mode === 'set') { const f = Math.floor(readHost / 80); L.setEncoder(dev, f, readHost - f * 80); }
        else if (o.mode === 'nudge') { const d = readHost - readDev; const f = Math.floor(d / 80); L.nudgeEncoder(dev, f, d - f * 80); }
      }
      L.encodeSample(host); L.encodeSample(dev);
    }
    return { errorBits: pos(host) - pos(dev), delayBits: (o.delayMs || 0) / 1000 * rate.fps * 80 };
  }
  // The device is `offBits` behind the host and corrects at `atSample` either by a move (nudge by the bits) or
  // by a trim (speed up by `trim` until the bits are made up). GoButton's reader listens: how many frames it
  // names in `seconds`, and whether every frame follows the one before.
  function tearOrTrim(L, o) {
    const rate = L.RATES[o.rate || '30'], sr = o.sr || 48000, seconds = o.seconds || 3;
    const e = L.newEncoder(rate, sr, 108000, 0);
    const n = Math.round(seconds * sr), at = o.atSample || Math.round(sr * 1.02);
    let owed = o.offBits || 0, trimming = false;
    const y = new Float32Array(n);
    for (let i = 0; i < n; i++) {
      if (i === at && owed) {
        if (o.mode === 'move') { L.nudgeEncoder(e, 0, owed); owed = 0; }
        else if (o.mode === 'trim') { e.speed = 1 + (o.trim || 0.001); trimming = true; }
      }
      if (trimming) {
        owed -= (80 * rate.fps / sr) * (o.trim || 0.001);   // the extra bits this sample made up
        if (owed <= 0) { e.speed = 1; trimming = false; owed = 0; }
      }
      y[i] = L.encodeSample(e);
    }
    const frames = L.decode(L.newDecoder(sr), y);
    let breaks = 0, lostAt = [], wrong = [];
    const first = 108000, last = first + Math.ceil(seconds * rate.fps) + 2;
    for (let i = 0; i < frames.length; i++) {
      const b = L.toFrames(frames[i], rate);
      if (b < first || b > last) wrong.push(L.text(frames[i]));
      if (i > 0 && b !== L.toFrames(frames[i - 1], rate) + 1) { breaks++; lostAt.push(L.text(frames[i - 1]) + ' → ' + L.text(frames[i])); }
    }
    return { y, frames: frames.length, breaks, lostAt, wrong, trimSamples: o.mode === 'trim' ? Math.round((o.offBits || 0) / ((80 * rate.fps / sr) * (o.trim || 0.001))) : 0 };
  }

  // ---- write a reader ----
  // A student's reader is a function body: (samples, sampleRate) → [{h,m,s,f}]. It is run on a clean second
  // of 30 fps and on three plain damages made here, and scored against what was sent.
  function readerTapes(L, sr) {
    sr = sr || 48000;
    const rate = L.RATES['30'];
    const make = (speed) => L.encode(Object.assign(L.newEncoder(rate, sr, 108000, 0), { speed }), sr);
    // what was sent: every frame whose eighty bits end inside the second (the last one begun does not)
    const sent = (speed) => { const n = Math.floor(rate.fps * speed); const t = []; for (let k = 0; k < n; k++) t.push(L.text(L.fromFrames(108000 + k, rate))); return t; };
    const clean = make(1);
    let seed = 7; const rnd = () => { seed = (seed * 1103515245 + 12345) & 0x7fffffff; return seed / 0x7fffffff - 0.5; };
    // softened edges (a 25 µs rise is 1.2 samples at 48 kHz; this is slower, like a long cable) and noise about 10 dB down
    const soft = new Float32Array(sr); let v = 0; for (let i = 0; i < sr; i++) { v += (clean[i] - v) * 0.2; soft[i] = v * 0.5 + rnd() * 0.3; }
    const inverted = clean.map((x) => -x * 0.03);
    return [
      { name: 'clean', y: clean, truth: sent(1) },
      { name: 'soft edges and noise', y: soft, truth: sent(1) },
      { name: 'upside down, 30 dB down', y: inverted, truth: sent(1) },
      { name: '40 % fast', y: make(1.4), truth: sent(1.4) },
    ];
  }
  function scoreReader(read, tape) {
    let named = [], error = null;
    try { named = (read(tape.y, 48000) || []).map((t) => (t && typeof t.text === 'string') ? t.text : fmt(t)); } catch (e) { error = String(e && e.message || e); }
    const wrong = named.filter((t) => !tape.truth.includes(t)).length;
    const right = new Set(named.filter((t) => tape.truth.includes(t))).size;   // each frame counts once
    const twice = named.length - wrong - right;
    return { name: tape.name, named: named.length, right, wrong, twice, of: tape.truth.length, error, pass: !error && wrong === 0 && twice === 0 && right >= tape.truth.length - 2 };
  }
  function fmt(t) { const p = (n) => String(n | 0).padStart(2, '0'); return t ? p(t.h) + ':' + p(t.m) + ':' + p(t.s) + ':' + p(t.f) : '?'; }
  // the starter the student is handed: the plainest reader, which reads the clean tape and nothing else
  const STARTER = [
    '// samples: Float32Array; sampleRate: number. Return the frames you read, each {h, m, s, f}.',
    '// This one times the gaps between zero crossings and sorts them short or long against a FIXED bit:',
    '// 30 fps at 48 kHz, 20 samples a bit. It reads the clean tape. Make it read the other three.',
    'const bitLen = sampleRate / 2400;              // try: measure it as you go (ltc.js keeps a running bit)',
    'const frames = [], bits = [];',
    'let last = Math.sign(samples[0]) || 1, count = 0, half = false;',
    'const SYNC = "0011111111111101";',
    'for (let i = 0; i < samples.length; i++) {',
    '  const s = Math.sign(samples[i]) || last;     // try: a threshold band, so noise near zero is not a crossing',
    '  count++;',
    '  if (s === last) continue;',
    '  last = s;',
    '  const pulse = count; count = 0;',
    '  let bit = -1;                                 // a short pulse is half a 1; a long one is a 0',
    '  if (pulse < bitLen * 0.75) { if (half) { bit = 1; half = false; } else half = true; }',
    '  else { bit = 0; half = false; }',
    '  if (bit < 0) continue;                        // the first half of a 1: no bit yet',
    '  bits.push(bit);',
    '  if (bits.length >= 80 && bits.slice(-16).join("") === SYNC) {',
    '    const w = bits.slice(-80), d = (a, n) => { let v = 0; for (let k = 0; k < n; k++) v += w[a + k] << k; return v; };',
    '    frames.push({ h: d(56, 2) * 10 + d(48, 4), m: d(40, 3) * 10 + d(32, 4), s: d(24, 3) * 10 + d(16, 4), f: d(8, 2) * 10 + d(0, 4) });',
    '  }',
    '}',
    'return frames;',
  ].join('\n');
  function compileReader(code) { return new Function('samples', 'sampleRate', code); }

  return { BLOCK, blockSums, encodeRun, compare, firstDrift, lateMessage, tearOrTrim, readerTapes, scoreReader, STARTER, compileReader, fmt };
});
