// audit-rhythm.mjs — which cards' written rhythm does the site's voice play as written, and which does it misread?
// Takes readPattern straight from site/voice.js (so the audit is the voice, not a copy of it) and asks, per card,
// which branch of playDemo the card falls into, and whether a list of note lengths was written but not played.
// Run: node audit-rhythm.mjs [--json]   (writes renders/rhythm-audit.json with --json)
import fs from 'node:fs'; import * as yaml from 'js-yaml';
const src = fs.readFileSync('site/voice.js', 'utf8');
const body = src.slice(src.indexOf('function readPattern(c){'), src.indexOf('function playDemo(c){'));
const readPattern = new Function('envTimes', body + '\nreturn readPattern;')(() => ({ a: 0.01, d: 0.2, s: 0.5, r: 0.2 }));
const LEN = /(?:\b(a|an|one|two|three|four)\s+)?(dotted\s+)?(whole|half|quarter|eighth|8th|sixteenth|16th)(?:[\s-]notes?|s)?\b/g;
const rows = [];
for (const f of fs.readdirSync('cards').filter(f => f.endsWith('.yaml')).sort()){
  const c = yaml.load(fs.readFileSync('cards/' + f, 'utf8')); if (!c?.render) continue;
  const r = c.render; const notes = Array.isArray(r.note) ? r.note : [r.note || 'C3']; const P = readPattern(c);
  const mono = /mono/.test(c.mode); const drum = c.family === 'Drums and Percussion';
  let branch;
  if (!mono && notes.length > 1 && !P.arp && !P.unit) branch = 'chord held';
  else if (notes.length === 1 && (P.hold !== null || (!P.unit && !drum && !P.fourOnFloor))) branch = 'one note held';
  else if (notes.length === 1 || drum) branch = 'hits';
  else if (!mono && (P.arp || P.unit)) branch = 'line on a grid';
  else if (P.rhythm && P.rhythm.length === notes.length && !P.slide) branch = 'written rhythm';
  else branch = 'mono line on a grid';
  const written = P.rhythm ? P.rhythm.length : 0;
  const beats = P.rhythm ? P.rhythm.reduce((a, x) => a + x.beats + x.rest * 1, 0) : null;
  let verdict = 'ok';
  if (P.rhythm && P.rhythm.length !== notes.length) verdict = `MISREAD: ${notes.length} notes, ${written} lengths`;
  else if (P.rhythm && branch !== 'written rhythm') verdict = `MISREAD: lengths written, played as ${branch}`;
  else if (branch === 'written rhythm' && beats > 4.001) verdict = `LONG: ${beats} beats in a bar`;
  rows.push({ id: c.id, name: c.name, notes: notes.length, branch, lengths: written, beats, pattern: r.pattern, verdict });
}
const bad = rows.filter(x => x.verdict !== 'ok');
for (const x of bad) console.log(`${x.id.padEnd(28)} ${x.verdict.padEnd(40)} "${x.pattern}"`);
const by = {}; for (const x of rows) by[x.branch] = (by[x.branch] || 0) + 1;
console.log(`\n${rows.length} cards with a render line · ${bad.length} misread ·`, JSON.stringify(by));
if (process.argv.includes('--json')) fs.writeFileSync('renders/rhythm-audit.json', JSON.stringify({ written: new Date().toISOString(), rows }, null, 1));
