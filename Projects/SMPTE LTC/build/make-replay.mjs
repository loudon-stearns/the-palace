// make-replay.mjs — reader/out/clock-replay.html: the LTC Reader plugin's clock, replayed from
// its own probes. The real processBlock reads three hostile files; every sample where a probe
// changes is kept, and the page plays them back through the plugin's own visualizer.js, at any
// speed, with a log of every frame the plugin trusted. Nothing in it is drawn from ltc.js: it is
// what the plugin said, sample by sample.
//   node make-replay.mjs        (after reader/plugin.sh build)
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { probe } from './plugin-reader.mjs';
const here = path.dirname(fileURLToPath(import.meta.url));
const FILES = path.join(here, '../hostile/files');
const TAPES = [
  ['02-drop-minute', 'drop-frame at the top of a minute: ;29 is followed by ;02'],
  ['24-dropout', '200 ms of silence: the run falls to 0 and must climb back to the trust ring'],
  ['25-rate-change', '25 fps, then a cut to 29.97 drop: the same reader, no setting, follows'],
];
function readWav(file) {
  const b = fs.readFileSync(file); let p = 12, sr = 0, ch = 1, data = null;
  while (p < b.length - 8) { const id = b.toString('ascii', p, p + 4), len = b.readUInt32LE(p + 4);
    if (id === 'fmt ') { ch = b.readUInt16LE(p + 10); sr = b.readUInt32LE(p + 12); }
    if (id === 'data') data = b.subarray(p + 8, p + 8 + len);
    p += 8 + len + (len & 1); }
  const n = data.length / (2 * ch), y = new Float32Array(n);
  for (let i = 0; i < n; i++) y[i] = data.readInt16LE(i * 2 * ch) / 32768;
  return { y, sr };
}
const NAMES = ['heard', 'h', 'm', 's', 'f', 'now_h', 'now_m', 'now_s', 'now_f', 'drop', 'fps', 'rate', 'run', 'trusted', 'bit'];
const tapes = TAPES.map(([name, why]) => {
  const { y, sr } = readWav(path.join(FILES, name + '.wav'));
  const { at, n } = probe(y, sr, { trust: 3 });
  const ev = []; let prev = null;
  for (let i = 0; i < n; i++) {
    // heard lasts one sample; the rest change only on a frame, a reset, or the bit's smoothing
    const row = NAMES.map((k) => k === 'bit' ? +at(k, i).toFixed(2) : k === 'fps' ? +at(k, i).toFixed(3) : at(k, i));
    row[0] = 0;
    const heard = at('heard', i) === 1;
    if (heard || !prev || row.some((v, j) => v !== prev[j] && j !== 14) || Math.abs(row[14] - prev[14]) >= 0.01) { ev.push([i, heard ? 1 : 0, ...row.slice(1)]); prev = row; }
  }
  return { name, why, sr, n, ev };
});
const vis = fs.readFileSync(path.join(here, 'reader/ui/visualizer.js'), 'utf8');
const html = `<!doctype html><html><head><meta charset="utf-8"><title>LTC Reader — the clock, replayed</title>
<meta name="piece:size" content="900x620">
<style>
body{margin:0;background:#020805;color:#9cf0b4;font:14px "JetBrains Mono",ui-monospace,monospace}
main{max-width:900px;margin:0 auto;padding:14px}
h1{font-size:15px;font-weight:500;letter-spacing:.12em;margin:0 0 4px} p{margin:4px 0;color:#6fb98a}
#screen{position:relative;height:300px;border:1px solid #2f5a3e;border-radius:14px;overflow:hidden;margin:10px 0}
.row{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:6px 0}
button{background:#05100a;color:#9cf0b4;border:1px solid #2f5a3e;padding:5px 10px;font:inherit;cursor:pointer}
button.on{background:#9cf0b4;color:#05100a}
#log{height:120px;overflow:auto;border-top:1px solid #2f5a3e;padding-top:6px;font-size:12px;color:#6fb98a;white-space:pre}
.skip{color:#f0c05a}
</style></head><body><main>
<h1>LTC READER — THE CLOCK, REPLAYED</h1>
<p>What the plugin itself said, read from its probes as VST Template's harness ran the real processBlock on three of the hostile files. The trust ring is set at 3.</p>
<div class="row" id="tapes"></div><p id="why"></p>
<div id="screen"></div>
<div class="row"><span>speed</span><span id="speeds"></span><button id="play">pause</button><button id="again">from the top</button><span id="clock"></span></div>
<div class="row"><span>show</span><button id="snow" class="on">now</button><button id="sread">as read</button></div>
<div id="log"></div>
</main><script>
${vis}
const TAPES = ${JSON.stringify(tapes)};
const el = document.getElementById('screen'); LtcClock.mount(el);
let tape = 0, t = 0, speed = 0.25, playing = true, show = 0, k = 0, last = performance.now(), logged = -1;
const q = new URLSearchParams(location.search);
if (q.has('tape')) tape = +q.get('tape'); if (q.has('t')) { t = +q.get('t'); playing = false; } if (q.has('show')) show = +q.get('show');
const two = (x) => String(x).padStart(2, '0');
// an event: [sample, heard, h, m, s, f, now_h, now_m, now_s, now_f, drop, fps, rate, run, trusted, bit]
function tc(e, o) { return two(e[o]) + ':' + two(e[o + 1]) + ':' + two(e[o + 2]) + (e[10] ? ';' : ':') + two(e[o + 3]); }
function pick(i) { tape = i; t = 0; k = 0; logged = -1; log.textContent = ''; why.textContent = TAPES[i].why; draw(0); [...tapesEl.children].forEach((b, j) => b.classList.toggle('on', j === i)); }
const tapesEl = document.getElementById('tapes'), why = document.getElementById('why'), log = document.getElementById('log');
TAPES.forEach((T, i) => { const b = document.createElement('button'); b.textContent = T.name; b.onclick = () => pick(i); tapesEl.append(b); });
const sp = document.getElementById('speeds');
[1, 0.25, 0.05, 0.01].forEach((s) => { const b = document.createElement('button'); b.textContent = s + '×'; b.className = s === speed ? 'on' : ''; b.onclick = () => { speed = s; [...sp.children].forEach((c) => c.classList.toggle('on', c === b)); }; sp.append(b); });
document.getElementById('play').onclick = (e) => { playing = !playing; e.target.textContent = playing ? 'pause' : 'play'; };
document.getElementById('again').onclick = () => pick(tape);
const sn = document.getElementById('snow'), sr = document.getElementById('sread');
sn.onclick = () => { show = 0; sn.className = 'on'; sr.className = ''; }; sr.onclick = () => { show = 1; sr.className = 'on'; sn.className = ''; };
function draw(dt) {
  const T = TAPES[tape], i = Math.floor(t * T.sr);
  if (k > 0 && T.ev[k - 1][0] > i) k = 0;
  let prevF = null;
  while (k < T.ev.length && T.ev[k][0] <= i) {
    const e = T.ev[k];
    if (e[1] === 1 && k > logged) {
      const line = (e[0] / T.sr).toFixed(3) + ' s   read ' + tc(e, 2) + '   now ' + tc(e, 6) + '   run ' + e[13] + (e[14] ? '  trusted' : '');
      const span = document.createElement('span'); span.textContent = line + '\\n';
      if (e[10] && e[5] === 2 && e[4] === 0 && e[3] % 10 !== 0) span.className = 'skip';   // the frame after the skipped numbers
      log.append(span); log.scrollTop = log.scrollHeight; logged = k;
    }
    k++;
  }
  const e = k > 0 ? T.ev[k - 1] : [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0];
  LtcClock.frame(e.slice(1), { listen: 1, show, trust: 3 }, dt);
  document.getElementById('clock').textContent = t.toFixed(3) + ' s of ' + (T.n / T.sr).toFixed(2);
}
function tick(now) {
  const dt = Math.min(0.1, (now - last) / 1000); last = now;
  if (playing) { t += dt * speed; const T = TAPES[tape]; if (t * T.sr >= T.n) { t = 0; k = 0; logged = -1; log.textContent = ''; } }
  draw(dt); requestAnimationFrame(tick);
}
const seek = t; pick(tape); if (q.has('t')) { t = seek; draw(0); }   // ?tape=1&t=1.6 opens paused there, the log filled up to it
requestAnimationFrame(tick);
</script></body></html>
`;
fs.mkdirSync(path.join(here, 'reader/out'), { recursive: true });
fs.writeFileSync(path.join(here, 'reader/out/clock-replay.html'), html);
console.log('wrote reader/out/clock-replay.html', tapes.map((T) => `${T.name} ${T.ev.length} events, ${T.ev.filter((e) => e[1]).length} frames`).join(' · '), (html.length / 1024).toFixed(0) + ' KB');
