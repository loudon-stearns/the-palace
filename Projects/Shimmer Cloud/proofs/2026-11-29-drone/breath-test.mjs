// breath-test.mjs — feeds the face's breath line the plugin's own probes (probes.py) and
// checks it hears the time between phrases. Run: node breath-test.mjs
import { readFileSync } from "node:fs";
const src = readFileSync(new URL("../../plugin/ui/visualizer.js", import.meta.url), "utf8");
let bad = 0;
for (const gap of [0, 2.5, 3.5, 5]) {
  const S = new Function(src + "; return ShimmerScope;")();
  const f = JSON.parse(readFileSync(new URL(`probes-${gap}.json`, import.meta.url)));
  for (const fr of f.frames) S.frame(fr, null, 1 / f.rate);
  const b = S.breath(), ok = gap ? Math.abs(b - gap) < 0.1 * gap : b === 0;
  if (!ok) bad++;
  console.log(`phrases ${gap || "once"}${gap ? " s apart" : ""}: heard ${b.toFixed(2)} s  ${ok ? "ok" : "WRONG"}`);
}
if (bad) process.exit(1);

// the same through the editor's history, delivered in uneven bursts as the plugin's timer does
let bad2 = 0;
for (const gap of [2.5, 5]) {
  const f = JSON.parse(readFileSync(new URL(`probes-${gap}.json`, import.meta.url)));
  globalThis.window = { editorProbes: { h: [], rate: f.rate } };
  const S = new Function(src + "; return ShimmerScope;")();
  for (let i = 0, k = 1; i < f.frames.length; i += k, k = 1 + (i * 7) % 23) {
    window.editorProbes.h = f.frames.slice(i, i + k);
    S.frame(window.editorProbes.h.at(-1), null, 0.1);
  }
  const b = S.breath(), ok = Math.abs(b - gap) < 0.1 * gap;
  if (!ok) bad2++;
  console.log(`through the editor's history, ${gap} s apart: heard ${b.toFixed(2)} s  ${ok ? "ok" : "WRONG"}`);
}
if (bad2) process.exit(1);
