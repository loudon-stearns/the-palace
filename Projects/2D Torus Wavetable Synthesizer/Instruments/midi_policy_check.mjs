// midi_policy_check.mjs — ask the board's own rules (_ops/rich-face/contract.mjs)
// what Permissions-Policy each instrument page is served with, so we know
// whether a MIDI keyboard can reach it there. Three readings per page:
//   before   the page as it was, with no piece:needs declaration
//   now      the page as built, read against grants.json as it stands
//   granted  the page as built, with the one grants.json line Loudon would add
//
//   node midi_policy_check.mjs  -> midi_policy_check.json
// It writes only midi_policy_check.json beside itself, and never grants.json.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
const here = path.dirname(fileURLToPath(import.meta.url));
const palace = path.resolve(here, '../../..');
const C = await import(pathToFileURL(path.join(palace, '_ops/rich-face/contract.mjs')).href);
const grants = C.readGrants(palace).byPiece;
const rel = path.relative(palace, here).split(path.sep).join('/');
const midiOf = (policy) => policy.split(', ').find((p) => p.startsWith('midi='));
const out = [];
for (const name of ['singer', 'atlas', 'hands', 'threshold']) {
  const piece = `${rel}/${name}.html`;
  const html = fs.readFileSync(path.join(here, `${name}.html`), 'utf8');
  const bare = html.replace(/<meta name="piece:needs"[^>]*>\n?/, '');
  const read = (h, grant) => {
    const plan = C.framePlan({ path: piece, contract: C.contractOf({ html: h }), grant, origin: 'https://piece.local' });
    return { midi: midiOf(C.piecePolicy(plan)), chips: plan.chips.map((c) => c.text) };
  };
  const row = {
    piece,
    before: read(bare, grants.get(piece)),
    now: read(html, grants.get(piece)),
    granted: read(html, { allow: new Set(['midi']), net: new Set() }),
  };
  out.push(row);
  console.log(`${name.padEnd(10)} before ${row.before.midi.padEnd(14)} now ${row.now.midi.padEnd(14)} [${row.now.chips.join('; ')}]  granted ${row.granted.midi}`);
}
const proposed = out.map((r) => ({ piece: r.piece, allow: ['midi'], yes: 'Loudon, <date>' }));
fs.writeFileSync(path.join(here, 'midi_policy_check.json'), JSON.stringify({ checked: new Date().toISOString(), pages: out, grant_lines_proposed: proposed }, null, 2) + '\n');
