// extract.mjs — the neighbourhood of one walk, read from the Palace Map.
// Reads walk.json (the path) and the map build it names. Keeps the five pages of the walk and every page one
// typed link away from any of them (in or out), and every link that touches a page of the walk.
// Checks each step of the walk twice: against the map's edge list, and against the source page's own frontmatter
// on disk today. Stops if either disagrees. Writes graph.json.
// Run from this folder: node extract.mjs
import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';

const HERE = path.dirname(new URL(import.meta.url).pathname.replace(/%20/g, ' '));
const PALACE = process.env.SHOP_PALACE || path.resolve(HERE, '../../../..');
const walk = JSON.parse(fs.readFileSync(path.join(HERE, 'walk.json'), 'utf8'));
const map = JSON.parse(fs.readFileSync(path.join(PALACE, walk.map), 'utf8'));
const byId = new Map(map.nodes.map((n) => [n.id, n]));

const pathPages = [walk.door.page, ...walk.steps.map((s) => s.to)];
const fail = (m) => { console.error('STOP: ' + m); process.exit(1); };

// 1. every step is an edge in the map, from → to, of the type the walk says
for (const s of walk.steps) {
  const hit = map.edges.filter((e) => e.source === s.from && e.target === s.to);
  if (hit.length !== 1 || hit[0].type !== s.type || (hit[0].label || null) !== (s.label || null)) fail(`map has no single ${s.type} edge ${s.from} → ${s.to}`);
}
// 2. the same step is in the source page's frontmatter today (a parse of the page, not of the map)
function frontLinks(file) {
  const t = fs.readFileSync(path.join(PALACE, file), 'utf8');
  const fm = t.slice(3, t.indexOf('\n---', 3));
  const out = []; let cur = null;
  for (const line of fm.split('\n')) {
    let m;
    if ((m = line.match(/^\s*-\s*target:\s*"?\[\[(.+?)\]\]"?\s*$/))) { cur = { target: m[1].split('|')[0] }; out.push(cur); }
    else if (cur && (m = line.match(/^\s+type:\s*"?([\w-]+)"?\s*$/))) cur.type = m[1];
    else if (cur && (m = line.match(/^\s+label:\s*"?(.+?)"?\s*$/))) cur.label = m[1];
  }
  return out;
}
const frontCheck = [];
for (const s of [...walk.steps, walk.end.next_link_not_walked]) {
  const links = frontLinks(byId.get(s.from).path);
  const hit = links.filter((l) => l.target === s.to && l.type === s.type);
  if (hit.length !== 1) fail(`${s.from}'s frontmatter has no single ${s.type} link to ${s.to}`);
  frontCheck.push({ from: s.from, type: s.type, to: s.to, in_frontmatter: true, links_on_page: links.length });
}
// 3. the door and the last page: no edge either way
const first = pathPages[0], last = pathPages[pathPages.length - 1];
const joined = map.edges.filter((e) => (e.source === first && e.target === last) || (e.source === last && e.target === first));
if (joined.length) fail('the first and last page are linked; the film says they are not');
const bothMirror = [first, last].every((p) => map.edges.some((e) => e.source === p && e.target === 'Hyperdimensional Prism' && e.type === 'mirrors'));
if (!bothMirror) fail('first and last do not both mirror the Prism');

// the neighbourhood
const onPath = new Set(pathPages);
const keep = new Set(pathPages);
const links = [];
for (const e of map.edges) {
  if (!byId.has(e.source) || !byId.has(e.target)) continue;          // a link to a page the map has no node for
  if (onPath.has(e.source) || onPath.has(e.target)) { keep.add(e.source); keep.add(e.target); links.push({ source: e.source, target: e.target, type: e.type, label: e.label || null }); }
}
const degree = Object.fromEntries([...keep].map((id) => [id, 0]));
for (const l of links) { degree[l.source]++; degree[l.target]++; }
const nodes = [...keep].sort().map((id) => ({ id, path: byId.get(id).path, kind: byId.get(id).type, step: pathPages.indexOf(id), degree: degree[id] }));

let head = null;
try { head = execFileSync('git', ['-C', PALACE, 'rev-parse', '--short', 'HEAD'], { encoding: 'utf8' }).trim(); } catch {}
const out = {
  made: new Date().toISOString().slice(0, 10),
  map: { file: walk.map, generated: map.meta.generated, built_at_commit: map.meta.use.head, nodes: map.meta.node_count, edges: map.meta.edge_count },
  read_at_commit: head,
  path: pathPages,
  steps: walk.steps.map((s) => ({ from: s.from, type: s.type, to: s.to, label: s.label })),
  not_walked: walk.end.next_link_not_walked,
  checks: { steps_in_map: true, steps_in_frontmatter: frontCheck, first_and_last_unlinked: true, first_and_last_both_mirror_the_prism: true },
  counts: { nodes: nodes.length, links: links.length, by_type: links.reduce((a, l) => ((a[l.type] = (a[l.type] || 0) + 1), a), {}) },
  nodes, links,
};
fs.writeFileSync(path.join(HERE, 'graph.json'), JSON.stringify(out, null, 1) + '\n');
console.log(JSON.stringify({ map: out.map, counts: out.counts, checks: 'all hold' }, null, 1));
