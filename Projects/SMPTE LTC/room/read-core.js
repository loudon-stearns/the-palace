// The Read stop's core: GoButton's reader, watched. Pure: give it the LTC library and some samples, and it
// runs ltc.js's own decodeSample over them, one sample at a time, and writes down what the reader did at
// every flip — how long the pulse was, what it took it for, the measure of a bit before and after, the
// eighty bits in its register, and the frame when one came. The page runs it in the browser; read-check.mjs
// runs the same text in Node.
//
// Nothing about reading is written here. The trace only looks at the decoder's state before and after
// each sample, and sorts the pulse by the same rules ltc.js uses; read-check.mjs confirms that every bit
// the trace says was heard is the bit that landed in the register.
//
// The one thing this file adds is the room's two checks (checkFrames), which GoButton's reader does not
// make: every frame holds an even count of 0s, and every frame is the one after the frame before. They
// are the careful reader's third change (hostile/careful-reader.mjs), set beside the reader, not in it.

// Timecode from GoButton's encoder, from a frame number, for so many frames. tamper(frameNumber, bits)
// may change a frame's bits just as the encoder starts it: the bits of a damaged frame. speed below 1
// is the tape slowed down; startPhase (0 to 80) starts the sound partway into the first frame.
function sendRun(L, o) {
  const rate = L.RATES[o.rate || '30'];
  const e = L.newEncoder(rate, o.sampleRate, o.startFrame || 0, o.startPhase || 0);
  e.speed = o.speed || 1;
  if (o.tamper) o.tamper(e.frame, e.bits);
  const n = Math.round(((o.frames || 4) * o.sampleRate) / (rate.fps * e.speed));
  const y = new Float32Array(n), starts = [{ i: 0, frame: e.frame }];
  let frame = e.frame;
  for (let i = 0; i < n; i++) {
    y[i] = L.encodeSample(e);
    if (e.frame !== frame) {
      frame = e.frame;
      if (o.tamper) o.tamper(e.frame, e.bits);
      starts.push({ i: i + 1, frame });
    }
  }
  return { y, starts, rate };
}

// ltc.js's reader over the samples, watched. Every flip becomes an event:
//   { i, pulse, before, after, kind, bit, fresh, register, frame }
// kind: 'first'  the first pulse, taken for a whole bit to start the measure
//       'reset'  longer than 1 1/2 bits: the measure was wrong, this pulse is the new one
//       'half'   short: the first half of a 1, waiting for its other half
//       'one'    short, and the second half: a 1
//       'zero'   long: a 0
// register and fresh are copied only when a bit was heard; frame only when one was read.
function trace(L, y, sampleRate) {
  const d = L.newDecoder(sampleRate), events = [], frames = [];
  for (let i = 0; i < y.length; i++) {
    const before = { last: d.last, count: d.count, bit: d.bit, half: d.half, fresh: d.fresh };
    const tc = L.decodeSample(d, y[i]);
    const sign = y[i] >= 0 ? 1 : -1;
    if (before.last === 0 || sign === before.last) continue;   // no flip
    const pulse = before.count + 1;
    let kind;
    if (before.bit === 0) kind = 'first';
    else if (pulse > before.bit * 1.5) kind = 'reset';
    else if (pulse < before.bit * 0.75) kind = before.half === 0 ? 'half' : 'one';
    else kind = 'zero';
    const ev = { i, pulse, before: before.bit, after: d.bit, kind, bit: kind === 'one' ? 1 : kind === 'zero' ? 0 : null };
    if (ev.bit !== null) { ev.fresh = d.fresh; ev.register = d.bits.slice(); ev.sync = isSync(L, d.bits); }
    if (tc) {
      ev.frame = { at: i, text: L.text(tc), now: L.text(tc.now), rate: tc.rate, drop: tc.drop, tc: { h: tc.h, m: tc.m, s: tc.s, f: tc.f, drop: tc.drop } };
      ev.frame.zeros = d.bits.filter((b) => b === 0).length;
      frames.push(ev.frame);
    }
    events.push(ev);
  }
  return { events, frames };
}

function isSync(L, bits) {
  for (let i = 0; i < 16; i++) if (bits[64 + i] !== L.SYNC[i]) return false;
  return true;
}

// The room's two checks over the frames the reader named, as the careful reader makes them: a frame is
// passed on only when its 0s are even and it is the one after the frame before. "run" is how many
// checked frames have come in a row, which is what a desk should count (tuning ledger, item 6).
function checkFrames(L, frames) {
  let prev = null, run = 0;
  return frames.map((f) => {
    const even = f.zeros % 2 === 0;
    const follows = !!(even && prev && prev.drop === f.tc.drop && [24, 25, 30].some((n) => L.text(L.nextFrame(prev, n, f.tc.drop)) === f.text));
    prev = even ? f.tc : null;
    run = follows ? run + 1 : 0;
    return Object.assign({}, f, { even, follows, passed: follows, run });
  });
}

// One call for the page: send, read, check.
function readStop(L, o) {
  const sent = sendRun(L, o);
  const t = trace(L, sent.y, o.sampleRate);
  return { y: sent.y, starts: sent.starts, rate: sent.rate, events: t.events, frames: checkFrames(L, t.frames) };
}

if (typeof module === 'object' && module.exports) module.exports = { sendRun, trace, isSync, checkFrames, readStop };
