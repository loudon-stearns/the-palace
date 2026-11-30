// make-demo.mjs — what the regenerator does, to hear and to see.
//   node build/jam/make-demo.mjs
// out/dropout — source left, regenerated right.wav   24-dropout: the hole in the left ear, the clock running on in the right
// out/mp3-32 — source left, regenerated right.wav    16-mp3-32: the codec's damage left, clean LTC right
// out/rate-change — source left, regenerated right.wav   25-rate-change: the cut, the doubt, the relock
// out/the dropout.html   the two signals drawn around the hole, with the frames each reader names
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
import { regenerate } from './jam-reader.mjs';
const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.join(here, '..', '..'), hostile = path.join(root, 'hostile');
const L = createRequire(import.meta.url)(path.join(root, 'SMPTE LTC — rich — ltc.js'));
const careful = await import(path.join(hostile, 'careful-reader.mjs'));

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
function writeStereo(file, l, r, sr) {
  const n = l.length, b = Buffer.alloc(44 + n * 4);
  b.write('RIFF', 0); b.writeUInt32LE(36 + n * 4, 4); b.write('WAVE', 8); b.write('fmt ', 12);
  b.writeUInt32LE(16, 16); b.writeUInt16LE(1, 20); b.writeUInt16LE(2, 22); b.writeUInt32LE(sr, 24);
  b.writeUInt32LE(sr * 4, 28); b.writeUInt16LE(4, 32); b.writeUInt16LE(16, 34); b.write('data', 36); b.writeUInt32LE(n * 4, 40);
  const q = (v) => Math.round(Math.max(-1, Math.min(1, v)) * 32767);
  for (let i = 0; i < n; i++) { b.writeInt16LE(q(l[i]), 44 + i * 4); b.writeInt16LE(q(r[i]), 46 + i * 4); }
  fs.writeFileSync(file, b);
}
fs.mkdirSync(path.join(here, 'out'), { recursive: true });
const made = {};
for (const name of ['24-dropout', '16-mp3-32', '25-rate-change']) {
  const { y, sr } = readWav(path.join(hostile, 'files', name + '.wav'));
  const { out, log } = regenerate(y, sr);
  const half = out.map((v) => 0.5 * v);
  const file = path.join(here, 'out', `${name.replace(/^\d+-/, '')} — source left, regenerated right.wav`);
  writeStereo(file, y, half, sr);
  made[name] = { y, out: half, sr, log, careful: careful.read(y, sr), behind: L.decode(L.newDecoder(sr), half) };
  console.log(path.basename(file), log.map((e) => `${(e.at / sr).toFixed(3)}s ${e.event} ${e.time}`).join(' · '));
}

// ---------- the picture: the dropout, 1.85 s to 2.55 s ----------
const d = made['24-dropout'], sr = d.sr, from = 1.85, to = 2.55, W = 1100, H = 64;
const cols = (y) => { const o = []; const per = (to - from) * sr / W; for (let c = 0; c < W; c++) { const a = Math.floor(from * sr + c * per), b = Math.floor(from * sr + (c + 1) * per); let lo = 1, hi = -1; for (let i = a; i < b; i++) { lo = Math.min(lo, y[i]); hi = Math.max(hi, y[i]); } o.push([+lo.toFixed(3), +hi.toFixed(3)]); } return o; };
const frames = (list) => list.filter((f) => f.at / sr >= from && f.at / sr <= to).map((f) => ({ x: +(((f.at / sr) - from) / (to - from) * W).toFixed(1), t: L.text(f) }));
const data = { from, to, W, H, src: cols(d.y), regen: cols(d.out), careful: frames(d.careful), behind: frames(d.behind), events: d.log.filter((e) => e.at / sr >= from && e.at / sr <= to).map((e) => ({ x: +(((e.at / sr) - from) / (to - from) * W).toFixed(1), event: e.event })) };
const html = `<!doctype html><html lang="en"><head><meta charset="utf-8"><title>the dropout, regenerated</title>
<meta name="piece:size" content="1160x400">
<style>body{margin:0;background:#141210;color:#e8e2d6;font:13px/1.4 -apple-system,Helvetica,Arial,sans-serif}main{padding:16px 24px}h1{font-size:15px;font-weight:600;margin:0 0 4px}p{margin:0 0 10px;color:#b8b0a2;max-width:70ch}.lane{position:relative;margin:10px 0 0}.lane b{display:block;font-weight:500;color:#e8e2d6;margin-bottom:2px}canvas{display:block;background:#1c1915;border-radius:3px}.names{position:relative;height:18px}.names span{position:absolute;transform:translateX(-50%);font:11px ui-monospace,Menlo,monospace;color:#9fb7a4;white-space:nowrap}.names span.src{color:#c9a06a}.ev{position:absolute;top:0;font:11px ui-monospace,Menlo,monospace;color:#e4b86b;transform:translateX(-50%)}</style></head><body><main>
<h1>24-dropout: 200 ms of silence, and the clock behind the regenerator</h1>
<p>Above, the gauntlet's file: 30 fps LTC with a 200 ms hole at 2.000 s. Below, what the regenerator writes from it: it kept counting through the hole at the speed it last heard, and the reader behind it never knew. Each tick under a lane is a frame that reader named, at the sample it named it; the careful reader alone loses ten frames to the hole, the reader behind the regenerator none.</p>
<div class="lane"><b>the source, as the careful reader hears it</b><canvas id="a" width="${W}" height="${H}"></canvas><div class="names" id="an"></div></div>
<div class="lane"><b>regenerated, as GoButton's plain reader hears it</b><canvas id="b" width="${W}" height="${H}"></canvas><div class="names" id="bn"></div></div>
<script>
const D=${JSON.stringify(data)};
function draw(id,cols,color){const c=document.getElementById(id).getContext('2d');c.fillStyle='#1c1915';c.fillRect(0,0,D.W,D.H);c.strokeStyle='#3a342c';c.beginPath();c.moveTo(0,D.H/2);c.lineTo(D.W,D.H/2);c.stroke();c.fillStyle=color;cols.forEach(([lo,hi],x)=>{const y1=D.H/2-hi*D.H*0.9,y2=D.H/2-lo*D.H*0.9;c.fillRect(x,Math.min(y1,y2),1,Math.max(1,Math.abs(y2-y1)));});
 for(let t=Math.ceil(D.from*10)/10;t<=D.to;t+=0.1){const x=(t-D.from)/(D.to-D.from)*D.W;c.fillStyle='#6b6356';c.fillText(t.toFixed(1)+' s',x+3,12);c.fillRect(x,0,1,D.H);}}
draw('a',D.src,'#c9a06a');draw('b',D.regen,'#9fb7a4');
function names(id,list,cls){const n=document.getElementById(id);list.forEach((f,i)=>{const s=document.createElement('span');s.className=cls;s.style.left=f.x+'px';s.textContent=f.t.slice(6);n.appendChild(s);});}
names('an',D.careful,'src');names('bn',D.behind,'');
D.events.forEach(e=>{const s=document.createElement('span');s.className='ev';s.style.left=e.x+'px';s.style.top='-14px';s.textContent=e.event;document.getElementById('bn').appendChild(s);});
</script></main></body></html>`;
fs.writeFileSync(path.join(here, 'out', 'the dropout.html'), html);
console.log('the dropout.html', data.careful.length, 'frames named by the careful reader in the window,', data.behind.length, 'behind the regenerator');
