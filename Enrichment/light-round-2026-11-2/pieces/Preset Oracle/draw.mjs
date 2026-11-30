// Drawn SVG: the captured card (plate.png, from capture.mjs) on Drafting Table paper, its six parts numbered
// in the order of the page's list, and one red thread from the theme to the technical guidance.
// Every position comes from capture.json, measured from the instrument's own layout at capture time.
// Writes one-card-whole.svg and one-card-whole.png (rasterised by headless Chrome at 2x).
// Usage: node draw.mjs
import { spawn } from "node:child_process";
import { readFileSync, writeFileSync, mkdtempSync } from "node:fs";
import { tmpdir } from "node:os";
import { join, dirname } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const cap = JSON.parse(readFileSync(join(here, "plate.json"), "utf8"));
if (!cap.ok || cap.dealt !== "heraclitus-flux-wav") { console.error("the capture did not deal the card as expected"); process.exit(2); }
const plate = readFileSync(join(here, "plate.png"));
const pw = plate.readUInt32BE(16), ph = plate.readUInt32BE(20);          // PNG IHDR width, height

// Drafting Table paper inks, as Enrichment/light-round-2026-11/lib.py line 10 copies them
const PAPER = "#f0eee5", INK = "#1a1916", INK2 = "#3a3a35", INK3 = "#6a6862", RULE = "#b8b09a", RED = "#c8261a";
const FONT = `font-family="'JetBrains Mono','IBM Plex Mono',ui-monospace,Menlo,monospace"`;

const W = 1000, PX = 196, PY = 64, PWIDTH = W - PX - 18;           // plate placement in the picture
const k = PWIDTH / pw, PH = ph * k;                                  // svg units per plate pixel
const css = (v) => (v + cap.crop_pad_css) * cap.device_scale * k;    // a css offset in the card -> svg units in the plate
const H = Math.ceil(PY + PH + 92);

const parts = [
  ["name", "name"], ["theme", "theme"], ["quote", "quote"],
  ["guidance", "guidance"], ["hints", "four hints"], ["transmission", "transmission"],
];
const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;");
const text = (x, y, s, size, fill, extra = "") => `<text x="${x.toFixed(1)}" y="${y.toFixed(1)}" font-size="${size}" fill="${fill}" ${extra}>${esc(s)}</text>`;

let g = "";
const cy = {};
parts.forEach(([key, label], i) => {
  const r = cap.parts[key];
  const y = PY + css(r.y + r.h / 2);
  cy[key] = y;
  const cx = 34;
  g += `<circle cx="${cx}" cy="${y.toFixed(1)}" r="14" fill="none" stroke="${INK}" stroke-width="1.6"/>`;
  g += text(cx, y + 5.5, String(i + 1), 16, INK, `text-anchor="middle" font-weight="700"`);
  g += text(cx + 24, y + 5.5, label, 15, INK2);
  g += `<line x1="${(cx + 28 + label.length * 9.2).toFixed(1)}" y1="${y.toFixed(1)}" x2="${(PX - 6).toFixed(1)}" y2="${y.toFixed(1)}" stroke="${RULE}" stroke-width="1"/>`;
});

// red boxes round the theme's words and the guidance's words, on the plate
const box = (r) => {
  const x = PX + css(r.x) - 6, y = PY + css(r.y) - 4, w = r.w * cap.device_scale * k + 12, h = r.h * cap.device_scale * k + 8;
  return `<rect x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="${w.toFixed(1)}" height="${h.toFixed(1)}" rx="4" fill="none" stroke="${PAPER}" stroke-width="5" opacity=".55"/>` +
         `<rect x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="${w.toFixed(1)}" height="${h.toFixed(1)}" rx="4" fill="none" stroke="${RED}" stroke-width="2.6"/>`;
};
const themeText = cap.parts.themeText, guideText = cap.parts.guidanceText;
// the theme's words fill only part of their line; box the words, not the line
const themeWords = { ...themeText, w: Math.min(themeText.w, cap.theme.length * 0.63 * 16.8) };
g += box(themeWords) + box(guideText);

// the thread: from the theme's box, down the plate's left edge, into the guidance's box
const tY = PY + css(themeText.y + themeText.h / 2), gY = PY + css(guideText.y + guideText.h / 2);
const xEdge = PX + css(themeText.x) - 6, xBend = PX - 16;
g += `<path d="M ${xEdge.toFixed(1)} ${tY.toFixed(1)} C ${xBend - 34} ${tY.toFixed(1)}, ${xBend - 34} ${gY.toFixed(1)}, ${xEdge.toFixed(1)} ${gY.toFixed(1)}" fill="none" stroke="${RED}" stroke-width="2.6"/>`;
g += `<path d="M ${(xEdge - 9).toFixed(1)} ${(gY - 5).toFixed(1)} L ${xEdge.toFixed(1)} ${gY.toFixed(1)} L ${(xEdge - 9).toFixed(1)} ${(gY + 5).toFixed(1)}" fill="none" stroke="${RED}" stroke-width="2.6"/>`;
// the word sits between the quote's label and the guidance's label, just left of the thread's bow
const mid = (cy.quote + cy.guidance) / 2;
g += text(xBend - 32, mid + 6, "seeds", 16, RED, `text-anchor="end" font-weight="700"`);

const svg = `<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 ${W} ${H}" width="${W}" height="${H}" ${FONT}>
<rect width="${W}" height="${H}" fill="${PAPER}"/>
${text(18, 38, "One card, whole: HERACLITUS_FLUX.wav", 22, INK, `font-weight="700"`)}
<image x="${PX}" y="${PY}" width="${PWIDTH.toFixed(1)}" height="${PH.toFixed(1)}" xlink:href="data:image/png;base64,${plate.toString("base64")}"/>
<rect x="${PX}" y="${PY}" width="${PWIDTH.toFixed(1)}" height="${PH.toFixed(1)}" fill="none" stroke="${INK}" stroke-width="1"/>
${g}
${text(18, PY + PH + 34, "The theme seeds the constraint. Typical of the deck; this card is shown because the page quotes it.", 15, RED)}
${text(18, PY + PH + 62, "As the oracle deals it when its name is typed: two hints face-up, the transmission under static.", 15, INK3)}
</svg>
`;
writeFileSync(join(here, "one-card-whole.svg"), svg);

// words added by the drawing (the card's own words are the instrument's, counted in plate.json)
const added = ["One card, whole: HERACLITUS_FLUX.wav", ...parts.map((p) => p[1]), "1 2 3 4 5 6", "seeds",
  "The theme seeds the constraint. Typical of the deck; this card is shown because the page quotes it.",
  "As the oracle deals it when its name is typed: two hints face-up, the transmission under static."].join(" ").split(/\s+/).filter((w) => /[A-Za-z]/.test(w)).length;

// rasterise through headless Chrome at 2x
const CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
const port = 9960 + (process.pid % 30);
const chrome = spawn(CHROME, ["--headless=new", `--remote-debugging-port=${port}`, "--hide-scrollbars", `--user-data-dir=${mkdtempSync(join(tmpdir(), "oracle-draw-"))}`, "about:blank"], { stdio: "ignore" });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
let tabs; for (let i = 0; i < 40; i++) { try { tabs = await (await fetch(`http://127.0.0.1:${port}/json`)).json(); break; } catch { await sleep(250); } }
const ws = new WebSocket(tabs.find((t) => t.type === "page").webSocketDebuggerUrl); await new Promise((r) => (ws.onopen = r));
let id = 0; const waiting = new Map();
ws.onmessage = (m) => { const d = JSON.parse(m.data); if (waiting.has(d.id)) { waiting.get(d.id)(d); waiting.delete(d.id); } };
const send = (method, params = {}) => new Promise((r) => { const n = ++id; waiting.set(n, r); ws.send(JSON.stringify({ id: n, method, params })); });
await send("Page.enable");
await send("Emulation.setDeviceMetricsOverride", { width: W, height: H, deviceScaleFactor: 2, mobile: false });
await send("Page.navigate", { url: pathToFileURL(join(here, "one-card-whole.svg")).href }); await sleep(1500);
const shot = await send("Page.captureScreenshot", { format: "png", clip: { x: 0, y: 0, width: W, height: H, scale: 1 } });
writeFileSync(join(here, "one-card-whole.png"), Buffer.from(shot.result.data, "base64"));
chrome.kill();
writeFileSync(join(here, "drawing.json"), JSON.stringify({ width: W, height: H, plate_px: [pw, ph], plate_scale_svg_per_px: +k.toFixed(4), card_css_scale: +(k * cap.device_scale).toFixed(4), words_added: added, card_words_visible: cap.visibleWords }, null, 1));
console.log("drawn", W, "x", H, "words added", added, "card words", cap.visibleWords);
