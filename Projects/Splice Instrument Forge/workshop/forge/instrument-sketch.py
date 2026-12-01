#!/usr/bin/env python3
# A rough bounce of a forge instrument Set: every MIDI clip on every MIDI track played through
# that track's Sampler, read from the .als itself — the zones, roots, detune, amp envelope,
# velocity-to-volume and the fader the forge wrote. Not Live: no filter, no crossfades between
# zones, linear resampling, and the Limiter is only reported, not run. Enough to hear the phrase
# and whether the zones agree with each other before Live opens the Set.
#
#   python3 instrument-sketch.py <recipe.json | Set.als> <out.wav>
#   python3 instrument-sketch.py <recipe.json | Set.als> <out.wav> --walk 24 72
#     plays every white key from 24 to 72 instead of the Set's clips, a quarter note each at
#     velocity 90, so the ear can find where a zone's stretch stops sounding like the instrument.
import gzip, json, math, os, subprocess, sys
import xml.etree.ElementTree as ET
import numpy as np

SR = 44100

# audio in and out through ffmpeg, as sketch-render.py does: float32, stereo, 44.1 kHz
def _read(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], check=True, capture_output=True).stdout, np.float32).reshape(-1, 2).astype(np.float64)
def _write(f, a): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-i', '-', '-c:a', 'pcm_s24le', f], input=a.astype(np.float32).tobytes(), check=True)

def val(e, p):
    x = e.find(p)
    if x is None: return None
    m = x.find('Manual')
    return float((m if m is not None else x).get('Value'))

def set_path(arg):
    if arg.endswith('.als'): return arg
    r = json.load(open(arg))
    return os.path.join(os.path.dirname(os.path.abspath(arg)), r['name'] + '.als')

def zones(ms):
    out = []
    for p in ms.iter('MultiSamplePart'):
        kr = p.find('KeyRange')
        path = p.find('SampleRef/FileRef/Path').get('Value')
        out.append(dict(lo=int(kr.find('Min').get('Value')), hi=int(kr.find('Max').get('Value')),
                        root=int(p.find('RootKey').get('Value')), cents=float(p.find('Detune').get('Value')),
                        gain=float(p.find('Volume').get('Value')), audio=_read(path), name=os.path.basename(path)))
    return out

def voice(z, key, vel, dur_s, env, velscale):
    ratio = 2 ** ((key - z['root']) / 12 - z['cents'] / 1200)  # Detune tunes the sample, so play against it
    src = z['audio']
    n = int(len(src) / ratio)
    idx = np.arange(n) * ratio
    i0 = np.minimum(idx.astype(int), len(src) - 1); i1 = np.minimum(i0 + 1, len(src) - 1); fr = (idx - i0)[:, None]
    y = src[i0] * (1 - fr) + src[i1] * fr
    a, d, s, r = env
    t = np.arange(n) / SR
    g = np.where(t < a, t / max(a, 1e-6), s + (1 - s) * np.exp(-(t - a) / max(d / 5, 1e-6)))
    off = int(dur_s * SR)
    if off < n:
        g[off:] *= np.exp(-np.arange(n - off) / SR / max(r / 5, 1e-6))  # release falls ~43 dB over its time
        n = min(n, off + int(r * SR)); y, g = y[:n], g[:n]
    # Vol < Vel at 100 %: velocity sets level; a power curve stands in for Live's own
    vg = (vel / 127) ** (1.0 * velscale)
    return y * (g * vg * z['gain'])[:, None]

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'move-3-drum-rack'))
from importlib import import_module; arranged = import_module('kit-sketch').arranged

def main(arg, out, walk=None):
    root = ET.fromstring(gzip.open(set_path(arg)).read())
    bpm = val(root, './/MainTrack/DeviceChain/Mixer/Tempo') or 120
    spb = 60 / bpm
    tracks, length = [], 0
    for tr in root.iter('MidiTrack'):
        ms = tr.find('.//MultiSampler')
        if ms is None or tr.find('.//DrumGroupDevice') is not None: continue   # a layered kit's pad Sampler is kit-sketch.py's
        zs = zones(ms)
        env = [val(ms, 'VolumeAndPan/Envelope/AttackTime') / 1000, val(ms, 'VolumeAndPan/Envelope/DecayTime') / 1000,
               val(ms, 'VolumeAndPan/Envelope/SustainLevel'), val(ms, 'VolumeAndPan/Envelope/ReleaseTime') / 1000]
        dev_db = val(ms, 'VolumeAndPan/Volume'); velscale = val(ms, 'VolumeAndPan/VolumeVelScale')
        fader = val(tr, 'DeviceChain/Mixer/Volume')
        notes = []
        notes = arranged(tr)   # the arranger's clips only, looped (kit-sketch.py's reading, 2026-12-01)
        if walk:
            keys = [k for k in range(walk[0], walk[1] + 1) if k % 12 in (0, 2, 4, 5, 7, 9, 11)]
            notes = [(i * 1.0, 0.9, k, 90.0) for i, k in enumerate(keys)]
        tracks.append((tr.find('Name/EffectiveName').get('Value'), zs, env, dev_db, velscale, fader, notes))
    buf = np.zeros((int(SR * 600), 2))
    report = []
    for name, zs, env, dev_db, velscale, fader, notes in tracks:
        g = 10 ** (dev_db / 20) * fader
        for t, dur, key, vel in sorted(notes):
            z = next((z for z in zs if z['lo'] <= key <= z['hi']), None)
            if z is None: report.append(f'  key {key} at beat {t:g}: no zone, silent'); continue
            y = voice(z, key, vel, dur * spb, env, velscale) * g
            s = int(t * spb * SR); buf[s:s + len(y)] += y[:len(buf) - s]
            length = max(length, s + len(y))
            report.append(f'  beat {t:5g}  key {key:3d}  vel {vel:3g}  zone {z["name"]} (root {z["root"]}, shift {key - z["root"]:+d} st)')
        print(f'{name}: {len(zs)} zones, {len(notes)} notes, device {dev_db:+g} dB, fader {20 * math.log10(fader):+.1f} dB, env A{env[0]*1000:g} D{env[1]*1000:g} S{env[2]:g} R{env[3]*1000:g} ms')
    print('\n'.join(report))
    y = buf[:length + SR // 2]
    peak = 20 * math.log10(np.abs(y).max() + 1e-12)
    print(f'{len(y) / SR:.1f} s, peak {peak:+.1f} dBFS' + ('  (the Set\'s Limiter would be working here)' if peak > 0 else ''))
    _write(out, y)
    print('wrote', out)

if __name__ == '__main__':
    a = sys.argv[1:]
    walk = tuple(map(int, a[a.index('--walk') + 1:a.index('--walk') + 3])) if '--walk' in a else None
    main(a[0], a[1], walk)
