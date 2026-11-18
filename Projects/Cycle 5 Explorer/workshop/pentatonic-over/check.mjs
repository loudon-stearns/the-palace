// Checks 0.6.0, the pentatonic over each chord, in a headless browser: the ● on the Chord Tones rows and the
// Chord Function cells, the underlines in Chord Tones, the inspector's line for the selected chord, and the
// sound of "Over this chord". Writes check.json and stills.
// Run: node check.mjs   → prints each check, exits 1 on a failure.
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
await page.evaluate(() => { window.__notes = []; const v = window.voice; window.voice = (m, ...a) => { __notes.push(m); return v(m, ...a); }; });

const rows = () => page.evaluate(() => [...document.querySelectorAll("#toneGrid th.rowh")].map(th => (th.querySelector(".pmark")?.textContent || "") + th.textContent.replace(/●/, "").trim().split(" ")[0]).join(" "));
ok("off: no ● in Chord Tones, no dots in Chord Function", await page.evaluate(() => !document.querySelector("#toneGrid .pmark") && !document.querySelector("#funcGrid .psits")));

await page.evaluate(() => setPent("major")); await page.waitForTimeout(100);
let r = await rows();
ok("C major pentatonic in C Ionian: ● on Cmaj7 D–7 Fmaj7 A–7", r === "●Fmaj7 ●Cmaj7 G7 ●D–7 ●A–7 E–7 B–7(♭5)", r);
r = await page.evaluate(() => [...document.querySelectorAll("#toneGrid tr:nth-child(2) td")].map(td => td.classList.contains("pent") ? "x" : ".").join(""));
ok("Chord Tones underlines the five columns (F C G D A E B → .xxxxx.)", r === ".xxxxx.", r);
r = await page.evaluate(() => [...document.querySelectorAll("#funcGrid tr.cur td")].map(td => td.classList.contains("psits") ? "●" : "·").join(""));
ok("Chord Function, Ionian row: dots on I II IV VI", r === "●●·●·●·", r);
r = await page.evaluate(() => document.querySelectorAll("#funcGrid td.psits").length);
ok("Chord Function: some borrowed chords carry the dot too", r > 4, `${r} cells`);

// select G7: the inspector names C as the avoid 11
await page.evaluate(() => selectChord({ d: 1, src: "c" }, false)); await page.waitForTimeout(100);
r = await page.evaluate(() => document.querySelector("#chordPanel .facts").textContent.replace(/\s+/g, " "));
ok("G7: inspector says C is 11, a half step above a chord tone", /C is 11, a half step above a chord tone/.test(r), r.slice(r.indexOf("over it") - 20));
await page.locator("#chordPanel").screenshot({ path: join(here, "inspector-g7-major-pentatonic.png") });

// select D–7: it sits
await page.evaluate(() => selectChord({ d: 2, src: "c" }, false)); await page.waitForTimeout(100);
r = await page.evaluate(() => document.querySelector("#chordPanel .facts").textContent.replace(/\s+/g, " "));
ok("D–7: inspector says it sits", /It sits on this chord/.test(r));
await page.evaluate(() => { __notes = []; }); await page.click("#bPentOver"); await page.waitForTimeout(200);
r = await page.evaluate(() => __notes.join(","));
ok("Over this chord: D–7 held (D2 F A C), then C D E G A C up and back an octave higher", r === "38,53,60,57,72,74,76,79,81,84,81,79,76,74,72", r);

// minor over C Ionian: sits on none; inspector names the outside notes
await page.evaluate(() => { setPent("minor"); selectChord({ d: 0, src: "c" }, false); }); await page.waitForTimeout(100);
r = await rows();
ok("C minor pentatonic over C Ionian: no ●", !r.includes("●"), r);
r = await page.evaluate(() => document.getElementById("toneNote").textContent);
ok("Chord Tones note says ♭3 and ♭7 are off this grid", /♭3 and ♭7 are not in this key/.test(r), r);
r = await page.evaluate(() => document.querySelector("#chordPanel .facts").textContent.replace(/\s+/g, " "));
ok("Cmaj7 with minor pentatonic: E♭ and B♭ are not in the chord's scale", /E♭ is not in the chord's scale; B♭ is not in the chord's scale/.test(r) || (/E♭ is not in the chord's scale/.test(r) && /B♭ is not in the chord's scale/.test(r)), r.slice(r.indexOf("over it") - 20));

// A Aeolian, minor: the same four chords as C major
await page.evaluate(() => { setTonic(3); setMode(4, "tonic"); }); await page.waitForTimeout(150);
r = await rows();
ok("A minor pentatonic in A Aeolian: ● on A–7 Cmaj7 D–7 Fmaj7", r === "●Fmaj7 ●Cmaj7 G7 ●D–7 ●A–7 E–7 B–7(♭5)", r);

// stills: grids at 1440 with major in C, and the room view; no hidden columns
await page.evaluate(() => { setTonic(0); setMode(1, "tonic"); setPent("major"); selectChord({ d: 1, src: "c" }, false); });
await page.waitForTimeout(150);
await page.locator("#toneGrid").screenshot({ path: join(here, "chord-tones-c-major-pentatonic.png") });
await page.locator("#funcGrid").screenshot({ path: join(here, "chord-function-c-major-pentatonic.png") });
for (const w of [1280, 1440, 1920]) {
  await page.setViewportSize({ width: w, height: 1000 }); await page.waitForTimeout(100);
  r = await page.evaluate(() => [...document.querySelectorAll(".scroll")].map(s => s.scrollWidth - s.clientWidth));
  ok(`no grid hides a column at ${w}`, r.every(x => x <= 1), r.join(","));
}
await page.evaluate(() => { document.body.classList.add("room"); renderWheel(); }); await page.setViewportSize({ width: 1920, height: 1080 }); await page.waitForTimeout(300);
await page.screenshot({ path: join(here, "room-1920-g7.png") });

ok("no page errors", errs.length === 0, errs.join(" | "));
writeFileSync(join(here, "check.json"), JSON.stringify({ ran: new Date().toISOString(), checks: out }, null, 1));
await browser.close(); process.exit(bad ? 1 : 0);
