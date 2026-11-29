// Builds the room's stops from their sources ("wave.html", "read.html", "break.html"), inlining the rich face's
// ltc.js whole (GoButton's specification, byte for byte) and each stop's core, so a piece needs no file beside it.
// Break it's core is lifted from the gauntlet at build time (break-lift.mjs), so it is the gauntlet as it stands.
// Run:  node "Projects/SMPTE LTC/room/make.mjs"
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { lift } from './break-lift.mjs';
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
for (const stop of ['wave', 'read', 'break']) {
  let html = fs.readFileSync(path.join(here, stop + '.src.html'), 'utf8');
  const core = stop === 'break' ? safe(lift()) : read(stop + '-core.js');
  html = html.replace('/*@LTC*/', () => read('../SMPTE LTC — rich — ltc.js'))
    .replace('/*@CORE*/', () => core)
    .replace('/*@RESULTS*/', () => safe(JSON.stringify(recorded())));
  fs.writeFileSync(path.join(here, stop + '.html'), html);
  console.log('wrote ' + stop + '.html,', html.length, 'bytes');
}
