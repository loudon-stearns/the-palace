// Runs the Build stop's claims in Node, through the same core and the same ltc.js the page runs, and fails if a
// number the page's words rest on moves. Run:  node "Projects/SMPTE LTC/room/build-check.mjs"
import path from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
import { sources, record } from './build-lift.mjs';
const here = path.dirname(fileURLToPath(import.meta.url));
const require = createRequire(import.meta.url);
const L = require(path.join(here, '..', 'SMPTE LTC — rich — ltc.js'));
const C = require(path.join(here, 'build-core.js'));
let bad = 0;
function claim(words, ok, got) { console.log(`${ok ? '✓' : '✗'} ${words}${got !== undefined ? '  (' + got + ')' : ''}`); if (!ok) bad++; }

// step 1 and 2: the lifted sources are the real files' lines
const S = sources();
for (const k of Object.keys(S.parts)) claim(`${k} is cut from ltc.js and ltc.hpp (and the codebox, if beside)`, S.parts[k].js.includes(k) && S.parts[k].cpp.includes(k) && (!S.genFound || S.parts[k].gen.length > 40), S.parts[k].js.split('\n').length + ' / ' + S.parts[k].cpp.split('\n').length + ' / ' + (S.parts[k].gen || '').split('\n').length + ' lines');
claim('all three copies write TINY as 1e-9', S.constants.js.includes('1e-9') && S.constants.cpp.includes('1e-9') && (!S.genFound || S.constants.gen.includes('0.000000001')), [S.constants.js, S.constants.cpp, S.constants.gen].join(' · '));
claim('the C++ encodeSample has every line of the JavaScript one (as statements, not comments)', ['before - step < bit', 'before >= half && before - step < half', 'e.phase + TINY >= 80'].every((l) => S.parts.encodeSample.js.includes(l) && S.parts.encodeSample.cpp.includes(l)));
// step 3: the record, and ltc.js against it
const R = record(L);
claim('the C++ encoder ran 9 times for the record', R.length === 9);
for (const r of R) { const c = C.compare(L, r); claim(`ltc.js agrees with the C++ on every block and the end state: ${r.name}`, c.agree && c.headSame, c.blocks.filter(Boolean).length + ' of ' + c.blocks.length + ', end ' + r.end); }
const d12 = C.firstDrift(L, R[0], 1e-12), d0 = C.firstDrift(L, R[0], 0), d6 = C.firstDrift(L, R[0], 1e-6);
claim('TINY = 1e-12 parts from the C++ inside the first second at 30 fps, 48 kHz', d12 > 0 && d12 < 48000, 'sample ' + d12);
claim('TINY = 0 parts within the first hundred samples', d0 > 0 && d0 < 100, 'sample ' + d0);
claim('TINY = 1e-6 does not part in that second', d6 === -1);
const c12 = C.compare(L, R[0], { tiny: 1e-12 });
claim('…and at 1e-12 the end state is a whole frame off', Math.abs(c12.end[0] - c12.endC[0]) >= 1, c12.end[0] + ' vs ' + c12.endC[0]);
// step 4: move by, not to
const late = (mode, ms) => C.lateMessage(L, { mode, delayMs: ms, behindBits: 3 });
claim('left alone, the device stays 3 bits behind', Math.abs(late('none', 15).errorBits - 3) < 1e-6);
claim('"be at" with a 15 ms late message leaves it off by the delay: 36 bits', Math.abs(late('set', 15).errorBits - 36) < 1e-6, late('set', 15).errorBits.toFixed(3));
claim('"move by" with the same late message leaves it off by nothing', Math.abs(late('nudge', 15).errorBits) < 1e-6, late('nudge', 15).errorBits.toExponential(2));
claim('"move by" is right at 0, 15 and 60 ms alike', [0, 15, 60].every((ms) => Math.abs(late('nudge', ms).errorBits) < 1e-6));
const none = C.tearOrTrim(L, { mode: 'none', offBits: 2 }), move = C.tearOrTrim(L, { mode: 'move', offBits: 2 }), trim = C.tearOrTrim(L, { mode: 'trim', offBits: 2 });
claim('a two-bit move tears a frame and GoButton\'s reader reads it wrong', move.wrong.length === 1 && move.breaks === 2, move.wrong.join(','));
claim('a 0.1 % trim makes up the two bits with no break and no wrong frame', trim.breaks === 0 && trim.wrong.length === 0 && trim.frames >= none.frames);
claim('the trim takes 40000 samples, 0.83 s', trim.trimSamples === 40000, trim.trimSamples);
// step 5: the starter and the three fixes
const tapes = C.readerTapes(L);
const score = (code) => tapes.map((t) => C.scoreReader(C.compileReader(code), t));
const s0 = score(C.STARTER);
claim('the starter reads the clean tape and the upside-down one, no wrong frame', s0[0].pass && s0[2].pass && s0.every((s) => s.wrong === 0), s0.map((s) => s.name + ' ' + (s.pass ? 'pass' : 'fail')).join(', '));
claim('…and fails soft edges with noise, and 40 % fast', !s0[1].pass && !s0[3].pass);
const band = C.STARTER.replace('const s = Math.sign(samples[i]) || last;', 'const s = samples[i] > 0.1 ? 1 : samples[i] < -0.1 ? -1 : last;');
const s1 = score(band);
claim('a fixed threshold band reads the noisy tape, and loses the quiet one', s1[1].pass && !s1[2].pass);
const peak = band.replace('samples[i] > 0.1 ? 1 : samples[i] < -0.1 ? -1 : last', 'samples[i] > top * 0.2 ? 1 : samples[i] < -top * 0.2 ? -1 : last').replace('let last = Math.sign', 'let top = 0; for (const x of samples) top = Math.max(top, Math.abs(x));\nlet last = Math.sign');
const s2 = score(peak);
claim('a band from the tape\'s own peak reads the quiet one too', s2[0].pass && s2[1].pass && s2[2].pass && !s2[3].pass);
const running = peak.replace('const bitLen = sampleRate / 2400;', 'let bitLen = sampleRate / 2400;').replace('  if (bit < 0) continue;', '  if (bit === 0) bitLen += (pulse - bitLen) * 0.25; if (bit === 1) bitLen += (2 * pulse - bitLen) * 0.25;\n  if (bit < 0) continue;');
const s3 = score(running);
claim('a running bit reads the fast tape: all four pass', s3.every((s) => s.pass), s3.map((s) => s.right + '/' + s.of).join(', '));
claim('nothing is ever named twice by the starter (the sync check runs per bit, not per flip)', s0.every((s) => s.twice === 0));

console.log(bad ? `\n${bad} claim(s) failed` : '\nall claims hold');
process.exit(bad ? 1 : 0);
