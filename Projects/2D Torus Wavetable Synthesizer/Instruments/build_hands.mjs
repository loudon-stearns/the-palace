// build_hands.mjs — inline the Hopf engine into the Hands and the Conductor
// so the page stands alone (the board plays HTML in a sandbox, one
// file, no fetch). One source: Hopf/hopf-control-surface.html for the engine.
//
//   node build_hands.mjs     -> hands.html
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const here = path.dirname(fileURLToPath(import.meta.url));
const grab = (f, id) => fs.readFileSync(path.join(here, f), 'utf8').match(new RegExp(`<script id="${id}">([\\s\\S]*?)<\\/script>`))[1];
const engine = grab('../Hopf/hopf-control-surface.html', 'engine');
const tpl = fs.readFileSync(path.join(here, 'hands.template.html'), 'utf8');
fs.writeFileSync(path.join(here, 'hands.html'), tpl.replace('/*ENGINE*/', () => engine));
console.log('wrote hands.html');
