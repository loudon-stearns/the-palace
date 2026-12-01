#!/usr/bin/env python3
"""build_stage.py — stage/stage.html: the stage piece's take, with the belief helix replayed beside it.

  python3 stage/build_stage.py      (after make-stage.py)

The helix is plugin/ui/visualizer.js, inlined unchanged, fed exactly as the plugin's CRT
feeds it: BeliefHelix.frame(probes, params). The probes are the engine's own, recorded
while it rendered the take (frames.json, 30 a second); the params are the knob rides of
the score, on top of the plugin's defaults. The page fetches frames.json and the take
from beside it, so it plays on this Mac; the take stays out of git.
"""
import json
import subprocess
from pathlib import Path

STAGE = Path(__file__).resolve().parent
PLUGIN = STAGE.parent / "plugin"
score = json.loads((STAGE / "score.json").read_text())
table = json.loads(subprocess.run([str(PLUGIN / "check" / "engine_check"), "params"], check=True, capture_output=True, text=True).stdout)
defaults = {p["id"]: p["default"] for p in table["params"]}
vis = (PLUGIN / "ui" / "visualizer.js").read_text()

page = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="piece:files" content="frames.json a-chord-is-a-hypothesis.wav">
<meta name="piece:size" content="fill 16/9">
<title>Belief Cloud — __TITLE__</title>
<style>
  html,body{margin:0;height:100%;background:#05070a;color:#cfe8dc;font:13px/1.4 ui-monospace,Menlo,monospace}
  #head{display:flex;flex-wrap:wrap;gap:10px 24px;align-items:center;padding:14px 18px 10px}
  #top{flex:0 0 auto;letter-spacing:.14em;text-transform:uppercase;font-size:11px;color:#7fb8a0}
  #top b{display:block;font-size:15px;color:#e7f5ec;letter-spacing:.06em;text-transform:none;font-weight:500;margin-top:3px}
  #bar{flex:1 1 260px;display:flex;gap:12px;align-items:center}
  #wrap{position:relative;width:min(100%,calc((100vh - 66px)*16/9));min-width:min(100%,320px);margin:0 auto;aspect-ratio:16/9;background:radial-gradient(ellipse at 50% 60%,#0b1418 0%,#05070a 70%);overflow:hidden}
  #screen{position:absolute;inset:0}
  #cap{position:absolute;left:18px;right:18px;top:10px;font-size:14px;color:#e7f5ec;text-shadow:0 0 8px #000;pointer-events:none}
  button{background:none;border:1px solid #3f7d66;color:#cfe8dc;font:inherit;padding:4px 12px;border-radius:3px;cursor:pointer}
  button:hover{border-color:#8fe0b8}
  #track{flex:1;height:14px;position:relative;cursor:pointer}
  #track i{position:absolute;top:6px;height:2px;background:#24433a}
  #track i.on{background:#8fe0b8}
  #track s{position:absolute;top:0;width:1px;height:14px;background:#3f7d66}
  #clock{width:40px;text-align:right;color:#7fb8a0}
</style></head><body>
<div id="head"><div id="top">Belief Cloud · stage piece<b>__TITLE__</b></div>
  <div id="bar"><button id="play">play</button><div id="track"><i style="left:0;right:0"></i><i class="on" id="done" style="left:0;width:0"></i></div><span id="clock">0:00</span></div></div>
<div id="wrap"><div id="screen"></div><div id="cap">Press play. Nothing held: the flat prior clicks.</div></div>
<audio id="take" preload="auto"></audio>
<script>
__VIS__
</script>
<script>
const DEFAULTS = __DEFAULTS__;
const audio = document.getElementById("take"), cap = document.getElementById("cap"), done = document.getElementById("done");
const track = document.getElementById("track"), clock = document.getElementById("clock"), btn = document.getElementById("play");
BeliefHelix.mount(document.getElementById("screen"));
// the take as a blob, so seeking works whether or not the server answers byte ranges
fetch("a-chord-is-a-hypothesis.wav").then(r => r.blob()).then(b => { audio.src = URL.createObjectURL(b); });
let F = null, lastCap = "";
fetch("frames.json").then(r => r.json()).then(f => {
  F = f;
  const end = f.p.length / f.fps + f.offset_s;
  for (const [s] of f.sections) { const m = document.createElement("s"); m.style.left = (100 * (s - f.offset_s) / (end - f.offset_s)) + "%"; track.appendChild(m); }
});
const params = i => {
  const q = Object.assign({}, DEFAULTS);
  for (const k of F.params) { const v = F.v[k]; q[k] = Array.isArray(v) ? v[i] : v; }
  return q;
};
btn.onclick = () => { if (audio.paused) { audio.play(); btn.textContent = "pause"; } else { audio.pause(); btn.textContent = "play"; } };
audio.onended = () => { btn.textContent = "play"; };
track.onclick = e => { const r = track.getBoundingClientRect(); if (audio.duration) audio.currentTime = audio.duration * (e.clientX - r.left) / r.width; };
const mmss = s => Math.floor(s / 60) + ":" + String(Math.floor(s % 60)).padStart(2, "0");
function tick() {
  if (F) {
    const t = audio.currentTime, i = Math.min(F.p.length - 1, Math.max(0, Math.floor(t * F.fps)));
    BeliefHelix.frame(F.p[i], params(i), audio.paused ? 0.004 : undefined);
    let name = F.sections[0][1];
    for (const [s, n] of F.sections) if (t + F.offset_s >= s) name = n;
    const shown = name.replace(/^\\d+ /, "");
    if (shown !== lastCap && (t > 0 || !audio.paused)) { cap.textContent = shown; lastCap = shown; }
    if (audio.duration) done.style.width = (100 * t / audio.duration) + "%";
    clock.textContent = mmss(t + F.offset_s);
  }
  requestAnimationFrame(tick);
}
requestAnimationFrame(tick);
</script></body></html>
"""
page = page.replace("__TITLE__", score["title"]).replace("__VIS__", vis).replace("__DEFAULTS__", json.dumps(defaults))
(STAGE / "stage.html").write_text(page)
print("wrote", STAGE / "stage.html", len(page), "bytes")
