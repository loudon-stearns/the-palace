// visualizer.js — Murmuration's picture for the CRT: the flock over its own terrain, in 3D.
//
// Every mark is data from the engine, nothing is decoration (the same reading as the
// bundle's murmuration-3d.html, now fed by the plugin's probes):
//   the ground   — the 2D wavetable as a landscape. Height = how bright the waveform at (u, v)
//                  is; colour = which corner it leans to (sine blue, saw amber, square rose,
//                  bell green). A bird reads the waveform under it.
//   a bird       — a dart along its heading, where it walks the terrain. Its altitude is how
//                  steady its course has been, the number that sets its grain length: steady
//                  birds fly high and sing long tonal grains, tumbling birds skim and click.
//                  So when Disorder melts the flock it sinks into churn, and when it orders
//                  the flock lifts off as one sheet. It flashes white while alarmed.
//   pillars      — the pad (when Pad is up): one per cell, height = level, hue = pitch.
//   the hawk     — an amber kite over where Hawk X / Hawk Y hold it, as solid as Hunt is,
//                  with the ring inside which birds see it.
//   strike rings — every note's strike, landing on the flock's centre.
//   the sky      — clears as the flock's order rises, hazes as it falls.
//
// Drag on the glass: the hawk follows your hand and hunts while you hold it (the Hawk X,
// Hawk Y and Hunt knobs move, with automation). Shift-drag orbits the camera.
//
// Contract with the editor (VST Template machinery/ui/editor.html, § the CRT's picture):
//   MurmurationSky.mount(el, hooks)        draws into el; hooks { get, set, begin, end } by id
//   MurmurationSky.frame(probes, params)   probes in kProbes order (src/Algorithm.h):
//     phi env hd base sT sx sy n, a00..a63 (x + 4096·y), b00..b63 (alt + 256·alarm +
//     65536·heading), c00..c39 (level + 4096·pitch class)
// Nothing is fetched.
const MurmurationSky = (() => {
  const FW = 920, FH = 520, NMAX = 64, FGX = 8, FGY = 5, FNC = 40, SEE_R = 150;
  const GX = 34, GY = 19, WW = 9.2, WH = 5.2;
  const NOTE = ["C", "C♯", "D", "D♯", "E", "F", "F♯", "G", "G♯", "A", "A♯", "B"];
  const CC = { TL: [86, 156, 255], TR: [240, 176, 74], BL: [232, 98, 132], BR: [96, 214, 150] };
  let el = null, cv = null, g = null, VW = 0, VH = 0, dpr = 1, hooks = null;

  // ── the terrain: brightness of the blended cycle, as in murmuration-3d.html ──
  const HGT = (() => {
    const n = 256, TL = [], TR = [], BL = [], BR = [];
    for (let i = 0; i < n; i++) { const p = i / n, t = p * 2 * Math.PI; TL.push(Math.sin(t)); TR.push(2 * p - 1); BL.push(p < 0.5 ? 1 : -1); BR.push(0.6 * Math.sin(t) + 0.4 * Math.sin(2.76 * t) + 0.28 * Math.sin(5.4 * t) + 0.18 * Math.sin(8.93 * t)); }
    const m = Math.max(...BR.map(Math.abs)); for (let i = 0; i < n; i++) BR[i] /= m;
    const bright = (u, v) => { let s = 0, d = 0, prev = 0, first = 0; for (let i = 0; i < n; i++) { const top = TL[i] + u * (TR[i] - TL[i]), bot = BL[i] + u * (BR[i] - BL[i]), w = top + v * (bot - top); s += w * w; if (i) d += (w - prev) * (w - prev); else first = w; prev = w; } d += (first - prev) * (first - prev); return Math.sqrt(d / n) / (Math.sqrt(s / n) + 1e-9); };
    const h = new Float32Array((GX + 1) * (GY + 1)); let lo = Infinity, hi = 0;
    for (let j = 0; j <= GY; j++) for (let i = 0; i <= GX; i++) { const b = bright(i / GX, j / GY); h[j * (GX + 1) + i] = b; lo = Math.min(lo, b); hi = Math.max(hi, b); }
    for (let k = 0; k < h.length; k++) h[k] = 1.1 * Math.pow((h[k] - lo) / (hi - lo), 1.1);
    return h;
  })();
  const colourAt = (u, v) => [0, 1, 2].map(k => { const top = CC.TL[k] + u * (CC.TR[k] - CC.TL[k]), bot = CC.BL[k] + u * (CC.BR[k] - CC.BL[k]); return top + v * (bot - top); });
  function groundAt(u, v) {
    const x = Math.min(GX - 1e-6, Math.max(0, u * GX)), y = Math.min(GY - 1e-6, Math.max(0, v * GY));
    const i = x | 0, j = y | 0, fx = x - i, fy = y - j, k = j * (GX + 1) + i;
    const a = HGT[k] + fx * (HGT[k + 1] - HGT[k]), b = HGT[k + GX + 1] + fx * (HGT[k + GX + 2] - HGT[k + GX + 1]);
    return a + fy * (b - a);
  }
  const toWorld = (px, py) => [(px / FW - 0.5) * WW, (py / FH - 0.5) * WH];

  // ── the camera ──
  const cam = { yaw: -0.55, pitch: 0.55, dist: 13, tz: 0.9 };
  let B = null;
  const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
  const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
  const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
  const nrm = a => { const n = Math.hypot(a[0], a[1], a[2]) || 1; return [a[0] / n, a[1] / n, a[2] / n]; };
  function setCam() {
    const cy = Math.cos(cam.yaw), sy = Math.sin(cam.yaw), cp = Math.cos(cam.pitch), sp = Math.sin(cam.pitch);
    const eye = [cam.dist * cp * sy, -cam.dist * cp * cy, cam.tz + cam.dist * sp];
    const f = nrm(sub([0, 0, cam.tz * 0.5], eye)), r = nrm(cross(f, [0, 0, 1])), u = cross(r, f);
    B = { eye, f, r, u, foc: 1.2 * Math.min(VW, VH * 1.7) };
  }
  function proj(x, y, z) {
    const d = [x - B.eye[0], y - B.eye[1], z - B.eye[2]], zc = dot(d, B.f);
    if (zc < 0.1) return null;
    return [VW / 2 + B.foc * dot(d, B.r) / zc, VH / 2 - B.foc * dot(d, B.u) / zc, zc];
  }
  function pickGround(sx, sy) {
    const dx = (sx - VW / 2) / B.foc, dy = -(sy - VH / 2) / B.foc;
    const dir = nrm([B.f[0] + B.r[0] * dx + B.u[0] * dy, B.f[1] + B.r[1] * dx + B.u[1] * dy, B.f[2] + B.r[2] * dx + B.u[2] * dy]);
    let t = (0.4 - B.eye[2]) / dir[2]; if (!(t > 0)) return null;
    for (let it = 0; it < 4; it++) { const x = B.eye[0] + dir[0] * t, y = B.eye[1] + dir[1] * t; t = (groundAt(x / WW + 0.5, y / WH + 0.5) - B.eye[2]) / dir[2]; }
    const x = B.eye[0] + dir[0] * t, y = B.eye[1] + dir[1] * t;
    return [Math.min(1, Math.max(0, x / WW + 0.5)), Math.min(1, Math.max(0, y / WH + 0.5))];
  }

  // ── what the probes say, kept between frames ──
  const alt = new Float32Array(NMAX).fill(0.4), trails = Array.from({ length: NMAX }, () => []);
  let now = { phi: 0, env: 0, base: 110, sT: 0, n: 0 }, lastST = 0, strikes = [], phiS = 0, haveFlock = false;
  let params = {}, drag = null, t = 0;

  function mount(target, h) {
    el = target; hooks = h || null;
    cv = document.createElement("canvas");
    cv.style.cssText = "width:100%;height:100%;display:block;cursor:crosshair;touch-action:none";
    el.append(cv);
    g = cv.getContext("2d");
    const fit = () => {
      dpr = Math.min(2, window.devicePixelRatio || 1);
      VW = el.clientWidth; VH = el.clientHeight;
      if (!VW || !VH) return;
      cv.width = Math.round(VW * dpr); cv.height = Math.round(VH * dpr);
      draw();
    };
    if (window.ResizeObserver) new ResizeObserver(fit).observe(el);
    fit();
    const local = e => { const r = cv.getBoundingClientRect(); return [(e.clientX - r.left) * VW / r.width, (e.clientY - r.top) * VH / r.height]; };
    cv.addEventListener("pointerdown", e => {
      cv.setPointerCapture(e.pointerId);
      const [x, y] = local(e);
      if (e.shiftKey || e.button === 2 || !hooks) { drag = { orbit: true, x, y, yaw: cam.yaw, pitch: cam.pitch }; return; }
      drag = { orbit: false, hunt0: hooks.get("hunt") ?? 0 };
      hooks.begin("hawk_x"); hooks.begin("hawk_y"); hooks.begin("hunt");
      hooks.set("hunt", 1);
      move(x, y);
    });
    const move = (x, y) => { const p = pickGround(x, y); if (p) { hooks.set("hawk_x", p[0]); hooks.set("hawk_y", p[1]); } };
    cv.addEventListener("pointermove", e => {
      if (!drag) return;
      const [x, y] = local(e);
      if (drag.orbit) { cam.yaw = drag.yaw - (x - drag.x) * 0.006; cam.pitch = Math.max(0.12, Math.min(1.4, drag.pitch + (y - drag.y) * 0.004)); }
      else move(x, y);
    });
    const up = () => {
      if (!drag) return;
      if (!drag.orbit) { hooks.set("hunt", drag.hunt0); hooks.end("hawk_x"); hooks.end("hawk_y"); hooks.end("hunt"); }
      drag = null;
    };
    cv.addEventListener("pointerup", up);
    cv.addEventListener("pointercancel", up);
    cv.addEventListener("contextmenu", e => e.preventDefault());
  }

  function frame(probes, p, dt) {
    params = p || {};
    const P = probes || [];
    t += dt || 1 / 60;
    now = { phi: P[0] || 0, env: P[1] || 0, hd: P[2] || 0, base: P[3] || 110, sT: P[4] || 0, sx: P[5] || 0, sy: P[6] || 0, n: Math.round(P[7] || 0) };
    haveFlock = now.n > 0;
    if (now.sT > lastST + 0.05) strikes.push({ x: now.sx, y: now.sy, t: 0, k: now.sT });
    lastST = now.sT;
    phiS += 0.06 * (now.phi - phiS);
    for (let i = 0; i < now.n; i++) {
      const a = P[8 + i] || 0, b = P[72 + i] || 0;
      const x = (a % 4096) / 4095 * FW, y = Math.floor(a / 4096) / 4095 * FH;
      const q = (b % 256) / 255, al = (Math.floor(b / 256) % 256) / 255, hd = Math.floor(b / 65536) / 255 * 2 * Math.PI;
      alt[i] += 0.12 * (0.18 + 1.6 * q - alt[i]);
      const tr = trails[i]; tr.push([x, y, alt[i], al, hd]); if (tr.length > 16) tr.shift();
    }
    for (let i = now.n; i < NMAX; i++) trails[i].length = 0;
    for (let c = 0; c < FNC; c++) lastCells[c] = P[136 + c] || 0;
    if (!drag && !params.__still) cam.yaw += 0.0009;
    draw();
  }

  function draw() {
    if (!g || !VW) return;
    g.setTransform(dpr, 0, 0, dpr, 0, 0);
    setCam();
    const haze = 1 - Math.min(1, phiS);
    const sky = g.createLinearGradient(0, 0, 0, VH);
    sky.addColorStop(0, `rgb(${8 + 30 * haze | 0},${12 + 24 * haze | 0},${26 + 14 * haze | 0})`);
    sky.addColorStop(1, `rgb(${16 + 40 * haze | 0},${18 + 34 * haze | 0},${24 + 22 * haze | 0})`);
    g.fillStyle = sky; g.fillRect(0, 0, VW, VH);

    // the ground, far to near
    const Lt = nrm([-0.4, -0.5, 0.75]), quads = [];
    for (let j = 0; j < GY; j++) for (let i = 0; i < GX; i++) {
      const k = j * (GX + 1) + i, xs = [i, i + 1, i + 1, i], ys = [j, j, j + 1, j + 1], hs = [HGT[k], HGT[k + 1], HGT[k + GX + 2], HGT[k + GX + 1]], pts = [];
      let zs = 0, ok = true;
      for (let q = 0; q < 4; q++) { const pp = proj((xs[q] / GX - 0.5) * WW, (ys[q] / GY - 0.5) * WH, hs[q]); if (!pp) { ok = false; break; } pts.push(pp); zs += pp[2]; }
      if (!ok) continue;
      const nx = -(hs[1] - hs[0] + hs[2] - hs[3]) * 0.5 / (WW / GX), ny = -(hs[3] - hs[0] + hs[2] - hs[1]) * 0.5 / (WH / GY);
      quads.push({ pts, z: zs / 4, c: colourAt((i + 0.5) / GX, (j + 0.5) / GY), l: 0.35 + 0.65 * Math.max(0, dot(nrm([nx, ny, 1]), Lt)) });
    }
    quads.sort((a, b) => b.z - a.z);
    for (const q of quads) {
      const fog = Math.min(1, Math.max(0, (q.z - 6) / 12)) * (0.4 + 0.5 * haze), c = q.c.map(v => v * q.l * 0.8 * (1 - fog) + 28 * fog);
      g.fillStyle = `rgb(${c[0] | 0},${c[1] | 0},${c[2] | 0})`; g.strokeStyle = "rgba(0,0,0,.2)"; g.lineWidth = 1;
      g.beginPath(); g.moveTo(q.pts[0][0], q.pts[0][1]); for (let s = 1; s < 4; s++) g.lineTo(q.pts[s][0], q.pts[s][1]); g.closePath(); g.fill(); g.stroke();
    }

    const ring = (wx, wy, R, style, lw) => {
      g.strokeStyle = style; g.lineWidth = lw; g.beginPath(); let started = false;
      for (let k = 0; k <= 56; k++) {
        const th = k / 56 * 2 * Math.PI, x = wx + R * Math.cos(th), y = wy + R * Math.sin(th);
        const pp = proj(x, y, groundAt(x / WW + 0.5, y / WH + 0.5) + 0.02);
        if (pp) { started ? g.lineTo(pp[0], pp[1]) : g.moveTo(pp[0], pp[1]); started = true; }
      }
      g.stroke();
    };
    // strikes
    for (const s of strikes) {
      s.t += 1 / 60; const [wx, wy] = toWorld(s.x, s.y);
      ring(wx, wy, 0.2 + 3.0 * s.t, `rgba(255,255,255,${Math.max(0, 1 - s.t / 1.4) * 0.85})`, 1.6);
    }
    strikes = strikes.filter(s => s.t < 1.4);

    const items = [];
    // pad pillars
    const pad = params.pad ?? 0;
    if (pad > 0.02 && haveFlock) for (let c = 0; c < FNC; c++) {
      const lv = (lastCells[c] % 4096) / 4095 * 1.5, pc = Math.floor(lastCells[c] / 4096) / 4095;
      const u = ((c % FGX) + 0.5) / FGX, v = (Math.floor(c / FGX) + 0.5) / FGY, [wx, wy] = toWorld(u * FW, v * FH), gz = groundAt(u, v);
      const top = proj(wx, wy, gz + 0.1 + 3.0 * Math.min(1.2, lv)), bot = proj(wx, wy, gz);
      if (top && bot) items.push({ z: bot[2], kind: 0, top, bot, pc, a: pad });
    }
    // birds
    for (let i = 0; i < now.n; i++) {
      const tr = trails[i]; if (!tr.length) continue;
      const [bx, by, ba] = tr[tr.length - 1], [wx, wy] = toWorld(bx, by), gz = groundAt(bx / FW, by / FH), pp = proj(wx, wy, gz + ba);
      if (pp) items.push({ z: pp[2], kind: 1, i, wx, wy, gz, z3: gz + ba, p: pp });
    }
    // the hawk
    const hunt = params.hunt ?? 0;
    if (hunt > 0.01) {
      const hx = (params.hawk_x ?? 0.5) * FW, hy = (params.hawk_y ?? 0.5) * FH, [wx, wy] = toWorld(hx, hy), gz = groundAt(hx / FW, hy / FH);
      ring(wx, wy, SEE_R / FW * WW, `rgba(255,179,71,${0.55 * hunt})`, 1.2);
      const pp = proj(wx, wy, gz + 2.3); if (pp) items.push({ z: pp[2], kind: 2, wx, wy, gz, p: pp, a: hunt });
    }
    items.sort((a, b) => b.z - a.z);
    for (const it of items) {
      if (it.kind === 0) {
        const w = Math.max(2, 110 / it.bot[2]), gr = g.createLinearGradient(0, it.bot[1], 0, it.top[1]);
        gr.addColorStop(0, `hsla(${it.pc * 360},80%,62%,${0.75 * it.a})`); gr.addColorStop(1, `hsla(${it.pc * 360},80%,70%,0)`);
        g.fillStyle = gr; g.fillRect(it.top[0] - w / 2, it.top[1], w, it.bot[1] - it.top[1]); continue;
      }
      if (it.kind === 2) {
        const s = 150 / it.p[2], fl = Math.sin(t * 9) * 0.25;
        g.fillStyle = `rgba(255,179,71,${it.a})`; g.beginPath();
        g.moveTo(it.p[0], it.p[1] - s * 0.25); g.lineTo(it.p[0] + s, it.p[1] + s * (0.1 + fl)); g.lineTo(it.p[0], it.p[1] + s * 0.18); g.lineTo(it.p[0] - s, it.p[1] + s * (0.1 + fl)); g.closePath(); g.fill();
        const sh = proj(it.wx, it.wy, it.gz + 0.01); if (sh) { g.strokeStyle = `rgba(255,179,71,${0.25 * it.a})`; g.setLineDash([3, 4]); g.beginPath(); g.moveTo(sh[0], sh[1]); g.lineTo(it.p[0], it.p[1]); g.stroke(); g.setLineDash([]); }
        continue;
      }
      const tr = trails[it.i], [bx, by, , al, hd] = tr[tr.length - 1];
      const sh = proj(it.wx, it.wy, it.gz + 0.01);
      if (sh) { g.fillStyle = "rgba(0,0,0,.35)"; g.beginPath(); g.ellipse(sh[0], sh[1], 28 / sh[2], 12 / sh[2], 0, 0, 7); g.fill(); g.strokeStyle = "rgba(255,255,255,.07)"; g.lineWidth = 1; g.beginPath(); g.moveTo(sh[0], sh[1]); g.lineTo(it.p[0], it.p[1]); g.stroke(); }
      const col = colourAt(bx / FW, by / FH).map(v => v + (255 - v) * (0.1 + 0.9 * al));
      g.lineWidth = Math.max(0.6, 9 / it.p[2]); let prev = null;
      for (let k = 0; k < tr.length; k++) {
        const [tx, ty, ta] = tr[k], [qx, qy] = toWorld(tx, ty), qq = proj(qx, qy, groundAt(tx / FW, ty / FH) + ta);
        if (qq && prev && Math.hypot(qq[0] - prev[0], qq[1] - prev[1]) < 70) { g.strokeStyle = `rgba(${col[0] | 0},${col[1] | 0},${col[2] | 0},${0.5 * k / tr.length})`; g.beginPath(); g.moveTo(prev[0], prev[1]); g.lineTo(qq[0], qq[1]); g.stroke(); }
        prev = qq;
      }
      const hx = Math.cos(hd) * 0.11, hy = Math.sin(hd) * 0.11, sx = -hy * 0.5, sy = hx * 0.5;
      const nose = proj(it.wx + hx, it.wy + hy, it.z3), lw = proj(it.wx - hx * 0.6 + sx, it.wy - hy * 0.6 + sy, it.z3 + 0.03), rw = proj(it.wx - hx * 0.6 - sx, it.wy - hy * 0.6 - sy, it.z3 + 0.03);
      if (nose && lw && rw) {
        if (al > 0.15) { g.fillStyle = `rgba(255,255,255,${0.25 * al})`; g.beginPath(); g.arc(it.p[0], it.p[1], 70 * al / it.p[2], 0, 7); g.fill(); }
        g.fillStyle = `rgb(${col[0] | 0},${col[1] | 0},${col[2] | 0})`; g.beginPath(); g.moveTo(nose[0], nose[1]); g.lineTo(lw[0], lw[1]); g.lineTo(rw[0], rw[1]); g.closePath(); g.fill();
      }
    }

    // the readout: order, a gauge from cloud to tone, the note
    const pad8 = 12, fs = Math.max(10, Math.min(13, VW / 60));
    g.font = `${fs}px "JetBrains Mono", "IBM Plex Mono", ui-monospace, monospace`;
    g.textBaseline = "top";
    const state = !haveFlock ? "waiting for the flock" : phiS > 0.7 ? "ordered · a tone" : phiS > 0.3 ? "at the knee" : "melted · a cloud";
    const who = (params.hand ?? 0) > 0.5 ? "HAND · dialed cloud  " : "";
    g.fillStyle = "rgba(200,255,225,.9)"; g.fillText(`${who}order φ ${phiS.toFixed(2)}  ${state}`, pad8, pad8);
    const gw = Math.min(180, VW * 0.3), gy = pad8 + fs + 6;
    g.strokeStyle = "rgba(200,255,225,.35)"; g.lineWidth = 1; g.strokeRect(pad8 + 0.5, gy + 0.5, gw, 6);
    g.fillStyle = "rgba(124,255,178,.85)"; g.fillRect(pad8 + 1, gy + 1, Math.max(0, Math.min(1, phiS)) * (gw - 1), 5);
    g.fillStyle = "rgba(200,255,225,.45)"; g.fillText("cloud", pad8, gy + 10); const tw = g.measureText("tone").width; g.fillText("tone", pad8 + gw - tw, gy + 10);
    const m = Math.round(69 + 12 * Math.log2((now.base || 110) / 440)), nn = NOTE[((m % 12) + 12) % 12] + (Math.floor(m / 12) - 1);
    const right = `${nn}${now.env > 0.01 ? " ●" : ""}  ·  ${now.n || "—"} ${(params.hand ?? 0) > 0.5 ? "voices" : "birds"}`;
    g.fillStyle = "rgba(200,255,225,.75)"; g.fillText(right, VW - pad8 - g.measureText(right).width, pad8);
    const hint = drag && !drag.orbit ? "hunting" : "drag: the hawk · shift-drag: orbit";
    g.fillStyle = "rgba(200,255,225,.4)"; g.textBaseline = "bottom"; g.fillText(hint, VW - pad8 - g.measureText(hint).width, VH - pad8);
  }
  const lastCells = new Float64Array(FNC);

  return { mount, frame };
})();
