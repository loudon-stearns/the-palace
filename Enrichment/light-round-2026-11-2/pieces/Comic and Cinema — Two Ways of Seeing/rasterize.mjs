// Rasterise an SVG to a PNG (headless Chromium, through the Playwright that STIGMERGY's app already has),
// at a device scale, on the SVG's own paper. Labels are set in the Drafting Table's IBM Plex Mono, loaded
// from the design system's own font files. Copied from the Animate the Background piece, with a scale
// argument added and the wrapper page written to the OS temp folder.   node rasterize.mjs in.svg out.png W H [scale]
import { createRequire } from 'node:module';
import { readFileSync, writeFileSync, rmSync } from 'node:fs';
import { resolve, dirname, join } from 'node:path';
import { tmpdir } from 'node:os';
import { fileURLToPath, pathToFileURL } from 'node:url';
const HERE = dirname(fileURLToPath(import.meta.url));
const ROOT = resolve(HERE, '../../../..');
const require = createRequire(resolve(ROOT, '_ops/stigmergy/app/package.json'));
const { chromium } = require('playwright');
const [svgPath, out, W, H, S = '1'] = process.argv.slice(2);
const fonts = pathToFileURL(resolve(ROOT, '_ops/drafting-table/design-system/fonts.css')).href;
const html = `<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="${fonts}">
<style>html,body{margin:0}</style></head><body>${readFileSync(svgPath, 'utf8')}</body></html>`;
const b = await chromium.launch();
const p = await b.newPage({ viewport: { width: +W, height: +H }, deviceScaleFactor: +S });
const page = join(tmpdir(), `raster-${process.pid}.html`);
writeFileSync(page, html);
await p.goto(pathToFileURL(page).href, { waitUntil: 'load' });
await p.evaluate(() => document.fonts.ready);
const ok = await p.evaluate(() => document.fonts.check('600 20px "IBM Plex Mono"'));
await p.screenshot({ path: out, clip: { x: 0, y: 0, width: +W, height: +H } });
await b.close();
rmSync(page);
console.log('WROTE', out, 'plex-mono loaded:', ok);
if (!ok) process.exit(2);
