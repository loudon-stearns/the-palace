// make_picture.mjs — the piece: the Sketch's own render (out/still.png, from render.mjs) with three
// labels, and below it the same bright line laid flat beside its two neighbour frames, drawn from the
// arrays the page itself decoded (out/table.json, out/cursor-pos050.json).
//   node make_picture.mjs   → the-bright-line.svg, the-bright-line.png (1000 px), out/look-375.png
// The 3D crop is the instrument's pixels enlarged ×(1000/460) with no smoothing; nothing in it is redrawn.
import { chromium } from '../../../../_ops/stigmergy/app/node_modules/playwright/index.mjs';
import fs from 'node:fs'; import path from 'node:path';
const HERE = path.dirname(decodeURIComponent(new URL(import.meta.url).pathname));
const OUT = path.join(HERE, 'out');
const M = JSON.parse(fs.readFileSync(path.join(OUT, 'measure.json')));
const T = JSON.parse(fs.readFileSync(path.join(OUT, 'table.json')));
const CUR = JSON.parse(fs.readFileSync(path.join(OUT, 'cursor-pos050.json')));
const still = fs.readFileSync(path.join(OUT, 'still.png')).toString('base64');

const W = 1000, CROP = { x: 300, y: 140, w: 460, h: 265 }, S = W / CROP.w;     // ×2.174
const TOP = 78, H3 = Math.round(CROP.h * S);
const c = ([x, y]) => [+((x - CROP.x) * S).toFixed(1), +((y - CROP.y) * S + TOP).toFixed(1)];
const R = M.ridges, L = M.piece.ridge_label_px, P = M.piece.cursor_points_px;
const { f0, f1 } = M.piece.cursor_vs_blend;
const BG = '#050c08', FG = '#c8f5d4', DIM = '#6f9c7c', ACC = R[5].colour;
const font = `font-family="JetBrains Mono, Menlo, monospace"`;

const RP = M.piece.ridge_points_px;
const back = c(RP[0].find(p => p.i === 256).px), front = c(RP[5].find(p => p.i === 0).px), tip = c(P.find(p => p.i === 896).px);
// flat panel
const FY = TOP + H3 + 34, FH = 250, FX0 = 40, FX1 = W - 40, fy0 = FY + 52;
const fx = i => +(FX0 + (i / 1023) * (FX1 - FX0)).toFixed(2);
const fyv = v => +(fy0 + (1 - v) / 2 * (FH - 60)).toFixed(2);
const pathOf = arr => arr.map((v, i) => (i ? 'L' : 'M') + fx(i) + ' ' + fyv(v)).join('');
const frame = k => T.samples.slice(k * 1024, (k + 1) * 1024);
const H = FY + FH + 20;

const svg = `<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">
<rect width="${W}" height="${H}" fill="${BG}"/>
<text x="40" y="50" ${font} font-size="34" fill="${FG}">The bright line is the blend being played</text>
<svg x="0" y="${TOP}" width="${W}" height="${H3}" viewBox="${CROP.x} ${CROP.y} ${CROP.w} ${CROP.h}" preserveAspectRatio="none">
  <image x="0" y="0" width="1050" height="520" style="image-rendering:pixelated" xlink:href="data:image/png;base64,${still}"/>
</svg>
<line x1="532" y1="${TOP + 52}" x2="${back[0] + 3}" y2="${back[1] - 3}" stroke="${R[0].colour}" stroke-width="2"/><circle cx="${back[0]}" cy="${back[1]}" r="5" fill="${R[0].colour}"/>
<text x="540" y="${TOP + 44}" ${font} font-size="24" fill="${R[0].colour}">frame 1 of 6 · dimmest colour</text>
<line x1="${front[0] + 4}" y1="${TOP + H3 - 92}" x2="${front[0]}" y2="${front[1] + 6}" stroke="${ACC}" stroke-width="2"/><circle cx="${front[0]}" cy="${front[1]}" r="5" fill="${ACC}"/>
<text x="40" y="${TOP + H3 - 60}" ${font} font-size="24" fill="${ACC}">frame 6 of 6</text>
<text x="40" y="${TOP + H3 - 30}" ${font} font-size="24" fill="${ACC}">brightest colour</text>
<line x1="${tip[0] - 20}" y1="${TOP + H3 - 92}" x2="${tip[0]}" y2="${tip[1] + 6}" stroke="${FG}" stroke-width="2"/><circle cx="${tip[0]}" cy="${tip[1]}" r="5" fill="${FG}"/>
<text x="${tip[0] - 120}" y="${TOP + H3 - 60}" ${font} font-size="24" fill="${FG}">the bright line</text>
<text x="${tip[0] - 120}" y="${TOP + H3 - 30}" ${font} font-size="24" fill="${FG}">Position 0.50</text>
<text x="40" y="${FY + 22}" ${font} font-size="24" fill="${FG}">laid flat: halfway between frame ${f0 + 1} and frame ${f1 + 1}</text>
<path d="${pathOf(frame(f0))}" fill="none" stroke="${R[f0].colour}" stroke-width="1.6" stroke-dasharray="6 5"/>
<path d="${pathOf(frame(f1))}" fill="none" stroke="${R[f1].colour}" stroke-width="1.6" stroke-dasharray="2 4"/>
<path d="${pathOf(CUR)}" fill="none" stroke="${ACC}" stroke-width="4"/>
<text x="${FX1}" y="${FY + FH + 8}" text-anchor="end" ${font} font-size="20" fill="${DIM}">dashed: frame ${f0 + 1} · dotted: frame ${f1 + 1}</text>
</svg>`;
fs.writeFileSync(path.join(HERE, 'the-bright-line.svg'), svg);

const b = await chromium.launch({ channel: 'chrome' });
const pg = await (await b.newContext({ viewport: { width: W, height: H }, deviceScaleFactor: 1 })).newPage();
await pg.setContent(`<html><body style="margin:0;background:${BG}">${svg}</body></html>`);
await pg.screenshot({ path: path.join(HERE, 'the-bright-line.png'), clip: { x: 0, y: 0, width: W, height: H } });
await pg.setViewportSize({ width: 375, height: 900 });
await pg.setContent(`<html><body style="margin:0;background:${BG}"><img src="data:image/png;base64,${fs.readFileSync(path.join(HERE, 'the-bright-line.png')).toString('base64')}" style="width:100%"></body></html>`);
await pg.screenshot({ path: path.join(OUT, 'look-375.png'), fullPage: true });
await b.close();
const words = svg.match(/<text[^>]*>([^<]*)<\/text>/g).map(t => t.replace(/<[^>]+>/g, '')).join(' ').split(/\s+/).filter(w => /\w/.test(w)).length;
console.log(JSON.stringify({ width: W, height: H, words_in_picture: words, eye: 'headline + 4 px accent line' }));
