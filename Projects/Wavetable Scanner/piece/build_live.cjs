// build_live.cjs — the demo's public face. Writes tour_live.html from tour_live.src.html.
// For each of the tour's four sections it prepares the table exactly as render_tour.cjs (and the
// synth page) does, then embeds two views of that one array: the ridges (the table's frames at
// the source cycles' places) and every played frame, for the line under the cursor. So the
// picture reads the numbers the sound was rendered from.
// usage: node build_live.cjs
const fs = require('fs'), path = require('path');
const BUNDLE = path.resolve(__dirname, '..');
const P = require(path.join(BUNDLE, 'packer/packer.js'));
const L = 1024, RIDGE_PTS = 256, CUR_PTS = 512;

// the tour's sections, as render_tour.cjs plays them (tables, copies, chords)
const SECTIONS = [
  { name: 'classics', file: '../plugin/reference/tables/classics.f32', label: 'the five classics, sine to bell', unison: 5,
    title: 'Five classics', about: 'sine, triangle, saw, square, bell',
    chords: [[0, 2.6, [45, 52, 57, 61]], [2.75, 2.6, [42, 49, 54, 57]], [5.5, 2.6, [38, 45, 50, 54]], [8.25, 2.0, [40, 47, 52, 56]]] },
  { name: 'cello', file: '../plugin/reference/tables/cello.f32', label: 'the 19 cello cycles', unison: 3,
    title: 'Cello', about: '19 AKWF cello cycles, dull to bright',
    chords: [[0, 5.3, [36, 43, 52]], [5.5, 4.8, [41, 48, 57]]] },
  { name: 'organ chain', file: '../packer/chain/eorgan_chain.wav', label: 'the AKWF organ folder, family chain', unison: 2,
    title: 'Organ', about: '154 AKWF organ cycles as a family chain',
    chords: [[0, 1.3, [60, 64, 67]], [1.375, 1.3, [62, 65, 69]], [2.75, 2.6, [64, 67, 71]], [5.5, 1.3, [65, 69, 72]], [6.875, 1.3, [64, 67, 71]], [8.25, 2.6, [62, 65, 69, 74]]] },
  { name: 'fm chain', file: '../plugin/reference/tables/fm.f32', label: 'the 122-cycle AKWF FM family chain', unison: 7,
    title: 'FM', about: '122 AKWF FM cycles as a family chain',
    chords: [[0, 9.3, [33, 45, 52, 57, 64]]] },
];
const SEC = 11.5;
const tour = JSON.parse(fs.readFileSync(path.join(__dirname, 'tour_budget.json'), 'utf8'));
if (tour.sections.length !== SECTIONS.length || Math.abs(tour.seconds - SEC * SECTIONS.length) > 0.01) throw new Error('tour.wav no longer matches these sections; rebuild both');

function raw(file) {
  if (file.endsWith('.f32')) { const b = fs.readFileSync(file); return new Float32Array(b.buffer.slice(b.byteOffset, b.byteOffset + b.length)); }
  return P.parseWav(fs.readFileSync(file).buffer).samples;
}
// render_tour.cjs morphed(), word for word, keeping `between` so the source frames can be found
function morphed(r) {
  const F = r.length / L, frames = [];
  for (let f = 0; f < F; f++) { const c = r.slice(f * L, f * L + L); let m = 0; for (const v of c) m += v; m /= L; frames.push(c.map(v => v - m)); }
  const { frames: out, between } = P.spectralMorph(P.alignRotations(frames), 512, true);
  const s = new Float32Array(out.length * L); out.forEach((c, i) => s.set(c, i * L));
  let e = 0; for (const v of s) e += v * v; e /= s.length;
  let e0 = 0; for (const v of r) e0 += v * v; e0 /= r.length;
  if (e > 0) { const k = Math.sqrt(e0 / e); for (let i = 0; i < s.length; i++) s[i] *= k; }
  return { samples: s, frames: out.length, between, source: F };
}
// n evenly spaced points of a cycle, read with the engine's own linear interpolation
function points(s, off, n) {
  const o = new Float32Array(n);
  for (let j = 0; j < n; j++) { const x = j * L / n, i0 = x | 0, xf = x - i0; o[j] = s[off + i0] + (s[off + ((i0 + 1) & (L - 1))] - s[off + i0]) * xf; }
  return o;
}
const i16 = (arr, scale) => { const b = Buffer.alloc(arr.length * 2); arr.forEach((v, i) => b.writeInt16LE(Math.max(-32767, Math.min(32767, Math.round(v * scale * 32767))), i * 2)); return b.toString('base64'); };

const out = [], report = [];
for (const [si, s] of SECTIONS.entries()) {
  const m = morphed(raw(path.join(__dirname, s.file)));
  if (m.source !== 1 && (m.source - 1) * (m.between + 1) + 1 !== m.frames) throw new Error(`${s.name}: source frames are not where spectralMorph puts them`);
  let pk = 0; for (const v of m.samples) pk = Math.max(pk, Math.abs(v));
  const scale = 1 / pk;   // each table fills the height; the ridges and the line share one scale
  const ridges = new Float32Array(m.source * RIDGE_PTS), cur = new Float32Array(m.frames * CUR_PTS);
  for (let f = 0; f < m.source; f++) ridges.set(points(m.samples, f * (m.between + 1) * L, RIDGE_PTS), f * RIDGE_PTS);
  for (let f = 0; f < m.frames; f++) cur.set(points(m.samples, f * L, CUR_PTS), f * CUR_PTS);
  out.push({ name: s.name, label: s.label, title: s.title, about: s.about, start: tour.sections[si].starts_s, source: m.source, frames: m.frames, between: m.between,
    unison: s.unison, chords: s.chords, ridges: i16(ridges, scale), cur: i16(cur, scale) });
  report.push({ table: s.name, source_frames: m.source, playing_frames: m.frames, between: m.between, peak: +pk.toFixed(4) });
}
const src = fs.readFileSync(path.join(__dirname, 'tour_live.src.html'), 'utf8');
const marker = '/*__TOUR__*/null';
if (src.split(marker).length !== 2) throw new Error('the data marker must appear exactly once');
const html = src.replace(marker, JSON.stringify({ seconds: tour.seconds, sec: SEC, ridgePts: RIDGE_PTS, curPts: CUR_PTS, sections: out }));
fs.writeFileSync(path.join(__dirname, 'tour_live.html'), html);
console.log(JSON.stringify({ bytes: html.length, sections: report }, null, 1));
