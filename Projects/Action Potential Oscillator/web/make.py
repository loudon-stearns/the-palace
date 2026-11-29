"""make.py — build the web instrument: Action Potential's own editor, playing in a browser.

The page is the plugin's editor exactly as the plugin draws it (VST Template's editor.html,
written by `ui.py mock --clean`, with the axon on its CRT), and one change: where the plugin
hands the editor JUCE's bridge, this hands it a stand-in that drives an AudioWorklet running
engine.js. So every knob, the drag on the glass and the axon are the plugin's; the sound is
the same engine, checked against the sketch by check.py. Added beside it: a keyboard strip
(the computer keys in Ableton's layout, the mouse, and MIDI where the browser allows it).

  python3 make.py      writes action-potential.html beside it
"""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
PLUGIN = HERE.parent / "plugin"
TEMPLATE = HERE.parent.parent / "VST Template"
OUT = HERE / "action-potential.html"

HEAD = """<!--
  title: Action Potential — the web instrument
  born: 2026-11-29
  parent: [[Action Potential Oscillator]]
  forward_vector: the crowd played from a link, the same engine as the plugin, so anyone can hear coupling become timbre
  Built by web/make.py from the plugin's own editor; do not edit by hand.
-->
<meta name="piece:needs" content="">
<meta name="piece:size" content="fill 3/2">
"""

# Before the editor decides whether it is in a plugin: a backend that carries "probes" events.
SHIM_BACKEND = """<script>
window.__JUCE__ = { backend: { _l: {}, addEventListener(name, fn) { (this._l[name] = this._l[name] || []).push(fn); },
  removeEventListener() {}, emitEvent() {}, _emit(name, ev) { (this._l[name] || []).forEach(f => f(ev)); } } };
</script>
"""

# After JUCE's own bridge, in place of it: parameter states kept here, each change sent to the worklet.
SHIM_JUCE = """<script>
(function () {
  const info = window.MOCK_INFO, ids = info.params.map(p => p.id);
  const WEB = window.APWeb = { info, ids, values: {}, subs: {}, send: null };
  info.params.forEach(p => { WEB.values[p.id] = p.default; WEB.subs[p.id] = []; });
  WEB.set = (id, v) => {
    WEB.values[id] = v;
    WEB.subs[id].forEach(f => { try { f(); } catch (e) { console.error(e); } });
    if (WEB.send) WEB.send({ t: "p", i: ids.indexOf(id), v: +v });
  };
  const ev = id => ({ addListener: fn => WEB.subs[id].push(fn), removeListener() {} });
  window.Juce = {
    getSliderState(id) {
      const p = info.params.find(q => q.id === id);
      return { properties: { start: p.min, end: p.max, skew: 1 },
               getScaledValue: () => WEB.values[id],
               setNormalisedValue: n => WEB.set(id, p.min + n * (p.max - p.min)),
               sliderDragStarted() {}, sliderDragEnded() {}, valueChangedEvent: ev(id) };
    },
    getComboBoxState: id => ({ getChoiceIndex: () => WEB.values[id], setChoiceIndex: i => WEB.set(id, i), valueChangedEvent: ev(id) }),
    getToggleState: id => ({ getValue: () => WEB.values[id] > 0.5, setValue: b => WEB.set(id, b ? 1 : 0), valueChangedEvent: ev(id) }),
    getNativeFunction: name => async () => name === "pluginInfo" ? info : undefined,
  };
})();
</script>
"""

PROCESSOR = r"""
class ActionPotentialProcessor extends AudioWorkletProcessor {
  constructor(opt) {
    super();
    const d = opt.processorOptions, E = ActionPotentialEngine;
    this.np = E.PARAMS.length;
    this.target = Float64Array.from(d.values);
    this.v = Float64Array.from(d.values);
    // the plugin smooths a knob over its smooth_ms; a menu, a toggle and the voice times jump
    this.coef = Float64Array.from(d.smooth, ms => ms > 0 ? 1 - Math.exp(-1 / (ms * 0.001 * sampleRate)) : 1);
    this.eng = E.create(sampleRate);
    this.eng.reset(this.v);
    this.every = Math.round(sampleRate / 60); this.hEvery = Math.round(sampleRate / 480);
    this.n = 0; this.hn = 0; this.h = []; this.peak = 0; this.hpeak = 0;
    this.port.onmessage = e => {
      const m = e.data;
      if (m.t === "p") this.target[m.i] = m.v;
      else if (m.t === "on") this.eng.noteOn(m.n, m.vel);
      else if (m.t === "off") this.eng.noteOff(m.n);
    };
  }
  process(_in, outs) {
    const out = outs[0], L = out[0], R = out[1], v = this.v, tg = this.target, c = this.coef, np = this.np;
    const pr = this.eng.state.probes;
    for (let i = 0; i < L.length; ++i) {
      for (let j = 0; j < np; ++j) v[j] += c[j] >= 1 ? tg[j] - v[j] : (tg[j] - v[j]) * c[j];
      const y = this.eng.step(v);
      L[i] = y; if (R) R[i] = y;
      const a = Math.abs(y); if (a > this.peak) this.peak = a; if (a > this.hpeak) this.hpeak = a;
      if (++this.hn >= this.hEvery) { this.hn = 0; const f = Array.from(pr); f.push(this.hpeak); this.h.push(f); this.hpeak = 0; }
      if (++this.n >= this.every) {
        this.n = 0;
        this.port.postMessage({ p: Array.from(pr), out: this.peak, h: this.h, rate: 480 });
        this.h = []; this.peak = 0;
      }
    }
    return true;
  }
}
registerProcessor("action-potential", ActionPotentialProcessor);
"""

KEYS_CSS = """<style>
  .ap-keys { flex: none; display: flex; align-items: stretch; gap: var(--s-3, 12px); padding: 8px 16px 12px;
             border-top: 1px solid var(--border-soft, rgba(255,255,255,.06)); }
  .ap-keys .ap-side { display: flex; flex-direction: column; justify-content: center; gap: 4px; min-width: 150px;
             font-family: var(--mono); font-size: 11px; letter-spacing: .12em; text-transform: uppercase; color: var(--fg-3, #8a8aa0); }
  .ap-keys .ap-side b { color: var(--accent, #e8b84a); font-weight: 400; }
  .ap-wake { font: inherit; letter-spacing: inherit; text-transform: inherit; color: var(--bg, #0a0a0f); background: var(--accent, #e8b84a);
             border: 0; border-radius: 2px; padding: 6px 10px; cursor: pointer; }
  .ap-wake[data-on] { background: transparent; color: var(--accent, #e8b84a); outline: 1px solid var(--accent-line, rgba(232,184,74,.5)); }
  .ap-bed { position: relative; flex: 1; height: 64px; touch-action: none; }
  .ap-k { position: absolute; top: 0; box-sizing: border-box; border-radius: 0 0 2px 2px; cursor: pointer; }
  .ap-k.w { height: 64px; background: var(--bg-elev-2, #1a1a28); border: 1px solid var(--border, #4a4a5e); z-index: 1; }
  .ap-k.b { height: 40px; background: var(--bg, #0a0a0f); border: 1px solid var(--border, #4a4a5e); z-index: 2; }
  .ap-k[data-down] { background: var(--accent, #e8b84a); }
  .ap-k .ap-l { position: absolute; bottom: 3px; left: 0; right: 0; text-align: center; font-family: var(--mono); font-size: 9px; color: var(--fg-4, #4a4a5a); }
  .ap-k[data-down] .ap-l { color: var(--bg, #0a0a0f); }
</style>
"""

KEYS_JS = r"""<script>
(function () {
  "use strict";
  const WEB = window.APWeb, info = WEB.info;
  // the keyboard strip: three octaves, computer keys in Ableton's layout (A is C, Z and X move the octave)
  const LAYOUT = "awsedftgyhujkolp;'";
  const NAMES = ["C", "C♯", "D", "D♯", "E", "F", "F♯", "G", "G♯", "A", "A♯", "B"];
  let base = 36, ctx = null, node = null, started = false;
  const down = new Map();   // note -> source (key, pointer, midi)
  const bar = document.createElement("footer"); bar.className = "ap-keys";
  const side = document.createElement("div"); side.className = "ap-side";
  const wake = document.createElement("button"); wake.className = "ap-wake"; wake.textContent = "wake the crowd";
  const hint = document.createElement("div"); hint.innerHTML = "keys <b>A–;</b> · <b>Z X</b> octave";
  const where = document.createElement("div");
  side.append(wake, hint, where);
  const bed = document.createElement("div"); bed.className = "ap-bed";
  bar.append(side, bed);
  document.body.append(bar);
  const LO = 24, HI = 84, keys = new Map();
  const white = n => [0, 2, 4, 5, 7, 9, 11].includes(((n % 12) + 12) % 12);
  function layout() {
    bed.innerHTML = ""; keys.clear();
    const whites = []; for (let n = LO; n <= HI; ++n) if (white(n)) whites.push(n);
    const w = 100 / whites.length;
    for (let n = LO; n <= HI; ++n) {
      const k = document.createElement("div"); k.dataset.note = n;
      if (white(n)) { const i = whites.indexOf(n); k.className = "ap-k w"; k.style.left = (i * w) + "%"; k.style.width = w + "%"; }
      else { const i = whites.indexOf(n - 1); k.className = "ap-k b"; k.style.left = ((i + 0.68) * w) + "%"; k.style.width = (w * 0.64) + "%"; }
      if (n % 12 === 0) { const l = document.createElement("span"); l.className = "ap-l"; l.textContent = "C" + (n / 12 - 1); k.append(l); }
      bed.append(k); keys.set(n, k);
    }
    label();
  }
  function label() { where.textContent = "A key = " + NAMES[base % 12] + (base / 12 - 1) + (navigator.requestMIDIAccess ? " · midi in" : ""); }
  async function start() {
    if (started) { if (ctx.state !== "running") await ctx.resume(); return; }
    started = true;
    ctx = new (window.AudioContext || window.webkitAudioContext)({ latencyHint: "interactive" });
    const src = document.getElementById("ap-engine").textContent + "\n" + document.getElementById("ap-processor").textContent;
    const url = URL.createObjectURL(new Blob([src], { type: "application/javascript" }));
    try { await ctx.audioWorklet.addModule(url); }
    catch (err) {   // a page opened straight from the disk (file://) may not run a worklet
      started = false; wake.textContent = location.protocol === "file:" ? "open me from STIGMERGY" : "no audio worklet here";
      hint.textContent = location.protocol === "file:" ? "a file opened from the disk can't run the engine" : String(err);
      throw err;
    } finally { URL.revokeObjectURL(url); }
    node = new AudioWorkletNode(ctx, "action-potential", {
      numberOfInputs: 0, numberOfOutputs: 1, outputChannelCount: [2],
      processorOptions: { values: WEB.ids.map(id => +WEB.values[id]), smooth: info.params.map(p => p.smooth_ms || 0) } });
    const comp = ctx.createDynamicsCompressor();
    comp.threshold.value = -6; comp.knee.value = 6; comp.ratio.value = 8; comp.attack.value = 0.003; comp.release.value = 0.15;
    node.connect(comp).connect(ctx.destination);
    WEB.send = m => node.port.postMessage(m);
    node.port.onmessage = e => window.__JUCE__.backend._emit("probes", e.data);
    if (ctx.state !== "running") await ctx.resume();
    if (window.RichPiece && RichPiece.capAfter) RichPiece.capAfter(600);   // an instrument: ten quiet minutes, not one
    wake.textContent = "awake · " + Math.round(ctx.sampleRate / 100) / 10 + " kHz"; wake.dataset.on = "";
    if (navigator.requestMIDIAccess) navigator.requestMIDIAccess().then(m => {
      const hook = () => m.inputs.forEach(inp => { inp.onmidimessage = e => {
        const [st, d1, d2] = e.data, k = st & 0xf0;
        if (k === 0x90 && d2 > 0) on(d1, d2 / 127, "midi"); else if (k === 0x80 || (k === 0x90 && d2 === 0)) off(d1, "midi");
      }; });
      hook(); m.onstatechange = hook;
    }).catch(() => {});
  }
  function on(n, vel, by) {
    if (down.has(n)) return;
    start().then(() => { if (WEB.send) WEB.send({ t: "on", n, vel }); });
    down.set(n, by); const k = keys.get(n); if (k) k.dataset.down = "";
  }
  function off(n) {
    if (!down.has(n)) return;
    down.delete(n); if (WEB.send) WEB.send({ t: "off", n });
    const k = keys.get(n); if (k) delete k.dataset.down;
  }
  wake.addEventListener("click", () => start());
  let held = null;
  bed.addEventListener("pointerdown", e => {
    const k = e.target.closest(".ap-k"); if (!k) return;
    bed.setPointerCapture(e.pointerId); held = +k.dataset.note; on(held, 0.8, "ptr");
  });
  bed.addEventListener("pointermove", e => {
    if (held === null) return;
    const el = document.elementFromPoint(e.clientX, e.clientY), k = el && el.closest && el.closest(".ap-k");
    if (k && +k.dataset.note !== held) { const n = +k.dataset.note; on(n, 0.8, "ptr"); off(held); held = n; }
  });
  const up = () => { if (held !== null) { off(held); held = null; } };
  bed.addEventListener("pointerup", up); bed.addEventListener("pointercancel", up);
  addEventListener("keydown", e => {
    if (e.metaKey || e.ctrlKey || e.altKey || e.repeat) return;
    const c = e.key.toLowerCase();
    if (c === "z") { base = Math.max(LO, base - 12); label(); return; }
    if (c === "x") { base = Math.min(HI - 12, base + 12); label(); return; }
    const i = LAYOUT.indexOf(c); if (i < 0) return;
    e.preventDefault(); on(base + i, 0.8, "key:" + c);
  });
  addEventListener("keyup", e => {
    const i = LAYOUT.indexOf(e.key.toLowerCase()); if (i < 0) return;
    for (const [n, by] of down) if (by === "key:" + e.key.toLowerCase()) off(n);
  });
  addEventListener("blur", () => { for (const n of [...down.keys()]) off(n); });
  layout();
})();
</script>
"""


def main():
    with tempfile.TemporaryDirectory() as tmp:
        mock = Path(tmp) / "mock.html"
        subprocess.run([sys.executable, str(TEMPLATE / "machinery/tools/ui.py"), "mock", str(PLUGIN), "--clean", "--out", str(mock)],
                       cwd=TEMPLATE, check=True)
        html = mock.read_text()
    engine = (HERE / "engine.js").read_text()

    marker = '<script>window.__IN_PLUGIN__ = typeof window.__JUCE__ !== "undefined";</script>'
    assert html.count(marker) == 1, "editor.html changed: no single __IN_PLUGIN__ line"
    html = html.replace(marker, SHIM_BACKEND + marker)

    m = re.search(r'<script>\s*"use strict";\s*// ── the trace', html)
    assert m, "editor.html changed: no editor script after the slots"
    html = html[:m.start()] + SHIM_JUCE + html[m.start():]

    # the header names the host it runs in: the browser here, not the plugin's WebView
    assert html.count('tool: "JUCE 8 · WebView"') == 1, "editor.html changed: no host line in the header"
    html = html.replace('tool: "JUCE 8 · WebView"', 'tool: "Web Audio · engine.js"')
    html = html.replace("<head>", "<head>\n" + HEAD, 1)
    html = html.replace("<title>Editor</title>", "<title>Action Potential — web instrument</title>", 1)
    tail = (f'<script type="text/plain" id="ap-engine">{engine}</script>\n'
            f'<script type="text/plain" id="ap-processor">{PROCESSOR}</script>\n' + KEYS_CSS + KEYS_JS)
    i = html.rindex("</body>")
    html = html[:i] + tail + html[i:]
    OUT.write_text(html)
    print(f"wrote {OUT.name}: {len(html) / 1e6:.2f} MB")


if __name__ == "__main__":
    main()
