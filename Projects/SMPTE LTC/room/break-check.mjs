// Holds the Break it stop's lifted gauntlet to the real one: every recipe the page can run must rebuild its
// hostile file sample for sample (after the same 16-bit rounding the WAV got), and every reader on the page
// must score each file exactly as the gauntlet's recorded run did. Then it times the sweeps the page offers.
// Run:  node "Projects/SMPTE LTC/room/break-check.mjs"
import fs from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
import { lift } from './break-lift.mjs';
const here = path.dirname(fileURLToPath(import.meta.url));
const require = createRequire(import.meta.url);
const self = { Ltc: require(path.join(here, '..', 'SMPTE LTC — rich — ltc.js')) };
vm.runInNewContext(lift(), { self, Math, Float32Array, Set, Array, Object, JSON, Number, String, Error });
const G = self.Gauntlet;
const FILES = path.join(here, '..', 'hostile', 'files');
const answers = JSON.parse(fs.readFileSync(path.join(FILES, 'answers.json'), 'utf8'));
const recorded = { gobutton: 'results.json', careful: 'results-careful-reader.json', matched: 'results-matched-reader.json' };
const rec = Object.fromEntries(Object.entries(recorded).map(([k, f]) => [k, JSON.parse(fs.readFileSync(path.join(here, '..', 'hostile', f), 'utf8'))]));
// what writeWav then readWav does to a sample
const q16 = (y) => y.map((v) => Math.round(Math.max(-1, Math.min(1, v)) * 32767) / 32768);
function wav(name) {
  const b = fs.readFileSync(path.join(FILES, name + '.wav')); let p = 12, data = null;
  while (p < b.length - 8) { const id = b.toString('ascii', p, p + 4), len = b.readUInt32LE(p + 4); if (id === 'data') data = b.subarray(p + 8, p + 8 + len); p += 8 + len + (len & 1); }
  const y = new Float32Array(data.length / 2); for (let i = 0; i < y.length; i++) y[i] = data.readInt16LE(i * 2) / 32768; return y;
}
let fails = 0; const claim = (ok, text) => { console.log((ok ? 'ok    ' : 'FAIL  ') + text); if (!ok) fails++; };
const cases = G.cases();
claim(cases.length === 26 && cases.every((c, i) => c.name === answers[i].name), 'the page lifts all 26 recipes, in the gauntlet\'s order');
let rebuilt = 0, scored = 0, mp3 = 0;
for (const c of cases) {
  let r; try { r = c.make(); } catch (e) {
    mp3++; claim(/mp3/.test(c.name), c.name + ' cannot be rebuilt here (it needs lame) and is fetched instead');
    // the page reads the fetched file, so score the file itself
    const a = answers.find((x) => x.name === c.name), y = wav(c.name);
    for (const k of Object.keys(recorded)) {
      const s = G.score(G.readers[k].read(y, a.sampleRate), a.key, c.wantRate), want = rec[k].find((x) => x.name === c.name);
      claim(s.right === want.right && s.wrong === want.wrong && s.missed === want.missed, c.name + ' · ' + k + ', from its file: ' + s.right + ' right, ' + s.wrong + ' wrong, as recorded');
    }
    continue;
  }
  const y = q16(r.y), f = wav(c.name);
  let same = y.length === f.length; for (let i = 0; same && i < y.length; i++) if (y[i] !== f[i]) same = false;
  if (same) rebuilt++; else claim(false, c.name + ' rebuilt differs from its file');
  for (const k of Object.keys(recorded)) {
    const s = G.score(G.readers[k].read(y, r.sr || G.SR), r.key, c.wantRate), want = rec[k].find((x) => x.name === c.name);
    const ok = s.right === want.right && s.wrong === want.wrong && s.missed === want.missed;
    if (ok) scored++; else claim(false, c.name + ' · ' + k + ': page ' + s.right + '/' + s.wrong + '/' + s.missed + ', recorded ' + want.right + '/' + want.wrong + '/' + want.missed);
  }
}
claim(rebuilt === 24 && mp3 === 2, rebuilt + ' files rebuilt sample for sample; the 2 MP3 files fetched');
claim(scored === 72, scored + ' of 72 scores (24 files × 3 readers) match the gauntlet\'s recorded run exactly');
// the sweeps, timed
for (const [k, fn] of Object.entries(G.SWEEPS)) {
  const t0 = Date.now(); const rows = {};
  for (const rk of Object.keys(G.readers)) {
    const trial = (r) => G.score(G.readers[rk].read(r.y, r.sr || G.SR), r.key, null);
    rows[rk] = fn(trial, (v, s) => [v, +(s.right / s.expected).toFixed(3), s.wrong]);
  }
  const want = JSON.parse(fs.readFileSync(path.join(here, '..', 'hostile', 'sweeps-careful-reader.json'), 'utf8'))[k];
  claim(JSON.stringify(rows.careful) === JSON.stringify(want), 'sweep ' + k + ': the careful reader\'s row matches its recorded sweep · all three in ' + (Date.now() - t0) + ' ms');
}
console.log(fails ? '\n' + fails + ' FAILED' : '\nall claims hold');
process.exit(fails ? 1 : 0);
