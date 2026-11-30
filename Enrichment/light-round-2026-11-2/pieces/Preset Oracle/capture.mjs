// Capture one card from a copy of the Preset Oracle, as the instrument deals it when a reader types its name.
// Drives oracle-copy-1315454d.html (a byte copy of Projects/Preset Oracle/oracle/Preset Oracle — the oracle.html
// at commit 1315454d) in headless Chrome over the DevTools protocol, the way the project's own
// oracle/tools/click-through.mjs does. Nothing in the project's folder is opened for writing.
//
// What this script does to the instrument, all of it named in lines.md:
//   - Math.random is replaced, before the page's own script runs, by a seeded generator (mulberry32, SEED),
//     so the stream of random numbers starts the same each run. It does not make the still repeat: the static
//     is redrawn every 90 ms and the eye turns by frame time, so how many numbers are drawn before the still
//     depends on timing. Two seeded runs differed in 5 to 6.5% of pixels, nearly all in the static and the iris.
//   - The pointer is parked at POINTER (a point on the card), so the eye's pupil sits there.
//   - The transmission is never rubbed or tuned. One thing is restyled: its text under the static is made
//     transparent (see below), because the static lets about 8% of it through.
//
// Usage: node capture.mjs [out.png] [pointerX,pointerY]      (writes the plate and capture.json beside itself)
import { spawn } from "node:child_process";
import { writeFileSync, readFileSync, mkdtempSync } from "node:fs";
import { createHash } from "node:crypto";
import { tmpdir } from "node:os";
import { join, dirname } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const COPY = join(here, "oracle-copy-1315454d.html");
const COPY_SHA = "c324ac11a839956f143e9ef6d5d86672510b60fde7c25163833f24a4e16f82c0";
const SEED = 7;
const WORD = "heraclitus";              // typed, as a reader would type it; the oracle deals the card whose name holds it
const WANT = "heraclitus-flux-wav";
const out = process.argv[2] || join(here, "plate.png");
const POINTER = (process.argv[3] || "700,1100").split(",").map(Number);   // css px in a 1400-wide window

const sha = createHash("sha256").update(readFileSync(COPY)).digest("hex");
if (sha !== COPY_SHA) { console.error("the copy is not the 1315454d instrument:", sha); process.exit(2); }

const CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
const port = 9800 + (process.pid % 150);
const chrome = spawn(CHROME, ["--headless=new", `--remote-debugging-port=${port}`, "--window-size=1400,1400", "--hide-scrollbars",
  "--mute-audio", `--user-data-dir=${mkdtempSync(join(tmpdir(), "oracle-capture-"))}`, "about:blank"], { stdio: "ignore" });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
let tabs;
for (let i = 0; i < 40; i++) { try { tabs = await (await fetch(`http://127.0.0.1:${port}/json`)).json(); break; } catch { await sleep(250); } }
const ws = new WebSocket(tabs.find((t) => t.type === "page").webSocketDebuggerUrl);
await new Promise((r) => (ws.onopen = r));
let id = 0; const waiting = new Map(); const errors = [];
ws.onmessage = (m) => { const d = JSON.parse(m.data); if (waiting.has(d.id)) { waiting.get(d.id)(d); waiting.delete(d.id); } if (d.method === "Runtime.exceptionThrown") errors.push(d.params.exceptionDetails.exception?.description || d.params.exceptionDetails.text); };
const send = (method, params = {}) => new Promise((r) => { const n = ++id; waiting.set(n, r); ws.send(JSON.stringify({ id: n, method, params })); });
const js = async (expr) => (await send("Runtime.evaluate", { expression: expr, returnByValue: true, awaitPromise: true })).result.result.value;
const mouse = (type, x, y) => send("Input.dispatchMouseEvent", { type, x, y, button: "none" });
async function key(k) { await send("Input.dispatchKeyEvent", { type: "keyDown", key: k, text: k }); await send("Input.dispatchKeyEvent", { type: "keyUp", key: k }); await sleep(60); }

await send("Runtime.enable"); await send("Page.enable");
await send("Emulation.setDeviceMetricsOverride", { width: 1400, height: 1400, deviceScaleFactor: 2, mobile: false });
await send("Page.addScriptToEvaluateOnNewDocument", { source: `(() => { let a = ${SEED} >>> 0; Math.random = () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; })();` });
await send("Page.navigate", { url: pathToFileURL(COPY).href });
await sleep(2500);
await js("document.fonts.ready.then(() => true)");

await mouse("mouseMoved", POINTER[0], POINTER[1]);
await js("document.activeElement && document.activeElement.blur()");
for (const k of WORD) await key(k);
// let the name and theme decode, the fade-in and the deal's dilation settle; keep the pointer recent so the eye follows it
for (let i = 0; i < 8; i++) { await sleep(450); await mouse("mouseMoved", POINTER[0] + (i % 2), POINTER[1]); }

// The static is drawn at alpha 235 of 255, so about 8% of the transmission's gold text shows through it.
// A maker's difference test (static frozen, text on and off) found the words, and a median high-pass on one
// still showed traces of them. So the text under the static is made transparent before the still is taken;
// the static itself is the instrument's own. The transmission stays hidden, as the coordinator asked.
await js("(() => { document.getElementById('ptrans').style.color = 'transparent'; return true; })()");
await sleep(200);
const state = await js("window.oracle.state()");
const facts = await js(`(() => {
  const box = document.getElementById("challengeBox").getBoundingClientRect();
  const rel = (el) => { const r = el.getBoundingClientRect(); return { x: r.x - box.x, y: r.y - box.y, w: r.width, h: r.height }; };
  const c = document.getElementById("challengeContent");
  return {
    box: { x: box.x, y: box.y, w: box.width, h: box.height },
    parts: {
      name: rel(document.getElementById("pname")),
      theme: rel(c.querySelectorAll(".section")[0]),
      quote: rel(c.querySelector(".philosophical-quote")),
      guidance: rel(c.querySelectorAll(".section")[1]),
      hints: rel(c.querySelectorAll(".section")[2]),
      transmission: rel(c.querySelector(".section.transmission")),
      themeText: rel(document.getElementById("ptheme")),
      guidanceText: rel(c.querySelectorAll(".section")[1].querySelector(".section-content")),
    },
    name: document.getElementById("pname").textContent,
    theme: document.getElementById("ptheme").textContent,
    guidance: c.querySelectorAll(".section")[1].querySelector(".section-content").textContent,
    hintsUp: c.querySelectorAll(".hint-tag:not(.down)").length,
    hintsDown: c.querySelectorAll(".hint-tag.down").length,
    hintAside: document.getElementById("hintAside").textContent,
    staticClear: document.getElementById("staticWrap").classList.contains("clear"),
    staticOpacity: getComputedStyle(document.getElementById("static")).opacity,
    eyeDozing: document.getElementById("bigeye").classList.contains("dozing"),
    mood: document.getElementById("mood").textContent,
    visibleWords: (() => { const t = [document.getElementById("pname").textContent, document.getElementById("ptheme").textContent,
      c.querySelector(".philosophical-quote").textContent, c.querySelectorAll(".section")[1].querySelector(".section-content").textContent,
      ...[...c.querySelectorAll(".hint-tag:not(.down)")].map((h) => h.textContent),
      ...[...c.querySelectorAll(".section-title")].map((s) => s.textContent)].join(" ");
      return t.split(/\\s+/).filter(Boolean).length; })(),
  };
})()`);

const ok = state.current === WANT && facts.hintsDown === 2 && facts.hintsUp === 2 && !facts.staticClear && errors.length === 0;
const pad = 10, b = facts.box;
const shot = await send("Page.captureScreenshot", { format: "png", clip: { x: b.x - pad, y: b.y - pad, width: b.w + 2 * pad, height: b.h + 2 * pad, scale: 1 } });
writeFileSync(out, Buffer.from(shot.result.data, "base64"));
const record = { copy: "oracle-copy-1315454d.html", copy_sha256: sha, seed: SEED, typed: WORD, pointer_css: POINTER, window_css: [1400, 1400], device_scale: 2, crop_pad_css: pad, dealt: state.current, ok, errors, ...facts };
writeFileSync(out.replace(/\.png$/, ".json"), JSON.stringify(record, null, 1));
console.log(ok ? "OK" : "NOT OK", state.current, `hints up ${facts.hintsUp} down ${facts.hintsDown}`, `static clear ${facts.staticClear}`, errors.join(" | "));
chrome.kill();
process.exit(ok ? 0 : 1);
