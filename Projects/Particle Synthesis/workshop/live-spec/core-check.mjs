// Particle Synthesis · 2026-11-30 · is the plugin's core the same sound as the GPU page?
// Plays one score on the GPU page (headless Chrome, WebGPU on Metal), writes the exact launch tables the page's hands
// produced, replays them through core_replay.cpp with each chirp, and compares every sample of both pickups.
// Run: clang++ -O3 -ffp-contract=off -o /tmp/core_replay core_replay.cpp && node core-check.mjs
import { chromium } from '../../../../_ops/stigmergy/app/node_modules/playwright-core/index.mjs';
import { writeFileSync, readFileSync, mkdirSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import path from 'node:path';
const here = path.dirname(fileURLToPath(import.meta.url));
const page_url = 'file://' + path.join(here, '../../proofs/2026-11-11-two-hands-of-ice.html');
const SR = 48000, TMP = '/tmp/ps11';
mkdirSync(TMP, { recursive: true });

const f32b = b64 => { const b = Buffer.from(b64, 'base64'); return new Float32Array(b.buffer.slice(b.byteOffset, b.byteOffset + b.byteLength)); };
const ch = (x, c) => { const o = new Float32Array(x.length / 2); for (let i = 0; i < o.length; i++) o[i] = x[i * 2 + c]; return o; };
function corr(a, b) { let ab = 0, aa = 0, bb = 0; for (let i = 0; i < a.length; i++) { ab += a[i] * b[i]; aa += a[i] * a[i]; bb += b[i] * b[i]; } return ab / Math.sqrt(aa * bb); }
function rms(a) { let e = 0; for (const v of a) e += v * v; return Math.sqrt(e / a.length); }
function peak(a) { let p = 0; for (const v of a) p = Math.max(p, Math.abs(v)); return p; }
function residualDb(a, b) { const d = new Float32Array(a.length); for (let i = 0; i < a.length; i++) d[i] = a[i] - b[i]; return 20 * Math.log10(rms(d) / rms(a)); }
// band levels in octaves by a plain DFT-free route: one-pole splits are too soft, so use the FFT of 8192-sample frames
function fft(re, im) {
  const n = re.length;
  for (let i = 1, j = 0; i < n; i++) { let bit = n >> 1; for (; j & bit; bit >>= 1) j ^= bit; j ^= bit; if (i < j) { [re[i], re[j]] = [re[j], re[i]]; [im[i], im[j]] = [im[j], im[i]]; } }
  for (let len = 2; len <= n; len <<= 1) { const a = -2 * Math.PI / len, wr = Math.cos(a), wi = Math.sin(a);
    for (let i = 0; i < n; i += len) { let cr = 1, ci = 0;
      for (let k = 0; k < len / 2; k++) { const ur = re[i + k], ui = im[i + k], vr = re[i + k + len / 2] * cr - im[i + k + len / 2] * ci, vi = re[i + k + len / 2] * ci + im[i + k + len / 2] * cr;
        re[i + k] = ur + vr; im[i + k] = ui + vi; re[i + k + len / 2] = ur - vr; im[i + k + len / 2] = ui - vi; const t = cr * wr - ci * wi; ci = cr * wi + ci * wr; cr = t; } } }
}
const EDGES = [62.5, 125, 250, 500, 1000, 2000, 4000, 8000, 16000, 24000];
function bands(x) {
  const N = 8192, e = new Float64Array(EDGES.length - 1);
  for (let f0 = 0; f0 + N <= x.length; f0 += N) {
    const re = new Float64Array(N), im = new Float64Array(N);
    for (let i = 0; i < N; i++) re[i] = x[f0 + i] * (0.5 - 0.5 * Math.cos(2 * Math.PI * i / N));
    fft(re, im);
    for (let k = 1; k < N / 2; k++) { const f = k * SR / N, p = re[k] * re[k] + im[k] * im[k];
      for (let b = 0; b < e.length; b++) if (f >= EDGES[b] && f < EDGES[b + 1]) { e[b] += p; break; } }
  }
  return Array.from(e, v => 10 * Math.log10(v + 1e-30));
}
function wav(file, x) {
  const n = x.length / 2, buf = Buffer.alloc(44 + n * 4), sc = 0.9 / Math.max(peak(x), 1e-9);
  buf.write('RIFF', 0); buf.writeUInt32LE(36 + n * 4, 4); buf.write('WAVEfmt ', 8); buf.writeUInt32LE(16, 16);
  buf.writeUInt16LE(1, 20); buf.writeUInt16LE(2, 22); buf.writeUInt32LE(SR, 24); buf.writeUInt32LE(SR * 4, 28);
  buf.writeUInt16LE(4, 32); buf.writeUInt16LE(16, 34); buf.write('data', 36); buf.writeUInt32LE(n * 4, 40);
  for (let i = 0; i < n * 2; i++) buf.writeInt16LE(Math.max(-32768, Math.min(32767, Math.round(x[i] * sc * 32767))), 44 + i * 2);
  writeFileSync(path.join(here, file), buf);
}

const browser = await chromium.launch({ channel: 'chrome', headless: true, args: ['--enable-unsafe-webgpu'] });
const page = await browser.newPage();
const logs = []; page.on('console', m => logs.push(m.text())); page.on('pageerror', e => logs.push('PAGEERROR ' + e.message));
await page.goto(page_url);
await page.waitForFunction(() => !!window.PS);

// the hands' launch tables for a score, built exactly as PS.render builds them (same seed, same slots, same aim and pour)
async function launchTables(o) {
  return page.evaluate(o => {
    const { B, SR } = PS, LS = 8, NMAX = 1024, n = o.n, hands = PS.makeHands(o.seed, n), launch = new Float32Array(NMAX * LS);
    const score = [...o.score].sort((a, b) => a.t - b.t); let k = 0;
    const nBlocks = Math.ceil(o.seconds * SR / B), all = new Float32Array(nBlocks * n * LS);
    for (let bi = 0; bi < nBlocks; bi++) {
      const s0 = bi * B;
      while (k < score.length && Math.round(score[k].t * SR) < s0 + B) {
        const e = score[k++], at = Math.round(e.t * SR);
        hands.press({ zone: e.zone, x: e.x, count: e.count ?? 1, start: at, end: at + Math.round((e.dur ?? 0) * SR) });
      }
      hands.block(s0, launch, o.aim, o.pour);
      all.set(launch.subarray(0, n * LS), bi * n * LS);
    }
    const u8 = new Uint8Array(all.buffer); let s = ''; for (let i = 0; i < u8.length; i += 0x8000) s += String.fromCharCode.apply(null, u8.subarray(i, i + 0x8000));
    return { nBlocks, b64: btoa(s) };
  }, o);
}

// two scores: the mirror score the page was checked with (64 slots), and a busier one at the plugin's size (256 slots)
const mscore = [];
for (let k = 0; k < 9; k++) mscore.push({ t: 0.1 + k * 0.55, zone: 'LBR'[k % 3], x: (k * 0.37) % 1, count: 2 });
mscore.push({ t: 2.0, zone: 'B', x: 0.6, count: 1, dur: 1.5 });
const bscore = [];
for (let k = 0; k < 24; k++) bscore.push({ t: 0.05 + k * 0.21, zone: 'LBR'[(k * 2) % 3], x: ((k * 0.61) % 1), count: 1 + (k % 4) });
bscore.push({ t: 1.0, zone: 'B', x: 0.45, count: 3, dur: 2.5 });
const SCORES = [
  { name: 'mirror', o: { n: 64, seconds: 6, aim: 0.1, pour: 10, seed: 7, score: mscore } },
  { name: 'busy', o: { n: 256, seconds: 6, aim: 1.0, pour: 12, seed: 22, score: bscore } },
];

const report = { date: '2026-11-30', page: '2026-11-11-two-hands-of-ice.html', note: 'corr = correlation of each pickup against the GPU page; resid = level of (GPU − copy) against GPU, dB; bands = worst octave-band level difference, dB', runs: [] };
for (const S of SCORES) {
  const lt = await launchTables(S.o);
  const raw = Buffer.from(lt.b64, 'base64'), hdr = Buffer.alloc(8); hdr.writeInt32LE(S.o.n, 0); hdr.writeInt32LE(lt.nBlocks, 4);
  const lfile = path.join(TMP, S.name + '-launch.bin'); writeFileSync(lfile, Buffer.concat([hdr, raw]));
  for (const collide of [0, 1]) {
    const o = { ...S.o, collide };
    const g = await page.evaluate(o => PS.render({ ...o, engine: 'gpu' }), o);
    const j = await page.evaluate(o => PS.render({ ...o, engine: 'cpu', f32: true }), o);
    const ga = f32b(g.audio), ja = f32b(j.audio);
    const gb = [bands(ch(ga, 0)), bands(ch(ga, 1))];
    const row = (label, x, extra) => {
      const r = { score: S.name, n: S.o.n, meetings_on: !!collide, copy: label, ...extra };
      for (const [k, c] of [['L', 0], ['R', 1]]) {
        const a = ch(ga, c), b = ch(x, c), bb = bands(b);
        r['corr_' + k] = +corr(a, b).toFixed(6); r['resid_db_' + k] = +residualDb(a, b).toFixed(1);
        r['bands_db_' + k] = +Math.max(...bb.map((v, i) => Math.abs(v - gb[c][i]))).toFixed(2);
      }
      r.peak_ratio = +(peak(x) / peak(ga)).toFixed(3);
      report.runs.push(r); console.log(JSON.stringify(r));
    };
    row('page CPU mirror (JS, 32-bit motion)', ja, { strikes: j.strikes, meetings: j.grain_clacks / 2, gpu_strikes: g.strikes, gpu_meetings: g.grain_clacks / 2 });
    for (const kind of [0, 2, 5]) {
      const ofile = path.join(TMP, `${S.name}-c${collide}-k${kind}.f32`);
      const info = JSON.parse(execFileSync('/tmp/core_replay', [lfile, ofile, String(collide), String(kind)]).toString());
      const b = readFileSync(ofile), x = new Float32Array(b.buffer.slice(b.byteOffset, b.byteOffset + b.byteLength));
      const label = { 0: 'plugin core, law as written', 2: 'plugin core, split chirp (tables)', 5: 'plugin core, split chirp (inline log, cosine)' }[kind];
      row(label, x, { strikes: info.strikes, meetings: info.meetings, cpu_share_of_one_core: info.share_of_one_core });
      if (S.name === 'busy' && collide === 1 && kind === 5) { wav('core-check-busy-plugin-core.wav', x); wav('core-check-busy-gpu.wav', ga); }
    }
  }
}
report.engine = (await page.evaluate(() => navigator.gpu ? 'webgpu' : 'none'));
report.console = logs.filter(l => /ERROR|error/.test(l)).slice(0, 5);
writeFileSync(path.join(here, 'core-check-2026-11-30.json'), JSON.stringify(report, null, 2));
await browser.close();
