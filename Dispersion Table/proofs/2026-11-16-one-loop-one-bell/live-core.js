
// ---- the live loop: the same loop as runLoop, streamed, so the knob can move while it rings ----
// Kept as source text so it runs in an AudioWorklet (from a Blob) or, failing that, on the main thread.
// The whole delay D = L + d and the sections' radius r glide toward their targets over ~40 ms,
// so a knob move bends the ringing partials instead of restarting them.
const CORE = String.raw`
class LoopCore {
  constructor(o) {
    this.N = 8192; this.y = new Float32Array(this.N); this.w = 0;
    this.D = o.D; this.Dt = o.D; this.r = o.r; this.rt = o.r;
    this.cth = Float64Array.from(o.cth); this.g = o.g; this.rho0 = o.rho; this.rho = o.rho; this.rhoT = o.rho;
    const S = this.S = this.cth.length;
    this.x1 = new Float64Array(S); this.x2 = new Float64Array(S); this.y1 = new Float64Array(S); this.y2 = new Float64Array(S);
    this.ip = 0; this.iq = 0; this.bp = 0; this.bq = 0; this.inj = [];
    this.k = 1 - Math.exp(-1 / (0.04 * o.sr)); this.kd = 1 - Math.exp(-1 / (0.05 * o.sr));
  }
  msg(m) {
    if (m.t === 'target') { this.Dt = m.D; this.rt = m.r; }
    else if (m.t === 'strike') { this.rho = this.rhoT = this.rho0; this.inj.push({ x: m.x, i: 0 }); }
    else if (m.t === 'damp') { this.rhoT = 0.8; }
  }
  run(out) {
    const N = this.N, y = this.y, S = this.S, x1 = this.x1, x2 = this.x2, y1 = this.y1, y2 = this.y2, cth = this.cth, g = this.g;
    for (let j = 0; j < out.length; j++) {
      this.D += this.k * (this.Dt - this.D); this.r += this.k * (this.rt - this.r); this.rho += this.kd * (this.rhoT - this.rho);
      // whole samples, then an allpass reader for the fraction, kept between 0.5 and 1.5 where it reads best
      const Li = Math.floor(this.D - 0.5), d = this.D - Li, a = (1 - d) / (1 + d);
      let u = y[(this.w - Li + N) % N];
      let v = a * u + this.ip - a * this.iq; this.ip = u; this.iq = v; u = v;
      v = g * u + (1 - 2 * g) * this.bp + g * this.bq; this.bq = this.bp; this.bp = u; u = v;
      const r = this.r, r2 = r * r;
      for (let s = 0; s < S; s++) {
        const c = 2 * r * cth[s];
        v = r2 * u - c * x1[s] + x2[s] + c * y1[s] - r2 * y2[s];
        x2[s] = x1[s]; x1[s] = u; y2[s] = y1[s]; y1[s] = v; u = v;
      }
      let e = 0;
      for (let q = this.inj.length - 1; q >= 0; q--) { const z = this.inj[q]; e += z.x[z.i++]; if (z.i >= z.x.length) this.inj.splice(q, 1); }
      let yn = this.rho * u + e;
      if (!(Math.abs(yn) < 8)) yn = yn > 0 ? 8 : yn < 0 ? -8 : 0;   // a guard, never expected to fire
      y[this.w] = yn; this.w = (this.w + 1) % N;
      out[j] = 0.5 * yn;
    }
  }
}`;
const WORKLET_SRC = CORE + `
class DispersionLoop extends AudioWorkletProcessor {
  constructor(o) { super(); this.c = new LoopCore(o.processorOptions); this.port.onmessage = (e) => this.c.msg(e.data); }
  process(ins, outs) { this.c.run(outs[0][0]); return true; }
}
registerProcessor('dispersion-loop', DispersionLoop);`;
