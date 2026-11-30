// Drawn SVG, the remake after the challenge: the same kept plate.png (never recaptured; its sha256 is checked
// below and again after drawing, in the embedded copy), its six parts numbered in the page's list order,
// red boxes on the theme's and the guidance's words and one red thread between them.
// Changed from draw.mjs: "seeds" sits on the theme's row, so it reads "theme seeds … guidance", not
// "quote seeds guidance"; the instrument's eye is named in the margin; the page's claim and the maker's
// reading are on separate lines under the picture, the reading marked as the maker's.
// Writes one-card-whole-2.svg, one-card-whole-2.png and drawing-2.json.   Usage: node draw2.mjs
import { spawn } from "node:child_process";
import { readFileSync, writeFileSync, mkdtempSync } from "node:fs";
import { createHash } from "node:crypto";
import { tmpdir } from "node:os";
import { join, dirname } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const PLATE_SHA = "478d18a74c457b2b3f9f37ca7b8a28d9bd1d8dfb444997f27b08404d9b9f14f0";   // the plate the challenger tested
const cap = JSON.parse(readFileSync(join(here, "plate.json"), "utf8"));
if (!cap.ok || cap.dealt !== "heraclitus-flux-wav") { console.error("the capture did not deal the card as expected"); process.exit(2); }
const plate = readFileSync(join(here, "plate.png"));
const sha = (b) => createHash("sha256").update(b).digest("hex");
if (sha(plate) !== PLATE_SHA) { console.error("plate.png is not the tested plate:", sha(plate)); process.exit(2); }
const pw = plate.readUInt32BE(16), ph = plate.readUInt32BE(20);          // PNG IHDR width, height

// Drafting Table paper inks, as Enrichment/light-round-2026-11/lib.py line 10 copies them
const PAPER = "#f0eee5", INK = "#1a1916", INK2 = "#3a3a35", INK3 = "#6a6862", RULE = "#b8b09a", RED = "#c8261a";
const FONT = `font-family="'JetBrains Mono','IBM Plex Mono',ui-monospace,Menlo,monospace"`;

const W = 1000, PX = 196, PY = 64, PWIDTH = W - PX - 18;
const k = PWIDTH / pw, PH = ph * k;
const css = (v) => (v + cap.crop_pad_css) * cap.device_scale * k;
const H = Math.ceil(PY + PH + 118);

const parts = [
  ["name", "name"], ["theme", "theme"], ["quote", "quote"],
  ["guidance", "guidance"], ["hints", "four hints"], ["transmission", "transmission"],
];
const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;");
const text = (x, y, s, size, fill, extra = "") => `<text x="${x.toFixed(1)}" y="${y.toFixed(1)}" font-size="${size}" fill="${fill}" ${extra}>${esc(s)}</text>`;
const CH = 9.03;   // JetBrains Mono advance at 15 px (0.602 em)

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
  let lineStart = cx + 28 + label.length * CH;
  if (key === "theme") {   // the thread's word, on the theme's own row
    g += text(lineStart + 4, y + 5.5, "seeds", 15, RED, `font-weight="700"`);
    lineStart += 4 + 5 * CH + 6;
  }
  g += `<line x1="${lineStart.toFixed(1)}" y1="${y.toFixed(1)}" x2="${(PX - 6).toFixed(1)}" y2="${y.toFixed(1)}" stroke="${key === "theme" ? RED : RULE}" stroke-width="${key === "theme" ? 1.6 : 1}"/>`;
});

// the instrument's eye, named once in the margin, below the six
const eyeY = cy.transmission + 62;
g += text(18, eyeY, "arcs and rings:", 14, INK3, `font-style="italic"`);
g += text(18, eyeY + 20, "the oracle's eye", 14, INK3, `font-style="italic"`);

const box = (r) => {
  const x = PX + css(r.x) - 6, y = PY + css(r.y) - 4, w = r.w * cap.device_scale * k + 12, h = r.h * cap.device_scale * k + 8;
  return `<rect x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="${w.toFixed(1)}" height="${h.toFixed(1)}" rx="4" fill="none" stroke="${PAPER}" stroke-width="5" opacity=".55"/>` +
         `<rect x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="${w.toFixed(1)}" height="${h.toFixed(1)}" rx="4" fill="none" stroke="${RED}" stroke-width="2.6"/>`;
};
const themeText = cap.parts.themeText, guideText = cap.parts.guidanceText;
const themeWords = { ...themeText, w: Math.min(themeText.w, cap.theme.length * 0.63 * 16.8) };
g += box(themeWords) + box(guideText);

const tY = PY + css(themeText.y + themeText.h / 2), gY = PY + css(guideText.y + guideText.h / 2);
const xEdge = PX + css(themeText.x) - 6, xBend = PX - 16;
g += `<path d="M ${xEdge.toFixed(1)} ${tY.toFixed(1)} C ${xBend - 34} ${tY.toFixed(1)}, ${xBend - 34} ${gY.toFixed(1)}, ${xEdge.toFixed(1)} ${gY.toFixed(1)}" fill="none" stroke="${RED}" stroke-width="2.6"/>`;
g += `<path d="M ${(xEdge - 9).toFixed(1)} ${(gY - 5).toFixed(1)} L ${xEdge.toFixed(1)} ${gY.toFixed(1)} L ${(xEdge - 9).toFixed(1)} ${(gY + 5).toFixed(1)}" fill="none" stroke="${RED}" stroke-width="2.6"/>`;

const L1 = "The theme seeds the constraint: the page's claim.";
const L2 = "Typical, by the maker's reading of 20 cards; shown because the page quotes it.";
const L3 = "Dealt by its typed name: two hints up, transmission under static.";
const svg = `<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 ${W} ${H}" width="${W}" height="${H}" ${FONT}>
<rect width="${W}" height="${H}" fill="${PAPER}"/>
${text(18, 38, "One card, whole: HERACLITUS_FLUX.wav", 22, INK, `font-weight="700"`)}
<image x="${PX}" y="${PY}" width="${PWIDTH.toFixed(1)}" height="${PH.toFixed(1)}" xlink:href="data:image/png;base64,${plate.toString("base64")}"/>
<rect x="${PX}" y="${PY}" width="${PWIDTH.toFixed(1)}" height="${PH.toFixed(1)}" fill="none" stroke="${INK}" stroke-width="1"/>
${g}
${text(18, PY + PH + 34, L1, 15, RED, `font-weight="700"`)}
${text(18, PY + PH + 62, L2, 15, INK3)}
${text(18, PY + PH + 88, L3, 15, INK3)}
</svg>
`;
writeFileSync(join(here, "one-card-whole-2.svg"), svg);

// the plate inside the SVG is the tested plate, byte for byte
const embedded = Buffer.from(svg.match(/base64,([A-Za-z0-9+/=]+)"/)[1], "base64");
const embeddedSha = sha(embedded);
if (embeddedSha !== PLATE_SHA) { console.error("the embedded plate changed"); process.exit(2); }

// words added by the drawing: every annotation string with a letter in it
const strings = ["One card, whole: HERACLITUS_FLUX.wav", ...parts.map((p) => p[1]), "seeds", "arcs and rings:", "the oracle's eye", L1, L2, L3];
const added = strings.join(" ").split(/\s+/).filter((w) => /[A-Za-z]/.test(w)).length;

// the card's own words as the plate shows them, counted the same way, from the instrument copy's deck
// (only this card's name, theme, quote, guidance and the two face-up hints are read; nothing else is kept)
const html = readFileSync(join(here, "oracle-copy-1315454d.html"), "utf8");
const deckCards = JSON.parse(html.match(/\/\*DECK\*\/(.*?)\/\*\/DECK\*\//s)[1]).cards;
const card = deckCards.find((c) => c.id === "heraclitus-flux-wav");
const cardStrings = [card.name, card.theme, card.quote, card.technical, card.hints[0], card.hints[1],
  "Thematic Essence", "Technical Guidance", "Synthesis Hints", "2 still face-down", "Hidden Transmission", "rub the static"];
const cardWords = cardStrings.join(" ").split(/\s+/).filter((w) => /[A-Za-z]/.test(w)).length;
const buttonWords = 2;   // ACCEPT, REFUSE

const CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
const port = 9400 + Math.floor(Math.random() * 400);
const chrome = spawn(CHROME, ["--headless=new", `--remote-debugging-port=${port}`, "--hide-scrollbars", `--user-data-dir=${mkdtempSync(join(tmpdir(), "oracle-draw-"))}`, "about:blank"], { stdio: "ignore" });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
let tabs; for (let i = 0; i < 120 && !(tabs && tabs.find((t) => t.type === "page")); i++) { try { tabs = await (await fetch(`http://127.0.0.1:${port}/json`)).json(); } catch { } await sleep(250); }
if (!tabs) { console.error("headless Chrome did not answer on port", port); chrome.kill(); process.exit(3); }
const ws = new WebSocket(tabs.find((t) => t.type === "page").webSocketDebuggerUrl); await new Promise((r) => (ws.onopen = r));
let id = 0; const waiting = new Map();
ws.onmessage = (m) => { const d = JSON.parse(m.data); if (waiting.has(d.id)) { waiting.get(d.id)(d); waiting.delete(d.id); } };
const send = (method, params = {}) => new Promise((r) => { const n = ++id; waiting.set(n, r); ws.send(JSON.stringify({ id: n, method, params })); });
await send("Page.enable");
await send("Emulation.setDeviceMetricsOverride", { width: W, height: H, deviceScaleFactor: 2, mobile: false });
await send("Page.navigate", { url: pathToFileURL(join(here, "one-card-whole-2.svg")).href }); await sleep(1500);
const shot = await send("Page.captureScreenshot", { format: "png", clip: { x: 0, y: 0, width: W, height: H, scale: 1 } });
writeFileSync(join(here, "one-card-whole-2.png"), Buffer.from(shot.result.data, "base64"));
chrome.kill();
writeFileSync(join(here, "drawing-2.json"), JSON.stringify({ width: W, height: H, plate_px: [pw, ph], plate_sha256: PLATE_SHA, embedded_plate_sha256: embeddedSha,
  plate_scale_svg_per_px: +k.toFixed(4), card_css_scale: +(k * cap.device_scale).toFixed(4), words_added: added, card_words: cardWords, card_words_with_buttons: cardWords + buttonWords }, null, 1));
console.log("drawn", W, "x", H, "words added", added, "card words", cardWords, "+buttons", cardWords + buttonWords, "plate unchanged", embeddedSha === PLATE_SHA);
