// Builds the room's stops from their sources ("wave.html", "read.html"), inlining the rich face's ltc.js
// whole (GoButton's specification, byte for byte) and each stop's core, so a piece needs no file beside it.
// Run:  node "Projects/SMPTE LTC/room/make.mjs"
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const here = path.dirname(fileURLToPath(import.meta.url));
const read = (p) => fs.readFileSync(path.join(here, p), 'utf8').replace(/<\/script/gi, '<\\/script');
for (const stop of ['wave', 'read']) {
  let html = fs.readFileSync(path.join(here, stop + '.src.html'), 'utf8');
  html = html.replace('/*@LTC*/', () => read('../SMPTE LTC — rich — ltc.js'))
    .replace('/*@CORE*/', () => read(stop + '-core.js'));
  fs.writeFileSync(path.join(here, stop + '.html'), html);
  console.log('wrote ' + stop + '.html,', html.length, 'bytes');
}
