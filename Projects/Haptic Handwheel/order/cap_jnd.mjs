// Haptic Handwheel — the cap sweep, re-scored against what the paper itself says.   node cap_jnd.mjs → cap_jnd.json + cap-jnd.svg
// cap_sweep.mjs drew touch's threshold at 28 %, read from search summaries. Read from the paper
// on 2026-11-29 (Debats, Kingma, Beek & Smeets 2012, PLoS ONE 7(9): e42941, 84 %-correct threshold):
// a rod twisted about a fixed axis, inertia told apart at 22 % with a light push and 13 % with a
// firm one, the threshold falling fast as the push grows and then levelling off. They set it beside
// Knowles & Sheridan's 15 % and older, looser 45 % and 86–168 %. So the 28 % line was cautious, and
// how hard the hand twists sets the line. A rod swung by the arm is not a knob turned by the fingers:
// these are the nearest numbers, not the knob's own. Same caps, same rotor band as cap_sweep.mjs.
import fs from 'node:fs';

const rho = { al: 2700, maple: 705, steel: 7850 };
const disc = (mat, dia, t) => { const r = dia / 2000, m = rho[mat] * Math.PI * r * r * t / 1000; return { m, J: 0.5 * m * r * r }; };
const ring = (dens, ro, ri, h) => { const m = dens * Math.PI * (ro * ro - ri * ri) * h * 1e-9; return { m, J: 0.5 * m * (ro * ro + ri * ri) * 1e-6 }; };
const pins = (n, rp) => { const e = Math.PI * 0.0047625 ** 2 * 0.0127 * (rho.steel - rho.maple); return { m: n * e, J: n * e * (rp / 1000) ** 2 }; };
const add = (...p) => p.reduce((a, b) => ({ m: a.m + b.m, J: a.J + b.J }), { m: 0, J: 0 });

const bell = add(ring(7850, 31.5, 29.5, 12), ring(7500, 29.5, 26.5, 8), disc('al', 63, 2.5));
const rotors = [
  { name: 'the lab\'s guess', J: 3e-5 },
  { name: 'parts sum', J: bell.J },
  { name: 'shape bracket, high', J: 0.096 * 0.031 ** 2 },
];
const maple = disc('maple', 80, 12.7);
const m0 = maple, m4 = add(maple, pins(4, 32)), m8 = add(maple, pins(8, 32));
const lines = [
  { id: 'firm', pct: 13, name: 'a firm twist (Debats 2012)' },
  { id: 'ks', pct: 15, name: 'Knowles & Sheridan' },
  { id: 'light', pct: 22, name: 'a light twist (Debats 2012)' },
  { id: 'old', pct: 28, name: 'the old line, from summaries' },
];
const step = (Jr, a, b) => 100 * ((Jr + b.J) / (Jr + a.J) - 1);
const rows = rotors.map(r => {
  const s = { '0→4': step(r.J, m0, m4), '4→8': step(r.J, m4, m8), '0→8': step(r.J, m0, m8) };
  return { rotor: r.name, Jrotor: +r.J.toExponential(2),
    steps: Object.fromEntries(Object.entries(s).map(([k, v]) => [k, +v.toFixed(0)])),
    felt: Object.fromEntries(lines.map(l => [l.id, Object.entries(s).filter(([, v]) => v >= l.pct).map(([k]) => k)])) };
});
fs.writeFileSync(new URL('./cap_jnd.json', import.meta.url), JSON.stringify({
  source: 'Debats et al. 2012 PLoS ONE 7(9) e42941, read from the article page 2026-11-29: 22 % low force, 13 % high force (84 %-correct); Knowles & Sheridan 15 % as cited there',
  caveat: 'a rod rotated by the arm, not a knob turned by the fingers; rotor J bracketed, not measured; flat discs + point-mass pins',
  lines, rows }, null, 1));
for (const r of rows) console.log(r.rotor.padEnd(20), r.Jrotor, r.steps, JSON.stringify(r.felt));

// ---- the picture: the three steps against the rotor band, with the band of thresholds ----
const W = 900, H = 540, x0 = 90, x1 = 860, y0 = 440, y1 = 100;
const Jmin = 2.5e-5, Jmax = 1e-4, smax = 80;
const X = J => x0 + (J - Jmin) / (Jmax - Jmin) * (x1 - x0), Y = s => y0 - s / smax * (y0 - y1);
const path = (fn, col, dash = '') => { let d = ''; for (let i = 0; i <= 60; i++) { const J = Jmin + i / 60 * (Jmax - Jmin); d += (i ? 'L' : 'M') + X(J).toFixed(1) + ',' + Y(fn(J)).toFixed(1); } return `<path d="${d}" fill="none" stroke="${col}" stroke-width="2.5"${dash ? ` stroke-dasharray="${dash}"` : ''}/>`; };
const ink = '#2b2620', dim = '#8a7f72', warm = '#b5651d';
const T = (x, y, s, o = {}) => `<text x="${x}" y="${y}" font-size="${o.size || 13}" fill="${o.fill || ink}"${o.anchor ? ` text-anchor="${o.anchor}"` : ''}${o.italic ? ' font-style="italic"' : ''}>${s}</text>`;
const s = [`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" font-family="Georgia, serif"><rect width="${W}" height="${H}" fill="#f4efe6"/>`];
s.push(T(40, 40, 'The maple cap\'s three weights, against what the paper says touch can tell apart', { size: 19 }));
s.push(T(40, 62, 'how much heavier the whole moving part gets, rotor included · threshold from Debats et al. 2012, read 2026-11-29', { fill: dim, italic: true }));
s.push(`<rect x="${X(3.1e-5)}" y="${y1}" width="${X(9.2e-5) - X(3.1e-5)}" height="${y0 - y1}" fill="#ece3d4"/>`);
s.push(T((X(3.1e-5) + X(9.2e-5)) / 2, y1 + 16, 'where the GM5208\'s bell probably is', { anchor: 'middle', fill: dim, size: 12 }));
s.push(`<rect x="${x0}" y="${Y(22)}" width="${x1 - x0}" height="${Y(13) - Y(22)}" fill="#3c6e71" opacity="0.18"/>`);
s.push(T(x0 + 160, Y(13) + 16, 'touch\'s threshold (shaded): 22 % twisting lightly … 13 % twisting firmly', { size: 12, fill: '#3c6e71' }));
s.push(`<line x1="${x0}" y1="${Y(28)}" x2="${x1}" y2="${Y(28)}" stroke="${dim}" stroke-dasharray="3 4"/>`, T(x0 + 6, Y(28) - 6, 'last cycle\'s 28 %, from summaries', { size: 11, fill: dim }));
s.push(path(J => step(J, m0, m4), warm, '6 4'), path(J => step(J, m4, m8), warm), path(J => step(J, m0, m8), ink));
const lab = (J, fn, txt) => T(X(J) + 6, Y(fn(J)) - 8, txt, { size: 12 });
s.push(lab(8.2e-5, J => step(J, m0, m8), 'bare → 8 pins'), lab(5.2e-5, J => step(J, m0, m4), 'bare → 4 pins'), T(X(8.2e-5) + 6, Y(step(8.2e-5, m4, m8)) + 20, '4 → 8 pins', { size: 12 }));
for (const r of rotors) s.push(`<line x1="${X(r.J)}" y1="${y0}" x2="${X(r.J)}" y2="${y0 + 6}" stroke="${ink}"/>`, T(X(r.J), y0 + 22, r.name, { anchor: r.J < 4e-5 ? 'start' : 'middle', size: 11 }));
s.push(`<line x1="${x0}" y1="${y0}" x2="${x1}" y2="${y0}" stroke="${ink}"/><line x1="${x0}" y1="${y0}" x2="${x0}" y2="${y1}" stroke="${ink}"/>`);
for (const v of [0, 20, 40, 60, 80]) s.push(T(x0 - 8, Y(v) + 4, v + ' %', { anchor: 'end', size: 11 }));
s.push(T((x0 + x1) / 2, y0 + 48, 'the rotor\'s own inertia, kg·m² (2.5 → 10 × 10⁻⁵) — unmeasured until box day', { anchor: 'middle', size: 12 }));
s.push(T(40, H - 14, 'Caveat: the paper\'s hand swung a rod about a fixed axis; a knob turned by the fingers is near kin, not the same test.', { size: 11, fill: dim, italic: true }));
s.push('</svg>');
fs.writeFileSync(new URL('./cap-jnd.svg', import.meta.url), s.join(''));
