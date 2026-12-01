// make_picture2.mjs — the remake. Top: the Sketch's own render at device scale 2 (v2/on.png via render2.mjs),
// with the current waveform line's own pixels (found by the on/off difference, diff.py) tinted amber by the
// maker. Bottom: the same line laid flat beside frames 3 and 4, from the arrays the page decoded.
//   node make_picture2.mjs   → the-current-waveform-line.svg, the-current-waveform-line.png (1000 px), v2/look-375.png
// The first version (make_picture.mjs → the-bright-line.*) is kept.
import { chromium } from '../../../../_ops/stigmergy/app/node_modules/playwright/index.mjs';
import fs from 'node:fs'; import path from 'node:path';
const HERE = path.dirname(decodeURIComponent(new URL(import.meta.url).pathname));
const M = JSON.parse(fs.readFileSync(path.join(HERE, 'out/measure.json')));          // projected points, 1× CSS px
const T = JSON.parse(fs.readFileSync(path.join(HERE, 'out/table.json')));
const CUR = JSON.parse(fs.readFileSync(path.join(HERE, 'out/cursor-pos050.json')));
const D = JSON.parse(fs.readFileSync(path.join(HERE, 'v2/diff.json')));
const R2 = JSON.parse(fs.readFileSync(path.join(HERE, 'v2/render2.json')));
const img = fs.readFileSync(path.join(HERE, 'v2/tinted.png')).toString('base64');
const [IW, IH] = D.image_px, DSF = R2.dsf;

const W = 1000, CROP = { x: 600, y: 280, w: 920, h: 530 }, S = W / CROP.w;            // device px; ×1.087
const TOP = 70, H3 = Math.round(CROP.h * S);
const c = ([x, y]) => [+((x * DSF - CROP.x) * S).toFixed(1), +((y * DSF - CROP.y) * S + TOP).toFixed(1)];
const RP = M.piece.ridge_points_px, P = M.piece.cursor_points_px;
const { f0, f1 } = M.piece.cursor_vs_blend;
const BG = '#050c08', FG = '#c8f5d4', DIM = '#6f9c7c', AMB = `rgb(${D.tint.rgb.join(',')})`;
const C1 = M.ridges[0].colour, C6 = M.ridges[5].colour;
const font = `font-family="JetBrains Mono, Menlo, monospace"`;
const back = c(RP[0].find(p => p.i === 256).px), front = c(RP[5].find(p => p.i === 0).px), tip = c(P.find(p => p.i === 768).px);

const FY = TOP + H3 + 30, FH = 250, FX0 = 40, FX1 = W - 40, fy0 = FY + 48;
const fx = i => +(FX0 + (i / 1023) * (FX1 - FX0)).toFixed(2);
const fyv = v => +(fy0 + (1 - v) / 2 * (FH - 60)).toFixed(2);
const pathOf = arr => arr.map((v, i) => (i ? 'L' : 'M') + fx(i) + ' ' + fyv(v)).join('');
const frame = k => T.samples.slice(k * 1024, (k + 1) * 1024);
const H = FY + FH + 20;

const svg = `<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">
<rect width="${W}" height="${H}" fill="${BG}"/>
<text x="40" y="46" ${font} font-size="30" fill="${FG}">The current waveform line is the blend being played</text>
<svg x="0" y="${TOP}" width="${W}" height="${H3}" viewBox="${CROP.x} ${CROP.y} ${CROP.w} ${CROP.h}" preserveAspectRatio="none">
  <image x="0" y="0" width="${IW}" height="${IH}" xlink:href="data:image/png;base64,${img}"/>
</svg>
<line x1="540" y1="${TOP + 30}" x2="${back[0] + 3}" y2="${back[1] - 3}" stroke="${C1}" stroke-width="2"/><circle cx="${back[0]}" cy="${back[1]}" r="5" fill="${C1}"/>
<text x="548" y="${TOP + 24}" ${font} font-size="24" fill="${C1}">frame 1 of 6</text>
<line x1="${front[0] + 4}" y1="${TOP + H3 - 70}" x2="${front[0]}" y2="${front[1] + 6}" stroke="${C6}" stroke-width="2"/><circle cx="${front[0]}" cy="${front[1]}" r="5" fill="${C6}"/>
<text x="40" y="${TOP + H3 - 40}" ${font} font-size="24" fill="${C6}">frame 6 of 6</text>
<line x1="${tip[0] + 30}" y1="${TOP + H3 - 96}" x2="${tip[0] + 4}" y2="${tip[1] + 10}" stroke="${AMB}" stroke-width="2"/>
<text x="${tip[0] - 40}" y="${TOP + H3 - 70}" ${font} font-size="24" fill="${AMB}">current waveform line</text>
<text x="${tip[0] - 40}" y="${TOP + H3 - 42}" ${font} font-size="17" fill="${DIM}">amber is the maker's; the instrument</text>
<text x="${tip[0] - 40}" y="${TOP + H3 - 20}" ${font} font-size="17" fill="${DIM}">draws it in frame 6's green</text>
<text x="40" y="${FY + 20}" ${font} font-size="24" fill="${FG}">laid flat: halfway between frame ${f0 + 1} and frame ${f1 + 1}</text>
<path d="${pathOf(frame(f0))}" fill="none" stroke="${M.ridges[f0].colour}" stroke-width="1.6" stroke-dasharray="6 5"/>
<path d="${pathOf(frame(f1))}" fill="none" stroke="${M.ridges[f1].colour}" stroke-width="1.6" stroke-dasharray="2 4"/>
<path d="${pathOf(CUR)}" fill="none" stroke="${AMB}" stroke-width="4"/>
<text x="${FX1}" y="${FY + FH + 8}" text-anchor="end" ${font} font-size="20" fill="${DIM}">dashed: frame ${f0 + 1} · dotted: frame ${f1 + 1}</text>
</svg>`;
fs.writeFileSync(path.join(HERE, 'the-current-waveform-line.svg'), svg);
const b = await chromium.launch({ channel: 'chrome' });
const pg = await (await b.newContext({ viewport: { width: W, height: H }, deviceScaleFactor: 1 })).newPage();
await pg.setContent(`<html><body style="margin:0;background:${BG}">${svg}</body></html>`);
await pg.screenshot({ path: path.join(HERE, 'the-current-waveform-line.png'), clip: { x: 0, y: 0, width: W, height: H } });
await pg.setViewportSize({ width: 375, height: 420 });
await pg.setContent(`<html><body style="margin:0;background:${BG}"><img src="data:image/png;base64,${fs.readFileSync(path.join(HERE, 'the-current-waveform-line.png')).toString('base64')}" style="width:100%;display:block"></body></html>`);
await pg.screenshot({ path: path.join(HERE, 'v2/look-375.png'), fullPage: true });
await b.close();
const words = svg.match(/<text[^>]*>([^<]*)<\/text>/g).map(t => t.replace(/<[^>]+>/g, '')).join(' ').split(/\s+/).filter(w => /\w/.test(w)).length;
console.log(JSON.stringify({ width: W, height: H, words_in_picture: words }));
