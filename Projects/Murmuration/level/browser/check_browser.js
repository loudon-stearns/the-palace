// The browser twin's level, measured: the same 41×41 grid as level/check.py, through the engine's
// own corners and gain (engine/murmur_engine.js, engine/field_reading.js) and through the page's
// worklet source (Murmuration.html), which is evaluated here with a stub AudioWorklet.
// Level means power (mean square), not loudness as the ear weighs it. Run: node level/browser/check_browser.js
"use strict";
const fs = require("fs"), path = require("path"), B = path.join(__dirname, "../..");
const E = require(path.join(B, "engine/murmur_engine.js")), FR = require(path.join(B, "engine/field_reading.js"));
let ok = true; const out = {};
const claim = (name, cond, val) => { ok = ok && !!cond; console.log((cond ? "PASS " : "FAIL ") + name + "  (" + val + ")"); out[name] = val; };
const L = 2048, grid = [...Array(41)].map((_, i) => i / 40);
// the engine's grain voice reads (top + v(bot − top))·lv; measure one cycle of it at every point
const g = new E.Grains(48000), { TL, TR, BL, BR, G } = g;
const db = (u, v, lv) => { let ms = 0; for (let i = 0; i < L; i++) { const top = TL[i] + u * (TR[i] - TL[i]), bot = BL[i] + u * (BR[i] - BL[i]), x = (top + v * (bot - top)) * lv; ms += x * x; } ms /= L;
  const w = [(1 - u) * (1 - v), u * (1 - v), (1 - u) * v, u * v], line = w[0] * G[0][0] + w[1] * G[1][1] + w[2] * G[2][2] + w[3] * G[3][3]; return 10 * Math.log10(ms / line); };
let worstRaw = 0, err = 0, peak = 0, maxG = 0;
for (const u of grid) for (const v of grid) {
  worstRaw = Math.min(worstRaw, db(u, v, 1));
  const lv = E.levelAt(G, u, v); maxG = Math.max(maxG, lv); err = Math.max(err, Math.abs(db(u, v, lv)));
  for (let i = 0; i < L; i++) { const top = TL[i] + u * (TR[i] - TL[i]), bot = BL[i] + u * (BR[i] - BL[i]); peak = Math.max(peak, Math.abs((top + v * (bot - top)) * lv)); }
}
claim("engine: the saw falls, so the plain blend's worst point is under 1.1 dB", worstRaw > -1.1, worstRaw.toFixed(2) + " dB");
claim("engine: with the gain, every blend on the 41×41 grid within 0.01 dB of the line", err < 0.01, err.toExponential(2) + " dB");
claim("engine: no blend peaks above 1.12", peak < 1.12, peak.toFixed(3));
claim("engine: the gain never exceeds 1.15", maxG < 1.15, maxG.toFixed(3));
// the plugin's Gram matrix, written down last cycle in level/gram.json (that one is the old, rising saw:
// turning the saw over flips the sign of its row and column, nothing else)
const old = JSON.parse(fs.readFileSync(path.join(B, "level/gram.json"), "utf8")).gram, s = [1, -1, 1, 1];
let gd = 0; for (let a = 0; a < 4; a++) for (let b = 0; b < 4; b++) gd = Math.max(gd, Math.abs(G[a][b] - s[a] * s[b] * old[a][b]));
claim("engine: Gram matrix matches the plugin's, saw turned over", gd < 1e-5, gd.toExponential(2));
// the pad reading bakes the gain into each cell's table
const fd = new FR.Field(48000), f = new Float32Array(4); f[0] = 0.5; f[1] = 0.0; f[2] = 1; f[3] = 0.5; fd.setField(f, 1, 110);
let ms = 0; for (const x of fd.cells[0].tab) ms += x * x; ms /= L;
claim("pad: the sine→saw midpoint cell sits on the line", Math.abs(10 * Math.log10(ms / (0.5 * G[0][0] + 0.5 * G[1][1]))) < 0.01, (10 * Math.log10(ms / (0.5 * G[0][0] + 0.5 * G[1][1]))).toExponential(2) + " dB");
// the page's own worklet: evaluate its source and drive one voice at the sine→saw midpoint
const html = fs.readFileSync(path.join(B, "Murmuration.html"), "utf8");
const src = html.match(/const workletCode = `([\s\S]*?)`;/)[1].replace(/\$\{L\}/g, String(L)).replace(/\$\{LMASK\}/g, String(L - 1));
let Proc = null; const port = { onmessage: null };
new Function("AudioWorkletProcessor", "registerProcessor", "sampleRate", src)(class { constructor() { this.port = port; } }, (n, c) => { Proc = c; }, 48000);
const pr = new Proc(), c = E.Grains.prototype.constructor.length >= 0 && new E.Grains(48000);
pr.port.onmessage({ data: { type: "tables", TL: c.TL, TR: c.TR, BL: c.BL, BR: c.BR } });
const buf = new Float32Array([0.5, 0, 48000 / L, 1, 0.0001, 0.5]);
pr.port.onmessage({ data: { type: "flock", buf: buf.buffer, n: 1 } });
claim("page worklet: computes the same gain at the sine→saw midpoint", Math.abs(pr.voices[0].lv - E.levelAt(G, 0.5, 0)) < 1e-12, pr.voices[0].lv.toFixed(4));
const oL = new Float32Array(128), oR = new Float32Array(128); let any = false; for (let k = 0; k < 40; k++) { pr.process([], [[oL, oR]]); if (oL.some(x => x !== 0)) any = true; if (oL.some(x => !isFinite(x))) any = NaN; }
claim("page worklet: runs and makes finite sound", any === true, any);
fs.writeFileSync(path.join(__dirname, "browser-level.json"), JSON.stringify({ when: "2026-12-01", ...out }, null, 1));
console.log(ok ? "ALL PASS" : "SOME FAILED"); process.exit(ok ? 0 : 1);
