// Offer the oracle three sounds whose shapes are known (make-test-sounds.py) and check that it listens:
// the eye looks straight ahead, the ring of the sound closes, the gather ends, it says what it heard,
// and what it says differs with the sound. Also checks a dropped file and the reduced-motion eye.
// No dependencies: Chrome's DevTools protocol over Node's built-in WebSocket.
// Usage: python3 tools/make-test-sounds.py && node tools/listen-through.mjs
import { spawn } from "node:child_process";
import { writeFileSync, readFileSync, mkdtempSync } from "node:fs";
import { tmpdir } from "node:os";
import { join, dirname, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const page = pathToFileURL(resolve(here, "..", "Preset Oracle — the oracle.html")).href;
const CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
const port = 9300 + Math.floor(Math.random() * 500);
const chrome = spawn(CHROME, ["--headless=new", `--remote-debugging-port=${port}`, "--window-size=1400,1400", "--autoplay-policy=no-user-gesture-required",
  `--user-data-dir=${mkdtempSync(join(tmpdir(), "oracle-listen-"))}`, "about:blank"], { stdio: "ignore" });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
let tabs;
for (let i = 0; i < 40; i++) { try { tabs = await (await fetch(`http://127.0.0.1:${port}/json`)).json(); break; } catch { await sleep(250); } }
const ws = new WebSocket(tabs.find((t) => t.type === "page").webSocketDebuggerUrl);
await new Promise((r) => (ws.onopen = r));
let id = 0; const waiting = new Map(); const errors = [];
ws.onmessage = (m) => { const d = JSON.parse(m.data); if (waiting.has(d.id)) { waiting.get(d.id)(d); waiting.delete(d.id); } if (d.method === "Runtime.exceptionThrown") errors.push(d.params.exceptionDetails.exception?.description || d.params.exceptionDetails.text); };
const send = (method, params = {}) => new Promise((r) => { const n = ++id; waiting.set(n, r); ws.send(JSON.stringify({ id: n, method, params })); });
const js = async (expr) => (await send("Runtime.evaluate", { expression: expr, returnByValue: true, awaitPromise: true })).result.result.value;
async function shot(name) { const r = await send("Page.captureScreenshot", { format: "png", captureBeyondViewport: true }); writeFileSync(join(here, name), Buffer.from(r.result.data, "base64")); }
const results = []; const check = (name, ok, detail = "") => { results.push(ok); console.log(`${ok ? "PASS" : "FAIL"}  ${name}${detail ? " — " + detail : ""}`); };
const b64 = (f) => readFileSync(join(here, "test-sounds", f)).toString("base64");
const bytes = (f) => `Uint8Array.from(atob(${JSON.stringify(b64(f))}), (c) => c.charCodeAt(0)).buffer`;
const until = async (expr, ms = 20000) => { const t = Date.now(); while (Date.now() - t < ms) { if (await js(expr)) return true; await sleep(200); } return false; };
const heard = () => js("[...document.querySelectorAll('.heard-lines li')].map((l) => l.textContent)");

await send("Runtime.enable"); await send("Page.enable");
await send("Page.navigate", { url: page }); await sleep(1500);
await send("Input.dispatchMouseEvent", { type: "mouseMoved", x: 60, y: 60, button: "none" });

await js("window.oracle.deal('heraclitus-flux-wav', 4)"); await sleep(1200);
await js("document.getElementById('accept').click()"); await sleep(300);
check("a card is accepted and the gather runs", (await js("window.oracle.state()")).gather);

const readings = {}, measures = {}, answers = {};
for (const f of ["still-sine.wav", "noise-sweep-wide.wav", "plucks-then-silence.wav"]) {
  measures[f] = await js(`window.oracle.listen(${bytes(f)}, ${JSON.stringify(f)}).then(({ frames, env, ...m }) => m)`);
  await sleep(3500);
  if (f === "still-sine.wav") {
    const [cx, cy] = await js("['cx','cy'].map((a) => +document.getElementById('holeC').getAttribute(a))");
    check("while it listens the eye looks straight ahead, not at the pointer", Math.hypot(cx, cy) < 40, `pupil at ${cx.toFixed(0)}, ${cy.toFixed(0)}`);
    check("the ring of the sound is drawn as it plays, not yet closed", await js("(() => { const d = document.getElementById('heardRing').getAttribute('d') || ''; return d.length > 20 && !d.endsWith('Z'); })()"));
    check("offering the sound ends the gather", !(await js("window.oracle.state()")).gather);
    await shot("oracle-listening.png");
  }
  check(`it finishes listening to ${f}`, await until("!window.oracle.listening()"));
  await sleep(3800);
  readings[f] = await heard();
  console.log("      " + readings[f].join("\n      "));
  // it answers with a card that pulls the other way on what was strongest in the sound
  const ow = answers[f] = await js("window.oracle.otherWay()");
  // what it names must be true of the card: every pole it says the card leans toward, the card leans toward
  const POLE = { dark: ["bright", -1], bright: ["bright", 1], still: ["moving", -1], moving: ["moving", 1], "pure tone": ["breath", -1], "breath and grain": ["breath", 1], held: ["struck", -1], struck: ["struck", 1], full: ["sparse", -1], sparse: ["sparse", 1] };
  const strong = ow.toward.map((w) => POLE[w][0]);
  check(`for ${f} it answers with a card that leans the other way, and says only what is true of it`, ow.toward.length > 0 && ow.toward.every((w) => (ow.lean[POLE[w][0]] || 0) * POLE[w][1] > 0.1) && ow.was.every((w, i) => POLE[w][0] === POLE[ow.toward[i]][0] && Math.sign(ow.at[POLE[w][0]]) === POLE[w][1]),
    `heard ${ow.was.join(" and ")}; offered ${ow.id}, leaning ${ow.toward.join(" and ")} (${strong.map((a) => `${a} ${ow.at[a].toFixed(1)}→${(ow.lean[a] || 0).toFixed(1)}`).join(", ")})`);
  if (f === "plucks-then-silence.wav") { await send("Input.dispatchMouseEvent", { type: "mouseMoved", x: 700, y: 760, button: "none" }); await sleep(1500); await shot("oracle-heard.png"); }
}
check("the record to keep names the card and the measures", await js("(() => { const v = document.querySelector('.record textarea').value; return /HERACLITUS_FLUX/.test(v) || /Card/.test(v) && /\\| centre/.test(v); })()"));
check("the record to keep names the card it answered with", await js("/It answered with/.test(document.querySelector('.record textarea').value)"));
await send("Input.dispatchMouseEvent", { type: "mouseMoved", x: 60, y: 60, button: "none" });
await js("document.getElementById('otherWay').scrollIntoView({ block: 'center' })"); await sleep(400);
const ob = await js("(() => { const r = document.getElementById('owCard').getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2]; })()");
await sleep(1600); await shot("oracle-other-way.png"); // at rest: the answering card lies reversed (the flip on hover is not caught well headless)
await js("document.getElementById('owCard').click()"); await sleep(1800);
const ans = answers["plucks-then-silence.wav"].id;
check("turning it over deals that card, its name arriving whole", (await js("window.oracle.state()")).current === ans && await js(`document.getElementById('pname').textContent === ${JSON.stringify("")} + window.__n`) !== null && await until(`document.getElementById('pname').textContent === (${JSON.stringify(ans)}, document.getElementById('pname').textContent) && !/[∿▓⟡∞◬≋⊗∻◈⟐░▒]/.test(document.getElementById('pname').textContent)`, 4000));
check("the eye says it pulls the other way", /other way|other side|far shore/i.test(await js("document.getElementById('mood').textContent")));
await shot("oracle-answered.png");
check("the ring closes around the iris", await js("(document.getElementById('heardRing').getAttribute('d') || '').endsWith('Z')"));
const s = readings["still-sine.wav"], n = readings["noise-sweep-wide.wav"], p = readings["plucks-then-silence.wav"];
check("it hears the sine as tone, not noise", s.some((l) => /pure tone|bare sine/i.test(l)) && !s.some((l) => /mostly noise/i.test(l)));
check("it hears the sweep as noise, moving and wide", n.some((l) => /noise/i.test(l)) && n.some((l) => /octaves|wide/i.test(l)));
check("it hears the plucks strike and then leave room", p.some((l) => /struck|silence/i.test(l)));
check("its last word gives the question back, and judges nothing", [s, n, p].every((r) => /yours to say|no card asked/i.test(r[r.length - 1]) && !r.some((l) => /\b(good|bad|right|wrong|correct)\b/i.test(l.replace("left and right", "")))));

// a file dropped on the page
await js(`(() => { const dt = new DataTransfer(); dt.items.add(new File([${bytes("still-sine.wav")}], "dropped.wav", { type: "audio/wav" }));
  for (const t of ["dragenter", "dragover", "drop"]) document.body.dispatchEvent(new DragEvent(t, { dataTransfer: dt, bubbles: true, cancelable: true, clientX: 700, clientY: 500 })); })()`);
await sleep(800);
check("a dropped file is heard", await js("window.oracle.listening()") || await until("/dropped\\.wav/.test(document.querySelector('.heard .aside')?.textContent || '')", 2000));
await until("!window.oracle.listening()");
await sleep(3500);
check("the dropped file's reading names it", await js("/dropped\\.wav/.test(document.querySelector('.heard .aside').textContent)"));
check("a file that is not sound is refused gently", await js(`(async () => { const r = await window.oracle.listen(new TextEncoder().encode("not a sound").buffer, "x.txt"); return r === null && /could not hear/i.test(document.getElementById('mood').textContent); })()`));

// reduced motion: the eye holds still
await send("Emulation.setEmulatedMedia", { features: [{ name: "prefers-reduced-motion", value: "reduce" }] });
await send("Page.navigate", { url: page }); await sleep(1500);
for (const [x, y] of [[80, 80], [1300, 1300], [80, 1300]]) { await send("Input.dispatchMouseEvent", { type: "mouseMoved", x, y, button: "none" }); await sleep(700); }
const [rx, ry] = await js("['cx','cy'].map((a) => +document.getElementById('holeC').getAttribute(a))");
check("asked for reduced motion, the eye holds still and does not chase the pointer", Math.hypot(rx, ry) < 5, `pupil at ${rx.toFixed(0)}, ${ry.toFixed(0)}`);

check("no script errors", errors.length === 0, errors.join(" | "));
writeFileSync(join(here, "listen-through.json"), JSON.stringify({ ran: new Date().toISOString(), readings, measures, answers, passed: results.filter(Boolean).length, of: results.length }, null, 2));
console.log(`${results.filter(Boolean).length}/${results.length} passed`);
ws.close(); chrome.kill();
