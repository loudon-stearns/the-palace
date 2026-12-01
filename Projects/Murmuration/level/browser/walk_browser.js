// One held voice of the browser engine walks the field — sine → saw → bell → square → sine,
// then corner to corner through the middle — first as the browser was (saw rising, no gain),
// then as it is now. Writes walk-browser-before-then-after.wav and walk-browser.json (level
// against the straight line between the corners' powers, every 100 ms). Power, not loudness.
// Run: node level/browser/walk_browser.js
"use strict";
const fs = require("fs"), path = require("path"), E = require(path.join(__dirname, "../../engine/murmur_engine.js"));
const SR = 48000, SEG = 2 * SR, L = 2048;
const pts = [[0, 0], [1, 0], [1, 1], [0, 1], [0, 0], [1, 1]];   // sine, saw, bell, square, sine, bell
const take = before => {
  const g = new E.Grains(SR, 7); g.master = 0.5;
  if (before) for (let i = 0; i < L; i++) g.TR[i] = 2 * (i / L) - 1;   // the rising saw it had
  const n = (pts.length - 1) * SEG, oL = new Float32Array(n), oR = new Float32Array(n), trace = [];
  const blk = 128, f = new Float32Array(6); let first = true;
  for (let s = 0; s < n; s += blk) {
    const seg = Math.floor(s / SEG), t = (s % SEG) / SEG, [u0, v0] = pts[seg], [u1, v1] = pts[seg + 1], u = u0 + t * (u1 - u0), v = v0 + t * (v1 - v0);
    f.set([u, v, 110, 1, 0, 0.5]); g.setFlock(f, 1);
    const o = g.voices[0]; if (first) { o.gp = 0.5; o.phase = 0; first = false; } if (before) o.lv = 1;
    const a = oL.subarray(s, s + blk), b = oR.subarray(s, s + blk); g.process(a, b, blk);
    if (s % 4800 < blk) { const w = [(1 - u) * (1 - v), u * (1 - v), (1 - u) * v, u * v], G = E.gramOf([g.TL, g.TR, g.BL, g.BR]); trace.push({ t: +(s / SR).toFixed(3), u: +u.toFixed(3), v: +v.toFixed(3), line: w[0] * G[0][0] + w[1] * G[1][1] + w[2] * G[2][2] + w[3] * G[3][3] }); }
  }
  // measured power in 100 ms windows (eleven whole cycles at 110 Hz) against the line (scaled by the take's own gain chain)
  const ref = 0.5 * 0.5 * 0.5;   // master² · pan² at centre (cos²(π/4)) — the voice's fixed gain on power
  for (const p of trace) { const i0 = Math.round(p.t * SR), win = 4800; let ms = 0; for (let i = i0; i < Math.min(n, i0 + win); i++) ms += oL[i] * oL[i]; ms /= win; p.below_line_db = +(10 * Math.log10(ms / (ref * p.line) + 1e-20)).toFixed(2); }
  return { oL, oR, trace };
};
const A = take(true), B = take(false), gap = SR, N = A.oL.length;
const L_ = new Float32Array(2 * N + gap), R_ = new Float32Array(2 * N + gap);
L_.set(A.oL, 0); R_.set(A.oR, 0); L_.set(B.oL, N + gap); R_.set(B.oR, N + gap);
E.writeWav16(path.join(__dirname, "walk-browser-before-then-after.wav"), L_, R_, SR);
const st = tr => { const d = tr.slice(1).map(p => p.below_line_db); return { worst_below_line_db: Math.min(...d), worst_above_line_db: Math.max(...d) }; };
const rep = { route: "sine → saw → bell → square → sine → (through the middle) → bell, 2 s a leg, 110 Hz", before: st(A.trace), after: st(B.trace), trace_before: A.trace, trace_after: B.trace };
fs.writeFileSync(path.join(__dirname, "walk-browser.json"), JSON.stringify(rep));
console.log("before", rep.before, "after", rep.after);
