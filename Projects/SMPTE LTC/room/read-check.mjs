// Runs the Read stop's claims in Node, through the same core and the same ltc.js the page runs, and fails
// if a number the page's words rest on moves. Run:  node "Projects/SMPTE LTC/room/read-check.mjs"
import path from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
const here = path.dirname(fileURLToPath(import.meta.url));
const require = createRequire(import.meta.url);
const L = require(path.join(here, '..', 'SMPTE LTC — rich — ltc.js'));
const R = require(path.join(here, 'read-core.js'));
const SR = 48000, F0 = L.toFrames(L.parse('01:00:00:00'), L.RATES['30']);
let bad = 0;
const run = (o) => R.readStop(L, { sampleRate: SR, rate: '30', startFrame: F0, ...o });
function claim(words, ok, got) { console.log(`${ok ? '✓' : '✗'} ${words}${got !== undefined ? '  (' + got + ')' : ''}`); if (!ok) bad++; }
const sentAt = (r, f) => L.text(L.fromFrames(r.starts.filter((s) => s.i < f.at).pop().frame, L.RATES['30']));

// the trace is honest: every bit it says was heard is the bit that landed in ltc.js's register,
// and every frame it reports is one ltc.js's own decode() names at the same sample
for (const [name, o] of [['from an edge', {}], ['from the middle of a 1', { startPhase: 48.5 }], ['partway in', { startPhase: 30.3 }], ['slowed 16 times', { speed: 1 / 16, frames: 3 }]]) {
  const r = run({ frames: 5, ...o });
  const off = r.events.filter((e) => e.bit !== null && e.register[79] !== e.bit).length;
  const plain = L.decode(L.newDecoder(SR), r.y).map((f) => f.at + ' ' + L.text(f)).join(',');
  claim(`${name}: the trace's bits are the register's, its frames are decode()'s`, off === 0 && plain === r.frames.map((f) => f.at + ' ' + f.text).join(','), off + ' off');
}
// step 1: crossings
const e = run({ frames: 3 });
const pulses = e.events.slice(1, 60).map((x) => x.pulse);
claim('at 30 fps and 48 kHz, a 0 is a 20-sample pulse and a 1 two of 10', pulses.every((p) => p === 20 || p === 10) && e.events.some((x) => x.kind === 'one'), [...new Set(pulses)].join(','));
claim('the first pulse is taken for a whole bit', e.events[0].kind === 'first' && e.events[0].after === e.events[0].pulse);
const s17 = run({ frames: 3, startFrame: F0 + 17 });
const k17 = s17.events.findIndex((x) => x.kind === 'reset');
claim('from 01:00:00:17 the halves of its first 1s are heard as 0s, until the first real 0 resets the measure', k17 > 1 && s17.events.slice(1, k17).every((x) => x.kind === 'zero' && x.pulse <= 11) && s17.events[k17 + 1].fresh === 1, s17.events.slice(0, k17 + 1).map((x) => x.pulse + (x.bit === null ? '' : '=' + x.bit)).join(' '));
claim('...and the first frame it reads from there is right', s17.frames[0].text === '01:00:00:18', s17.frames[0].text);
// step 2: short and long
const one = run({ frames: 2, startPhase: 48.5 });
claim('begun in the middle of a 1: the measure starts at 11, and the next whole bit, 20, throws it out', one.events[0].pulse === 11 && one.events[1].kind === 'reset' && one.events[1].pulse === 20, one.events.slice(0, 3).map((x) => x.kind + ':' + x.pulse).join(' '));
const slow = run({ frames: 3, speed: 1 / 16 });
claim('sixteen times slower it still reads: the measure follows the tape', slow.frames.length > 0 && slow.frames[0].text === '01:00:00:01', slow.frames.map((f) => f.text).join(','));
// step 3: the register
const syncs = e.events.filter((x) => x.sync);
claim('the first sync word arrives with 79 bits heard, and is not read', syncs[0].fresh === 79 && !syncs[0].frame, syncs[0].fresh);
claim('the second is read: the frame before it is whole', !!syncs[1].frame && syncs[1].frame.text === '01:00:00:01', syncs[1].frame && syncs[1].frame.text);
// step 4: a frame late
const late = run({ frames: 5 });
claim('the first frame of the sound is never read', late.frames[0].text === '01:00:00:01');
claim('every frame is named at its own end, and the time now is the next', late.frames.every((f) => L.text(L.nextFrame(L.parse(f.text), 30, false)) === f.now && Math.abs(f.at - ((L.toFrames(L.parse(f.text), L.RATES['30']) - F0 + 1) * SR / 30)) <= 1));
const mid = run({ frames: 5, startPhase: 30.3 });
claim('begun partway in, the first name comes 54 ms after the sound', Math.abs(mid.frames[0].at / SR * 1000 - 54) < 0.5, (mid.frames[0].at / SR * 1000).toFixed(1) + ' ms');
// step 5: wrong, and checked
const scen = {
  one: (n, b) => { if (n === F0 + 5) b[1] ^= 1; },
  two: (n, b) => { if (n === F0 + 5) { b[1] ^= 1; b[2] ^= 1; } },
  both: (n, b) => { if (n === F0 + 5) { b[1] ^= 1; b[2] ^= 1; } if (n === F0 + 6) { b[1] ^= 1; b[4] ^= 1; } },
};
const tally = (k, need) => {
  const r = run({ frames: 10, tamper: scen[k] });
  const wrong = r.frames.filter((f) => sentAt(r, f) !== f.text);
  return { r, wrong, passed: wrong.filter((f) => f.passed), trusted: wrong.filter((f) => f.passed && f.run >= need) };
};
const t1 = tally('one', 1), t2 = tally('two', 1), t3 = tally('both', 1), t3b = tally('both', 2);
claim('one bit flipped: frame 05 reads as 07, its 0s odd, thrown out', t1.wrong.length === 1 && t1.wrong[0].text === '01:00:00:07' && !t1.wrong[0].even && !t1.passed.length);
claim('two bits: 05 reads as 03, 0s even, does not follow 04, thrown out', t2.wrong.length === 1 && t2.wrong[0].text === '01:00:00:03' && t2.wrong[0].even && !t2.passed.length);
claim('two frames wrong in a row: 04 follows 03 and passes both checks, wrong', t3.wrong.length === 2 && t3.passed.length === 1 && t3.passed[0].text === '01:00:00:04', t3.passed.map((f) => f.text).join(','));
claim('...it is the first checked frame in a row: a desk that waits for two never takes it', t3.trusted.length === 1 && t3b.trusted.length === 0);
claim('a frame thrown out costs the good frame after it too', t1.r.frames.find((f) => f.text === '01:00:00:06' && !f.passed) !== undefined);
console.log(bad ? `\n${bad} claim(s) failed` : '\nevery claim the Read stop makes holds');
process.exit(bad ? 1 : 0);
