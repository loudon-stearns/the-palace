// The same voice built from Tone's blocks: ToneBufferSource (loop, loopStart, loopEnd), Filter, Gain, WaveShaper.
// Tone schedules 100 ms ahead by default; lookAhead = 0 is what makes a press sound at once.
function makeToneVoice(buffers, R, ENV, SR) {
  const pre = new Tone.Gain(BUS_TRIM / SHAPER_SPAN);
  const shaper = new Tone.WaveShaper(ceilingCurve());
  pre.connect(shaper); shaper.toDestination();
  return {
    kind: 'Tone.js', out: shaper,
    on(midi, vel, when) {
      const s = noteSpec(midi, vel, R, ENV, SR, Tone.getContext().sampleRate), t = when == null ? Tone.now() : when;
      const lp = new Tone.Filter({ frequency: s.cutoff, type: 'lowpass', rolloff: -12, Q: 0 });
      const g = new Tone.Gain(s.amp);
      const src = new Tone.ToneBufferSource({ url: buffers[s.root], loop: true, loopStart: s.loopStart, loopEnd: s.loopEnd, playbackRate: s.playbackRate, fadeIn: s.attack, fadeOut: s.release, curve: 'linear' });
      src.connect(lp); lp.connect(g); g.connect(pre); src.start(t, 0);                // offset 0 said aloud: a looping ToneBufferSource otherwise starts at loopStart and skips the take's opening
      return { src, g, lp, s };
    },
    off(h, when) {
      const t = when == null ? Tone.now() : when;
      if (when == null) h.src.loop = false;
      h.src.stop(t);                                  // ToneBufferSource starts its fadeOut at the stop time and ends the source after it
      // In Tone.Offline a stop scheduled ahead fired onended at once and the note was disposed before it rendered (measured: silence).
      if (when == null) h.src.onended = () => { h.src.dispose(); h.lp.dispose(); h.g.dispose(); };
    },
  };
}
