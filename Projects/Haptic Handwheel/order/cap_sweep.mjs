// Haptic Handwheel — do the shop caps still feel different if the rotor is heavier?   node cap_sweep.mjs → cap_sweep.json + cap-sweep.svg
// shop_caps.mjs scored every cap against the feel lab's ASSUMED rotor, 3e-5 kg·m².
// motor_numbers.mjs (cycle 10) already bracketed the GM5208's bell at 3.1e-5 … 9.2e-5
// from its shape, and a parts-by-parts sum below lands near the middle. A heavy rotor
// is a flywheel the cap can't take away: it shrinks every cap's share of the moving
// part, and with it the difference the hand is asked to feel. This sweeps the band.
// Touch's threshold for a change in a twisted inertia: Debats et al. (2012, PLoS ONE)
// find it falls as the hand pushes harder; search summaries put earlier studies at
// 28 % and above. Read from summaries, not the paper. 0.28 is used as the line here.
import fs from 'node:fs';

const rho = { al: 2700, maple: 705, steel: 7850 };
const disc = (mat, dia, t) => { const r = dia / 2000, m = rho[mat] * Math.PI * r * r * t / 1000; return { m, J: 0.5 * m * r * r }; };
const ring = (dens, ro, ri, h) => { const m = dens * Math.PI * (ro * ro - ri * ri) * h * 1e-9; return { m, J: 0.5 * m * (ro * ro + ri * ri) * 1e-6 }; };
const pins = (n, rp, host) => { const v = Math.PI * 0.0047625 ** 2 * 0.0127, e = v * (rho.steel - rho[host]); return { m: n * e, J: n * e * (rp / 1000) ** 2 }; };
const add = (...p) => p.reduce((a, b) => ({ m: a.m + b.m, J: a.J + b.J }), { m: 0, J: 0 });

// the bell, part by part (ASSUMED dimensions for a Ø63 × ~12 mm gimbal outrunner, not measured):
// steel back-iron 31.5/29.5 mm × 12 mm, magnets 29.5/26.5 mm × 8 mm, aluminium top 2.5 mm
const bell = add(ring(7850, 31.5, 29.5, 12), ring(7500, 29.5, 26.5, 8), disc('al', 63, 2.5));
const rotors = [
  { name: 'the lab\'s guess', J: 3e-5 },
  { name: 'shape bracket, low', J: 0.064 * 0.022 ** 2 },
  { name: 'parts sum', J: bell.J, grams: +(bell.m * 1000).toFixed(0) },
  { name: 'shape bracket, high', J: 0.096 * 0.031 ** 2 },
];

const maple = disc('maple', 80, 12.7), maple100 = disc('maple', 98, 12.7);
const caps = [
  { id: 'lab', name: 'the lab\'s 40 g printed cap', ...{ m: 0.040, J: 0.5 * 0.040 * 0.04 ** 2 } },
  { id: 'al3', name: '3 mm aluminium, 80 mm', ...disc('al', 80, 3) },
  { id: 'm0', name: 'maple 80 mm, no pins', ...maple },
  { id: 'm4', name: 'maple 80 mm + 4 pins at 32 mm', ...add(maple, pins(4, 32, 'maple')) },
  { id: 'm8', name: 'maple 80 mm + 8 pins at 32 mm', ...add(maple, pins(8, 32, 'maple')) },
  // the change: a 4" hole saw (plug ≈ 98 mm) and the pins moved out to 42 mm
  { id: 'M0', name: 'maple 98 mm, no pins', ...maple100 },
  { id: 'M4', name: 'maple 98 mm + 4 pins at 42 mm', ...add(maple100, pins(4, 42, 'maple')) },
  { id: 'M8', name: 'maple 98 mm + 8 pins at 42 mm', ...add(maple100, pins(8, 42, 'maple')) },
];
const JND = 0.28;
// a cap family is a fair three-weight test if each step up is past the threshold
const steps = (Jr, a, b, c) => [ (Jr + b.J) / (Jr + a.J) - 1, (Jr + c.J) / (Jr + b.J) - 1 ];
const by = Object.fromEntries(caps.map(c => [c.id, c]));
const out = rotors.map(r => ({
  rotor: r.name, Jrotor: +r.J.toExponential(2),
  caps: caps.map(c => ({ cap: c.name, grams: +(c.m * 1000).toFixed(0), total_vs_bare_rotor: +((r.J + c.J) / r.J).toFixed(2),
    struck_hz: +(Math.sqrt(0.085 / (r.J + c.J)) / (2 * Math.PI)).toFixed(1) })),
  steps_80mm: steps(r.J, by.m0, by.m4, by.m8).map(v => +(100 * v).toFixed(0)),
  steps_98mm: steps(r.J, by.M0, by.M4, by.M8).map(v => +(100 * v).toFixed(0)),
  // skip the middle: bare against all eight pins
  jump_80mm_0_to_8: +(100 * ((r.J + by.m8.J) / (r.J + by.m0.J) - 1)).toFixed(0),
}));
fs.writeFileSync(new URL('./cap_sweep.json', import.meta.url), JSON.stringify({ note: 'flat discs + point-mass pins; rotor J bracketed, not measured; JND 0.28 from search summaries', bell_parts_sum: { grams: +(bell.m * 1000).toFixed(0), J: +bell.J.toExponential(2) }, JND, rows: out }, null, 1));
for (const r of out) console.log(r.rotor.padEnd(22), r.Jrotor, ' 80mm steps %', r.steps_80mm, ' 98mm steps %', r.steps_98mm, ' 80mm 0→8 %', r.jump_80mm_0_to_8, ' struck Hz lab-cap', r.caps[0].struck_hz, ' M8', r.caps[7].struck_hz);
console.log('bell parts sum', bell.m * 1000, 'g', bell.J);
caps.forEach(c => console.log(c.id, (c.m * 1000).toFixed(0), 'g', c.J.toExponential(2)));

// ---- the picture: each step up, against the rotor band, with touch's threshold ----
const W = 900, H = 520, x0 = 90, x1 = 860, y0 = 430, y1 = 90;
const Jmin = 2.5e-5, Jmax = 1e-4, smax = 120;
const X = J => x0 + (J - Jmin) / (Jmax - Jmin) * (x1 - x0), Y = s => y0 - s / smax * (y0 - y1);
const line = (fn, col, dash = '') => { let d = ''; for (let i = 0; i <= 60; i++) { const J = Jmin + i / 60 * (Jmax - Jmin); d += (i ? 'L' : 'M') + X(J).toFixed(1) + ',' + Y(100 * fn(J)).toFixed(1); } return `<path d="${d}" fill="none" stroke="${col}" stroke-width="2.5"${dash ? ` stroke-dasharray="${dash}"` : ''}/>`; };
const ink = '#2b2620', dim = '#8a7f72', warm = '#b5651d', cool = '#3c6e71';
const T = (x, y, s, o = {}) => `<text x="${x}" y="${y}" font-size="${o.size || 13}" fill="${o.fill || ink}"${o.anchor ? ` text-anchor="${o.anchor}"` : ''}${o.italic ? ' font-style="italic"' : ''}>${s}</text>`;
const s = [`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" font-family="Georgia, serif"><rect width="${W}" height="${H}" fill="#f4efe6"/>`];
s.push(T(40, 40, 'Does each step up in cap weight still reach the hand?', { size: 20 }));
s.push(T(40, 62, 'step = how much heavier the whole moving part gets, rotor included · nothing measured, drawn 2026-11-29', { fill: dim, italic: true }));
s.push(`<rect x="${X(3.1e-5)}" y="${y1}" width="${X(9.2e-5) - X(3.1e-5)}" height="${y0 - y1}" fill="#e6dccb"/>`);
s.push(T((X(3.1e-5) + X(9.2e-5)) / 2, y1 + 16, 'where the GM5208\'s bell probably is', { anchor: 'middle', fill: dim, size: 12 }));
s.push(`<line x1="${x0}" y1="${Y(28)}" x2="${x1}" y2="${Y(28)}" stroke="${ink}" stroke-dasharray="5 4"/>`);
s.push(T(x1 - 4, Y(28) - 6, 'touch\'s threshold, about 28 % (unchecked)', { anchor: 'end', size: 12 }));
s.push(line(J => steps(J, by.m0, by.m4, by.m8)[0], warm, '6 4'), line(J => steps(J, by.m0, by.m4, by.m8)[1], warm));
s.push(line(J => (J + by.m8.J) / (J + by.m0.J) - 1, ink), T(X(6.9e-5) + 10, Y(100 * ((6.9e-5 + by.m8.J) / (6.9e-5 + by.m0.J) - 1)) - 10, '80 mm, 0 → 8 pins in one jump', { size: 12 }));
s.push(line(J => steps(J, by.M0, by.M4, by.M8)[0], cool, '6 4'), line(J => steps(J, by.M0, by.M4, by.M8)[1], cool));
for (const r of rotors.filter(r => r.name !== 'shape bracket, low')) s.push(`<line x1="${X(r.J)}" y1="${y0}" x2="${X(r.J)}" y2="${y0 + 6}" stroke="${ink}"/>`, T(X(r.J), y0 + 22, r.name === 'the lab\'s guess' ? 'the lab\'s guess ≈ low bracket' : r.name, { anchor: r.J < 4e-5 ? 'start' : 'middle', size: 11 }));
s.push(`<line x1="${x0}" y1="${y0}" x2="${x1}" y2="${y0}" stroke="${ink}"/><line x1="${x0}" y1="${y0}" x2="${x0}" y2="${y1}" stroke="${ink}"/>`);
for (const v of [0, 40, 80, 120]) s.push(T(x0 - 8, Y(v) + 4, v + ' %', { anchor: 'end', size: 11 }));
s.push(T((x0 + x1) / 2, y0 + 48, 'the rotor\'s own inertia, kg·m² (2.5 → 10 × 10⁻⁵)', { anchor: 'middle', size: 12 }));
const ly = 470;
s.push(`<line x1="100" y1="${ly + 20}" x2="130" y2="${ly + 20}" stroke="${warm}" stroke-width="2.5"/>`, T(138, ly + 24, 'the 80 mm maple cap, pins at 32 mm (dashed: 0→4, solid: 4→8)', { size: 12 }));
s.push(`<line x1="520" y1="${ly + 20}" x2="550" y2="${ly + 20}" stroke="${cool}" stroke-width="2.5"/>`, T(558, ly + 24, 'a 98 mm maple cap, pins at 42 mm', { size: 12 }));
s.push('</svg>');
fs.writeFileSync(new URL('./cap-sweep.svg', import.meta.url), s.join(''));
