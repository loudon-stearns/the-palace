// layout.mjs — D3.js (d3-force 3.0.0, run in Node) settles the walk's neighbourhood, with room in it.
// D3's open test, in Loudon's words of 2026-11-29 on the Shop graph: it ends "after settling way too scrunched up".
// So this runs the Shop graph's own forces on this data first (variant A), then changes one thing at a time
// (B, C, D, E), and measures room after each: how far each page sits from its nearest neighbour, how much of the
// frame the pages use, and how far apart the five pages of the walk are.
// The film uses the last variant. Run from this folder: node layout.mjs        writes layout.json, layout-measured.json, stills/layout-*.svg
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';

const HERE = path.dirname(new URL(import.meta.url).pathname.replace(/%20/g, ' '));
const MAIN = process.env.SHOP_MAIN || path.resolve(HERE, '../../../..');
// d3-force is not on a shelf Node can import; STIGMERGY's own install carries it. Say so in the Shop log.
const require = createRequire(path.join(MAIN, '_ops/stigmergy/package.json'));
const d3path = require.resolve('d3-force');
const d3 = await import(d3path);
const d3version = JSON.parse(fs.readFileSync(path.join(path.dirname(d3path), '..', 'package.json'), 'utf8')).version;

const graph = JSON.parse(fs.readFileSync(path.join(HERE, 'graph.json'), 'utf8'));
// The frame the film gives the map, in the film's own 1280x720 units: the band below y=548 is for words.
const FRAME = { x0: 36, y0: 30, x1: 1244, y1: 540 };
const W = FRAME.x1 - FRAME.x0, H = FRAME.y1 - FRAME.y0, CX = (FRAME.x0 + FRAME.x1) / 2, CY = (FRAME.y0 + FRAME.y1) / 2;
const NPATH = graph.path.length;
const radius = (d) => (d.step >= 0 ? 30 : 4.5);            // a page of the walk is drawn large enough for its icon; others are dots

function run(v) {
  const nodes = graph.nodes.map((n) => ({ ...n }));
  const links = graph.links.map((l) => ({ ...l }));
  const deg = Object.fromEntries(nodes.map((n) => [n.id, n.degree]));
  const sim = d3.forceSimulation(nodes).stop();
  const isHub = (l) => v.hubRule && (deg[l.source.id ?? l.source] > 25 || deg[l.target.id ?? l.target] > 25);
  sim.force('link', d3.forceLink(links).id((d) => d.id)
    .distance((l) => v.distance(l, isHub(l)))
    .strength((l) => v.strength(l, isHub(l), deg)));
  sim.force('charge', d3.forceManyBody().strength(v.charge).distanceMax(v.chargeMax));
  sim.force('collide', d3.forceCollide((d) => radius(d) + v.pad(d)).iterations(v.collideIter || 1));
  sim.force('x', d3.forceX((d) => v.targetX(d)).strength((d) => v.xStrength(d)));
  sim.force('y', d3.forceY((d) => v.targetY(d)).strength((d) => v.yStrength(d)));
  if (v.clear) sim.force('clear', () => {          // keep other pages off the walked links, so the walker's trail is its own
    const P = graph.path.map((id) => nodes.find((n) => n.id === id));
    for (let i = 0; i < P.length - 1; i++) for (const n of nodes) {
      if (n.step >= 0) continue;
      const ax = P[i].x, ay = P[i].y, bx = P[i + 1].x, by = P[i + 1].y, t = Math.max(0, Math.min(1, ((n.x - ax) * (bx - ax) + (n.y - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2)));
      let dx = n.x - (ax + t * (bx - ax)), dy = n.y - (ay + t * (by - ay)); const dist = Math.hypot(dx, dy) || 1e-6;
      if (dist < v.clear) { if (dist < 1e-3) { dx = -(by - ay); dy = bx - ax; } const k = (v.clear - dist) / dist * 0.5; n.vx += dx * k; n.vy += dy * k; }
    }
  });
  sim.force('frame', () => { for (const d of nodes) { const r = radius(d) + 2; d.x = Math.max(FRAME.x0 + r, Math.min(FRAME.x1 - r, d.x)); d.y = Math.max(FRAME.y0 + r, Math.min(FRAME.y1 - r, d.y)); } });
  // d3-force starts nodes on a phyllotaxis spiral at the origin; move it to the frame's centre, as the Shop graph did by its x and y forces
  for (const d of nodes) { d.x += CX; d.y += CY; }
  sim.tick(v.ticks || 300);
  return { nodes, links, alpha: sim.alpha() };
}

// ---- measures of room (none of them is taken from the forces; all are read off the settled positions) ----
function hullArea(pts) {
  const p = pts.map((q) => [q.x, q.y]).sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  const cross = (o, a, b) => (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]);
  const lo = []; for (const q of p) { while (lo.length >= 2 && cross(lo[lo.length - 2], lo[lo.length - 1], q) <= 0) lo.pop(); lo.push(q); }
  const up = []; for (const q of p.slice().reverse()) { while (up.length >= 2 && cross(up[up.length - 2], up[up.length - 1], q) <= 0) up.pop(); up.push(q); }
  const h = lo.slice(0, -1).concat(up.slice(0, -1)); let a = 0;
  for (let i = 0; i < h.length; i++) { const j = (i + 1) % h.length; a += h[i][0] * h[j][1] - h[j][0] * h[i][1]; }
  return Math.abs(a) / 2;
}
function segCross(a, b, c, d) {
  const o = (p, q, r) => Math.sign((q.x - p.x) * (r.y - p.y) - (q.y - p.y) * (r.x - p.x));
  return o(a, b, c) !== o(a, b, d) && o(c, d, a) !== o(c, d, b);
}
function measure({ nodes, links, alpha }) {
  const nn = nodes.map((a) => Math.min(...nodes.filter((b) => b !== a).map((b) => Math.hypot(a.x - b.x, a.y - b.y) - radius(a) - radius(b))));
  const sorted = nn.slice().sort((a, b) => a - b);
  const P = graph.path.map((id) => nodes.find((n) => n.id === id));
  const pathGaps = []; for (let i = 0; i < P.length; i++) for (let j = i + 1; j < P.length; j++) pathGaps.push(Math.hypot(P[i].x - P[j].x, P[i].y - P[j].y));
  const stepLens = P.slice(1).map((p, i) => Math.hypot(p.x - P[i].x, p.y - P[i].y));
  // cells of a 12 x 5 grid over the frame with at least one page in them
  const GX = 12, GY = 5, cells = new Set(nodes.map((n) => Math.min(GX - 1, Math.floor((n.x - FRAME.x0) / W * GX)) + ',' + Math.min(GY - 1, Math.floor((n.y - FRAME.y0) / H * GY))));
  // walked links crossing each other, and other pages sitting on a walked link
  let pathCross = 0; for (let i = 0; i < P.length - 1; i++) for (let j = i + 2; j < P.length - 1; j++) if (segCross(P[i], P[i + 1], P[j], P[j + 1])) pathCross++;
  let onTrail = 0;
  for (let i = 0; i < P.length - 1; i++) for (const n of nodes) {
    if (n.step >= 0) continue;
    const ax = P[i].x, ay = P[i].y, bx = P[i + 1].x, by = P[i + 1].y, t = Math.max(0, Math.min(1, ((n.x - ax) * (bx - ax) + (n.y - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2)));
    if (Math.hypot(n.x - (ax + t * (bx - ax)), n.y - (ay + t * (by - ay))) < 12) onTrail++;
  }
  let crossings = 0;
  const L = links.map((l) => [l.source, l.target]);
  for (let i = 0; i < L.length; i++) for (let j = i + 1; j < L.length; j++) { const [a, b] = L[i], [c, d] = L[j]; if (a === c || a === d || b === c || b === d) continue; if (segCross(a, b, c, d)) crossings++; }
  const r1 = (x) => Math.round(x * 10) / 10;
  return {
    alpha_at_rest: +alpha.toFixed(4),
    nearest_neighbour_gap_px: { min: r1(sorted[0]), median: r1(sorted[Math.floor(sorted.length / 2)]), p10: r1(sorted[Math.floor(sorted.length / 10)]) },
    overlaps: nn.filter((g) => g < 0).length,
    hull_share_of_frame: +(hullArea(nodes) / (W * H)).toFixed(3),
    grid_cells_used_of_60: cells.size,
    walk_pages_min_apart_px: r1(Math.min(...pathGaps)),
    walk_step_lengths_px: stepLens.map(r1),
    walked_links_crossing_each_other: pathCross,
    other_pages_within_12px_of_a_walked_link: onTrail,
    link_crossings: crossings,
  };
}

// ---- the variants: A is the Shop graph proof's forces, then one change each ----
const pathX = (d) => FRAME.x0 + W * (0.10 + 0.80 * d.step / (NPATH - 1));
const A = {
  name: 'A', change: "the Shop graph's forces of 2026-11-15, unchanged: link distance 50 (200 and loose for a page with more than 25 links), charge -180 out to 480, collide radius + 4, pull to centre x 0.04, y 0.07",
  hubRule: true, distance: (l, hub) => (hub ? 200 : 50), strength: (l, hub, deg) => (hub ? 0.02 : 1 / Math.min(deg[l.source.id], deg[l.target.id])),
  charge: -180, chargeMax: 480, pad: () => 4, targetX: () => CX, targetY: () => CY, xStrength: () => 0.04, yStrength: () => 0.07,
};
const B = { ...A, name: 'B', change: 'link distance 50 -> 110, and the loose-hub rule dropped (here the hubs are the walk itself, and their links are the picture)',
  hubRule: false, distance: () => 110 };
const C = { ...B, name: 'C', change: 'charge -180 -> -420, reach 480 -> 700',
  charge: -420, chargeMax: 700 };
const D = { ...C, name: 'D', change: 'collide padding 4 -> 14 px round a dot and 26 px round a page of the walk, 3 passes a tick',
  pad: (d) => (d.step >= 0 ? 26 : 14), collideIter: 3 };
const E = { ...D, name: 'E', change: 'the pull to the centre swapped for a pull that knows the frame is wide: each page of the walk is drawn toward its own place in a left-to-right row (strength 0.5), other pages feel no x pull, and every page a y pull of 0.03, down from 0.07',
  targetX: (d) => (d.step >= 0 ? pathX(d) : CX), xStrength: (d) => (d.step >= 0 ? 0.5 : 0), yStrength: () => 0.03 };
const F = { ...E, name: 'F', change: 'the walk given a meander: its pages are pulled alternately above and below the middle (y strength 0.25 on those five only), so a walked link is longer and never runs along the row of dots',
  targetY: (d) => (d.step >= 0 ? CY + (d.step % 2 === 0 ? -1 : 1) * H * 0.2 : CY), yStrength: (d) => (d.step >= 0 ? 0.25 : 0.03) };

const G = { ...F, name: 'G', change: 'one new force: any other page within 26 px of a walked link is pushed off it, so the trail the walker leaves is not read as passing through a page',
  clear: 26 };
const variants = [A, B, C, D, E, F, G];
const CAT = { mirrors: '#b07cff', 'connects-to': '#4a8fff', 'couples-with': '#6bd45a', deepens: '#e8b84a' };
function svg(res, v, m) {
  const P = new Set(graph.path);
  const walked = (l) => graph.steps.some((s) => s.from === l.source.id && s.to === l.target.id);
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720" font-family="IBM Plex Mono, Menlo, monospace">
<rect width="1280" height="720" fill="#050a06"/><rect x="${FRAME.x0}" y="${FRAME.y0}" width="${W}" height="${H}" fill="none" stroke="#133d20"/>
${res.links.map((l) => `<line x1="${l.source.x.toFixed(1)}" y1="${l.source.y.toFixed(1)}" x2="${l.target.x.toFixed(1)}" y2="${l.target.y.toFixed(1)}" stroke="${walked(l) ? CAT[l.type] : '#1f8a3c'}" stroke-width="${walked(l) ? 3 : 1}" opacity="${walked(l) ? 1 : 0.55}"/>`).join('\n')}
${res.nodes.map((n) => `<circle cx="${n.x.toFixed(1)}" cy="${n.y.toFixed(1)}" r="${radius(n)}" fill="${P.has(n.id) ? '#0b2a14' : '#1f8a3c'}" stroke="${P.has(n.id) ? '#d7f6dc' : 'none'}" stroke-width="2"/>${P.has(n.id) ? `<text x="${n.x.toFixed(1)}" y="${(n.y + 8).toFixed(1)}" fill="#d7f6dc" font-size="24" text-anchor="middle">${n.step + 1}</text>` : ''}`).join('\n')}
<text x="40" y="590" fill="#d7f6dc" font-size="24">${v.name}: nearest-neighbour gap, median ${m.nearest_neighbour_gap_px.median} px · pages use ${(m.hull_share_of_frame * 100).toFixed(0)}% of the frame · ${m.grid_cells_used_of_60}/60 cells</text>
<text x="40" y="626" fill="#33ff66" font-size="22">walk pages at least ${m.walk_pages_min_apart_px} px apart · overlaps ${m.overlaps} · link crossings ${m.link_crossings}</text>
</svg>`;
}
fs.mkdirSync(path.join(HERE, 'stills'), { recursive: true });
const report = { made: new Date().toISOString().slice(0, 10), d3_force: d3version, d3_force_from: path.relative(MAIN, d3path), frame_px: FRAME, ticks: 300, node_radius: 'a page of the walk 30, any other page 4.5', variants: [] };
let last = null;
for (const v of variants) {
  const res = run(v); const m = measure(res);
  report.variants.push({ name: v.name, change: v.change, measured: m });
  fs.writeFileSync(path.join(HERE, 'stills', `layout-${v.name}.svg`), svg(res, v, m));
  last = { v, res, m };
  console.log(v.name, JSON.stringify(m));
}
// twice the same? d3-force has no randomness after its starting spiral
const again = run(last.v); const same = again.nodes.every((n, i) => n.x === last.res.nodes[i].x && n.y === last.res.nodes[i].y);
report.rerun_identical = same;
report.used = last.v.name;
fs.writeFileSync(path.join(HERE, 'layout-measured.json'), JSON.stringify(report, null, 1) + '\n');
fs.writeFileSync(path.join(HERE, 'layout.json'), JSON.stringify({
  made: report.made, variant: last.v.name, d3_force: d3version, frame: FRAME, map: graph.map, path: graph.path, steps: graph.steps, not_walked: graph.not_walked, counts: graph.counts,
  nodes: last.res.nodes.map((n) => ({ id: n.id, step: n.step, x: +n.x.toFixed(2), y: +n.y.toFixed(2), r: radius(n) })),
  links: last.res.links.map((l) => ({ source: l.source.id, target: l.target.id, type: l.type })),
}, null, 1) + '\n');
console.log('rerun identical:', same, '· used', last.v.name);
