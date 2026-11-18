// Builds "wave.html" from its source, inlining the rich face's ltc.js whole (GoButton's specification,
// byte for byte) and the Wave core, so the piece needs no file beside it.
// Run:  node "Projects/SMPTE LTC/room/make.mjs"
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const here = path.dirname(fileURLToPath(import.meta.url));
const read = (p) => fs.readFileSync(path.join(here, p), 'utf8').replace(/<\/script/gi, '<\\/script');
let html = fs.readFileSync(path.join(here, 'wave.src.html'), 'utf8');
html = html.replace('/*@LTC*/', () => read('../SMPTE LTC — rich — ltc.js'))
  .replace('/*@CORE*/', () => read('wave-core.js'));
fs.writeFileSync(path.join(here, 'wave.html'), html);
console.log('wrote wave.html,', html.length, 'bytes');
