// What both voices share: the SFZ's numbers, turned into what one note needs.
// REGIONS[midi] = { root, tune (cents), loopStart, loopEnd (frames at SR) }; ENV = the SFZ <global>.
function noteSpec(midi, vel, R, ENV, SR, rate) {
  const r = R[midi];
  return {
    root: r.root,
    playbackRate: Math.pow(2, ((midi - r.root) * 100 + r.tune) / 1200),
    // The SFZ's loop_end is inclusive: the last sample played before the jump (the steward's loop_sustain.py loops y[ls:le+1]).
    // Web Audio's loopEnd is exclusive, so it is one frame further on. Without the +1 every loop was one sample short.
    loopStart: r.loopStart / SR, loopEnd: (r.loopEnd + 1) / SR,
    attack: Math.max(0.003, ENV.attack + ENV.vel2attack * vel),                 // ampeg_attack + ampeg_vel2attack * velocity
    release: ENV.release,
    amp: 1 - (ENV.veltrack / 100) * (1 - vel * vel),                            // amp_veltrack, on the SFZ's squared velocity curve
    cutoff: Math.min(ENV.cutoff * Math.pow(2, ENV.fil_veltrack * vel / 1200), 0.45 * rate),   // cutoff + fil_veltrack * velocity (cents)
  };
}
// The bus: a trim, then a soft ceiling with no look-ahead (a limiter would add about 6 ms).
// Below 0.6 of full scale nothing is touched; above, it bends toward 0.98 and never passes it.
const BUS_TRIM = 0.7, SHAPER_SPAN = 4;
function ceilingCurve() {
  const n = 8193, c = new Float32Array(n);
  for (let i = 0; i < n; i++) { const x = (i / (n - 1) * 2 - 1) * SHAPER_SPAN, a = Math.abs(x); c[i] = Math.sign(x) * (a <= 0.6 ? a : 0.6 + 0.38 * Math.tanh((a - 0.6) / 0.38)); }
  return c;
}
