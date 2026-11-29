// build_atlas.mjs — inline the Hopf engine and the Singer's pitch solve into
// the Atlas so the page stands alone (the board plays HTML in a sandbox, one
// file, no fetch). One source each: Hopf/hopf-control-surface.html for the
// engine, singer.template.html for the solve.
//
//   node build_atlas.mjs     -> atlas.html
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const here = path.dirname(fileURLToPath(import.meta.url));
const grab = (f, id) => fs.readFileSync(path.join(here, f), 'utf8').match(new RegExp(`<script id="${id}">([\\s\\S]*?)<\\/script>`))[1];
const engine = grab('../Hopf/hopf-control-surface.html', 'engine');
const singer = grab('singer.template.html', 'singer');
const tpl = fs.readFileSync(path.join(here, 'atlas.template.html'), 'utf8');
fs.writeFileSync(path.join(here, 'atlas.html'), tpl.replace('/*ENGINE*/', () => engine).replace('/*SINGER*/', () => singer));
console.log('wrote atlas.html');
