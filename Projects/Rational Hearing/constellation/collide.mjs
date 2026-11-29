// Finds where text collides or touches (closer than 4 screen px; a line within 3 px) in the ladder (the constellation): every pair of text boxes, chips and numerals whose
// rendered boxes overlap, and every line that runs through a label it does not belong to. Shoots the ladder panel.
// Run: node "Projects/Rational Hearing/constellation/collide.mjs" <page.html> <name>  (uses the STIGMERGY app's Playwright)
import { createRequire } from "node:module";
import { writeFileSync } from "node:fs";
import { fileURLToPath, pathToFileURL } from "node:url";
import { dirname, join, resolve } from "node:path";
const here = dirname(fileURLToPath(import.meta.url));
const require = createRequire(join(here, "../../../_ops/stigmergy/app/package.json"));
const { chromium } = require("playwright");
const file = resolve(process.argv[2] || join(here, "..", "rational-hearing.html"));
const name = process.argv[3] || "current";
const extra = process.argv[4] || ""; // e.g. "f=A&p=2,3" — kept in every load
const browser = await chromium.launch();
const out = { page: file, measured: new Date().toISOString(), runs: [] };
for (const present of ["off", "on"]) for (const theme of ["paper"]) {
  const page = await browser.newPage({ viewport: { width: 1440, height: 1000 }, deviceScaleFactor: 2 });
  const q = [present === "on" ? "present=on" : "", extra].filter(Boolean).join("&");
  await page.goto(pathToFileURL(file).href + (q ? "?" + q : ""));
  await page.waitForTimeout(500);
  await page.evaluate(() => { const b = document.getElementById("sendBanner"); if (b) b.hidden = true; }); // the student-link tap prompt would sit over the shot
  const r = await page.evaluate(() => {
    const svg = document.getElementById("ladder");
    const items = [];
    const label = el => (el.textContent || el.tagName).trim().slice(0, 12);
    const own = el => { const g = el.closest(".node,.edge"); return g ? g : el.parentNode; };
    // a text's ink, not its em box: from the baseline up one cap height (digits and capitals have no descender)
    const ink = t => { const r = t.getBoundingClientRect(), fs = parseFloat(getComputedStyle(t).fontSize) * svg.getScreenCTM().a, rot = t.getAttribute("transform");
      if (rot) return r; const base = svg.createSVGPoint(); base.x = 0; base.y = +t.getAttribute("y"); const sy = base.matrixTransform(svg.getScreenCTM()).y;
      return { left: r.left, right: r.right, top: sy - 0.73 * fs, bottom: sy }; };
    svg.querySelectorAll("text").forEach(t => { if (!t.textContent.trim()) return; const b = ink(t); items.push({ kind: t.closest(".node") ? (t.classList.contains("num") ? "numeral" : "letter") : t.closest(".edge") ? "edge" : t.closest(".brackets") ? "bracket" : "head", text: label(t), b, g: own(t), n: t.closest(".node") ? +t.closest(".node").querySelector(".num").textContent : null }); });
    svg.querySelectorAll(".edge .chip").forEach(c => { const b = c.getBoundingClientRect(); items.push({ kind: "chip", text: c.parentNode.querySelector("text").textContent, b, g: c.parentNode }); });
    const pad = -4; // touching counts: anything closer than 4 screen px
    const hit = (a, b) => a.left < b.right - pad && b.left < a.right - pad && a.top < b.bottom - pad && b.top < a.bottom - pad;
    const coll = [];
    for (let i = 0; i < items.length; i++) for (let j = i + 1; j < items.length; j++) {
      const A = items[i], B = items[j];
      if (A.g === B.g) continue;
      if (hit(A.b, B.b)) coll.push(`${A.kind} "${A.text}" × ${B.kind} "${B.text}"`);
    }
    // lines through labels they don't belong to: sample each edge line
    const lines = [...svg.querySelectorAll(".edge line")];
    const ctm = svg.getScreenCTM();
    lines.forEach(l => {
      const g = l.parentNode, me = g.querySelector("text").textContent, ends = (g.getAttribute("aria-label").match(/partials (\d+) and (\d+)/) || []).slice(1).map(Number);
      const x1 = +l.getAttribute("x1"), y1 = +l.getAttribute("y1"), x2 = +l.getAttribute("x2"), y2 = +l.getAttribute("y2");
      const seen = new Set();
      for (let k = 0; k <= 200; k++) {
        const p = svg.createSVGPoint(); p.x = x1 + (x2 - x1) * k / 200; p.y = y1 + (y2 - y1) * k / 200;
        const s = p.matrixTransform(ctm);
        items.forEach(it => { if (it.g === g || it.kind === "chip" || (it.kind === "numeral" && ends.includes(it.n))) return; const b = it.b; if (s.x > b.left - 3 && s.x < b.right + 3 && s.y > b.top - 3 && s.y < b.bottom + 3) seen.add(`line "${me}" through ${it.kind} "${it.text}"`); });
      }
      coll.push(...seen);
    });
    const sb = svg.getBoundingClientRect();
    return { coll, svg: { x: sb.x, y: sb.y + window.scrollY, w: sb.width, h: sb.height }, minFont: Math.min(...[...svg.querySelectorAll("text")].filter(t=>t.textContent.trim()).map(t => parseFloat(getComputedStyle(t).fontSize) * ctm.a)) };
  });
  const panel = await page.$(".panel.ladder");
  const shot = `${name}-${present === "on" ? "projector" : "normal"}.png`;
  await panel.screenshot({ path: join(here, shot) });
  out.runs.push({ present, collisions: r.coll, count: r.coll.length, smallest_text_px: +r.minFont.toFixed(1), shot });
  await page.close();
}
await browser.close();
writeFileSync(join(here, `${name}-collisions.json`), JSON.stringify(out, null, 2));
for (const r of out.runs) { console.log(`${name} · present ${r.present} · ${r.count} collisions · smallest text ${r.smallest_text_px}px`); r.collisions.forEach(c => console.log("   " + c)); }
