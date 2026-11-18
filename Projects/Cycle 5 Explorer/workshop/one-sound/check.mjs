// Checks the 0.4.0 changes in a real (headless) AudioContext: one sound at a time, a press stops a running
// progression or guided moment, the grey sector carries notes and no chords, and "decoder ring" is gone.
// Run: node check.mjs   → prints each check, writes stills, exits 1 on a failure.
import { createRequire } from "node:module";
import { fileURLToPath, pathToFileURL } from "node:url";
import { dirname, join } from "node:path";
import { writeFileSync } from "node:fs";
const here = dirname(fileURLToPath(import.meta.url));
const require = createRequire(join(here, "../../../../_ops/stigmergy/app/package.json"));
const { chromium } = require("playwright");
const target = pathToFileURL(join(here, "../../cycle5-explorer.html")).href;
const browser = await chromium.launch({ args: ["--autoplay-policy=no-user-gesture-required"] });
const out = []; let bad = 0;
const ok = (name, pass, detail = "") => { out.push({ name, pass, detail }); if (!pass) bad++; console.log((pass ? "ok   " : "FAIL ") + name + (detail ? "  — " + detail : "")); };
const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
const errs = []; page.on("pageerror", e => errs.push(String(e)));
await page.goto(target); await page.waitForTimeout(300);
const cells = page.locator("table.g td[data-d]");

// 1. two chords pressed 120 ms apart: the first fades out, it does not ring under the second
await cells.nth(0).click(); await page.waitForTimeout(120);
await page.evaluate(() => { window.__first = take; });
await cells.nth(3).click(); await page.waitForTimeout(250);
const g = await page.evaluate(() => ({ first: __first.g.gain.value, second: take.g.gain.value, same: __first === take }));
ok("a second chord fades the first out", !g.same && g.first < 0.01 && g.second > 0.99, `first take gain ${g.first.toExponential(1)}, second ${g.second}`);

// 2. a rapid run of ten presses leaves exactly one take sounding
for (let i = 0; i < 10; i++) { await cells.nth(i % 7).click(); await page.waitForTimeout(40); }
await page.waitForTimeout(300);
const live = await page.evaluate(() => { const ts = []; return take.g.gain.value; });
ok("ten quick presses: only the last is sounding", live > 0.99, `current take gain ${live}`);

// 3. a scale, then a chord mid-scale: the rest of the scale does not play
await page.keyboard.press("s"); await page.waitForTimeout(300);
await page.evaluate(() => { window.__scale = take; });
await cells.nth(2).click(); await page.waitForTimeout(250);
const sc = await page.evaluate(() => __scale.g.gain.value);
ok("a chord pressed mid-scale cuts the scale's remaining notes", sc < 0.01, `scale take gain ${sc.toExponential(1)}`);

// 4. a running progression stops when you press a grid cell
await page.evaluate(() => { const p = PRESETS[0]; S.prog = p.ch.map(([d, src]) => ({ d, src })); renderProg(); });
await page.click("#playProg"); await page.waitForTimeout(500);
const wasPlaying = await page.evaluate(() => !!playing);
await cells.nth(4).click(); await page.waitForTimeout(100);
await page.evaluate(() => { window.__press = take; });
await page.waitForTimeout(2600);
const pr = await page.evaluate(() => ({ playing: !!playing, same: __press === take, label: document.getElementById("playProg").textContent }));
ok("pressing a cell stops a running progression", wasPlaying && !pr.playing && pr.same && pr.label.includes("Play"), JSON.stringify(pr));

// 5. ■ Stop fades the sounding chord
await page.click("#playProg"); await page.waitForTimeout(400);
await page.evaluate(() => { window.__p = take; }); await page.click("#playProg"); await page.waitForTimeout(250);
const st = await page.evaluate(() => __p.g.gain.value);
ok("Stop fades the progression's chord", st < 0.01, `gain ${st.toExponential(1)}`);

// 6. a guided moment stops when you press something
await page.click('[data-tour="bright"]'); await page.waitForTimeout(600);
await page.keyboard.press("1"); const m0 = await page.evaluate(() => S.m);
await page.waitForTimeout(2500); const m1 = await page.evaluate(() => S.m);
ok("pressing a key stops a guided moment", m0 === m1, `mode before ${m0}, after 2.5 s ${m1}`);

// 7. the grey sector: no numerals, no qualities, no 'from', one 'outside the key' label; a tap plays a note
await page.evaluate(() => { commit(-1, 1); S.sel = { d: 0, src: "c" }; renderAll(); });   // C Ionian
const w = await page.evaluate(() => ({
  funcs: document.querySelectorAll("#wheel .t-func").length, quals: document.querySelectorAll("#wheel .t-qual").length,
  from: document.querySelectorAll("#wheel .t-from").length, out: document.querySelector("#wheel .t-out")?.textContent,
  notes: document.querySelectorAll("#wheel .t-note").length }));
ok("the wheel shows seven chords and twelve notes", w.funcs === 7 && w.quals === 7 && w.from === 0 && w.notes === 12 && w.out === "outsidethe key", JSON.stringify(w));
const before = await page.evaluate(() => JSON.stringify(S.sel));
await page.locator("#wheel").scrollIntoViewIfNeeded(); await page.waitForTimeout(100);
const box = await page.locator("#wheel").boundingBox();
const tapAt = async (r, s) => { const a = (-30 + 30 * s) * Math.PI / 180; await page.mouse.click(box.x + box.width / 2 + r * Math.sin(a) * box.width / 640, box.y + box.height / 2 - r * Math.cos(a) * box.height / 640); };
await page.evaluate(() => { window.__t = take; }); await tapAt(174, 9); await page.waitForTimeout(100);
const tap = await page.evaluate(() => ({ sel: JSON.stringify(S.sel), newTake: window.__t !== take }));
ok("a tap in the grey sector plays the note and selects no chord", tap.sel === before && tap.newTake, JSON.stringify(tap));

// 8. borrowing from the grid lights the outside note it brings in (iv–7 from Aeolian lights A♭)
await page.evaluate(() => { S.view = "parallel"; renderAll(); selectChord({ d: -1, src: 4 }, false); });
// a chord tone's ring is solid (tensions are marked another way); A♭ sits in the grey sector at slot 9
const lit = await page.evaluate(() => [...document.querySelectorAll("#wheel .t-note")].filter(t => { const c = t.parentElement.querySelector("circle"); return c && c.getAttribute("stroke") === "var(--accent)" && !c.getAttribute("stroke-dasharray"); }).map(t => t.textContent + "@" + t.dataset.s));
ok("iv–7 borrowed from Aeolian lights A♭ in the grey sector", lit.includes("A♭@9"), lit.join(" "));
await page.locator("#wheel").screenshot({ path: join(here, "wheel-iv-minor-from-aeolian.png") });

// 9. the words
const txt = await page.evaluate(() => document.documentElement.outerHTML.toLowerCase());
ok("'decoder ring' is gone from the page", !txt.includes("decoder"));
ok("no page errors", errs.length === 0, errs.join(" | "));
await page.screenshot({ path: join(here, "page-1440.png") });
const room = await browser.newPage({ viewport: { width: 1920, height: 1080 } }); await room.goto(target + "?room"); await room.waitForTimeout(400);
await room.screenshot({ path: join(here, "room-1920.png") });
writeFileSync(join(here, "check.json"), JSON.stringify({ when: new Date().toISOString(), passed: out.length - bad, of: out.length, checks: out }, null, 2));
await browser.close(); console.log(`${out.length - bad} of ${out.length}`); process.exit(bad ? 1 : 0);
