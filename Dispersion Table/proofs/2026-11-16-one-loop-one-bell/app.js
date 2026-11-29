
// ---- this rough ----
const $ = (id) => document.getElementById(id);
let SR = 48000, actx = null, master = null, src = null;
const F1 = 220, SECS = 4;
// the designed curve, found offline (design: fit2.js) at 48 kHz; th is radians per sample at 48 kHz, kept as Hz so it holds at any rate
const BELL = { L48: 215, d: 1.7, secs: [[0.9995, 0.06895267704774057 * 48000 / (2 * Math.PI)], [0.9995, 0.15315920738203367 * 48000 / (2 * Math.PI)]] };
const BELL_RATIOS = [1, 2, 2.4, 3, 4, 5, 5.33, 6, 8];
const REF = [[1, 0.6, 8], [2, 0.8, 5], [2.4, 1.0, 4], [3, 0.4, 3], [4, 1.0, 3], [5, 0.5, 2], [5.33, 0.4, 2], [6, 0.3, 1.5], [8, 0.3, 1.2]];
function rOf(s) { return s <= 0 ? 0 : 1 - Math.pow(0.0005, s); }        // knob 0..1 → pole radius 0..0.9995
function bellSpec(s) {
  const r = rOf(s), sections = BELL.secs.map(([, hz]) => ({ o: 2, r, th: 2 * Math.PI * hz / SR }));
  const spec = { L: 0, interp: { kind: 'ap', d: BELL.d }, avg: false, bright: { kind: 'fir3', v: 0.03 }, rho: 0.9992, sections };
  // hold the hum at 220 Hz: choose the whole delay whose first root lands nearest, then trim with the fractional reader
  let best = null;
  for (let L = 120; L <= Math.round(SR / F1) + 2; L++) { spec.L = L; const p = predictPartials(spec, 1, SR)[0]; if (p && (!best || Math.abs(cents(p, F1)) < Math.abs(best.c))) best = { L, c: cents(p, F1) }; }
  spec.L = best.L;
  let lo = 0.3, hi = 1.7;                                               // the fractional reader's delay, bisected so the hum sits on 220
  for (let it = 0; it < 40; it++) { const m = (lo + hi) / 2; spec.interp.d = m; const p = predictPartials(spec, 1, SR)[0]; if (p > F1) lo = m; else hi = m; }
  spec.interp.d = (lo + hi) / 2;
  return spec;
}
function strike(n) { const x = new Float64Array(n); for (let i = 0; i < n; i++) x[i] = 0.9 * Math.sin(Math.PI * i / n) ** 2; return x; }
function additive(len, ratios) {
  const y = new Float64Array(len);
  for (let i = 0; i < len; i++) { const t = i / SR, a = Math.min(1, i / 48); for (const [r, g, t60] of ratios) y[i] += a * g * Math.exp(-6.91 * t / t60) * Math.sin(2 * Math.PI * r * F1 * t); }
  return y;
}
function voicedStrike() { const v = additive(Math.round(0.03 * SR), REF), N = v.length; return v.map((x, i) => x * 0.15 * Math.cos(Math.PI / 2 * i / N)); }
function render(kind) {
  const n = SR * SECS;
  if (kind === 'string') { const sp = specFor(SR, F1, { interp: { kind: 'ap', d: 0.5 }, bright: { kind: 'fir3', v: 0.03 }, rho: 0.9992 }); return runLoop(sp, strike(48), n); }
  if (kind === 'loopPlain') return runLoop(bellSpec(1), strike(48), n);
  if (kind === 'loopVoiced') return runLoop(bellSpec(1), voicedStrike(), n);
  if (kind === 'loopHalf') return runLoop(bellSpec(0.5), voicedStrike(), n);
  if (kind === 'sineBell') return additive(n, REF);
  if (kind === 'sineLoopSet') {                                           // the sines at the loop's own partials, the 7th included
    const p = predictPartials(bellSpec(1), 10, SR).map((f) => f / F1);
    const w = [0.6, 0.8, 1.0, 0.4, 1.0, 0.5, 0.4, 0.3, 0.3, 0.3], t = [8, 5, 4, 3, 3, 2, 2, 1.5, 1.3, 1.2];
    return additive(n, p.map((r, i) => [r, w[i], t[i]]));
  }
}
const cache = {};
function get(kind) { const k = kind + SR; return cache[k] || (cache[k] = render(kind)); }
function ensureAudio() {
  if (actx) return;
  actx = new (window.AudioContext || window.webkitAudioContext)(); SR = actx.sampleRate;
  const comp = actx.createDynamicsCompressor(); comp.threshold.value = -10; comp.ratio.value = 6;
  master = actx.createGain(); master.gain.value = 0.5; master.connect(comp); comp.connect(actx.destination);
}
function play(data) {
  if (actx.state !== 'running') actx.resume();
  stop();
  let pk = 1e-9; for (const v of data) pk = Math.max(pk, Math.abs(v));
  const d = Float32Array.from(data, (v) => 0.8 * v / pk); const T = 2048; for (let i = 0; i < T; i++) d[d.length - 1 - i] *= i / T;
  const b = actx.createBuffer(1, d.length, SR); b.copyToChannel(d, 0);
  const s = actx.createBufferSource(); s.buffer = b; s.connect(master); s.start(); src = s;
  s.onended = () => { if (src === s) src = null; };
}
function stop() { if (src) { try { src.stop(); } catch (e) {} src = null; } }
document.addEventListener('visibilitychange', () => { if (document.hidden) stop(); });

// ---- 1 · the blind six ----
const CLIPS = [
  { kind: 'loopVoiced', truth: 'loop with the stored bell curve, bell-voiced strike' },
  { kind: 'string', truth: 'plain plucked loop, no stored curve' },
  { kind: 'sineLoopSet', truth: 'added sines, at the loop’s own partials (7th harmonic included)' },
  { kind: 'loopPlain', truth: 'loop with the stored bell curve, plain strike' },
  { kind: 'sineBell', truth: 'added sines, a church bell’s ratios' },
  { kind: 'loopHalf', truth: 'loop with the knob at half, bell-voiced strike' },
];
const ANS = CLIPS.map(() => ({ sounds: null, made: null }));
CLIPS.forEach((c, i) => {
  const el = document.createElement('div'); el.className = 'clip';
  el.innerHTML = `<div class="n">${i + 1}</div><div>
    <div class="row"><button data-play="${i}">▸ play</button></div>
    <div class="row"><span class="lab">sounds</span>${['bell', 'string', 'neither'].map((v) => `<button data-q="sounds" data-i="${i}" data-v="${v}" aria-pressed="false">${v}</button>`).join('')}</div>
    <div class="row"><span class="lab">made by</span>${['loop', 'sines', 'can’t tell'].map((v) => `<button data-q="made" data-i="${i}" data-v="${v}" aria-pressed="false">${v}</button>`).join('')}</div>
  </div><div class="reveal" id="rv${i}"></div>`;
  $('clips').appendChild(el);
});
$('clips').addEventListener('click', (e) => {
  const b = e.target.closest('button'); if (!b) return;
  if (b.dataset.play != null) { ensureAudio(); if (live) live.send({ t: 'damp' }); play(get(CLIPS[+b.dataset.play].kind)); return; }
  const i = +b.dataset.i, q = b.dataset.q; ANS[i][q] = b.dataset.v;
  document.querySelectorAll(`button[data-q="${q}"][data-i="${i}"]`).forEach((x) => x.setAttribute('aria-pressed', String(x === b)));
});
$('submit').onclick = () => {
  let madeRight = 0, counted = 0;
  CLIPS.forEach((c, i) => {
    const isLoop = c.kind.startsWith('loop') || c.kind === 'string';
    if (ANS[i].made && ANS[i].made !== 'can’t tell') { counted++; if ((ANS[i].made === 'loop') === isLoop) madeRight++; }
    $('rv' + i).textContent = `${c.truth} · you heard: ${ANS[i].sounds || '—'}, made by ${ANS[i].made || '—'}`; $('rv' + i).classList.add('on');
  });
  $('score').textContent = `made-by right on ${madeRight} of ${counted} you called`;
  $('after').hidden = false;
  const text = CLIPS.map((c, i) => `${i + 1}. ${c.kind}: sounds ${ANS[i].sounds || '—'}, made by ${ANS[i].made || '—'}`).join('\n') + `\nmade-by right on ${madeRight} of ${counted} called`;
  if (window.PalaceAnswers) window.PalaceAnswers.submit({ page: 'Dispersion Table', task: 'one-loop-one-bell', answers: { clips: CLIPS.map((c, i) => ({ kind: c.kind, ...ANS[i] })), madeRight, counted }, text });
};

// ---- 2 · the knob ----
const specs = {};
function specAt(s) { const k = s.toFixed(2) + '@' + SR; return specs[k] || (specs[k] = bellSpec(s)); }
let pending = false;
function drawSoon() { if (pending) return; pending = true; requestAnimationFrame(() => { pending = false; draw(); }); }
function draw() {
  // drawn as SVG, not canvas: Chrome kept losing the canvas's GPU surface while the knob moved
  const w = 820, h = 230;
  const s = +$('knob').value, spec = specAt(s), p = predictPartials(spec, 12, SR).map((f) => f / F1);
  const x = (r) => (30 + (w - 50) * (r - 0.5) / 9).toFixed(1);
  const rows = [['harmonic grid', 40, Array.from({ length: 9 }, (_, i) => i + 1), '#8a8aa0'], ['the loop', 115, p.filter((r) => r < 9.4), '#e8b84a'], ['church bell', 190, BELL_RATIOS, '#4a8fff']];
  let o = '';
  for (const [name, y, rs, col] of rows) {
    o += `<text x="30" y="${y - 18}" fill="#8a8aa0">${name}</text><line x1="30" y1="${y}" x2="${w - 20}" y2="${y}" stroke="#2a2a3a"/>`;
    for (const r of rs) o += `<line x1="${x(r)}" y1="${y - 10}" x2="${x(r)}" y2="${y + 10}" stroke="${col}" stroke-width="2"/>`;
  }
  for (let k = 1; k <= 9; k++) o += `<text x="${x(k) - 8}" y="${h - 6}" fill="#4a4a5a">×${k}</text>`;
  $('lad').innerHTML = o;
  const dev = BELL_RATIOS.map((r) => { let b = p[0]; for (const q of p) if (Math.abs(cents(q, r)) < Math.abs(cents(b, r))) b = q; return cents(b * F1, r * F1); });
  $('kread').textContent = `pole radius ${rOf(s).toFixed(4)}`;
  $('tab').textContent = 'loop partials ÷ hum: ' + p.slice(0, 10).map((r) => r.toFixed(2)).join('  ') + '\neach bell partial vs the nearest loop partial, cents: ' + dev.map((v) => (isNaN(v) ? '—' : (v > 0 ? '+' : '') + v.toFixed(0))).join('  ');
}
// the live loop: strike it, then move the knob while it rings
let live = null, liveStarting = null;
function liveTarget(s) { const sp = specAt(s); return { t: 'target', D: sp.L + sp.interp.d, r: rOf(s) }; }
async function ensureLive() {
  ensureAudio(); if (actx.state !== 'running') await actx.resume();
  if (live) return live;
  if (liveStarting) return liveStarting;
  const t = liveTarget(+$('knob').value);
  const opts = { sr: SR, D: t.D, r: t.r, cth: BELL.secs.map(([, hz]) => Math.cos(2 * Math.PI * hz / SR)), g: 0.03, rho: 0.9992 };
  liveStarting = (async () => {
    try {
      // a data: URL, because a page opened as a file can't load a worklet from a Blob
      await actx.audioWorklet.addModule('data:application/javascript,' + encodeURIComponent(WORKLET_SRC));
      const n = new AudioWorkletNode(actx, 'dispersion-loop', { numberOfInputs: 0, outputChannelCount: [1], processorOptions: opts });
      n.connect(master); live = { kind: 'worklet', node: n, send: (m) => n.port.postMessage(m) };
    } catch (e) {                                                          // no worklet here: run the same loop on the main thread
      const LC = new Function(CORE + '; return LoopCore;')(), core = new LC(opts), n =actx.createScriptProcessor(1024, 1, 1);
      n.onaudioprocess = (ev) => core.run(ev.outputBuffer.getChannelData(0));
      const z = actx.createConstantSource(); z.offset.value = 0; z.connect(n); z.start();
      n.connect(master); live = { kind: 'main thread', node: n, keep: z, send: (m) => core.msg(m) };
    }
    $('kmode').textContent = 'live loop (' + live.kind + ')';
    return live;
  })();
  return liveStarting;
}
async function liveStrike(x) { stop(); const L = await ensureLive(); L.send({ t: 'target', ...liveTarget(+$('knob').value) }); L.send({ t: 'strike', x: Float32Array.from(x) }); }
$('knob').addEventListener('input', () => { drawSoon(); if (live) live.send(liveTarget(+$('knob').value)); });
$('strike').onclick = () => liveStrike(voicedStrike());
$('strikeplain').onclick = () => liveStrike(strike(48));
$('damp').onclick = () => { if (live) live.send({ t: 'damp' }); };
draw();
</script>
</body>
</html>
