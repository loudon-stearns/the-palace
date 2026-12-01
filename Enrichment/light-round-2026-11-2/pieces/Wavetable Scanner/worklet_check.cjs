// worklet_check.cjs — run the Sketch's own AudioWorklet source in Node and compare one cycle of its
// output with the cursor line the page drew (out/cursor-pos050.json), at Position 0.5.
//   node worklet_check.cjs   → out/worklet_check.json
// What it tests: the page keeps two copies of the frame blend, one inside the worklet string and one
// in updateCursor() on the main thread. They agree only if both copies pick the same two frames with
// the same fraction. The check can fail if an edit lets them drift; the positive control below makes
// one such edit (frames picked by rounding instead of flooring) and must fail.
// What it does not test: what reaches a speaker. After the worklet the page runs a GainNode (1.0)
// and a DynamicsCompressor (threshold -3, knee 6, ratio 12, attack 3 ms, release 180 ms); not modelled.
const fs = require('fs'), path = require('path');
const HERE = __dirname, OUT = path.join(HERE, 'out');
const HTML = path.resolve(HERE, '../../../../Projects/Wavetable Scanner/wavetable_scanner.html');
const html = fs.readFileSync(HTML, 'utf8');
const FRAME_LEN = 1024;
const a0 = html.indexOf('const workletSource = `') + 'const workletSource = `'.length;
const src0 = html.slice(a0, html.indexOf('`;', a0))
  .replace(/\$\{FRAME_LEN\}/g, String(FRAME_LEN)).replace(/\$\{FRAME_LEN - 1\}/g, String(FRAME_LEN - 1));
const table = JSON.parse(fs.readFileSync(path.join(OUT, 'table.json')));
const cursor = JSON.parse(fs.readFileSync(path.join(OUT, 'cursor-pos050.json')));
const POS = 0.5, GAIN = 0.55, SR = 48000;

function runWorklet(src, freq, n) {
  let Proc = null;
  const AudioWorkletProcessor = class { constructor() { this.port = { onmessage: null }; } };
  const registerProcessor = (_n, c) => { Proc = c; };
  new Function('AudioWorkletProcessor', 'registerProcessor', 'sampleRate', src)(AudioWorkletProcessor, registerProcessor, SR);
  const p = new Proc();
  const buf = new Float32Array(table.samples).buffer;
  p.port.onmessage({ data: { type: 'load', buf, frames: table.frames } });
  p.port.onmessage({ data: { type: 'param', freq, pos: POS, gain: GAIN } });
  const L = new Float32Array(n), R = new Float32Array(n);
  for (let o = 0; o < n; o += 128) {
    const l = new Float32Array(128), r = new Float32Array(128);
    p.process([], [[l, r]]); L.set(l.subarray(0, Math.min(128, n - o)), o);
  }
  return L;
}
// 1) at 46.875 Hz one cycle is exactly 1024 samples, so output sample k reads cursor vertex k
function atVertices(src) {
  const y = runWorklet(src, SR / FRAME_LEN, FRAME_LEN); let max = 0;
  for (let k = 0; k < FRAME_LEN; k++) max = Math.max(max, Math.abs(y[k] / GAIN - cursor[k]));
  return max;
}
// 2) at 220 Hz the phase falls between vertices; compare with the drawn polyline read at that phase
function between(src) {
  const n = Math.round(SR / 220) * 4, y = runWorklet(src, 220, n); let max = 0, ph = 0;
  const step = 220 / SR;
  for (let k = 0; k < n; k++) {
    const idx = ph * FRAME_LEN, i0 = idx | 0, fr = idx - i0, i1 = (i0 + 1) & (FRAME_LEN - 1);
    const line = cursor[i0] + fr * (cursor[i1] - cursor[i0]);
    max = Math.max(max, Math.abs(y[k] / GAIN - line));
    ph += step; if (ph >= 1) ph -= 1;
  }
  return max;
}
const TOL = 1e-6;
const control = src0.replace('const f0    = fIdx | 0;', 'const f0    = Math.round(fIdx);');
if (control === src0) throw new Error('positive control did not apply: the worklet source changed');
const res = {
  instrument: 'Projects/Wavetable Scanner/wavetable_scanner.html', position: POS, gain: GAIN, sample_rate: SR, tolerance: TOL,
  as_built: { at_vertices_max_abs: atVertices(src0), at_220hz_between_vertices_max_abs: between(src0) },
  positive_control: { edit: 'worklet picks frames by Math.round instead of flooring', at_vertices_max_abs: atVertices(control) },
};
res.as_built.pass = res.as_built.at_vertices_max_abs < TOL && res.as_built.at_220hz_between_vertices_max_abs < TOL;
res.positive_control.fails_as_it_should = res.positive_control.at_vertices_max_abs > TOL;
res.not_modelled = 'GainNode 1.0 and DynamicsCompressor (threshold -3 dB, knee 6, ratio 12) after the worklet';
fs.writeFileSync(path.join(OUT, 'worklet_check.json'), JSON.stringify(res, null, 1));
console.log(JSON.stringify(res, null, 1));
if (!res.as_built.pass || !res.positive_control.fails_as_it_should) process.exit(1);
