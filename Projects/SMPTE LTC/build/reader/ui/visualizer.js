// visualizer.js — LTC Reader's picture for the CRT: the clock a desk would chase.
//
//   the time     the frame read, plus the one every reader is late (show: now), or the frame as
//                read (show: as read). Drop-frame writes its last colon as a semicolon. It holds
//                the last time it heard and dims when the signal goes.
//   the rate     what the reader names from the bit spacing and the drop flag, and its fps
//   the run      ten pips: checked frames in a row. The ring is the trust setting; the clock is
//                trusted once the run reaches it, and the word under the pips says so.
//   the bit      samples a bit, as the reader measures it; 0 is lost
//
// Contract with the editor (the CRT move on VST Template):
//   LtcClock.mount(el)                    draws into el; sizes itself
//   LtcClock.frame(probes, params[, dt])  probes in Algorithm.h kProbes order:
//     [heard, h, m, s, f, now_h, now_m, now_s, now_f, drop, fps, rate, run, trusted, bit]
//   params: { listen, show, trust }
// Canvas 2D; nothing fetched.
const LtcClock = (() => {
  const RATES = ['23.976', '24', '25', '29.97', '29.97 drop', '30'];
  const INK = '#9cf0b4', DIM = '#2f5a3e', AMBER = '#f0c05a', BG = '#05100a';
  let cv, cx, el, W = 0, H = 0, dpr = 1;
  let p = new Array(15).fill(0), q = {}, glow = 0, lastF = -1;
  const two = (x) => String(Math.max(0, Math.round(x))).padStart(2, '0');

  function mount(target) {
    el = target;
    cv = document.createElement('canvas');
    cv.style.cssText = 'position:absolute;inset:0;width:100%;height:100%;display:block';
    el.append(cv);
    cx = cv.getContext('2d');
    const size = () => {
      dpr = window.devicePixelRatio || 1; W = el.clientWidth; H = el.clientHeight;
      cv.width = Math.max(1, Math.round(W * dpr)); cv.height = Math.max(1, Math.round(H * dpr));
      draw();
    };
    new ResizeObserver(size).observe(el); size();
  }

  function frame(probes, params, dt = 1 / 60) {
    p = probes; q = params || {};
    const f = probes[4] + 100 * probes[3];
    if (f !== lastF) { glow = 1; lastF = f; }
    glow = Math.max(0, glow - dt * 6);
    draw();
  }

  function draw() {
    if (!cx) return;
    cx.setTransform(dpr, 0, 0, dpr, 0, 0);
    cx.fillStyle = BG; cx.fillRect(0, 0, W, H);
    const now = (q.show || 0) < 0.5, o = now ? 5 : 1;
    const run = p[12], trusted = p[13] === 1, bit = p[14], lost = bit === 0 || run === 0 && !trusted && p[1] + p[2] + p[3] + p[4] === 0;
    const live = bit > 0 && run > 0;
    const drop = p[9] === 1;
    const text = `${two(p[o])}:${two(p[o + 1])}:${two(p[o + 2])}${drop ? ';' : ':'}${two(p[o + 3])}`;
    const big = Math.min(W / 7.6, H / 3.4);   // eleven characters of a mono face, about 0.6 em each
    cx.textAlign = 'center'; cx.textBaseline = 'middle';
    cx.font = `500 ${big}px "JetBrains Mono", monospace`;
    cx.shadowColor = INK; cx.shadowBlur = live ? 8 + 10 * glow : 0;
    cx.fillStyle = live ? (trusted ? INK : AMBER) : DIM;
    cx.fillText(lost ? '--:--:--:--' : text, W / 2, H * 0.40);
    cx.shadowBlur = 0;

    const small = Math.max(11, big * 0.17);
    cx.font = `400 ${small}px "JetBrains Mono", monospace`;
    cx.fillStyle = live ? INK : DIM;
    const ri = p[11], rate = !live ? 'no signal' : ri >= 0 ? RATES[ri] : 'rate unnamed';
    cx.fillText(`${now ? 'time now' : 'as read, a frame late'}  ·  ${rate}${live && p[10] ? '  ·  ' + p[10].toFixed(3) + ' fps' : ''}`, W / 2, H * 0.40 + big * 0.72);

    // the run: ten pips, the trust setting ringed
    const trust = Math.round(q.trust || 3), n = 10, r = Math.max(4, big * 0.07), gap = r * 3.2;
    const x0 = W / 2 - gap * (n - 1) / 2, y = H * 0.78;
    for (let i = 0; i < n; i++) {
      const x = x0 + i * gap, on = i < Math.min(run, n);
      cx.beginPath(); cx.arc(x, y, r, 0, 6.283);
      cx.fillStyle = on ? (trusted ? INK : AMBER) : DIM; cx.fill();
      if (i === trust - 1) { cx.beginPath(); cx.arc(x, y, r * 1.7, 0, 6.283); cx.strokeStyle = AMBER; cx.lineWidth = 1.5; cx.stroke(); }
    }
    cx.fillStyle = trusted ? INK : (live ? AMBER : DIM);
    cx.fillText(trusted ? `trusted · ${run >= n ? n + '+' : run} checked frames in a row`
      : live ? `waiting · ${run} of ${trust} checked frames` : 'nothing to trust', W / 2, y + r * 4);
    cx.fillStyle = DIM; cx.textAlign = 'right';
    cx.fillText(bit > 0 ? `${bit.toFixed(2)} samples a bit` : 'bit: lost', W - 12, H - small);
    cx.textAlign = 'left';
    cx.fillText((q.listen || 0) > 0.5 ? 'passing LTC through' : 'output silent', 12, H - small);
  }

  return { mount, frame };
})();
