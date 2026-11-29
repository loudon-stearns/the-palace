// check-browser.mjs — play the web instrument in headless Chromium and read what it does.
//   node check-browser.mjs            writes check-browser.json and playing.png beside it
// Clicks "wake the crowd", holds A2 from the computer keys, and reads the worklet's own probes
// (agreement, output peak, how many probe messages arrive a second) at three Coupling settings.
import { createRequire } from "node:module";
import { writeFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
const HERE = dirname(fileURLToPath(import.meta.url));
const require = createRequire(join(resolve(HERE, "../../../_ops/stigmergy/app"), "package.json"));
const { chromium } = require("playwright");

// served over http, as STIGMERGY serves it: Chromium won't load a worklet from a file:// page
import { createServer } from "node:http";
import { readFileSync } from "node:fs";
const server = createServer((q, r) => { r.setHeader("content-type", "text/html"); r.end(readFileSync(join(HERE, "action-potential.html"))); });
await new Promise(ok => server.listen(0, ok));
const URL_ = `http://localhost:${server.address().port}/`;
const browser = await chromium.launch({ args: ["--autoplay-policy=no-user-gesture-required"] });
const page = await browser.newPage({ viewport: { width: 1100, height: 800 } });
const errors = [];
page.on("pageerror", e => errors.push(String(e)));
page.on("console", m => { if (m.type() === "error") errors.push(m.text()); });
await page.goto(URL_);
await page.evaluate(() => {
  const log = window.__apLog = [];
  const b = window.__JUCE__.backend, emit = b._emit.bind(b);
  b._emit = (name, ev) => { if (name === "probes") log.push({ t: performance.now(), sync: ev.p[0], f0: ev.p[2], env: ev.p[3], out: ev.out }); emit(name, ev); };
});
await page.click(".ap-wake");
await page.waitForFunction(() => window.APWeb.send !== null, null, { timeout: 10000 });
const rate = await page.evaluate(() => { const c = document.querySelector(".ap-wake").textContent; return c; });
await page.keyboard.down("h");   // A2, 110 Hz, with the A key on C2
const results = [];
for (const couple of [0.1, 0.5, 0.9]) {
  await page.evaluate(c => window.APWeb.set("couple", c), couple);
  await page.waitForTimeout(2500);   // let the crowd settle
  const t0 = await page.evaluate(() => performance.now());
  await page.waitForTimeout(1500);
  const r = await page.evaluate(t0 => {
    const w = window.__apLog.filter(e => e.t >= t0);
    const avg = k => w.reduce((s, e) => s + e[k], 0) / Math.max(1, w.length);
    const secs = (w.length > 1 ? (w[w.length - 1].t - w[0].t) / 1000 : 1);
    return { messages_per_s: w.length / secs, sync: avg("sync"), out_peak: Math.max(...w.map(e => e.out)), f0: avg("f0"), env: avg("env") };
  }, t0);
  results.push({ couple, ...r });
  console.log(`coupling ${couple}: agreement ${r.sync.toFixed(2)} · output peak ${r.out_peak.toFixed(2)} · f0 ${r.f0.toFixed(1)} Hz · ${r.messages_per_s.toFixed(0)} probe messages/s`);
}
await page.evaluate(() => window.APWeb.set("couple", 0.62));
await page.waitForTimeout(2000);
await page.screenshot({ path: join(HERE, "playing.png") });
await page.keyboard.up("h");
await page.waitForTimeout(1200);
const after = await page.evaluate(() => { const w = window.__apLog.slice(-10); return Math.max(...w.map(e => e.out)); });
console.log(`after release: output peak ${after.toFixed(4)}`);
console.log(errors.length ? "page errors:\n" + errors.join("\n") : "no page errors");
writeFileSync(join(HERE, "check-browser.json"), JSON.stringify({ checked: new Date().toISOString().slice(0, 10), wake: rate, note: "A2 held from the H key", results, after_release_peak: after, errors }, null, 2) + "\n");
await browser.close();
server.close();
