// Level through the blend: measure before and after the engine's pair gain (2026-11-25).
// "Level" here is power (mean square), not loudness as the ear weighs it.
// For each pair of neighbouring frames, read the engine's own blended frame at
// t = 0.05 .. 0.95 (band-limited level 0) and compare its power with the straight
// line between the two ends' powers. Worst dip and worst rise, in dB, per table and path.
// Writes level_check.json and four sweep WAVs; exits 1 if a check fails.
// usage: node level_check.cjs
const fs = require('fs'), path = require('path');
const HERE = __dirname, ROOT = path.join(HERE, '..');
const P = require(path.join(ROOT, 'packer/packer.js'));
const builds = { before: require(path.join(HERE, 'wt-synth.before.js')), after: require(path.join(ROOT, 'synth/wt-synth.js')) };
const FRAME = 1024;

const raw = f => P.parseWav(fs.readFileSync(path.join(ROOT, 'packer/chain', f)).buffer).samples;
// synth/page.html morphed(), as the page runs it: DC off, align, lock + morph to ≤ 512, loudness match
function morphed(samples) {
  const F = samples.length / FRAME, fr = [];
  for (let f = 0; f < F; f++) { const c = samples.slice(f * FRAME, f * FRAME + FRAME); let m = 0; for (const v of c) m += v; m /= FRAME; fr.push(c.map(v => v - m)); }
  const { frames: out, between } = P.spectralMorph(P.alignRotations(fr), 512, true);
  const s = new Float32Array(out.length * FRAME); out.forEach((c, i) => s.set(c, i * FRAME));
  let e = 0; for (const v of s) e += v * v; e /= s.length; let e0 = 0; for (const v of samples) e0 += v * v; e0 /= samples.length;
  const k = Math.sqrt(e0 / e); for (let i = 0; i < s.length; i++) s[i] *= k;
  return { samples: s, between };
}
const fm = raw('fmsynth_chain.wav'), organ = raw('eorgan_chain.wav');
const both = new Float32Array(organ.length + fm.length); both.set(organ); both.set(fm, organ.length);
const fmM = morphed(fm), bothM = morphed(both);
const cases = {
  'FM chain · Crossfade option': fm,
  'FM chain · Spectral (default)': fmM.samples,
  'organ + FM end to end, 276 frames · Spectral': bothM.samples,
};

function measure(S, samples) {
  const F = samples.length / FRAME, e = new (S.engineFactory())(48000);
  e.setTable(S.buildMips(samples, F), F);
  const pow = fp => { let p = 0; for (let i = 0; i < FRAME; i++) { const v = e.read(fp, i / FRAME, 0, 0); p += v * v; } return p / FRAME; };
  let dip = 0, rise = 0, pairsDipping = 0;
  for (let f = 0; f < F - 1; f++) {
    const pa = pow(f), pb = pow(f + 1); let worst = 0;
    for (let j = 1; j < 19; j++) {
      const t = j / 19, d = 10 * Math.log10(pow(f + t) / (pa + (pb - pa) * t));
      dip = Math.min(dip, d); rise = Math.max(rise, d); worst = Math.min(worst, d);
    }
    if (worst < -1) pairsDipping++;
  }
  return { frames: F, worst_dip_db: +dip.toFixed(2), worst_rise_db: +rise.toFixed(2), pairs_dipping_over_1db: `${pairsDipping} of ${F - 1}` };
}

function sweep(S, samples, file, secs) {   // one held A2, Position 0 → 1, unfiltered
  const F = samples.length / FRAME, e = new (S.engineFactory())(48000), sr = 48000, B = 128, n = secs * sr;
  e.setTable(S.buildMips(samples, F), F); e.setAll({ cutoff: 20000, reso: 0, aA: 0.01, aS: 1, gain: 0.3 }); e.noteOn(45, 127);
  const L = new Float32Array(B), R = new Float32Array(B), out = new Int16Array(n);
  for (let i = 0; i < n; i += B) { e.set('position', i / n); e.render(L, R, B); for (let k = 0; k < B && i + k < n; k++) out[i + k] = Math.round(Math.max(-1, Math.min(1, L[k])) * 32767); }
  const b = Buffer.alloc(44 + n * 2);
  b.write('RIFF', 0); b.writeUInt32LE(36 + n * 2, 4); b.write('WAVEfmt ', 8); b.writeUInt32LE(16, 16); b.writeUInt16LE(1, 20); b.writeUInt16LE(1, 22);
  b.writeUInt32LE(sr, 24); b.writeUInt32LE(sr * 2, 28); b.writeUInt16LE(2, 32); b.writeUInt16LE(16, 34); b.write('data', 36); b.writeUInt32LE(n * 2, 40);
  Buffer.from(out.buffer).copy(b, 44); fs.writeFileSync(path.join(HERE, file), b);
}

// Exports: a host only crossfades its frames, so what it plays is the plain blend
// (the engine before the gain). The old export (crossfade pack) against the new one
// (locked morph), each thinned to the format's frame count as formats.js thins it.
const os = require('os'), W = require(path.join(ROOT, 'packer/formats.js'));
const akwf = d => fs.readdirSync(d).filter(n => /\.wav$/i.test(n)).map(n => { const b = fs.readFileSync(path.join(d, n)); return { name: n, buffer: b.buffer.slice(b.byteOffset, b.byteOffset + b.byteLength) }; });
const fmFiles = akwf(path.join(os.homedir(), 'Desktop/AKWF/AKWF_fmsynth'));
const thin = (s, max) => { const F = s.length / FRAME, idx = W.thinIndex(F, max), o = new Float32Array(idx.length * FRAME); idx.forEach((k, j) => o.set(s.subarray(k * FRAME, (k + 1) * FRAME), j * FRAME)); return o; };
const oldPack = P.packCycles(fmFiles, { order: 'chain' }).samples, newPack = P.packCycles(fmFiles, { order: 'chain', morph: 'locked' }).samples;
const exportsMeasured = {};
for (const [kind, max] of [['Serum / Vital and Ableton (256 frames)', 256], ['Surge XT (512 frames)', 512]])
  exportsMeasured[`FM chain export · ${kind}, played by a host's plain crossfade`] = { before: measure(builds.before, thin(oldPack, max)), after: measure(builds.before, thin(newPack, max)) };

const report = { note: 'power of the engine\'s blended frame against the straight line between its two ends, t = 0.05..0.95, level 0; power, not loudness', between: { 'FM chain · Spectral (default)': fmM.between, 'organ + FM end to end, 276 frames · Spectral': bothM.between }, results: {} };
for (const [name, s] of Object.entries(cases)) report.results[name] = { before: measure(builds.before, s), after: measure(builds.after, s) };
Object.assign(report.results, exportsMeasured);
sweep(builds.before, fm, 'fm-crossfade-before.wav', 12); sweep(builds.after, fm, 'fm-crossfade-after.wav', 12);
sweep(builds.before, bothM.samples, 'organ-fm-276-before.wav', 16); sweep(builds.after, bothM.samples, 'organ-fm-276-after.wav', 16);

// the claims: in the engine, no pair dips or rises more than 0.1 dB on any path;
// an export, played by a host that only crossfades, dips no more than 0.6 dB. A host's
// crossfade can't be cured inside the file, only made short: the in-betweens shrink each
// gap, and at 256 frames about 0.6 dB is left (morphing straight to 256 leaves 0.62).
const fails = [];
for (const [name, r] of Object.entries(report.results)) {
  const lim = name in exportsMeasured ? 0.6 : 0.1;
  if (r.after.worst_dip_db < -lim || r.after.worst_rise_db > lim) fails.push(name);
}
report.passed = !fails.length; report.fails = fails;
fs.writeFileSync(path.join(HERE, 'level_check.json'), JSON.stringify(report, null, 1));
console.log(JSON.stringify(report, null, 1));
process.exit(fails.length ? 1 : 0);
