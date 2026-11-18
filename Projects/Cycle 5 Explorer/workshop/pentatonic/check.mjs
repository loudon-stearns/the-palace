// Checks the 0.5.0 pentatonic layer in a headless browser: the band on the wheel, the frame on the line of
// fifths, the marks in the scale grid, the inspector line, the sound, the guided moment. Writes stills.
// Run: node check.mjs   → prints each check, writes check.json and stills, exits 1 on a failure.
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
// record what the page plays: every voice() call's MIDI note
await page.evaluate(() => { window.__notes = []; const v = window.voice; window.voice = (m, ...a) => { __notes.push(m); return v(m, ...a); }; });

ok("off by default: no band, no frame", await page.evaluate(() => !document.querySelector(".pentband") && !document.querySelector(".pwin")));

// major in C Ionian
await page.click('#pentSeg [data-v="major"]'); await page.waitForTimeout(1800);
let r = await page.evaluate(() => ({
  band: !!document.querySelector(".pentband"),
  notes: [...document.querySelectorAll("#scaleGrid tr.cur td.pent small")].map(n => n.textContent).join(" "),
  marks: [...document.querySelectorAll("#scaleGrid .pmark")].map(i => i.textContent).join("|"),
  fact: document.querySelector("#modePanel .facts").textContent.replace(/\s+/g, " "),
  played: __notes.join(","),
}));
ok("major: band drawn on the wheel", r.band);
ok("major: C Ionian row underlines C D E G A", r.notes === "C D E G A", r.notes);
ok("major: ● on Lydian, Ionian, Mixolydian only", r.marks === "●|●|●||||", r.marks);
ok("major: inspector says it sits whole inside C Ionian", /sits whole inside C Ionian/.test(r.fact), r.fact.slice(r.fact.indexOf("Pentatonic")));
ok("major: plays C D E G A C up", r.played === "60,62,64,67,69,72", r.played);

// minor over C Ionian: the outside notes come in, spelled E♭ and B♭, at full strength
await page.evaluate(() => { __notes = []; }); await page.click('#pentSeg [data-v="minor"]'); await page.waitForTimeout(1800);
r = await page.evaluate(() => ({
  wheel: [...document.querySelectorAll("#noteRot .t-note")].map(t => t.textContent + (t.getAttribute("opacity") === "1" ? "" : "~")).join(" "),
  fact: document.querySelector("#modePanel .facts").textContent.replace(/\s+/g, " "),
  played: __notes.join(","),
  frame: (() => { const w = document.querySelector(".lof .win").getBoundingClientRect(), p = document.querySelector(".lof .pwin").getBoundingClientRect(); return { winL: w.left, pL: p.left, cw: 46 }; })(),
}));
ok("minor over C Ionian: wheel shows E♭ and B♭ at full strength", /E♭ /.test(r.wheel + " ") && /B♭ /.test(r.wheel + " ") && !/E♭~|B♭~/.test(r.wheel), r.wheel);
ok("minor over C Ionian: inspector names ♭3 ♭7 from outside", /brings in ♭3 ♭7 \(E♭, B♭\) from outside/.test(r.fact));
ok("minor: plays C E♭ F G B♭ C", r.played === "60,63,65,67,70,72", r.played);
ok("minor over C Ionian: frame starts two cells left of the key's window (sticks out)", Math.round((r.frame.winL - r.frame.pL) / 46) === 2, JSON.stringify(r.frame));
await page.screenshot({ path: join(here, "minor-over-c-ionian-1440.png"), fullPage: false });
await page.locator(".lof").screenshot({ path: join(here, "strip-minor-over-c-ionian.png") });

// A Aeolian with minor: whole, no outside
await page.evaluate(() => { setTonic(3); setMode(4, "tonic"); }); await page.waitForTimeout(200);
r = await page.evaluate(() => document.querySelector("#modePanel .facts").textContent.replace(/\s+/g, " "));
ok("A Aeolian (via setTonic/setMode): minor pentatonic sits whole", /A minor pentatonic: A C D E G/.test(r) && /sits whole inside A Aeolian/.test(r));
await page.locator("#wheel").screenshot({ path: join(here, "wheel-a-minor-pentatonic.png") });

// keyboard M cycles off → major → minor → off
await page.evaluate(() => setPent("off"));
const seqM = []; for (let i = 0; i < 3; i++) { await page.keyboard.press("m"); seqM.push(await page.evaluate(() => S.pent)); }
ok("M cycles major, minor, off", seqM.join(",") === "major,minor,off", seqM.join(","));

// relative view: underlines follow the notes
await page.evaluate(() => { setTonic(0); setMode(1, "tonic"); setPent("major"); S.view = "relative"; renderGrids(); });
r = await page.evaluate(() => [...document.querySelectorAll("#scaleGrid tr:nth-child(2) td")].map(td => td.classList.contains("pent") ? "x" : ".").join(""));
ok("relative view: F C G D A E B columns marked .xxxxx. ", r === ".xxxxx.", r);
await page.evaluate(() => { S.view = "parallel"; renderGrids(); });

// guided moment runs the six modes and can be stopped
await page.evaluate(() => { __modes = []; const c = window.commit; window.commit = (L, m, ...a) => { __modes.push(m); return c(L, m, ...a); }; });
await page.click('[data-tour="pent"]'); await page.waitForTimeout(400);
const p0 = await page.evaluate(() => [S.pent, S.m]);
await page.waitForTimeout(5400); const p1 = await page.evaluate(() => [S.pent, S.m]);
await page.keyboard.press("1"); await page.waitForTimeout(5500); const p2 = await page.evaluate(() => [S.pent, S.m]);
ok("guided moment: starts major on Lydian and moves on", p0.join() === "major,0" && p1[1] === 1, `${p0} → ${p1}`);
ok("guided moment: a key press stops it", p1[1] === p2[1], `${p1} → ${p2}`);

// room view and phosphor stills
await page.setViewportSize({ width: 1920, height: 1080 });
await page.evaluate(() => { document.body.classList.add("room"); setTonic(0); setMode(1, "tonic"); setPent("major"); renderWheel(); });
await page.waitForTimeout(300); await page.screenshot({ path: join(here, "scale-grid-room-1920-major.png") });
const roomCtl = await page.evaluate(() => getComputedStyle(document.querySelector("#pentSeg").closest(".ctl")).display !== "none");
ok("room view keeps the pentatonic switch visible", roomCtl);
await page.evaluate(() => { document.body.classList.remove("room"); setTheme("phosphor"); setPent("minor"); });
await page.setViewportSize({ width: 1440, height: 900 }); await page.waitForTimeout(200);
await page.locator("#wheel").screenshot({ path: join(here, "wheel-phosphor-minor-over-c-ionian.png") });

ok("no page errors", errs.length === 0, errs.join(" | "));
writeFileSync(join(here, "check.json"), JSON.stringify({ ran: new Date().toISOString(), checks: out }, null, 1));
await browser.close(); process.exit(bad ? 1 : 0);
