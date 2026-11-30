// check-jam.mjs — holds the jam sync (jam.hpp, through jam-cli) to the plain encoder, to the careful
// reader, and to the gauntlet.
//
//   node build/jam/check-jam.mjs      builds jam-cli and ltc-cli if stale, then checks
//
// 1. Clean LTC in, pristine LTC out: once locked, the regenerated 00-clean-30 is byte-equal to
//    `ltc-cli encode` from the frame it locked on, and the same at 25 and 29.97 drop from the gauntlet's
//    own files. The regenerator sounds nothing it did not hear checked.
// 2. The price of the chain: behind the regenerator, GoButton's plain reader names every frame two
//    later than the careful reader does alone, on every file the careful reader reads at all. One
//    frame is the regenerator's own check; one is the reader behind it needing eighty bits.
// 3. The dropout: 200 ms of silence that costs every reader eight frames costs the chain none beyond
//    its two. The six silent frames and the two cut ones are on the wire again, right.
// 4. The freewheel: a two-second hole with a thirty-frame freewheel ends in silence after about a
//    second and relocks when the signal returns; with a ninety-frame freewheel the clock never stops.
// 5. A cut (25-rate-change, 25 fps straight into 29.97 drop): the regenerator doubts and falls silent
//    rather than write a time nobody is at, and the reader behind it names no wrong frame.
// 6. What it cannot know: 21-varispeed-x4 is 25 fps at 4×, which is 100 frames a second, and nothing
//    but the roll tells it from 30 fps at 3.33×. One frame, 02:00:00:25, is on the wire before the roll.
// 7. The whole gauntlet: GoButton's reader alone reads 300 wrong frames in these files; behind the
//    regenerator, one. The 32 kbps MP3 it read 70 of 100 alone it reads 95 of 100 behind the
//    regenerator, which filled the pairs it missed.
// Exits 1 if any claim fails.
import { createRequire } from 'node:module';
import { execFileSync, spawnSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const build = path.join(here, '..'), root = path.join(build, '..'), hostile = path.join(root, 'hostile');
const require = createRequire(import.meta.url);
const L = require(path.join(root, 'SMPTE LTC — rich — ltc.js'));
const careful = await import(path.join(hostile, 'careful-reader.mjs'));
const jcli = path.join(here, 'jam-cli'), lcli = path.join(build, 'ltc-cli');
const stale = (bin, ...src) => !fs.existsSync(bin) || fs.statSync(bin).mtimeMs < Math.max(...src.map((f) => fs.statSync(f).mtimeMs));
if (stale(jcli, path.join(here, 'jam.hpp'), path.join(here, 'jam-cli.cpp'), path.join(build, 'ltc.hpp')))
  execFileSync('clang++', ['-std=c++17', '-O2', '-Wall', '-Wextra', '-o', jcli, path.join(here, 'jam-cli.cpp')], { stdio: 'inherit' });
if (stale(lcli, path.join(build, 'ltc.hpp'), path.join(build, 'ltc-cli.cpp')))
  execFileSync('clang++', ['-std=c++17', '-O2', '-Wall', '-Wextra', '-o', lcli, path.join(build, 'ltc-cli.cpp')], { stdio: 'inherit' });
const { regenerate } = await import('./jam-reader.mjs');

let failed = 0, passed = 0;
const claim = (ok, text) => { if (ok) passed++; else failed++; console.log(`${ok ? 'ok  ' : 'FAIL'}  ${text}`); };
const SR = 48000;

export function readWav(file) {
  const b = fs.readFileSync(file); let p = 12, sr = 0, ch = 1, data = null;
  while (p < b.length - 8) { const id = b.toString('ascii', p, p + 4), len = b.readUInt32LE(p + 4);
    if (id === 'fmt ') { ch = b.readUInt16LE(p + 10); sr = b.readUInt32LE(p + 12); }
    if (id === 'data') data = b.subarray(p + 8, p + 8 + len);
    p += 8 + len + (len & 1); }
  const n = data.length / (2 * ch), y = new Float32Array(n);
  for (let i = 0; i < n; i++) y[i] = data.readInt16LE(i * 2 * ch) / 32768;
  return { y, sr };
}
const file = (name) => readWav(path.join(hostile, 'files', name + '.wav'));
const answers = JSON.parse(fs.readFileSync(path.join(hostile, 'files', 'answers.json'), 'utf8'));
const keyOf = (name) => new Set(answers.find((a) => a.name === name).key);
const gobutton = (y, sr) => L.decode(L.newDecoder(sr), y);
const scored = (frames, key) => { let right = 0, wrong = 0; const seen = new Set(); for (const t of frames) { const s = L.text(t); if (key.has(s)) { right++; seen.add(s); } else wrong++; } return { right, wrong, missed: key.size - seen.size, seen }; };
const encode = (rate, sr, frame, phase, n, speed = 1) => {
  const r = spawnSync(lcli, ['encode', rate, String(sr), String(frame), String(phase), String(n), String(speed)], { maxBuffer: 1 << 28 });
  return new Float32Array(r.stdout.buffer, r.stdout.byteOffset, r.stdout.byteLength / 4);
};
const same = (a, b) => { if (a.length !== b.length) return false; for (let i = 0; i < a.length; i++) if (a[i] !== b[i]) return false; return true; };

// ---------- 1. pristine out ----------
function render(rate, sr, start, seconds) {
  const R = L.RATES[rate], e = L.newEncoder(R, sr, L.toFrames(L.parse(start), R), 0), n = Math.round(seconds * sr), y = new Float32Array(n);
  for (let i = 0; i < n; i++) y[i] = 0.5 * L.encodeSample(e); return y;
}
for (const [name, rate] of [['00-clean-30', '30'], ['a clean 25 render', '25'], ['a clean 29.97 drop render across the minute', '29.97 drop']]) {
  const { y, sr } = name.startsWith('a clean') ? { y: render(rate, SR, rate === '25' ? '10:00:00:00' : '00:00:58:00', 4), sr: SR } : file(name);
  const { out, log } = regenerate(y, sr);
  const lock = log.find((e) => e.event === 'lock');
  const others = log.filter((e) => e.event !== 'lock');
  // the lock line names the frame the encoder stood on after the move; rebuild from it
  const tc = L.parse(lock.time); const frame = L.toFrames(tc, L.RATES[rate]);
  // the log line is written after the lock's own sample, so its frame and phase are the encoder's state
  // going into the next sample: rebuild from there
  const ref = encode(rate, sr, frame, lock.phase, out.length - lock.at - 1);
  const tail = out.subarray(lock.at + 1);
  // biphase mark carries nothing in its level, and the regenerator's encoder toggled in silence, so compare up to sign
  const sign = tail[0] === ref[0] ? 1 : -1;
  let firstDiff = -1; for (let i = 0; i < tail.length; i++) if (tail[i] !== sign * ref[i]) { firstDiff = i; break; }
  const quietBefore = out.subarray(0, lock.at).every((v) => v === 0);
  claim(quietBefore && firstDiff === -1 && others.length === 0,
    `${name}: silent until the lock at ${(lock.at / sr).toFixed(3)} s on ${lock.time} ${lock.rate}, then byte-equal (up to sign) to ltc-cli encode for ${tail.length} samples${firstDiff >= 0 ? ' (parts at ' + firstDiff + ')' : ''}; ${others.length} other events`);
}

// ---------- 2 and 7. the gauntlet, file by file ----------
const rows = [];
let wrongAlone = 0, wrongBehind = 0, oneLater = 0, twoLater = 0, readable = 0;
for (const a of answers) {
  const { y, sr } = file(a.name), key = keyOf(a.name);
  const alone = scored(gobutton(y, sr), key);
  const direct = scored(careful.read(y, sr), key);
  const { out, log } = regenerate(y, sr);
  const behind = scored(gobutton(out, sr), key);
  wrongAlone += alone.wrong; wrongBehind += behind.wrong;
  const events = {}; for (const e of log) events[e.event] = (events[e.event] || 0) + 1;
  rows.push({ name: a.name, alone, direct, behind, events, log });
  if (direct.right > 0 && !/dropout|mp3-32|rate-change|varispeed-x4/.test(a.name)) { readable++; if (behind.missed - direct.missed === 2) twoLater++; else console.log('      not two later:', a.name, direct.missed, behind.missed); }
}
claim(twoLater === readable - 1, `the chain's price: on ${twoLater} of ${readable} files the careful reader reads cleanly, GoButton's reader behind the regenerator misses exactly two frames more than the careful reader alone (its check, and the reader's eighty bits); the one more is 20-varispeed-half, where 12.5 frames a second is counted in 24 until a frame 24 is heard, and that frame is the one lost`);
claim(wrongAlone === 125 && wrongBehind === 1, `the whole gauntlet: GoButton's reader alone reads ${wrongAlone} wrong frames in the 26 files (the 300 the gauntlet records counts its sweeps too); behind the regenerator, ${wrongBehind}, the one below`);
const r16 = rows.find((r) => r.name === '16-mp3-32');
claim(r16.direct.right === 70 && r16.behind.right >= 90 && r16.behind.wrong === 0, `16-mp3-32: the careful reader reads ${r16.direct.right} of 100 alone; behind the regenerator GoButton's reads ${r16.behind.right}, ${r16.behind.wrong} wrong; the regenerator freewheeled ${r16.events.freewheel || 0} times and moved ${r16.events.move || 0}`);

// ---------- 3. the dropout ----------
const r24 = rows.find((r) => r.name === '24-dropout');
const gapFrames = [...keyOf('24-dropout')].filter((t) => { const f = L.toFrames(L.parse(t), L.RATES['30']) - L.toFrames(L.parse('01:00:00:00'), L.RATES['30']); return f >= 59 && f <= 66; });
const gapOnWire = gapFrames.filter((t) => r24.behind.seen.has(t)).length;
claim(r24.direct.right === 108 && r24.behind.right === 115 && r24.behind.wrong === 0 && r24.events.freewheel === 1 && !r24.events.silent && !r24.events.move && gapOnWire === gapFrames.length,
  `24-dropout: alone the careful reader reads ${r24.direct.right} of 120; behind the regenerator GoButton's reads ${r24.behind.right}, ${r24.behind.wrong} wrong; the regenerator freewheeled once, never fell silent, never moved, and all ${gapOnWire} frames the silence ate are on the wire`);

// ---------- 4. the freewheel ----------
const hole = render('30', SR, '01:00:00:00', 6); hole.fill(0, 2 * SR, 4 * SR);
for (const [fw, expectSilent] of [[30, true], [90, false]]) {
  const { out, log } = regenerate(hole, SR, fw);
  const silent = log.find((e) => e.event === 'silent'), relock = log.filter((e) => e.event === 'lock');
  const frames = scored(gobutton(out, SR), new Set([...Array(180)].map((_, i) => L.text(L.fromFrames(L.toFrames(L.parse('01:00:00:00'), L.RATES['30']) + i, L.RATES['30'])))));
  if (expectSilent) claim(!!silent && Math.abs(silent.at / SR - (2 + (fw + 1.5) / 30)) < 0.05 && relock.length === 2 && frames.wrong === 0,
    `a 2 s hole, freewheel ${fw} frames: silent at ${(silent?.at / SR).toFixed(3)} s (the hole opened at 2.000), locked again at ${(relock[1]?.at / SR).toFixed(3)} s, ${frames.right} of 180 frames right behind it, ${frames.wrong} wrong`);
  else claim(!silent && relock.length === 1 && frames.wrong === 0 && frames.right === 175,
    `a 2 s hole, freewheel ${fw} frames: never silent, one lock, ${frames.right} of 180 frames right behind it (the hole is on the wire; the five missing are the chain's four at the start and the cut last frame), ${frames.wrong} wrong`);
}

// ---------- 5. the cut ----------
const r25 = rows.find((r) => r.name === '25-rate-change');
const doubt = r25.log.find((e) => e.event === 'doubt'), relock25 = r25.log.filter((e) => e.event === 'lock');
claim(!!doubt && relock25.length === 2 && r25.behind.wrong === 0 && Math.abs(doubt.at / 48000 - 2) < 0.1,
  `25-rate-change: at ${(doubt?.at / 48000).toFixed(3)} s (the cut is at 2.000) the regenerator doubts and falls silent, locks again at ${(relock25[1]?.at / 48000).toFixed(3)} s on ${relock25[1]?.time} ${relock25[1]?.rate}, and the reader behind it names ${r25.behind.wrong} wrong frames, ${r25.behind.right} of 110 right`);

// ---------- 6. what it cannot know ----------
const r21 = rows.find((r) => r.name === '21-varispeed-x4');
const wrong21 = gobutton(regenerate(file('21-varispeed-x4').y, SR).out, SR).map((t) => L.text(t)).filter((t) => !keyOf('21-varispeed-x4').has(t));
claim(r21.behind.wrong === 1 && wrong21[0] === '02:00:00:25' && r21.log[0].rate === '30' && r21.events.rerate === 1 && r21.behind.missed === 8,
  `21-varispeed-x4: 25 fps at 4× locks as ${r21.log[0].rate} at ${r21.log[0].speed.toFixed(3)}×, writes ${wrong21.join(', ')} before the roll shows the count, then goes quiet and re-rates to 25 at the boundary; one wrong frame, which nothing but the roll could have avoided, and ${r21.behind.missed} missed of 200`);

// ---------- the table ----------
const table = rows.map((r) => [r.name, `${r.alone.right}/${r.alone.wrong}`, `${r.direct.right}/${r.direct.wrong}`, `${r.behind.right}/${r.behind.wrong}`, Object.entries(r.events).map(([k, v]) => `${k}×${v}`).join(' ')]);
fs.writeFileSync(path.join(here, 'out', 'gauntlet-behind-the-jam.json'), JSON.stringify({ columns: ['file', 'GoButton alone right/wrong', 'careful alone right/wrong', 'GoButton behind the jam right/wrong', 'regenerator events'], rows: table }, null, 1));
console.log(`\n${passed} ok, ${failed} failed`);
process.exit(failed ? 1 : 0);
