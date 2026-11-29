// visualizer.js — Shimmer Cloud's picture for the CRT: light through a prism, and when it leaves.
//
// The plugin is a prism in time, not in space: every frequency of the sound leaves
// at its own moment. So the screen has two halves.
//
//  - On the left, the door and the prism. The input comes in as a white beam, as
//    bright as the light entering the bands (probes i0..i15). If Interval is set,
//    the beam jumps that far at the door. The prism splits it into sixteen coloured
//    rays, red the lowest band (80 Hz) to violet the highest (11 kHz).
//  - On the right, the cloud. Each band is a lane, lows at the bottom. Across, on a
//    log scale from 1 ms to 10 s, is *when* the light leaves. Every lens is a glint
//    in its band's lane, at its own delay, breathing as Drift moves it, lit by the
//    light leaving that band now (probes o0..o15). Bend at +1 lines the glints up
//    with the highs last, at −1 with the lows last, at 0 scatters them. The lenses
//    sit where Algorithm.h puts them, from the same random draw (src/Constants.h).
//  - Behind each band's lenses its tail runs on, faint, to where it has fallen
//    60 dB: Tail, drawn on the same clock.
//  - The music's breath: the face times the gaps between the input's phrases (a start of
//    sound after a quiet, from probes i0..i15) and draws that time on the clock as a dashed
//    line. Once the cloud's far edge passes it, each phrase is still leaving when the next
//    arrives, and the cloud stops following the music: shimmer has turned to drone. Measured
//    on 2026-11-29 (proofs/2026-11-29-drone): with phrases 2.5 s apart the level stops moving
//    between 2 and 3 s of Spread; 5 s apart, just past 5 s. Tail barely moves the line.
//  - Drag on the cloud: across moves Spread, up and down moves Bend, both as the
//    knobs, with automation and undo. Hold shift for fine moves.
//
// Contract with the editor (VST Template machinery/ui/editor.html, § the CRT's picture):
//   ShimmerScope.mount(el, hooks)            draws into el; hooks { get, set, begin, end } by id
//   ShimmerScope.frame(probes, params, dt)   probes in kProbes order; params in natural units
// Nothing else is read; nothing is fetched.
const ShimmerScope = (() => {
  const NB = 16, T0 = 1, T1 = 10000, MAX_SPREAD = 8000;   // ms
  const LENS = {"u":[0.2208,0.1599,0.2729,0.8518,0.6975,0.6137,0.4587,0.519,0.7507,0.0386,0.5435,0.7184,0.1397,0.971,0.1098,0.755,0.0921,0.3588,0.7302,0.4859,0.462,0.1386,0.1702,0.2527,0.1913,0.8625,0.0861,0.5871,0.8977,0.6391,0.1932,0.8048,0.9514,0.8535,0.7725,0.0921,0.4053,0.5734,0.7511,0.0355,0.2864,0.1941,0.2639,0.6733,0.992,0.985,0.1105,0.7207,0.693,0.2778,0.3303,0.5559,0.3041,0.1198,0.6946,0.3819,0.2856,0.1803,0.818,0.8914,0.7721,0.1653,0.8308,0.3586,0.2672,0.7616,0.1544,0.8346,0.0956,0.0596,0.4739,0.7303,0.4263,0.33,0.1794,0.4008,0.7896,0.3646,0.9115,0.6421,0.9318,0.615,0.0713,0.4468,0.0794,0.0802,0.4803,0.7342,0.558,0.3498,0.0562,0.1735,0.3566,0.9214,0.5761,0.6189,0.3153,0.2408,0.6192,0.7546,0.0809,0.8505,0.0434,0.4288,0.6829,0.6388,0.095,0.2573,0.9394,0.0411,0.5455,0.3021,0.8002,0.1835,0.8911,0.6679,0.1161,0.5338,0.0845,0.7677,0.2987,0.3462,0.9072,0.1533,0.8133,0.4668,0.9225,0.9973,0.4672,0.2152,0.3027,0.892,0.9142,0.6385,0.1395,0.5528,0.6935,0.2625,0.4423,0.812,0.1627,0.6859,0.5818,0.8783,0.0292,0.6816,0.9068,0.0899,0.2418,0.6425,0.8416,0.1984,0.1174,0.207,0.5362,0.0842,0.9395,0.0609,0.9629,0.5231,0.9697,0.5175,0.892,0.7328,0.6504,0.5662,0.7956,0.0944,0.7158,0.7868,0.0169,0.9181,0.7868,0.4902,0.6217,0.9096,0.8241,0.1847,0.0111,0.3185,0.0586,0.3756,0.2303,0.7536,0.9107,0.687,0.1209,0.2642,0.7397,0.3808,0.2602,0.1299,0.1807,0.1108,0.1032,0.5895,0.6762,0.6243,0.6262,0.7483,0.218,0.752,0.7397,0.4628,0.4141,0.4871,0.922,0.4081,0.475,0.4295,0.6353,0.5217,0.996,0.1735,0.5296,0.8308,0.1891,0.2037,0.7875,0.5049,0.9374,0.8207,0.5949,0.6923,0.1093,0.1447,0.9738,0.7053,0.7914,0.6561,0.0013,0.6433,0.6389,0.6806,0.0341,0.0655,0.2407,0.0905,0.461,0.6534,0.2557,0.4281,0.0552,0.9862,0.4027,0.7275,0.8294,0.0877,0.2364,0.9376,0.7966,0.9802,0.8896,0.7941,0.4137,0.2091],"jit":[0.1082,-0.1742,-0.3032,-0.3895,-0.1451,0.3748,0.4797,0.4224,0.383,-0.1143,0.1943,-0.2529,-0.4798,-0.1316,-0.0457,-0.0342,0.0767,-0.4848,0.289,0.2918,-0.4062,-0.46,0.2368,-0.2289,0.081,-0.0703,-0.3961,-0.2519,-0.1497,-0.173,-0.144,0.1964,-0.2881,0.2568,0.411,-0.2979,-0.0908,0.3247,-0.4992,-0.0402,-0.3693,0.2548,-0.1585,0.4675,-0.3978,-0.474,0.2763,-0.3677,-0.4845,-0.1505,-0.3774,0.3248,0.2902,-0.4779,0.2198,-0.1405,-0.0125,-0.19,-0.4433,-0.3527,-0.1099,0.247,-0.1108,0.2756,0.1615,0.3635,-0.4682,0.0489,0.2111,0.2296,-0.2799,0.1598,-0.4173,0.1063,-0.0092,0.1055,-0.3406,-0.1825,0.3773,0.188,0.1616,0.1416,0.2519,0.4548,0.0255,0.3967,-0.0211,0.3542,-0.0013,-0.1318,-0.3269,-0.4316,0.1047,0.4032,0.162,-0.1879,-0.1349,0.0816,0.0879,0.1155,0.3428,-0.332,0.2056,0.0424,0.2205,-0.3841,0.3471,-0.438,-0.3501,-0.3916,-0.0625,-0.1192,-0.0347,0.0026,0.4933,-0.083,0.2101,-0.0648,-0.1993,-0.2517,0.2453,0.2362,0.4749,-0.2326,-0.3908,-0.1025,0.409,-0.0874,-0.452,0.4769,0.1566,-0.2643,0.0627,0.0906,0.3089,-0.305,-0.3218,0.2925,-0.4006,0.325,-0.0169,-0.2064,-0.0563,0.4133,0.0189,-0.1881,-0.0811,-0.1892,-0.4353,0.1658,-0.221,-0.3047,-0.4833,0.0927,-0.4439,-0.139,-0.3522,-0.3527,0.3748,-0.4921,-0.0228,0.0506,0.4578,-0.3845,-0.0703,-0.0593,-0.4126,-0.4402,-0.0819,-0.3461,-0.1801,0.2582,-0.2427,-0.143,-0.0558,0.1875,-0.1936,0.2841,0.0049,-0.2412,0.33,0.4503,-0.1002,0.0404,0.1528,0.3645,-0.2567,0.4781,0.303,0.4109,0.469,-0.3537,0.1719,-0.2382,-0.2713,0.252,0.4595,-0.272,0.0379,0.4687,-0.1102,-0.3774,-0.4719,0.469,-0.2171,-0.4961,0.2901,-0.4394,-0.4105,0.0857,0.1256,-0.0009,0.4633,0.1527,0.0803,-0.4832,-0.0954,0.4835,0.4741,-0.2157,-0.0484,0.3006,-0.3125,-0.188,0.2651,0.3956,-0.2007,-0.0576,-0.3824,0.2381,-0.2618,-0.1862,0.11,0.3548,-0.0418,0.4107,0.3468,-0.3145,-0.1441,0.3631,-0.0493,-0.341,0.4948,-0.2608,0.4214,-0.4755,-0.3067,0.1198,-0.4929,-0.3203,0.1398,0.1119,-0.4446,0.0479,-0.1536,0.4203],"rate":[0.2505,0.164,0.1868,0.1595,0.3063,0.2096,0.2866,0.2791,0.06,0.375,0.1835,0.1044,0.2838,0.2216,0.2958,0.1187,0.1387,0.182,0.3066,0.3915,0.2129,0.3277,0.2622,0.3836,0.3919,0.1573,0.2312,0.0678,0.0507,0.2803,0.1523,0.073,0.0748,0.2075,0.0932,0.3562,0.1572,0.349,0.3175,0.3391,0.1195,0.0998,0.0681,0.1313,0.1837,0.1221,0.1622,0.3453,0.2691,0.2559,0.1493,0.1229,0.0515,0.3561,0.337,0.0861,0.1816,0.248,0.2678,0.2344,0.2327,0.1747,0.0814,0.0692,0.1347,0.3401,0.3559,0.1493,0.3899,0.1216,0.3668,0.086,0.0816,0.1226,0.1708,0.3929,0.3544,0.2886,0.3831,0.2311,0.2336,0.2434,0.1646,0.2118,0.1776,0.2947,0.1968,0.0967,0.0707,0.0672,0.2091,0.3205,0.1208,0.2816,0.3136,0.3621,0.3522,0.0782,0.1017,0.1933,0.2783,0.2229,0.2979,0.2167,0.0745,0.2261,0.2694,0.3962,0.3639,0.2191,0.1671,0.323,0.1217,0.124,0.175,0.3785,0.0767,0.2937,0.2919,0.1112,0.1876,0.3162,0.3626,0.2928,0.1793,0.0676,0.2499,0.1475,0.255,0.23,0.0662,0.3238,0.1618,0.3593,0.3979,0.3461,0.1088,0.2314,0.2809,0.0908,0.1153,0.273,0.0766,0.2952,0.1423,0.3084,0.2978,0.231,0.3325,0.3178,0.292,0.3022,0.3827,0.1382,0.1821,0.3326,0.2473,0.214,0.3726,0.1045,0.2867,0.0892,0.2229,0.3164,0.0607,0.3767,0.323,0.3849,0.2018,0.184,0.0545,0.0591,0.2681,0.3558,0.0794,0.2208,0.2006,0.365,0.3458,0.2374,0.391,0.3418,0.2596,0.3763,0.0917,0.1368,0.1798,0.2019,0.0743,0.3428,0.3205,0.2194,0.2397,0.2531,0.1971,0.3095,0.3822,0.381,0.1036,0.2522,0.2081,0.3719,0.3769,0.2995,0.3679,0.2795,0.3313,0.3266,0.2893,0.0631,0.3782,0.0982,0.1171,0.3278,0.345,0.2101,0.0584,0.2163,0.189,0.1106,0.1503,0.1201,0.0546,0.2784,0.165,0.2184,0.3395,0.0775,0.0833,0.2987,0.2412,0.259,0.1176,0.2787,0.3597,0.2743,0.1503,0.3103,0.331,0.2927,0.3069,0.3384,0.0924,0.2646,0.1634,0.2973,0.1643,0.096,0.243,0.3974,0.3401,0.3691,0.26,0.2855,0.1334,0.3197],"phase":[0.9979,0.545,0.9112,0.7533,0.6664,0.7681,0.5331,0.1595,0.7003,0.7065,0.4692,0.5672,0.4132,0.6244,0.9894,0.4944,0.3655,0.1392,0.7754,0.2973,0.9973,0.1949,0.968,0.1985,0.1328,0.8205,0.3568,0.4331,0.2681,0.2931,0.9254,0.1341,0.0045,0.1615,0.5752,0.7706,0.7997,0.8729,0.059,0.4171,0.4978,0.6954,0.249,0.6509,0.8841,0.9499,0.6782,0.8736,0.5378,0.8313,0.3285,0.043,0.2172,0.5784,0.5029,0.8139,0.4204,0.5976,0.7694,0.5702,0.0895,0.0423,0.7661,0.7254,0.5934,0.424,0.8462,0.9221,0.943,0.2925,0.1248,0.2324,0.0202,0.106,0.7495,0.133,0.4341,0.7948,0.7401,0.1643,0.3558,0.1823,0.1019,0.4697,0.0949,0.1727,0.2894,0.8282,0.9036,0.0048,0.6904,0.5281,0.9154,0.3714,0.3936,0.434,0.0441,0.691,0.2901,0.3952,0.394,0.02,0.4394,0.6158,0.3365,0.4393,0.1432,0.524,0.5252,0.4607,0.1277,0.1577,0.5569,0.0652,0.7679,0.8301,0.5612,0.5579,0.3498,0.9176,0.2216,0.8628,0.586,0.1656,0.6818,0.6963,0.1252,0.0463,0.6982,0.3441,0.4462,0.2627,0.3021,0.2311,0.3156,0.9999,0.1488,0.8438,0.2371,0.7078,0.858,0.95,0.7305,0.9381,0.16,0.3838,0.746,0.4341,0.2611,0.507,0.6693,0.1352,0.8174,0.3085,0.8382,0.9444,0.9791,0.3612,0.3248,0.4118,0.9623,0.4833,0.1381,0.0087,0.948,0.8354,0.2219,0.728,0.6508,0.0844,0.7488,0.7161,0.9207,0.2436,0.4698,0.5439,0.0895,0.0702,0.504,0.5546,0.401,0.5455,0.7614,0.8046,0.4,0.8944,0.3844,0.6097,0.7549,0.0724,0.9261,0.1717,0.9338,0.4043,0.5272,0.2137,0.5773,0.4965,0.2663,0.1653,0.2441,0.7033,0.672,0.2765,0.7769,0.5861,0.0268,0.482,0.4096,0.3772,0.5334,0.8809,0.4351,0.6514,0.2287,0.5917,0.8224,0.2792,0.5277,0.7016,0.1789,0.2448,0.2292,0.0419,0.8956,0.7172,0.7364,0.0296,0.8641,0.6104,0.8697,0.1135,0.1832,0.8315,0.6726,0.4707,0.7035,0.5037,0.5051,0.8054,0.1824,0.3563,0.4473,0.228,0.3959,0.7828,0.2672,0.5402,0.5384,0.6196,0.3958,0.2112,0.9836,0.8361,0.7326,0.2251]};   // reference/sketch.py constants(), rounded: u, jit, rate, phase
  const PHOS = [124, 255, 178];
  let el = null, cv = null, g = null, W = 0, H = 0, dpr = 1, hooks = null;
  const ph = Float64Array.from(LENS.phase);
  const lvIn = new Float32Array(NB), lvOut = new Float32Array(NB);
  let P = { spread: 300, bend: 0.7, lenses: 3, drift: 3, interval: 0, tail: 3, mix: 50 };
  let drag = null;

  // the music's breath: the median of the last five times between phrase starts, in s
  const BR = { t: 0, pk: -120, quiet: 0, armed: false, last: -1, gaps: [] };
  let heard = null;
  function hear(db, dt) {
    BR.t += dt;
    BR.pk = Math.max(db, BR.pk - 6 * dt);                     // a peak that falls 6 dB a second
    BR.quiet = (db < BR.pk - 30 || db < -60) ? BR.quiet + dt : 0;
    if (BR.quiet >= 0.25) BR.armed = true;                    // a real quiet, not a word's gap
    if (BR.armed && db > BR.pk - 18 && db > -50) {            // sound starts again
      BR.armed = false;
      if (BR.last >= 0) { BR.gaps.push(BR.t - BR.last); if (BR.gaps.length > 5) BR.gaps.shift(); }
      BR.last = BR.t;
    }
    if (BR.last >= 0 && BR.t - BR.last > 20) { BR.gaps.length = 0; BR.last = -1; }   // the music stopped
  }
  const breath = () => {
    if (!BR.gaps.length) return 0;
    const g = [...BR.gaps].sort((a, b) => a - b);
    return g[g.length >> 1];
  };

  const rgba = (c, a) => `rgba(${c[0]},${c[1]},${c[2]},${a})`;
  const hue = b => `hsla(${(b / (NB - 1)) * 275},100%,62%,`;
  const lvl = a => Math.max(0, Math.min(1, (20 * Math.log10(Math.max(1e-7, a)) + 54) / 48));   // −54 dB dark, −6 dB full

  // geometry, recomputed on every draw so a resize needs nothing else
  const geo = () => {
    const m = W * 0.035;
    return { m, fx0: W * 0.30, fx1: W - m, ty: H * 0.22, by: H * 0.76, cx: W * 0.155, cy: H * 0.48, ps: Math.min(W * 0.1, H * 0.22) };
  };
  const laneY = (G, b) => G.by - (b / (NB - 1)) * (G.by - G.ty);
  const xOf = (G, ms) => G.fx0 + Math.log(Math.max(T0, Math.min(T1, ms)) / T0) / Math.log(T1 / T0) * (G.fx1 - G.fx0);

  // where Algorithm.h reads lens k, in ms, without its breathing
  function lensMs(k, be) {
    const ab = Math.abs(be), b = k % NB;
    const xpos = Math.max(0, Math.min(1, b / (NB - 1) + LENS.jit[k] / (NB - 1)));
    const lp = be >= 0 ? xpos : 1 - xpos;
    return 1 + P.spread * ((1 - ab) * LENS.u[k] + ab * lp);
  }
  function bandMs(b, be) {
    const ab = Math.abs(be), x = b / (NB - 1), side = be >= 0 ? x : 1 - x;
    return 1 + P.spread * ((1 - ab) * 0.5 + ab * side);
  }

  function mount(target, h) {
    el = target; hooks = h || null;
    cv = document.createElement("canvas");
    cv.style.cssText = "width:100%;height:100%;display:block;touch-action:none;cursor:crosshair";
    el.append(cv);
    g = cv.getContext("2d");
    const fit = () => {
      dpr = Math.min(2, window.devicePixelRatio || 1);
      W = el.clientWidth; H = el.clientHeight;
      if (!W || !H) return;
      cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr);
      draw();
    };
    if (window.ResizeObserver) new ResizeObserver(fit).observe(el);
    window.addEventListener("resize", fit);
    fit();

    cv.addEventListener("pointerdown", e => {
      if (!hooks) return;
      cv.setPointerCapture(e.pointerId);
      drag = { x: e.clientX, y: e.clientY, s: hooks.get("spread") ?? P.spread, b: hooks.get("bend") ?? P.bend };
      hooks.begin("spread"); hooks.begin("bend");
    });
    cv.addEventListener("pointermove", e => {
      if (!drag) return;
      const G = geo(), fine = e.shiftKey ? 0.1 : 1;
      const dx = (e.clientX - drag.x) * fine, dy = (e.clientY - drag.y) * fine;
      const s = drag.s * Math.exp(dx / (G.fx1 - G.fx0) * Math.log(T1 / T0));
      const b = drag.b - 2 * dy / (G.by - G.ty);
      P.spread = Math.max(1, Math.min(MAX_SPREAD, s)); P.bend = Math.max(-1, Math.min(1, b));
      hooks.set("spread", P.spread); hooks.set("bend", P.bend);
      draw();
    });
    const up = () => { if (!drag) return; drag = null; hooks.end("spread"); hooks.end("bend"); };
    cv.addEventListener("pointerup", up); cv.addEventListener("pointercancel", up);
  }

  function frame(probes, params, dt) {
    if (params) P = Object.assign({}, P, params);
    if (probes && probes.length >= 2 + 2 * NB)
      for (let b = 0; b < NB; ++b) { lvIn[b] = lvl(probes[2 + b]); lvOut[b] = lvl(probes[2 + NB + b]); }
    const d = dt || 1 / 60;
    // the breath hears every frame since the last event (the editor's h, ~480 a second), so a
    // slow or covered window still times the quiets; without h, the latest probes and dt
    const E = typeof window !== "undefined" ? window.editorProbes : null;
    const loud = f => { let m = 1e-9; for (let b = 0; b < NB; ++b) m = Math.max(m, Math.abs(f[2 + b])); return 20 * Math.log10(m); };
    if (E && E.h && E.h.length && E.rate && E.h !== heard) { heard = E.h; for (const f of E.h) hear(loud(f), 1 / E.rate); }
    else if (probes && probes.length >= 2 + NB && !(E && E.rate)) hear(loud(probes), d);
    for (let k = 0; k < ph.length; ++k) { ph[k] += LENS.rate[k] * d; ph[k] -= Math.floor(ph[k]); }
    draw();
  }

  function draw() {
    if (!g || !W || !H) return;
    const G = geo(), be = P.bend, ab = Math.abs(be);
    const n = 16 << Math.round(P.lenses || 0);
    const font = px => `${Math.max(8, Math.min(px, W * 0.024))}px "JetBrains Mono", monospace`;
    g.setTransform(dpr, 0, 0, dpr, 0, 0);
    g.fillStyle = "#020604"; g.fillRect(0, 0, W, H);

    // the clock: a line at every decade
    g.lineWidth = 1; g.font = font(H * 0.03);
    for (const [ms, name] of [[1, "1 ms"], [10, "10 ms"], [100, "100 ms"], [1000, "1 s"], [10000, "10 s"]]) {
      const x = xOf(G, ms);
      g.strokeStyle = rgba(PHOS, 0.09); g.beginPath(); g.moveTo(x, G.ty - H * 0.03); g.lineTo(x, G.by + H * 0.02); g.stroke();
      g.fillStyle = rgba(PHOS, 0.4); g.textAlign = ms === T1 ? "right" : "left";
      g.fillText(name, ms === T1 ? x : x + 3, G.by + H * 0.065);
    }
    g.textAlign = "left";
    g.fillStyle = rgba(PHOS, 0.32); g.textAlign = "right";
    g.fillText("when each frequency leaves →", G.fx1, G.ty - H * 0.045); g.textAlign = "left";

    // the beam and the door
    const inLevel = Math.max(...lvIn);
    const apexY = G.cy - G.ps * 0.62, baseY = G.cy + G.ps * 0.5;
    const L = [G.cx - G.ps * 0.58, baseY], R = [G.cx + G.ps * 0.58, baseY], A = [G.cx, apexY];
    const hitL = [G.cx - G.ps * 0.29, G.cy - G.ps * 0.06];
    const doorX = G.m + (hitL[0] - G.m) * 0.45, jump = (P.interval || 0) / 36 * G.ps * 0.8;
    g.strokeStyle = `rgba(255,255,255,${0.18 + 0.8 * inLevel})`; g.lineWidth = 2 + 2 * inLevel;
    g.beginPath(); g.moveTo(G.m * 0.4, hitL[1]); g.lineTo(doorX, hitL[1]);
    g.lineTo(doorX + 6, hitL[1] - jump); g.lineTo(hitL[0], hitL[1] - jump * 0.6); g.stroke();
    g.strokeStyle = rgba(PHOS, 0.35); g.lineWidth = 1;
    g.beginPath(); g.moveTo(doorX + 3, hitL[1] - G.ps * 0.3); g.lineTo(doorX + 3, hitL[1] + G.ps * 0.3); g.stroke();
    g.fillStyle = rgba(PHOS, 0.5); g.font = font(H * 0.028);
    const iv = P.interval || 0;
    g.fillText(Math.abs(iv) < 0.05 ? "door · no jump" : `door · ${iv > 0 ? "+" : ""}${iv.toFixed(1)} st`, G.m * 0.4, hitL[1] - G.ps * 0.62);

    // the prism
    g.strokeStyle = rgba(PHOS, 0.85); g.lineWidth = 1.5; g.fillStyle = "rgba(124,255,178,0.05)";
    g.beginPath(); g.moveTo(...A); g.lineTo(...R); g.lineTo(...L); g.closePath(); g.fill(); g.stroke();

    // inside the glass, then out of the right face to each lane
    for (let b = 0; b < NB; ++b) {
      const t = b / (NB - 1), y = laneY(G, b);
      const ex = [A[0] + (R[0] - A[0]) * (0.75 - 0.5 * t), A[1] + (R[1] - A[1]) * (0.75 - 0.5 * t)];
      const a = 0.12 + 0.75 * lvIn[b];
      g.strokeStyle = hue(b) + (a * 0.5) + ")"; g.lineWidth = 1;
      g.beginPath(); g.moveTo(...hitL); g.lineTo(...ex); g.stroke();
      g.strokeStyle = hue(b) + a + ")"; g.lineWidth = 1.2;
      g.beginPath(); g.moveTo(...ex); g.lineTo(G.fx0, y); g.stroke();
      // the lane, and the band's tail beyond its lenses, to −60 dB
      const t0 = bandMs(b, be), tEnd = t0 + 1000 * (P.tail || 3);
      g.strokeStyle = hue(b) + "0.07)"; g.beginPath(); g.moveTo(G.fx0, y); g.lineTo(G.fx1, y); g.stroke();
      const x0 = xOf(G, t0), x1 = xOf(G, tEnd);
      if (x1 > x0 + 1) {
        const gr = g.createLinearGradient(x0, 0, x1, 0);
        gr.addColorStop(0, hue(b) + (0.1 + 0.45 * lvOut[b]) + ")"); gr.addColorStop(1, hue(b) + "0)");
        g.strokeStyle = gr; g.lineWidth = 3; g.beginPath(); g.moveTo(x0, y); g.lineTo(x1, y); g.stroke();
      }
    }

    // the lenses
    const gap = (G.by - G.ty) / (NB - 1);
    const ln2 = Math.log(2);
    g.globalCompositeOperation = "lighter";
    for (let k = 0; k < n; ++k) {
      const b = k % NB;
      const wob = (P.drift || 0) * ln2 / 1200 / (2 * Math.PI * LENS.rate[k]) * 1000 * (1 + Math.sin(2 * Math.PI * ph[k]));
      const x = xOf(G, lensMs(k, be) + wob), y = laneY(G, b) + LENS.jit[k] * gap * 0.8;
      const a = 0.22 + 0.78 * lvOut[b], r = 1.4 + 2.4 * lvOut[b];
      g.fillStyle = hue(b) + a + ")";
      g.beginPath(); g.arc(x, y, r, 0, 2 * Math.PI); g.fill();
      if (lvOut[b] > 0.35) { g.fillStyle = hue(b) + (0.15 * lvOut[b]) + ")"; g.beginPath(); g.arc(x, y, r * 3, 0, 2 * Math.PI); g.fill(); }
    }
    g.globalCompositeOperation = "source-over";

    // the music's breath, and past it the drone
    const br = 1000 * breath(), edge = 1 + P.spread, drone = br > 0 && edge >= br;
    if (br > 0) {
      const xb = xOf(G, br), xh = xOf(G, br / 2);
      g.fillStyle = rgba(PHOS, 0.035); g.fillRect(xh, G.ty - H * 0.02, xb - xh, G.by - G.ty + H * 0.04);
      if (xb < G.fx1) { g.fillStyle = drone ? "rgba(255,190,90,0.07)" : rgba(PHOS, 0.02); g.fillRect(xb, G.ty - H * 0.02, G.fx1 - xb, G.by - G.ty + H * 0.04); }
      g.setLineDash([4, 4]); g.lineWidth = 1.2;
      g.strokeStyle = drone ? "rgba(255,190,90,0.85)" : rgba(PHOS, 0.6);
      g.beginPath(); g.moveTo(xb, G.ty - H * 0.03); g.lineTo(xb, G.by + H * 0.08); g.stroke(); g.setLineDash([]);
      g.font = font(H * 0.026); g.fillStyle = drone ? "rgba(255,190,90,0.9)" : rgba(PHOS, 0.6);
      const lab = `breath ${(br / 1000).toFixed(1)} s · drone past here`;
      g.textAlign = xb > G.fx1 - W * 0.22 ? "right" : "left";
      g.fillText(lab, xb + (g.textAlign === "left" ? 4 : -4), G.by + H * 0.105); g.textAlign = "left";
    }

    // the readout, and what this build doesn't do
    const sp = P.spread >= 1000 ? (P.spread / 1000).toFixed(2) + " s" : P.spread.toFixed(P.spread < 10 ? 1 : 0) + " ms";
    const bendName = ab < 0.05 ? "no sort, a scattered cloud" : be > 0 ? "highs arrive last" : "lows arrive last";
    g.fillStyle = rgba(PHOS, 0.9); g.font = font(H * 0.036);
    g.fillText(`SPREAD ${sp}   BEND ${be >= 0 ? "+" : "−"}${ab.toFixed(2)} · ${bendName}`, G.m, H * 0.075);
    if (drone) { g.fillStyle = "rgba(255,190,90,0.95)"; g.textAlign = "right"; g.fillText("DRONE", G.fx1, H * 0.075); g.textAlign = "left"; }
    g.fillStyle = rgba(PHOS, 0.5); g.font = font(H * 0.028);
    g.fillText(`${n} lenses · drift ${(P.drift || 0).toFixed((P.drift || 0) < 1 ? 2 : 1)} ct · tail ${(P.tail || 0).toFixed(1)} s`, G.m, H * 0.13);
    g.fillStyle = rgba(PHOS, drag ? 0.8 : 0.5); g.textAlign = "right";
    g.fillText(drag ? "← → spread · ↑ ↓ bend · shift for fine" : "drag the cloud: ← → spread · ↑ ↓ bend", G.fx1, H * 0.905);
    g.textAlign = "left"; g.fillStyle = rgba(PHOS, 0.38);
    g.fillText("no swell yet: a cloud that arrives before the sound needs lookahead", G.m, H * 0.955);
  }

  return { mount, frame, breath };
})();
