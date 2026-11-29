// visualizer.js — Torus Singer's picture for the CRT: the knot on the doughnut.
//
// The instrument is a surface wrapped on a torus and read by two phases. So the
// screen shows exactly that, as a phosphor hologram:
//
//  - The torus turns slowly in the glass, its skin pushed out where the surface is
//    high and drawn in where it is low: the voice you picked, as a shape.
//  - The amber line is the scan path. On a lock a:b it closes into a knot that goes
//    b times round one way and a times round the other, and it holds still. Let go,
//    or slip, and the knot stops closing: it precesses at the beat rate and leaves
//    ghosts of itself in green, and the torus fills in. That is the harmonic to
//    inharmonic move, drawn as geometry. At the pole the knot is one ring: the plain
//    1D wavetable, one point on this instrument.
//  - The bright sparks are where the plugin actually read the surface, about 480 a
//    second, with the hands (bend, shear) already applied. They land on the knot.
//  - The small square, lower left, is the same torus cut open and laid flat, with the
//    path drawn across it.
//  - Drag up and down on the glass to slide the knot round the tube (Longitude, the
//    left hero). Drag sideways to turn the torus.
//
// Contract (VST Template machinery/ui/editor.html § the CRT's picture):
//   TorusKnotScope.mount(el, hooks)            draws into el; hooks.{get,set,begin,end}(id)
//   TorusKnotScope.frame(probes, params, dt)   probes in kProbes order:
//     [p1, p2, lock_a, lock_b, locked, beat, heard, amp, k, h]
const TorusKnotScope = (() => {
  const TAU = Math.PI * 2;
  const PHOS = [124, 255, 178], AMBER = [255, 179, 71], DEEP = [40, 120, 110];
  const NU = 120, NV = 44, FLAT = 72, SPARKS = 1400, GHOSTS = 18;
  const NOTE = ["C", "C♯", "D", "D♯", "E", "F", "F♯", "G", "G♯", "A", "A♯", "B"];
  const SURF = ["Penrose Lattice", "Knot Shadow", "Membrane", "Chladni Ghost", "Theta Surface", "Kuramoto Bloom"];
  const LOCKS = [[0, 1], [1, 1], [3, 2], [2, 3], [2, 1], [1, 2], [3, 1], [4, 3], [5, 4], [5, 3]];

  // The six surfaces, the same formulas as the sketch (phi along x, psi along y), unnormalised.
  function rawW(idx, ph, ps) {
    let v = 0;
    switch (idx) {
      case 0: for (let k = 0; k < 5; k++) { const th = TAU * k / 5;
        v += Math.cos(Math.round(11 * Math.cos(th)) * ph + Math.round(11 * Math.sin(th)) * ps); } return v;
      case 1: return Math.cos(2 * ph - 3 * ps) + 0.45 * Math.cos(4 * ph - 6 * ps) + 0.25 * Math.cos(6 * ph - 9 * ps) + 0.15 * Math.cos(3 * ph + 2 * ps);
      case 2: for (const [m, n, a] of [[1,1,1],[2,1,.55],[1,2,.55],[2,2,.4],[3,1,.3],[1,3,.3],[3,2,.22],[2,3,.22],[3,3,.15],[4,1,.12],[1,4,.12],[4,2,.09],[2,4,.09]])
        v += a * Math.sin(m * ph) * Math.sin(n * ps); return v;
      case 3: { const c = Math.sin(3 * ph) * Math.sin(5 * ps) + Math.sin(5 * ph) * Math.sin(3 * ps); return Math.sign(c) * Math.sqrt(Math.abs(c)); }
      case 4: for (let m = -6; m <= 6; m++) for (let n = -6; n <= 6; n++) if (m || n) v += Math.pow(0.55, m * m + n * n) * Math.cos(m * ph + n * ps); return v;
      default: { const lk = 1.6 * Math.sin(ph - ps);
        for (const [m, n, a] of [[1,1,1],[2,1,.55],[1,2,.55],[3,2,.4],[2,3,.4],[3,1,.28],[1,3,.28],[4,3,.2],[3,4,.2]]) v += a * Math.cos(m * ph + n * ps + lk);
        return v + 0.5 * Math.cos(ph - ps); }
    }
  }
  function bend(p, b) { if (Math.abs(b) < 1e-6) return p; const k = 4 * b, u = 2 * p - 1; return 0.5 * (Math.tanh(k * u) / Math.tanh(k) + 1); }
  const wrap = x => x - Math.floor(x);
  const rgba = (c, a) => `rgba(${c[0]},${c[1]},${c[2]},${Math.max(0, Math.min(1, a)).toFixed(3)})`;

  let el, cv, g, W = 0, H = 0, dpr = 1, hooks = null;
  let surfIdx = -1, mesh = null, flatImg = null, flatCv = null;
  let yaw = 0.6, pitchA = 1.05, yawVel = 0.12, t = 0;
  let st = { p1: 0, p2: 0, a: 1, b: 1, locked: 1, beat: 0, heard: 0, amp: 0, k: 1, h: 0 };
  let params = {};
  const sparks = new Float32Array(SPARKS * 3); let sparkN = 0, sparkI = 0;
  const ghosts = []; let ghostT = 0;
  let drag = null;

  function buildSurface(idx) {
    surfIdx = idx;
    const vals = new Float32Array(NU * NV); let peak = 0;
    for (let j = 0; j < NV; j++) for (let i = 0; i < NU; i++) {
      const v = rawW(idx, TAU * i / NU, TAU * j / NV); vals[j * NU + i] = v; peak = Math.max(peak, Math.abs(v)); }
    for (let k = 0; k < vals.length; k++) vals[k] /= peak || 1;
    mesh = { vals, pos: new Float32Array(NU * NV * 3) };
    for (let j = 0; j < NV; j++) for (let i = 0; i < NU; i++) {
      const p = torusPoint(i / NU, j / NV, vals[j * NU + i]); mesh.pos.set(p, (j * NU + i) * 3); }
    // the flat square
    flatCv = document.createElement("canvas"); flatCv.width = flatCv.height = FLAT;
    const fg = flatCv.getContext("2d"), img = fg.createImageData(FLAT, FLAT);
    let pk = 0; const fv = new Float32Array(FLAT * FLAT);
    for (let y = 0; y < FLAT; y++) for (let x = 0; x < FLAT; x++) { const v = rawW(idx, TAU * x / FLAT, TAU * y / FLAT); fv[y * FLAT + x] = v; pk = Math.max(pk, Math.abs(v)); }
    for (let k = 0; k < fv.length; k++) {
      const u = 0.5 + 0.5 * fv[k] / (pk || 1), o = k * 4;
      img.data[o] = DEEP[0] * (1 - u) + PHOS[0] * u * 0.55; img.data[o + 1] = DEEP[1] * 0.4 + PHOS[1] * u * 0.6;
      img.data[o + 2] = DEEP[2] * 0.5 + PHOS[2] * u * 0.5; img.data[o + 3] = 255; }
    fg.putImageData(img, 0, 0); flatImg = flatCv;
  }

  // phi1 goes the long way round, phi2 round the tube; the skin moves with the surface
  function torusPoint(u, v, w) {
    const R = 1, r = 0.42 * (1 + 0.16 * w), a = TAU * u, b = TAU * v;
    return [(R + r * Math.cos(b)) * Math.cos(a), (R + r * Math.cos(b)) * Math.sin(a), r * Math.sin(b)];
  }
  function heightAt(u, v) {   // nearest mesh value, for putting the knot on the skin
    const i = ((Math.round(u * NU) % NU) + NU) % NU, j = ((Math.round(v * NV) % NV) + NV) % NV;
    return mesh ? mesh.vals[j * NU + i] : 0;
  }
  function project(p) {
    const cy = Math.cos(yaw), sy = Math.sin(yaw), cp = Math.cos(pitchA), sp = Math.sin(pitchA);
    const x1 = p[0] * cy - p[1] * sy, y1 = p[0] * sy + p[1] * cy, z1 = p[2];
    const y2 = y1 * cp - z1 * sp, z2 = y1 * sp + z1 * cp;
    const d = 3.4, s = Math.min(W, H) * 0.92 / (d - y2) * 1.25;
    return [W * 0.56 + x1 * s, H * 0.5 - z2 * s, y2];   // y2 > 0 is nearer
  }

  function mount(target, h) {
    el = target; hooks = h || null;
    cv = document.createElement("canvas"); cv.style.cssText = "width:100%;height:100%;display:block;cursor:ns-resize";
    el.append(cv); g = cv.getContext("2d");
    const fit = () => { dpr = Math.min(2, window.devicePixelRatio || 1); W = el.clientWidth; H = el.clientHeight;
      if (!W || !H) return; cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr); draw(); };
    if (window.ResizeObserver) new ResizeObserver(fit).observe(el);
    window.addEventListener("resize", fit); fit();
    cv.addEventListener("pointerdown", e => {
      drag = { x: e.clientX, y: e.clientY, lon: hooks ? Number(hooks.get("lon")) || 0 : 0, yaw };
      cv.setPointerCapture(e.pointerId); if (hooks) hooks.begin("lon"); });
    cv.addEventListener("pointermove", e => {
      if (!drag) return;
      yaw = drag.yaw + (e.clientX - drag.x) * 0.01;
      if (hooks) hooks.set("lon", wrap(drag.lon - (e.clientY - drag.y) / Math.max(120, H)));
    });
    const up = () => { if (drag && hooks) hooks.end("lon"); drag = null; };
    cv.addEventListener("pointerup", up); cv.addEventListener("pointercancel", up);
  }

  function addSpark(p1, p2) { sparks[sparkI * 3] = p1; sparks[sparkI * 3 + 1] = p2; sparks[sparkI * 3 + 2] = 1; sparkI = (sparkI + 1) % SPARKS; sparkN = Math.min(SPARKS, sparkN + 1); }

  function frame(probes, prm, dt) {
    params = prm || {}; dt = dt || 1 / 60; t += dt;
    const pr = probes || [];
    st = { p1: pr[0] || 0, p2: pr[1] || 0, a: pr[2] || 1, b: pr[3] || 1, locked: pr[4] || 0, beat: pr[5] || 0,
           heard: pr[6] || 0, amp: pr[7] || 0, k: pr[8] || 1, h: pr[9] || 0 };
    const idx = Math.round(params.surface || 0);
    if (idx !== surfIdx) buildSurface(idx);
    // sparks: every probe frame since the last event, else the latest
    const hist = (window.editorProbes && window.editorProbes.h) || [];
    if (hist.length && Array.isArray(hist[0])) for (const f of hist) addSpark(f[0], f[1]);
    else addSpark(st.p1, st.p2);
    for (let k = 0; k < SPARKS; k++) sparks[k * 3 + 2] *= Math.exp(-dt / 0.7);
    // ghosts of the knot while it slips
    ghostT += dt;
    if (!st.locked && ghostT > 0.05) { ghostT = 0; ghosts.unshift(knotOffset()); if (ghosts.length > GHOSTS) ghosts.pop(); }
    if (st.locked && ghosts.length) ghosts.pop();
    if (!drag) yaw += dt * yawVel;
    draw();
  }

  // the scan path's own geometry: phi2 = ratio * phi1 + offset
  function ratio() {
    const lock = LOCKS[Math.round(params.lock || 0)] || [1, 1];
    if (lock[0] === 0) return 0;
    if (st.locked) return st.a / st.b;
    return (1 + st.h) / Math.max(1e-6, 1 - st.h);
  }
  function knotOffset() { return wrap(st.p2 - ratio() * st.p1); }
  function knotPoints(off, dense = true) {
    const q = ratio(), lock = LOCKS[Math.round(params.lock || 0)] || [1, 1];
    const turns = lock[0] === 0 ? 1 : st.locked ? st.b : Math.max(st.b, 6);
    const n = Math.min(dense ? 1600 : 500, (dense ? 140 : 60) * turns + 40), out = [];
    const bx = params.bend_x || 0, by = params.bend_y || 0, sh = params.shear || 0;
    for (let i = 0; i <= n; i++) {
      const tau = turns * i / n;
      let u = wrap(tau), v = wrap(q * tau + off);
      if (lock[0] === 0) { u = wrap(tau); v = wrap(params.lon || 0); }
      u = bend(u, bx); v = bend(v, by); if (Math.abs(sh) > 1e-6) v = wrap(v + sh * Math.sin(TAU * u));
      out.push([u, v]);
    }
    return out;
  }
  // one path per depth band, so a knot costs four strokes, not a thousand
  function strokeKnot(pts, col, alpha, width) {
    const bands = [[], [], [], []], jump = Math.min(W, H) * 0.2;
    let prev = null;
    for (const [u, v] of pts) {
      const P = project(torusPoint(u, v, heightAt(u, v) + 0.25));
      if (prev && Math.abs(P[0] - prev[0]) + Math.abs(P[1] - prev[1]) < jump) {
        const near = Math.max(0, Math.min(0.999, (P[2] + 1.4) / 2.8));
        bands[Math.floor(near * 4)].push(prev[0], prev[1], P[0], P[1]);
      }
      prev = P;
    }
    bands.forEach((seg, b) => {
      if (!seg.length) return;
      const near = (b + 0.5) / 4;
      g.strokeStyle = rgba(col, alpha * (0.4 + 0.6 * near)); g.lineWidth = width * (0.6 + near * 0.8);
      g.beginPath();
      for (let i = 0; i < seg.length; i += 4) { g.moveTo(seg[i], seg[i + 1]); g.lineTo(seg[i + 2], seg[i + 3]); }
      g.stroke();
    });
  }

  function draw() {
    if (!g || !W || !H) return;
    g.setTransform(dpr, 0, 0, dpr, 0, 0);
    g.globalCompositeOperation = "source-over";
    const bg = g.createRadialGradient(W * 0.56, H * 0.5, 0, W * 0.56, H * 0.5, Math.max(W, H) * 0.7);
    bg.addColorStop(0, "#071510"); bg.addColorStop(1, "#010403");
    g.fillStyle = bg; g.fillRect(0, 0, W, H);
    if (!mesh) return;
    const life = 0.38 + 0.62 * Math.min(1, st.amp * 1.4);
    g.globalCompositeOperation = "lighter";
    // the skin, bucketed by brightness
    const buckets = Array.from({ length: 8 }, () => []);
    for (let k = 0; k < NU * NV; k++) {
      const P = project([mesh.pos[k * 3], mesh.pos[k * 3 + 1], mesh.pos[k * 3 + 2]]);
      const near = Math.max(0, Math.min(1, (P[2] + 1.4) / 2.8)), hgt = 0.5 + 0.5 * mesh.vals[k];
      const b = Math.min(7, Math.floor((0.15 + 0.55 * hgt + 0.3 * near) * 8));
      buckets[b].push(P);
    }
    const dot = Math.max(1, Math.min(W, H) / 260);
    buckets.forEach((pts, b) => {
      g.fillStyle = rgba(b > 4 ? PHOS : DEEP, (0.05 + b * 0.05) * life);
      for (const P of pts) g.fillRect(P[0] - dot / 2, P[1] - dot / 2, dot, dot);
    });
    // ghosts, then the knot
    ghosts.forEach((off, i) => strokeKnot(knotPoints(off, false), PHOS, 0.22 * (1 - i / GHOSTS) * life, 1));
    strokeKnot(knotPoints(knotOffset()), AMBER, (st.locked ? 0.9 : 0.65) * life, st.locked ? 2.2 : 1.6);
    // sparks: where the surface was really read
    for (let k = 0; k < sparkN; k++) {
      const a = sparks[k * 3 + 2]; if (a < 0.03) continue;
      const u = sparks[k * 3], v = sparks[k * 3 + 1];
      const P = project(torusPoint(u, v, heightAt(u, v) + 0.3));
      g.fillStyle = rgba([255, 236, 200], a * 0.8 * life); g.fillRect(P[0] - dot, P[1] - dot, dot * 2, dot * 2);
    }
    g.globalCompositeOperation = "source-over";
    // the flat square, cut open
    const fs = Math.min(W, H) * 0.26, fx = 14, fy = H - fs - 30;
    g.globalAlpha = 0.85; g.imageSmoothingEnabled = true; g.drawImage(flatImg, fx, fy, fs, fs); g.globalAlpha = 1;
    g.strokeStyle = rgba(PHOS, 0.5); g.lineWidth = 1; g.strokeRect(fx + 0.5, fy + 0.5, fs, fs);
    g.save(); g.beginPath(); g.rect(fx, fy, fs, fs); g.clip();
    let prev = null; g.strokeStyle = rgba(AMBER, 0.85); g.lineWidth = 1.2; g.beginPath();
    for (const [u, v] of knotPoints(knotOffset())) {
      const X = fx + u * fs, Y = fy + v * fs;
      if (prev && Math.abs(X - prev[0]) < fs / 2 && Math.abs(Y - prev[1]) < fs / 2) g.lineTo(X, Y); else g.moveTo(X, Y);
      prev = [X, Y];
    }
    g.stroke(); g.restore();
    // words
    const lock = LOCKS[Math.round(params.lock || 0)] || [1, 1];
    const pole = lock[0] === 0, f = st.heard;
    const m = f > 0 ? Math.round(69 + 12 * Math.log2(f / 440)) : 0;
    const noteName = f > 0 ? NOTE[((m % 12) + 12) % 12] + (Math.floor(m / 12) - 1) : "—";
    g.font = `${Math.max(10, Math.round(Math.min(W, H) / 34))}px "JetBrains Mono", ui-monospace, Menlo, monospace`;
    g.textBaseline = "top";
    g.fillStyle = rgba(PHOS, 0.9);
    g.fillText(SURF[surfIdx] || "", 14, 12);
    g.fillStyle = rgba(st.locked || pole ? AMBER : PHOS, 0.95);
    const state = pole ? "pole · one ring · a plain wavetable" : st.locked ? `${st.a}:${st.b} · locked · a knot` : `${st.a}:${st.b} · slipping · beat ${st.beat.toFixed(1)} Hz`;
    g.fillText(state, 14, 12 + Math.min(W, H) / 26);
    g.fillStyle = rgba(PHOS, 0.75); g.textAlign = "right";
    g.fillText(`${noteName}  ${f > 0 ? f.toFixed(1) : "—"} Hz`, W - 14, 12);
    g.fillText(`heard partial ${Math.round(st.k)}`, W - 14, 12 + Math.min(W, H) / 26);
    g.fillStyle = rgba(PHOS, 0.4);
    g.fillText("drag ↕ longitude · ↔ turn", W - 14, H - 12 - Math.min(W, H) / 34);
    g.textAlign = "left";
  }

  return { mount, frame };
})();
