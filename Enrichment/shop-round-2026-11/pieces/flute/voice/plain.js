// The flute's voice in plain Web Audio: one buffer source per note, looped at the SFZ's points.
function makeVoice(ac, buffers, R, ENV, SR) {
  const pre = ac.createGain(); pre.gain.value = BUS_TRIM / SHAPER_SPAN;
  const shaper = ac.createWaveShaper(); shaper.curve = ceilingCurve();
  pre.connect(shaper); shaper.connect(ac.destination);
  return {
    kind: 'plain Web Audio', out: shaper,
    on(midi, vel, when) {
      const s = noteSpec(midi, vel, R, ENV, SR, ac.sampleRate), t = when == null ? ac.currentTime : when;
      const src = ac.createBufferSource(); src.buffer = buffers[s.root];
      src.playbackRate.value = s.playbackRate; src.loop = true; src.loopStart = s.loopStart; src.loopEnd = s.loopEnd;
      const lp = ac.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = s.cutoff; lp.Q.value = 0;   // Q 0 dB: no resonance peak
      const g = ac.createGain(); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(s.amp, t + s.attack);
      const rel = ac.createGain();                     // the release has a gain of its own, so letting go mid-attack needs no cancelling
      src.connect(lp); lp.connect(g); g.connect(rel); rel.connect(pre); src.start(t);
      return { src, g, lp, rel, s };
    },
    // Let go: the note fades over the release and keeps looping while it does. (The SFZ's loop_sustain would run on past the
    // loop instead; over a 0.35 s fade the page does not, so the frames mended for the loop's jump are never played as a run.)
    off(h, when) {
      const t = when == null ? ac.currentTime : when;
      h.rel.gain.setValueAtTime(1, t); h.rel.gain.linearRampToValueAtTime(0, t + h.s.release);
      h.src.stop(t + h.s.release + 0.02);
      h.src.onended = () => { h.src.disconnect(); h.lp.disconnect(); h.g.disconnect(); h.rel.disconnect(); };
    },
  };
}
