// engine.js — Action Potential's crowd in JavaScript, for the web instrument.
//
// A line-for-line port of plugin/src/Algorithm.h, which follows plugin/reference/sketch.py
// operation for operation. Nothing here is new: the same four-phase neuron, the same
// crowd, the same Coupling scale measured against where the crowd locks
// (plugin/taper/README.md), the same per-neuron pow cache (plugin/bench/README.md).
// check.py renders the plugin's own test paths through this file in Node and compares
// it with the sketch sample for sample.
//
// The same text runs in three places: the AudioWorklet (instrument.html inlines it),
// Node (render.mjs), and nowhere else. It defines one global, ActionPotentialEngine.
var ActionPotentialEngine = (function () {
  "use strict";
  // Parameter order is Algorithm.h's enum; values are natural units (a menu's index).
  const PARAMS = ["couple", "spread", "size", "anchor", "leakspread", "thrspread",
    "leak", "spike", "rise", "peak", "hyp", "damp", "refr",
    "glide", "attack", "release", "velocity", "even", "level", "gating"];
  const P = {}; PARAMS.forEach((id, i) => { P[id] = i; });
  const KMAX = 64, SIZES = [1, 8, 16, 32, 64], SHOW = 32, METER = 32;
  const A1 = 0.8191725133961645, LN001 = -4.605170185988091, TWO_PI = 2 * Math.PI;
  const RISE_EXP = 0.22, LOCK_SCALE = 1.5, RATIO_MAX = 16 / 3, K_MAX = 0.5;

  function ratio(x) {
    const x1 = 1 / (1 + 1 / (RATIO_MAX * RATIO_MAX));
    const xe = x <= 0.5 ? x : 0.5 + (x - 0.5) * (2 * x1 - 1);
    return Math.sqrt(xe / (1 - xe));
  }
  const fract = x => x - Math.floor(x);
  const jitter = i => fract(Math.sin(i * 12.9898 + 78.233) * 43758.5453) * 2 - 1;
  const noteHz = note => 440 * Math.pow(2, (note - 69) / 12);

  function create(sampleRate) {
    const s = {
      sr: sampleRate, ksr: 44100 / sampleRate,
      agcA: 1 - Math.exp(-1 / (0.3 * sampleRate)), gainA: 1 - Math.exp(-1 / (0.045 * sampleRate)),
      sizeIdx: 3, n: 32, d: 32, top: 0, mf: 0,
      jr: new Float64Array(KMAX), jt: new Float64Array(KMAX), jh: new Float64Array(KMAX),
      V: new Float64Array(KMAX), vel: new Float64Array(KMAX), v0: new Float64Array(KMAX), cyc: new Float64Array(KMAX),
      ca: new Float64Array(KMAX), cm: new Float64Array(KMAX), cc: new Float64Array(KMAX),
      sIn: new Float64Array(KMAX), off: new Float64Array(KMAX), dprev: new Float64Array(KMAX), dlt: new Float64Array(KMAX),
      ph: new Int32Array(KMAX), t: new Int32Array(KMAX), el: new Int32Array(KMAX), shown: new Int32Array(SHOW),
      f0: 110, f0s: 110, velIn: 0, env: 0, envStage: 0, held: [], current: -1,
      lvl: 1e-4, gain: 1, dcx: 0, dcy: 0, sync: 0, mcount: 0,
      probes: new Float64Array(4 + SHOW),
    };

    function build(idx) {
      s.sizeIdx = idx; const n = s.n = SIZES[idx];
      for (let i = 0; i < n; ++i) { s.jr[i] = jitter(i); s.jt[i] = jitter(i + 101); s.jh[i] = jitter(i + 211); }
      let top = s.jr[0];
      for (let i = 1; i < n; ++i) if (s.jr[i] > top) top = s.jr[i];
      s.top = top;
      const order = new Int32Array(KMAX);
      for (let i = 0; i < n; ++i) {
        let r = 0;
        for (let j = 0; j < n; ++j) if (s.jr[j] < s.jr[i]) ++r;
        order[r] = i;
      }
      s.d = Math.min(n, SHOW);
      for (let k = 0; k < s.d; ++k) s.shown[k] = order[Math.floor((k * n) / s.d)];
      for (let i = 0; i < n; ++i) {
        s.V[i] = 0; s.ph[i] = 0; s.t[i] = 0; s.vel[i] = 0; s.v0[i] = 0; s.cyc[i] = 0;
        s.sIn[i] = 0; s.off[i] = 0; s.dprev[i] = 0; s.dlt[i] = 0;
        s.el[i] = Math.floor(fract(0.5 + i * A1) * s.sr / 110);
      }
      s.mf = 0;
    }

    function reset(v) {
      build(v[P.size] | 0);
      s.f0 = s.f0s = 110; s.held = []; s.current = -1; s.velIn = 0;
      s.envStage = 0; s.env = 0; s.lvl = 1e-4; s.gain = 1; s.dcx = s.dcy = 0; s.mcount = 0; s.sync = 0;
    }

    function removeHeld(note) { const k = s.held.indexOf(note); if (k >= 0) s.held.splice(k, 1); }
    function noteOn(note, velocity) {
      removeHeld(note);
      if (s.held.length === 16) s.held.shift();
      s.held.push(note);
      s.current = note; s.velIn = velocity; s.f0 = noteHz(note); s.envStage = 1;
    }
    function noteOff(note) {
      removeHeld(note);
      if (note === s.current) {
        if (s.held.length) { s.current = s.held[s.held.length - 1]; s.f0 = noteHz(s.current); }
        else if (s.envStage !== 0) s.envStage = 2;
      }
    }

    // One sample. v: the parameters in PARAMS order. Returns the output; s.probes holds
    // sync, mf, f0, env, then each shown neuron's place in its cycle (c00..c31).
    function step(v) {
      const sr = s.sr, ksr = s.ksr;
      if ((v[P.size] | 0) !== s.sizeIdx) build(v[P.size] | 0);

      if (s.envStage === 1) { s.env += 1 / (v[P.attack] * sr); if (s.env >= 1) { s.env = 1; s.envStage = 3; } }
      else if (s.envStage === 2) { s.env *= Math.exp(LN001 / (v[P.release] * sr)); if (s.env < 1e-5) { s.env = 0; s.envStage = 0; } }

      s.f0s += (s.f0 - s.f0s) * (1 - Math.exp(-1 / (v[P.glide] * sr + 1)));

      const tauMs = v[P.leak], spikeMs = v[P.spike], riseFr = v[P.rise];
      const peak = v[P.peak], hyp = v[P.hyp], damp = v[P.damp], refrMs = v[P.refr];
      const hf = v[P.spread], htau = v[P.leakspread], hthr = v[P.thrspread];
      const fbase = s.f0s / (1 + v[P.anchor] * hf * s.top);
      const spikeS = Math.max(2, spikeMs * 0.001 * sr);
      const riseS = Math.max(1, spikeS * riseFr);
      const fallS = Math.max(1, spikeS - riseS);
      const refrS = Math.max(1, refrMs * 0.001 * sr);
      const lt0 = Math.max(2, tauMs * 0.001 * sr);
      const per0 = sr / Math.max(1, s.f0s);
      const m0 = Math.max(1, per0 - spikeS - refrS);
      const c0 = Math.pow(1 - 1 / lt0, m0);
      const slope0 = Math.max(1 / (lt0 * (1 - c0)) - 1 / lt0, 0.012 / m0);
      const spreadEff = Math.sqrt(hf * hf + hthr * hthr + 0.09 * htau * htau);
      const lockK = spreadEff * per0 * slope0 * Math.pow(riseFr / 0.3, RISE_EXP) / (riseS * ksr);
      const K = Math.min(K_MAX, LOCK_SCALE * ratio(v[P.couple]) * lockK);
      const kick = K * ksr * s.mf;
      const span = peak - hyp;
      const gating = v[P.gating];
      const easeS = Math.max(2, Math.min(riseS, 0.5 * m0));
      const tick = s.mcount + 1 >= METER;
      const n = s.n, V = s.V, ph = s.ph, t = s.t, el = s.el, vel = s.vel, v0 = s.v0, cyc = s.cyc;

      let sum = 0, cx = 0, cy = 0, spk = 0;
      for (let i = 0; i < n; ++i) {
        const myFreq = Math.max(1, fbase * (1 + hf * s.jr[i]));
        const myTau = Math.max(0.1, tauMs * (1 + htau * s.jt[i]));
        const thr = Math.max(0.1, 1 + hthr * s.jh[i]);
        const leakTau = Math.max(2, myTau * 0.001 * sr);
        const a = 1 - 1 / leakTau;
        const period = sr / myFreq;
        const p = ph[i], ti = t[i], Vi = V[i];
        let nV, nvel = 0, nph;
        if (p === 0) {
          const m = Math.max(1, period - (el[i] - ti) - 0.5);
          if (a !== s.ca[i] || m !== s.cm[i]) { s.ca[i] = a; s.cm[i] = m; s.cc[i] = Math.pow(a, m); }
          const c = s.cc[i];
          const drive = (thr - v0[i] * c) / (leakTau * (1 - c)) + kick;
          const cv = Vi * a + drive;
          if (cv >= thr) {
            nV = thr; nph = 1;
            const dv = cv - Vi;
            s.off[i] = dv > 1e-12 ? Math.min(1, Math.max(0, (cv - thr) / dv)) : 0;
            s.sIn[i] = peak - thr > 1e-9 ? Math.min(3, Math.max(0, dv * riseS / (peak - thr))) : 1;
          } else { nV = cv; nph = 0; }
        } else if (p === 1) {
          nV = Math.min(peak, Vi + (peak - thr) / riseS);
          nph = (ti + 1 >= riseS) ? 2 : 1;
        } else if (p === 2) {
          nV = Math.max(hyp, Vi + (hyp - peak) / fallS);
          nph = (ti + 1 >= fallS) ? 3 : 2;
        } else {
          const springK = 1 / leakTau;
          const accel = -springK * Vi - damp * 2 * Math.sqrt(springK) * vel[i];
          const rv = vel[i] + accel;
          nV = Vi + rv;
          nph = (ti + 1 >= refrS && Vi > hyp * 0.3) ? 0 : 3;
          if (nph === 3) nvel = rv;
        }
        t[i] = nph !== p ? 0 : ti + 1;
        vel[i] = nvel;
        el[i] = (p === 0 && nph === 1) ? 0 : el[i] + 1;
        if (p === 3 && nph === 0) v0[i] = nV;
        V[i] = nV;
        ph[i] = nph;
        // Gating: only the sound is shaped (Algorithm.h)
        let w = nV;
        if (gating > 0 && p === 0 && nph === 0) {
          if (ti === 0) s.dlt[i] = (nV - Vi) - s.dprev[i];
          const kk = ti + 1;
          if (kk < easeS) { const e = 1 - kk / easeS; w = nV - gating * s.dlt[i] * kk * e * e * e; }
        } else if (gating > 0 && nph !== 0 && nph !== 3) {
          const tau = el[i] + s.off[i];
          let ws;
          if (tau < riseS) {
            const q = tau / riseS, q2 = q * q, q3 = q2 * q;
            ws = thr + (peak - thr) * (q3 * (10 - 15 * q + 6 * q2) + s.sIn[i] * (q - 6 * q3 + 8 * q3 * q - 3 * q3 * q2));
          } else if (tau < riseS + fallS) {
            const q = (tau - riseS) / fallS, q2 = q * q, q3 = q2 * q;
            ws = peak - span * (q3 * (10 - 15 * q + 6 * q2));
          } else ws = hyp;
          w = nV + gating * (ws - nV);
        }
        s.dprev[i] = nV - Vi;
        const x = (w - hyp) / span;
        sum += x * 2 - 1;
        if (nph === 1) ++spk;
        cyc[i] = el[i] / period;
        if (tick) { const ang = TWO_PI * cyc[i]; cx += Math.cos(ang); cy += Math.sin(ang); }
      }
      s.mf = spk / n;
      if (tick) { s.mcount = 0; s.sync = Math.sqrt(cx * cx + cy * cy) / n; } else ++s.mcount;

      let y = sum / n;
      const dc = y - s.dcx + 0.995 * s.dcy;
      s.dcx = y; s.dcy = dc; y = dc;
      s.lvl += (y * y - s.lvl) * s.agcA;
      const g = v[P.even] > 0.5 ? Math.min(40, 0.16 / Math.sqrt(s.lvl + 1e-9)) : 0.5;
      s.gain += (g - s.gain) * s.gainA;
      const amp = Math.pow(10, v[P.level] / 20) * (1 - v[P.velocity] * (1 - s.velIn)) * s.env;
      const pr = s.probes;
      pr[0] = s.sync; pr[1] = s.mf; pr[2] = s.f0s; pr[3] = s.env;
      for (let k = 0; k < SHOW; ++k) pr[4 + k] = k < s.d ? cyc[s.shown[k]] : 0;
      return Math.tanh(y * s.gain * amp);
    }

    return { state: s, build, reset, noteOn, noteOff, step };
  }

  return { PARAMS, P, SHOW, create };
})();
if (typeof module !== "undefined") module.exports = ActionPotentialEngine;
