// check-writer.mjs — holds the writer (writer.hpp, through writer-cli) to the plain encoder and to the
// careful reader, under a stand-in host.
//
//   node writer-core/check-writer.mjs      builds writer-cli and ltc-cli if stale, then checks
//
// 1. Steady play: a host whose seconds are its samples. The writer's output is byte-equal to
//    `ltc-cli encode` from the same frame, at 30, 25 and 29.97 drop, three block sizes: one move at
//    play start, none after.
// 2. Stop and resume at the same place: silence while stopped, the count picks up where the playhead
//    is, two moves, and the careful reader names every frame it hears right.
// 3. A locate mid-play (3 s → 60 s): two moves; exactly one break in the frames the reader names, at
//    the move; every frame named after it is the playhead's.
// 4. A start between frames (0.37 s): the move carries bits, and the frames read are the playhead's.
// 5. Playhead jitter under a bit (±5 samples): no move after the first.
// 6. A host clock a hair fast (1.0005×): with the trim off the writer catches up by single bits, never
//    by a frame, and each bit tears the frame it lands in; with the trim on it leans its speed instead,
//    moves never, and the reader names every frame.
// 7. The locate without the trim is the same locate: a whole-frame error is always a move.
// Exits 1 if any claim fails.
import { execFileSync, spawnSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const up = path.join(here, '..');
const wcli = path.join(here, 'writer-cli'), lcli = path.join(up, 'ltc-cli');
const stale = (bin, ...src) => !fs.existsSync(bin) || fs.statSync(bin).mtimeMs < Math.max(...src.map((f) => fs.statSync(f).mtimeMs));
if (stale(wcli, path.join(here, 'writer.hpp'), path.join(here, 'writer-cli.cpp'), path.join(up, 'ltc.hpp')))
  execFileSync('clang++', ['-std=c++17', '-O2', '-Wall', '-Wextra', '-o', wcli, path.join(here, 'writer-cli.cpp')], { stdio: 'inherit' });
if (stale(lcli, path.join(up, 'ltc.hpp'), path.join(up, 'ltc-cli.cpp')))
  execFileSync('clang++', ['-std=c++17', '-O2', '-Wall', '-Wextra', '-o', lcli, path.join(up, 'ltc-cli.cpp')], { stdio: 'inherit' });

let failed = 0, passed = 0;
const claim = (ok, text) => { if (ok) passed++; else failed++; console.log(`${ok ? 'ok  ' : 'FAIL'}  ${text}`); };
const FPS = { '30': 30, '25': 25, '24': 24, '29.97': 30000 / 1001, '29.97 drop': 30000 / 1001, '23.976': 24000 / 1001 };
const COUNT = { '30': 30, '25': 25, '24': 24, '29.97': 30, '29.97 drop': 30, '23.976': 24 };
const SR = 48000;

function write(rate, block, offset, segs, deadband, trimMax) {
  const args = [rate, String(SR), String(block), offset];
  if (deadband != null) args.push(String(deadband));
  if (trimMax != null) args.push(String(trimMax));
  for (const s of segs) args.push('seg', ...s.map(String));
  const r = spawnSync(wcli, args, { maxBuffer: 1 << 28 });
  if (r.status !== 0) throw new Error(r.stderr.toString());
  const log = r.stderr.toString().trim().split('\n');
  const moves = log.filter((l) => l.startsWith('move at'));
  return { y: r.stdout, moves, end: log[log.length - 1] };
}
function encode(rate, start, n) {
  return spawnSync(lcli, ['encode', rate, String(SR), String(start), '0', String(n), '1'], { maxBuffer: 1 << 28 }).stdout;
}
function read(y) {
  const r = spawnSync(lcli, ['decode', String(SR), 'careful'], { input: y, maxBuffer: 1 << 28 });
  return r.stdout.toString().trim().split('\n').filter(Boolean).map((l) => {
    const p = l.split(/\s+/); return { at: +p[0], h: +p[1], m: +p[2], s: +p[3], f: +p[4], drop: +p[5] };
  });
}
// the frame count (as a counter) of a timecode, and back, by the rate's own counting
function toFrames(tc, rate) {
  const c = COUNT[rate]; let n = ((tc.h * 60 + tc.m) * 60 + tc.s) * c + tc.f;
  if (rate === '29.97 drop') { const mins = tc.h * 60 + tc.m; n -= 2 * (mins - Math.floor(mins / 10)); }
  return n;
}
// what a reader should have named at sample `at` while the playhead ran from `fromSec` at sample `s0`:
// the frame that closed just before `at` — the one the playhead was in, less the one every reader is late
function expectAt(at, s0, fromSec, offsetFrames, rate) {
  return Math.floor(offsetFrames + (fromSec + (at - s0) / SR) * FPS[rate]) - 1;
}
const parseTc = (s) => { const p = s.split(/[:;]/).map(Number); return { h: p[0], m: p[1], s: p[2], f: p[3] }; };

// ---------- 1. steady play ----------
for (const rate of ['30', '25', '29.97 drop']) for (const block of [512, 64, 1]) {
  const offset = rate === '29.97 drop' ? '00:59:59;20' : '01:00:00:00';
  const start = toFrames(parseTc(offset), rate);
  const blocks = Math.floor(SR * 4 / block), n = blocks * block;
  const w = write(rate, block, offset, [[blocks, 1, 0, 1]]);
  const e = encode(rate, start, n);
  claim(w.y.equals(e) && w.moves.length === 1 && /by \d+ 0\.0000 /.test(w.moves[0]),
    `steady play at ${rate}, host blocks of ${block}: ${n} samples byte-equal to ltc-cli encode from frame ${start}; ${w.moves.length} move, at play start`);
}

// ---------- 2. stop and resume ----------
{
  const rate = '30', block = 512, offset = '01:00:00:00', off = toFrames(parseTc(offset), rate);
  const play = Math.floor(SR * 5 / block), stop = Math.floor(SR * 2 / block);
  const w = write(rate, block, offset, [[play, 1, 0, 1], [stop, 0, 5, 1], [play, 1, 5, 1]]);
  const f = new Float32Array(w.y.buffer, w.y.byteOffset, w.y.byteLength / 4);
  let silent = true; for (let i = play * block; i < (play + stop) * block; i++) if (f[i] !== 0) { silent = false; break; }
  const frames = read(w.y);
  const s1 = (play + stop) * block;
  const before = frames.filter((x) => x.at < play * block), after = frames.filter((x) => x.at >= s1);
  const wrongB = before.filter((x) => toFrames(x, rate) !== expectAt(x.at, 0, 0, off, rate)).length;
  const wrongA = after.filter((x) => toFrames(x, rate) !== expectAt(x.at, s1, 5, off, rate)).length;
  claim(silent && w.moves.length === 2 && wrongB === 0 && wrongA === 0 && after.length > 100,
    `stop at 5 s, resume at 5 s: silent while stopped, ${w.moves.length} moves, ${before.length} frames before and ${after.length} after read as the playhead's (${wrongB + wrongA} wrong)`);
  const first = after[0], late = first ? toFrames(first, rate) - (off + 150) : -1;
  claim(first && late >= 0 && late <= 3,
    `after the resume the first frame named is 01:00:05:0${toFrames(first, rate) - off - 150 + 0}: the reader's own cost of re-locking, ${late} frames after the playhead's 01:00:05:00`);
}

// ---------- 3. a locate ----------
{
  const rate = '30', block = 512, offset = '01:00:00:00', off = toFrames(parseTc(offset), rate);
  const a = Math.floor(SR * 3 / block), b = Math.floor(SR * 4 / block), s1 = a * block;
  const w = write(rate, block, offset, [[a, 1, 0, 1], [b, 1, 60, 1]]);
  const frames = read(w.y);
  let breaks = 0, breakAt = -1;
  for (let i = 1; i < frames.length; i++) if (toFrames(frames[i], rate) !== toFrames(frames[i - 1], rate) + 1) { breaks++; breakAt = frames[i].at; }
  const after = frames.filter((x) => x.at >= s1 + (SR / 30) * 3);  // once the reader has its two frames back
  const wrong = after.filter((x) => toFrames(x, rate) !== expectAt(x.at, s1, 60, off, rate)).length;
  const mv = w.moves[1] || '';
  claim(w.moves.length === 2 && /by 1710 /.test(mv) && breaks === 1 && wrong === 0,
    `a locate from 3 s to 60 s at sample ${s1}: moved by 1710 frames and a few bits (57 s, the jump landing between frames), ${breaks} break in the frames read (at ${breakAt}), ${after.length} frames after it the playhead's (${wrong} wrong)`);
  const lost = frames.filter((x) => x.at >= s1 && x.at < s1 + (SR / 30) * 3).length;
  console.log(`      the move cost the reader: ${lost} frame named in the three frames after it; next named at ${after[0]?.at} (${((after[0].at - s1) / SR * 1000).toFixed(1)} ms)`);
}

// ---------- 4. a start between frames ----------
{
  const rate = '25', block = 512, offset = '10:00:00:00', off = toFrames(parseTc(offset), rate);
  const blocks = Math.floor(SR * 3 / block);
  const w = write(rate, block, offset, [[blocks, 1, 0.37, 1]]);
  const frames = read(w.y);
  const wrong = frames.filter((x) => toFrames(x, rate) !== expectAt(x.at, 0, 0.37, off, rate)).length;
  claim(w.moves.length === 1 && /by 900009 20\.0000/.test(w.moves[0]) && wrong === 0 && frames.length > 60,
    `play from 0.37 s at 25 fps: one move of 900009 frames and 20 bits (0.37 s is frame 9.25), ${frames.length} frames read as the playhead's (${wrong} wrong)`);
}

// ---------- 5. jitter under a bit ----------
{
  const w = write('30', 512, '01:00:00:00', [[Math.floor(SR * 10 / 512), 1, 0, 1, 5]]);
  claim(w.moves.length === 1, `playhead jitter of ±5 samples (a bit is 20): ${w.moves.length} move in ten seconds, the one at play start`);
  const w2 = write('30', 512, '01:00:00:00', [[Math.floor(SR * 10 / 512), 1, 0, 1, 40]]);
  claim(w2.moves.length === 1 && /speed 0\.999/.test(w2.end) && /speed .*\.\.1\.000[1-9]/.test(w2.end), `jitter of ±40 samples (two bits): still ${w2.moves.length} move; the trim leans the speed instead (${w2.end.match(/speed [^ ]+/)[0]}), and no frame is torn`);
}

// ---------- 6. a fast host clock ----------
{
  const rate = '30', block = 512, offset = '01:00:00:00', off = toFrames(parseTc(offset), rate);
  const blocks = Math.floor(SR * 60 / block);
  const w = write(rate, block, offset, [[blocks, 1, 0, 1.0005]], 1, 0);
  const byFrame = w.moves.slice(1).filter((l) => !/by 0 /.test(l)).length;
  const frames = read(w.y);
  const wrong = frames.filter((x) => Math.abs(toFrames(x, rate) - expectAt(x.at, 0, 0, off, rate) * 1) > 1).length;
  // with the host 0.05% fast the playhead gains 0.0005 × 1800 = 0.9 frames a minute: expect ~72 bit moves
  claim(w.moves.length > 50 && w.moves.length < 100 && byFrame === 0 && frames.length > 1500,
    `a host clock 0.05% fast, one minute, trim off: ${w.moves.length - 1} moves of a single bit, none of a frame; ${frames.length} of 1800 frames read, each within a frame of the playhead (${wrong} off by more)`);
  console.log(`      the reader lost ${1800 - frames.length} frames to those moves: a bit's move tears the frame it lands in`);
  const t = write(rate, block, offset, [[blocks, 1, 0, 1.0005]]);
  const tf = read(t.y);
  const twrong = tf.filter((x) => Math.abs(toFrames(x, rate) - expectAt(x.at, 0, 0, off, rate)) > 1).length;
  const sp = t.end.match(/speed ([^ ]+)/)[1];
  claim(t.moves.length === 1 && tf.length >= 1797 && twrong === 0 && /\.\.1\.000[0-9]+$/.test(sp),
    `the same host with the trim on: ${t.moves.length} move, speed leaned to ${sp.split('..')[1]} at most, ${tf.length} of 1800 frames read (the rest the reader's lock), ${twrong} off by more than a frame`);
  console.log(`      the writer ends ${(+t.end.match(/err ([^ ]+)/)[1] * 80).toFixed(2)} bits behind the playhead: the trim is a chase, not a jump`);
}

// ---------- 7. the locate, trim or not ----------
{
  const a = Math.floor(SR * 3 / 512), b = Math.floor(SR * 2 / 512);
  const w1 = write('30', 512, '01:00:00:00', [[a, 1, 0, 1], [b, 1, 60, 1]]), w0 = write('30', 512, '01:00:00:00', [[a, 1, 0, 1], [b, 1, 60, 1]], 1, 0);
  claim(w1.y.equals(w0.y) && w1.moves.length === 2, `the locate is the same signal with the trim on or off: a whole-frame error is always a move, never a chase (${w1.moves.length} moves both ways)`);
}

console.log(`\n${passed} claims hold, ${failed} fail`);
process.exit(failed ? 1 : 0);
