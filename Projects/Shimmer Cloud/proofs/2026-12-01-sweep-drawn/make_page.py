"""Builds the-sweep-drawn.html from sweep-data.json beside it."""
import json
from pathlib import Path

HERE = Path(__file__).parent
DATA = (HERE / "sweep-data.json").read_text()

PAGE = r'''<!doctype html>
<!--
  title: Shimmer Cloud — the sweep, drawn, a Daily Page rough, 2026-12-01
  born: 2026-12-01
  parent: [[Shimmer Cloud]]
  made by: the Daily Page's sit, 2026-12-01; built by make_page.py from takes render.py made through plugin/reference/sketch.py.
-->
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Shimmer Cloud · the sweep, drawn</title>
<meta name="theme-color" content="#0a0a0f">
<style>
:root { color-scheme: dark; --bg:#0a0a0f; --fg:#e8e8f0; --fg2:#8a8aa0; --fg3:#4a4a5a; --line:#22222e; --acc:#e8b84a; }
* { box-sizing: border-box; }
body { margin:0; background:var(--bg); color:var(--fg); font: 14px/1.5 'JetBrains Mono', ui-monospace, 'SF Mono', Menlo, monospace; }
main { max-width: 980px; margin: 0 auto; padding: 28px 24px 40px; }
.eyebrow { font-size:11px; letter-spacing:.18em; text-transform:uppercase; color:var(--fg2); }
h1 { font-size: 28px; margin: 6px 0 4px; letter-spacing:.02em; }
p { color: var(--fg2); max-width: 70ch; margin: 6px 0; }
.stage { display:grid; grid-template-columns: minmax(0,1fr) 240px; gap: 22px; margin-top: 18px; align-items:start; }
canvas { width:100%; aspect-ratio:1/1; background:#050508; border:1px solid var(--line); display:block; }
.panel { display:flex; flex-direction:column; gap:14px; }
.group .lab { font-size:11px; letter-spacing:.18em; text-transform:uppercase; color:var(--fg2); margin-bottom:6px; }
.seg { display:flex; flex-wrap:wrap; gap:6px; }
.seg button, .play { background:#12121a; color:var(--fg); border:1px solid #4a4a5e; padding:7px 10px; font:inherit; cursor:pointer; }
.seg button[aria-pressed=true] { border-color: var(--acc); color: var(--acc); }
.play { width:100%; font-size:15px; padding:10px; }
.play.on { border-color: var(--acc); color: var(--acc); }
input[type=range] { width:100%; accent-color: var(--acc); }
.note { font-size:12px; color:var(--fg2); }
.legend { height:10px; background: linear-gradient(to right, hsl(0 90% 55%), hsl(40 90% 55%), hsl(80 90% 50%), hsl(160 80% 50%), hsl(210 90% 60%), hsl(275 85% 65%)); }
.legend-l { display:flex; justify-content:space-between; font-size:11px; color:var(--fg2); }
@media (max-width: 760px) { .stage { grid-template-columns: 1fr; } }
</style></head>
<body><main>
<div class="eyebrow">Shimmer Cloud · the Daily Page · a rough</div>
<h1>The sweep, drawn</h1>
<p hidden>Every frequency band of the cloud is a colour on the ring, red the lowest, violet the highest, each scaled to its own loudest so a quiet band still shows. What sounds now is drawn at the ring; then it flows outward, so the past fans out around it. The dry strike lands as a white ring inside it, all bands at once. A band glows while its light is there, and flares where its light arrives. When the prism sorts the light, each band leaves in turn, and the sweep you hear draws itself as a spiral. Highs last and lows last turn it opposite ways. With no sort, the cloud blooms in no order.</p>
<p>A clock of the cloud. The hand goes round once in a few seconds, starting at the top. Frequency runs outward: the lowest band is red, near the centre, and the highest is violet, at the rim. A band lights where its light is loud, each band against its own loudest. The dry sound is the white track inside. When the prism sorts the light, the bands arrive one after another and the sweep draws itself as a curving arm. Highs last curls one way, lows last the other, and no sort draws a straight spoke.</p>
<div class="stage">
  <canvas id="c" width="900" height="900" aria-label="the cloud's light, by band, flowing outward in time"></canvas>
  <div class="panel">
    <button class="play" id="play" type="button">▸ play</button>
    <div class="group"><div class="lab">sound</div><div class="seg" id="src">
      <button type="button" data-v="chord" aria-pressed="true">struck chord</button>
      <button type="button" data-v="phrase" aria-pressed="false">the phrase</button></div></div>
    <div class="group"><div class="lab">the plugin</div><div class="seg" id="set">
      <button type="button" data-v="highs" aria-pressed="true">highs last</button>
      <button type="button" data-v="scatter" aria-pressed="false">no sort</button>
      <button type="button" data-v="lows" aria-pressed="false">lows last</button>
      <button type="button" data-v="far" aria-pressed="false">pushed far</button></div>
      <div class="note" id="settings"></div></div>
    <div class="group"><div class="lab">one turn of the hand</div>
      <input type="range" id="span" min="1" max="12" step="0.5" value="4">
      <div class="note"><span id="spanv">4</span> s</div></div>
    <div class="group"><div class="lab">the bands</div><div class="legend"></div>
      <div class="legend-l"><span>80 Hz</span><span>11 kHz</span></div></div>
    <p class="note">The light is measured from the sound you hear, rendered by the plugin's own reference sketch, which the plugin matches sample for sample. Nothing plays until you click.</p>
  </div>
</div>
</main>
<script>
const D = __DATA__;
const cv = document.getElementById('c'), g = cv.getContext('2d');
const W = cv.width, C = W / 2, R0 = 70, REDGE = W / 2 - 8, NB = D.bands, FPS = D.fps;
const back = document.createElement('canvas'); back.width = back.height = W; const bg = back.getContext('2d');
let src = 'chord', set = 'highs', span = 4, take, wet, dry, audio = null, playing = false, last = -1;
// Each band is scaled to its own loudest (36 dB of range), so a quiet high band still shows its colour;
// and each band's arrival, a rise of 2 to 11 dB over 100 ms, is lit apart from its level.
function prep(q, n) {
  const lvl = new Float32Array(n * NB), on = new Float32Array(n * NB);
  for (let b = 0; b < NB; b++) {
    let mx = 0; for (let i = 0; i < n; i++) mx = Math.max(mx, q[i * NB + b]);
    if (mx < 0.35 * 255) continue;   // a band the sound barely reaches (quieter than -39 dB) stays dark, not lit by its own noise
    for (let i = 0; i < n; i++) {
      const db = (q[i * NB + b] - mx) / 255 * 60;
      lvl[i * NB + b] = Math.max(0, 1 + db / 36);
      const rise = i >= 6 ? (q[i * NB + b] - q[(i - 6) * NB + b]) / 255 * 60 : 0;
      on[i * NB + b] = Math.max(0, Math.min(1, (rise - 2) / 9)) * (db > -30 ? 1 : 0);
    }
  }
  return { lvl, on };
}
const dec = s => Uint8Array.from(atob(s), c => c.charCodeAt(0));
const audios = {};
function load() {
  take = D.takes[src + '-' + set]; wet = prep(dec(take.wet), take.frames); dry = prep(dec(take.dry), take.frames);
  const s = take.settings;
  document.getElementById('settings').textContent = `spread ${s.spread} ms · bend ${s.bend > 0 ? '+' : ''}${s.bend} · tail ${s.tail} s · mix ${s.mix} %`;
  if (!audios[src + '-' + set]) { const a = new Audio('data:audio/mpeg;base64,' + take.audio); a.preload = 'auto'; audios[src + '-' + set] = a; }
  span = set === 'far' ? 10 : 4;   // pushed far smears over six seconds: give the hand time
  document.getElementById('span').value = span; document.getElementById('spanv').textContent = span;
  clear();
}
function clear() { g.fillStyle = '#050508'; g.fillRect(0, 0, W, W); last = -1; }
// The hand goes once round in `span` seconds; frequency runs outward, red at the centre, violet at the rim.
const RIN = 70, ROUT = W / 2 - 14, BW = (ROUT - RIN) / NB;
const hue = b => 275 * b / (NB - 1);
function frame(i) {
  // what has been drawn fades over one turn, to a fifth
  g.fillStyle = `rgba(5,5,8,${1 - Math.pow(0.2, 1 / (span * FPS))})`; g.fillRect(0, 0, W, W);
  if (i < 0 || i >= take.frames) return;
  const step = 2 * Math.PI / (span * FPS), th = -Math.PI / 2 + i * step;
  for (let b = 0; b < NB; b++) {
    const k = i * NB + b, L = wet.lvl[k];
    const v = Math.pow(Math.max(0, L - 0.5) / 0.5, 2.2);   // only the band's top 18 dB lights
    if (v < 0.01) continue;
    g.strokeStyle = `hsla(${hue(b)}, 95%, ${40 + 30 * v}%, ${0.2 + 0.8 * v})`;
    g.lineWidth = BW * (0.55 + 0.45 * v);
    g.beginPath(); g.arc(C, C, RIN + (b + 0.5) * BW, th - step * 0.6, th + step * 0.6); g.stroke();
  }
  let d = 0; for (let b = 0; b < NB; b++) d = Math.max(d, dry.lvl[i * NB + b]);   // the dry, as a white track inside
  const u = Math.pow(Math.max(0, d - 0.5) / 0.5, 2);
  if (u > 0.02) { g.strokeStyle = `rgba(240,240,248,${0.2 + 0.8 * u})`; g.lineWidth = 6;
    g.beginPath(); g.arc(C, C, RIN - 14, th - step * 0.6, th + step * 0.6); g.stroke(); }
  // the hand
  g.strokeStyle = 'rgba(232,184,74,0.07)'; g.lineWidth = 1;
  g.beginPath(); g.moveTo(C + (RIN - 22) * Math.cos(th + step), C + (RIN - 22) * Math.sin(th + step));
  g.lineTo(C + ROUT * Math.cos(th + step), C + ROUT * Math.sin(th + step)); g.stroke();
}
function tick() {
  if (!playing) return;
  const a = audios[src + '-' + set];
  const i = Math.floor(a.currentTime * FPS);
  if (last < 0) last = i - 1;
  for (let k = last + 1; k <= i; k++) frame(k);   // never skip a frame of light
  last = i;
  if (a.ended) { stop(false); return; }
  requestAnimationFrame(tick);
}
function stop(reset = true) {
  playing = false; const b = document.getElementById('play'); b.textContent = '▸ play'; b.classList.remove('on');
  Object.values(audios).forEach(a => { a.pause(); if (reset) a.currentTime = 0; });
}
document.getElementById('play').addEventListener('click', () => {
  if (playing) { stop(); return; }
  const a = audios[src + '-' + set]; a.currentTime = 0; clear();
  a.play().then(() => { playing = true; const b = document.getElementById('play'); b.textContent = '■ stop'; b.classList.add('on'); requestAnimationFrame(tick); }).catch(() => stop());
});
for (const [id, setter] of [['src', v => src = v], ['set', v => set = v]]) {
  document.getElementById(id).addEventListener('click', e => {
    const t = e.target.closest('button'); if (!t) return;
    stop(); document.querySelectorAll('#' + id + ' button').forEach(x => x.setAttribute('aria-pressed', x === t));
    setter(t.dataset.v); load(); still();
  });
}
document.getElementById('span').addEventListener('input', e => { span = +e.target.value; document.getElementById('spanv').textContent = span; if (!playing) still(); });
// a still for the eye before anything plays: the light up to a moment, drawn without sound
function still() {
  const tq = new URLSearchParams(location.search).get('t');
  const t = tq ? +tq : Math.min(span * 0.6, take.frames / FPS);
  clear(); for (let k = 0; k <= Math.min(take.frames - 1, Math.floor(t * FPS)); k++) frame(k);
}
document.addEventListener('visibilitychange', () => { if (document.hidden) stop(); });
window.addEventListener('pagehide', () => stop());
const q = new URLSearchParams(location.search);
if (q.get('src')) src = q.get('src'); if (q.get('set')) set = q.get('set');
document.querySelectorAll('#src button').forEach(x => x.setAttribute('aria-pressed', x.dataset.v === src));
document.querySelectorAll('#set button').forEach(x => x.setAttribute('aria-pressed', x.dataset.v === set));
load(); still();
</script></body></html>'''

out = HERE / "the-sweep-drawn.html"
out.write_text(PAGE.replace("__DATA__", DATA))
print(out, round(out.stat().st_size / 1e6, 2), "MB")
