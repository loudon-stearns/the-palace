// Haptic Handwheel — caps from Loudon's shop.   node shop_caps.mjs → shop_caps.json + shop-made.svg
// Loudon, 2026-11-07: no 3D printer, no lathe or Bridgeport, but carpentry and
// metalworking tools and comfortable making things. So the printed caps on the
// first order become plugs cut with a hole saw, from plate or hardwood, and
// trued on the motor itself (spin it slowly under power and hold a file to
// the rim: the motor is the lathe).
//
// The question each cap answers: how far does it move the knob from the one
// the feel lab was tuned on (a 40 g, 80 mm printed disc)? The cap's inertia
// sets the struck spring's ring, how hard a flick it takes, and how much delay
// a stiff feel survives down a cable. Inertia here is a flat disc's, ½·m·r²,
// plus point masses for steel slugs. The rotor's own 3e-5 kg·m² is the feel
// lab's ASSUMED figure, not a measured one; box day measures the real cap by
// hanging it (bench/disc_inertia.py), so these are for choosing what to cut.
import fs from 'node:fs';

const Jrotor = 3e-5;                // kg·m², ASSUMED (feel_engine.js)
const kStruck = 0.085;              // N·m/rad, the struck spring's default (feel_engine.js)
const density = { '6061 aluminium': 2700, 'hard maple': 705, 'black walnut': 640, 'brass': 8500 };
const disc = (mat, dia, thick) => {
  const r = dia / 2000, t = thick / 1000;
  const m = density[mat] * Math.PI * r * r * t;
  return { m, J: 0.5 * m * r * r };
};
// steel slugs in through-holes: n of them at radius rp (mm), 3/8" x 1/2"
// steel dowel pins (d, len in mm), a snug press in maple, pushed out with a
// punch, so the same cap plays at 0, 4 or 8
const slugs = (n, rp, d, len, host) => {
  const v = Math.PI * (d / 2000) ** 2 * (len / 1000);
  const each = v * (7850 - density[host]);  // steel in, the wood it replaces out
  return { m: n * each, J: n * each * (rp / 1000) ** 2 };
};

const lab = { name: 'the feel lab\'s cap (printed, 40 g, 80 mm)', m: 0.040, J: 0.5 * 0.040 * 0.040 ** 2 };

const caps = [
  { name: '3 mm aluminium plate, 80 mm plug', how: '3-1/4" hole saw (plug ≈ 80 mm), trued on the motor', ...disc('6061 aluminium', 80, 3.0) },
  { name: '1/2" black walnut, 80 mm plug', how: '3-1/4" hole saw in the drill press, sand the face flat', ...disc('black walnut', 80, 12.7) },
  { name: '1/2" hard maple, 80 mm plug', how: 'the same, in maple', ...disc('hard maple', 80, 12.7) },
  { name: '1/4" aluminium plate, 80 mm plug', how: 'the same saw, slow, with cutting fluid', ...disc('6061 aluminium', 80, 6.35) },
];
// the weighted cap: the maple plug with eight 3/8" holes at r = 32 mm, so
// one cap can be played at 0, 4 or 8 slugs of 3/8" steel rod
const maple = disc('hard maple', 80, 12.7);
for (const n of [4, 8]) {
  const s = slugs(n, 32, 9.525, 12.7, 'hard maple');
  caps.push({ name: `1/2" maple plug + ${n} steel pins`, how: `eight 3/8" through-holes at 32 mm radius, ${n} holding 3/8" × 1/2" steel dowel pins`, m: maple.m + s.m, J: maple.J + s.J });
}

const row = (c) => {
  const Jt = Jrotor + c.J, JtLab = Jrotor + lab.J;
  return {
    cap: c.name, how: c.how || '',
    grams: +(c.m * 1000).toFixed(1),
    J_cap: +c.J.toExponential(2),
    weight_vs_lab: +(Jt / JtLab).toFixed(2),            // the whole moving part, rotor included
    struck_hz: +(Math.sqrt(kStruck / Jt) / (2 * Math.PI)).toFixed(2),
    flick_rpm_at_half_rad: Math.round(0.5 * Math.sqrt(kStruck / Jt) * 60 / (2 * Math.PI)),
    // a stiff spring down a delayed wire: the stable delay scales roughly
    // with sqrt(J/k), so the margin moves with the square root of the weight
    delay_margin_vs_lab: +Math.sqrt(Jt / JtLab).toFixed(2),
  };
};
const rows = [row(lab), ...caps.map(row)];
fs.writeFileSync(new URL('./shop_caps.json', import.meta.url), JSON.stringify({
  note: 'flat-disc inertia plus point-mass slugs; rotor inertia ASSUMED 3e-5 kg·m²; nothing measured',
  rows }, null, 1));
console.table(rows.map(r => ({ cap: r.cap, g: r.grams, 'weight×': r.weight_vs_lab, 'struck Hz': r.struck_hz, 'flick rpm': r.flick_rpm_at_half_rad, 'delay×': r.delay_margin_vs_lab })));

// ---- the shop drawing: cap, disc, mount, no printed parts ----
const ink = '#2b2620', dim = '#8a7f72', paper = '#f4efe6', warm = '#b5651d';
const t = (x, y, s, o = {}) => `<text x="${x}" y="${y}" font-size="${o.size || 13}" fill="${o.fill || ink}"${o.anchor ? ` text-anchor="${o.anchor}"` : ''}${o.italic ? ' font-style="italic"' : ''}>${s}</text>`;
const svg = [];
svg.push(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 720" font-family="Georgia, serif">`);
svg.push(`<rect width="1100" height="720" fill="${paper}"/>`);
svg.push(t(40, 46, 'Haptic Handwheel — first body, made in Loudon\'s shop', { size: 22 }));
svg.push(t(40, 70, 'no printer, no lathe · hole saw, drill press, file, hand tools · drawn 2026-11-29, nothing built', { size: 13, fill: dim, italic: true }));

// 1. side section of the whole stack
const X = 60, Y = 120;
svg.push(t(X, Y, '1 · the stack, in section', { size: 15 }));
// cap
svg.push(`<rect x="${X + 40}" y="${Y + 30}" width="240" height="26" fill="#d9c8a9" stroke="${ink}"/>`);
for (const px of [X + 70, X + 250]) svg.push(`<rect x="${px - 10}" y="${Y + 30}" width="20" height="26" fill="#6f6a66" stroke="${ink}"/>`);
svg.push(t(X + 300, Y + 48, 'cap: 1/2" maple plug, Ø80, steel pins in through-holes'));
// motor
svg.push(`<rect x="${X + 98}" y="${Y + 56}" width="124" height="44" fill="#9aa3a8" stroke="${ink}"/>`);
svg.push(`<rect x="${X + 152}" y="${Y + 56}" width="16" height="70" fill="${paper}" stroke="${ink}" stroke-dasharray="3 2"/>`);
svg.push(t(X + 300, Y + 82, 'GM5208-12, Ø63; top bolts into the cap (measure the pattern)'));
svg.push(t(X + 300, Y + 100, 'hollow shaft: the cap needs a Ø12 relief, nothing more', { fill: dim }));
// encoder + block
svg.push(`<rect x="${X + 118}" y="${Y + 100}" width="84" height="10" fill="#5d8a5a" stroke="${ink}"/>`);
svg.push(t(X + 340, Y + 128, 'AS5048A board under the motor — keep steel and wires away from it'));
svg.push(`<rect x="${X + 0}" y="${Y + 110}" width="320" height="70" fill="#c9a77c" stroke="${ink}"/>`);
svg.push(`<rect x="${X + 110}" y="${Y + 110}" width="100" height="30" fill="${paper}" stroke="${ink}" stroke-dasharray="4 3"/>`);
svg.push(`<rect x="${X + 150}" y="${Y + 140}" width="20" height="40" fill="${paper}" stroke="${ink}" stroke-dasharray="4 3"/>`);
svg.push(t(X + 340, Y + 150, 'mount: hardwood block ~ 150 × 100 × 45, clamped to the bench'));
svg.push(t(X + 340, Y + 168, 'Ø50 forstner pocket 15 deep for the encoder, a Ø16 hole down for its lead', { fill: dim }));
svg.push(`<path d="M${X - 10} ${Y + 180} h340" stroke="${ink}" stroke-width="3"/>`);
svg.push(t(X, Y + 200, 'bench top · two C-clamps · the base must not move when the knob pushes back', { size: 12, fill: dim }));

// 2. the cap, plan view, with eight holes
const cx = 210, cy = 505, R = 120; // 1.5 px per mm
svg.push(t(60, 362, '2 · the cap, from above (1.5 × scale)', { size: 15 }));
svg.push(`<circle cx="${cx}" cy="${cy}" r="${R}" fill="#d9c8a9" stroke="${ink}" stroke-width="1.5"/>`);
svg.push(`<circle cx="${cx}" cy="${cy}" r="9" fill="${paper}" stroke="${ink}"/>`);
for (let i = 0; i < 8; i++) {
  const a = i * Math.PI / 4, px = cx + 48 * Math.cos(a), py = cy + 48 * Math.sin(a);
  const filled = i % 2 === 0;
  svg.push(`<circle cx="${px.toFixed(1)}" cy="${py.toFixed(1)}" r="7.1" fill="${filled ? '#6f6a66' : paper}" stroke="${ink}"/>`);
}
svg.push(`<path d="M${cx - R} ${cy + R + 18} h${2 * R}" stroke="${dim}"/>`);
svg.push(t(cx, cy + R + 34, 'Ø80 · hole-saw plug, trued on the motor', { anchor: 'middle', fill: dim, size: 12 }));
svg.push(t(cx + R + 16, cy - 40, 'eight 3/8" through-holes at r 32', { size: 12 }));
svg.push(t(cx + R + 16, cy - 24, 'fill 0, 4 (shown) or 8 with', { size: 12 }));
svg.push(t(cx + R + 16, cy - 8, '3/8" × 1/2" steel dowel pins', { size: 12 }));
svg.push(t(cx + R + 16, cy + 16, 'one cap, three weights:', { size: 12, fill: warm }));
svg.push(t(cx + R + 16, cy + 32, 'real mass against mass', { size: 12, fill: warm }));
svg.push(t(cx + R + 16, cy + 48, 'the motor pretends', { size: 12, fill: warm }));

// 3. the table
const tx = 540, ty = 362;
svg.push(t(tx, ty, '3 · what each cap does to the feels the lab tuned', { size: 15 }));
const cols = [['cap', 0], ['g', 290], ['weight', 330], ['struck Hz', 395], ['delay room', 465]];
cols.forEach(([h, dx]) => svg.push(t(tx + dx, ty + 30, h, { size: 12, fill: dim })));
rows.forEach((r, i) => {
  const y = ty + 54 + i * 24;
  const name = r.cap.replace(' (printed, 40 g, 80 mm)', ' (printed)');
  const hl = i === 0 ? dim : (r.cap.includes('4 steel') ? warm : ink);
  svg.push(t(tx, y, name, { size: 12, fill: hl }));
  svg.push(t(tx + 290, y, r.grams.toFixed(0), { size: 12, fill: hl }));
  svg.push(t(tx + 330, y, '×' + r.weight_vs_lab.toFixed(2), { size: 12, fill: hl }));
  svg.push(t(tx + 395, y, r.struck_hz.toFixed(1), { size: 12, fill: hl }));
  svg.push(t(tx + 465, y, '×' + r.delay_margin_vs_lab.toFixed(2), { size: 12, fill: hl }));
});
svg.push(t(tx, ty + 54 + rows.length * 24 + 14, 'weight = cap + rotor against the lab\'s; rotor inertia is a guess until box day.', { size: 11, fill: dim, italic: true }));
svg.push(t(tx, ty + 54 + rows.length * 24 + 30, 'delay room: how much slower a cable a stiff feel survives, ≈ √weight.', { size: 11, fill: dim, italic: true }));
svg.push(`</svg>`);
fs.writeFileSync(new URL('./shop-made.svg', import.meta.url), svg.join('\n'));
