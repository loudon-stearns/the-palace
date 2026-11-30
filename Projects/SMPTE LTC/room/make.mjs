// Builds the room's stops from their sources ("wave.html", "read.html", "break.html", "build.html"), inlining the rich face's
// ltc.js whole (GoButton's specification, byte for byte) and each stop's core, so a piece needs no file beside it.
// Break it's core is lifted from the gauntlet at build time (break-lift.mjs), so it is the gauntlet as it stands.
// Run:  node "Projects/SMPTE LTC/room/make.mjs"
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { lift } from './break-lift.mjs';
import { sources, record } from './build-lift.mjs';
import { createRequire } from 'node:module';
const here = path.dirname(fileURLToPath(import.meta.url));
const safe = (s) => s.replace(/<\/script/gi, '<\\/script');
// Break it's last step shows the gauntlet's recorded scores, five readers, files only
function recorded() {
  const H = (f) => JSON.parse(fs.readFileSync(path.join(here, '..', 'hostile', f), 'utf8'));
  const answers = H('files/answers.json').map(({ name, key }) => ({ name, key }));
  const readers = [['GoButton\'s', 'results.json'], ['the careful one', 'results-careful-reader.json'], ['the matched one', 'results-matched-reader.json'],
    ['two checks only', 'results-sure-reader.json'], ['the room\'s backward, checked', 'results-checked-backward-reader.json']]
    .map(([name, f]) => ({ name, rows: H(f).map(({ name, pass, right, expected, wrong }) => ({ name, pass, right, expected, wrong })) }));
  return { answers, readers };
}
const read = (p) => safe(fs.readFileSync(path.join(here, p), 'utf8'));
// Build's material: the three copies' source and the C++ record, lifted now (build-lift.mjs)
const L = createRequire(import.meta.url)(path.join(here, '..', 'SMPTE LTC — rich — ltc.js'));
const BUILD = { sources: safe(JSON.stringify(sources())), record: safe(JSON.stringify(record(L))) };
for (const stop of ['wave', 'read', 'break', 'build']) {
  let html = fs.readFileSync(path.join(here, stop + '.src.html'), 'utf8');
  const core = stop === 'break' ? safe(lift()) : read(stop + '-core.js');
  html = html.replace('/*@LTC*/', () => read('../SMPTE LTC — rich — ltc.js'))
    .replace('/*@CORE*/', () => core)
    .replace('/*@RESULTS*/', () => safe(JSON.stringify(recorded())))
    .replace('/*@SOURCES*/ null', () => BUILD.sources)
    .replace('/*@RECORD*/ null', () => BUILD.record);
  fs.writeFileSync(path.join(here, stop + '.html'), html);
  console.log('wrote ' + stop + '.html,', html.length, 'bytes');
}
