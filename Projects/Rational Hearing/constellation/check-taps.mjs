// Each study version still plays: tap P5, tap partial 5, toggle Projector (the ladder rebuilds) and tap M3 again.
// Run: node "Projects/Rational Hearing/constellation/check-taps.mjs"
import { createRequire } from "node:module";
import { writeFileSync } from "node:fs";
import { fileURLToPath, pathToFileURL } from "node:url";
import { dirname, join } from "node:path";
const here = dirname(fileURLToPath(import.meta.url));
const require = createRequire(join(here, "../../../_ops/stigmergy/app/package.json"));
const { chromium } = require("playwright");
const browser = await chromium.launch();
const results = [];
for (const v of ["a-tidy", "b-stars", "c-wide"]) {
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
  const errors = []; page.on("pageerror", e => errors.push(String(e)));
  await page.goto(pathToFileURL(join(here, `constellation-${v}.html`)).href);
  await page.waitForTimeout(300);
  const ratio = () => page.$eval("#readout .ratio", e => e.textContent.replace(/\s/g, "")).catch(() => "");
  const tapEdge = lab => page.evaluate(l => [...document.querySelectorAll("#ladder .edge")].find(g => g.querySelector("text").textContent === l).dispatchEvent(new Event("click")), lab);
  await tapEdge("P5"); const r1 = await ratio();
  await page.evaluate(() => [...document.querySelectorAll("#ladder .node")].find(g => g.querySelector(".num").textContent === "5").dispatchEvent(new Event("click")));
  const r2 = await ratio();
  await page.click("#presentBtn"); await page.waitForTimeout(150);
  const edges = await page.$$eval("#ladder .edge", a => a.length), fs = await page.$eval("#ladder .edge text", t => t.getAttribute("font-size"));
  await tapEdge("M3"); const r3 = await ratio();
  const lit = await page.$$eval("#ladder .edge.lit text", a => a.map(t => t.textContent));
  const ok = r1 === "3:2" && r2 === "2:3:5" && edges === 11 && fs === "19" && r3 === "5:4" && lit.join() === "M3" && !errors.length;
  results.push({ version: v, ok, after_P5: r1, after_adding_5: r2, projector_edges: edges, projector_label_size: fs, after_M3: r3, lit, errors });
  await page.close();
}
await browser.close();
writeFileSync(join(here, "check-taps.json"), JSON.stringify({ checked: new Date().toISOString(), results }, null, 2));
results.forEach(r => console.log(r.ok ? "pass" : "FAIL", r.version, r.after_P5, r.after_adding_5, r.after_M3, r.projector_label_size, r.errors.join(";")));
