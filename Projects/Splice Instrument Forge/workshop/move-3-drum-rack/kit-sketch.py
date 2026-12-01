#!/usr/bin/env python3
# A rough bounce of a forge kit Set, read from the .als itself: every MIDI clip on every MIDI track
# played through that track's Drum Rack, pad by pad, the way Live will play it. Unlike
# sketch-render.py (which reads the recipe and plays every sample whole), this follows each pad's
# own device: a Simpler in One-Shot rings to the sample's end whatever the note length; a Simpler
# in Classic, or a Sampler, stops at note-off and fades over its release. Choke groups cut with the
# pad's One-Shot fade. Levels are the device's Volume, its Vol < Vel, the pad's chain volume and
# the track fader. Not Live: no filter, linear resampling, the Limiter only reported.
#
#   python3 kit-sketch.py <recipe.json | Set.als> <out.wav>
# Prints, per pad, how much of each sample Live will actually play.
import gzip, json, math, os, subprocess, sys
import xml.etree.ElementTree as ET
import numpy as np

SR = 44100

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

_cache = {}
def arranged(tr):
    """Every note the track's Arrangement plays: only the arranger's clips (a Session slot's clip is not on the timeline), each
    looped from LoopStart to LoopEnd across CurrentStart..CurrentEnd, as Live plays a looped clip laid longer than its loop."""
    out = []
    for clip in tr.find('DeviceChain/MainSequencer/ClipTimeable/ArrangerAutomation').iter('MidiClip'):
        start, end = float(clip.find('CurrentStart').get('Value')), float(clip.find('CurrentEnd').get('Value'))
        lp = clip.find('Loop'); ls, le = float(lp.find('LoopStart').get('Value')), float(lp.find('LoopEnd').get('Value'))
        looped = lp.find('LoopOn').get('Value') == 'true'; span = le - ls
        for kt in clip.iter('KeyTrack'):
            key = int(kt.find('MidiKey').get('Value'))
            for ev in kt.iter('MidiNoteEvent'):
                t, d, v = float(ev.get('Time')), float(ev.get('Duration')), float(ev.get('Velocity'))
                if not looped: (start + t < end) and out.append((start + t, d, key, v)); continue
                if not ls <= t < le: continue
                k = 0
                while start + (t - ls) + k * span < end: out.append((start + (t - ls) + k * span, d, key, v)); k += 1
    return sorted(out)
def audio(path):
    if path not in _cache: _cache[path] = _read(path)
    return _cache[path]

def cell(branch, d):
    # Live 12's Drum Sampler (DrumCell): one sample at its own pitch, Trigger mode (Voice_Envelope_Mode 0) holds for Hold
    # seconds whatever the note length, then decays over Decay; level is its Volume and Voice_VelocityToVolume (forge, 2026-12-01)
    v = lambda k: val(d, k)
    return dict(name=branch.find('Name/EffectiveName').get('Value'), device='DrumCell', one_shot=False, cell=(v('Voice_Envelope_Hold'), v('Voice_Envelope_Decay')),
                parts=[dict(lo=1, hi=127, root=int(branch.find('BranchInfo/SendingNote').get('Value')), gain=1.0, path=d.find('UserSample/Value/SampleRef/FileRef/Path').get('Value'))],
                env=None, note=128 - int(branch.find('BranchInfo/ReceivingNote').get('Value')), sending=int(branch.find('BranchInfo/SendingNote').get('Value')),
                choke=int(branch.find('BranchInfo/ChokeGroup').get('Value')), fade=0.005,
                gain=10 ** (v('Volume') / 20) * (val(branch, 'MixerDevice/Volume') or 1), velscale=v('Voice_VelocityToVolume') or 0)

def pad(branch):
    d = next(branch.iter('Devices'))[0]
    if d.tag == 'DrumCell': return cell(branch, d)
    one_shot = d.tag == 'OriginalSimpler' and val(d, 'Globals/PlaybackMode') == 1  # 0 Classic, 1 One-Shot (study § Simpler)
    parts = [dict(lo=int(p.find('VelocityRange/Min').get('Value')), hi=int(p.find('VelocityRange/Max').get('Value')),
                  root=int(p.find('RootKey').get('Value')), gain=float(p.find('Volume').get('Value')),
                  path=p.find('SampleRef/FileRef/Path').get('Value')) for p in d.iter('MultiSamplePart')]
    env = [val(d, 'VolumeAndPan/Envelope/' + k) / 1000 for k in ('AttackTime', 'DecayTime')] + \
          [val(d, 'VolumeAndPan/Envelope/SustainLevel'), val(d, 'VolumeAndPan/Envelope/ReleaseTime') / 1000]
    return dict(name=branch.find('Name/EffectiveName').get('Value'), device=d.tag, one_shot=one_shot, parts=parts, env=env,
                note=128 - int(branch.find('BranchInfo/ReceivingNote').get('Value')),  # Live stores 128 − the pad's note
                sending=int(branch.find('BranchInfo/SendingNote').get('Value')),
                choke=int(branch.find('BranchInfo/ChokeGroup').get('Value')),
                fade=(val(d, 'VolumeAndPan/OneShotEnvelope/FadeOutTime') or 0.1) / 1000,
                gain=10 ** (val(d, 'VolumeAndPan/Volume') / 20) * (val(branch, 'MixerDevice/Volume') or 1),
                velscale=val(d, 'VolumeAndPan/VolumeVelScale') or 0)

def gate(n, dur_s, env, one_shot, cell=None):
    """The amp envelope over n samples: One-Shot is flat to the end; Classic follows ADSR and stops at note-off + release;
    a Drum Sampler in Trigger mode is flat for its Hold, then falls over its Decay."""
    if one_shot: return np.ones(n), n
    if cell:
        hold, decay = cell; t = np.arange(n) / SR
        g = np.where(t < hold, 1.0, np.exp(-(t - hold) / max(decay / 5, 1e-6))); n = min(n, int((hold + decay) * SR)); return g[:n], n
    a, d, s, r = env
    t = np.arange(n) / SR
    g = np.where(t < a, t / max(a, 1e-6), s + (1 - s) * np.exp(-(t - a) / max(d / 5, 1e-6)))
    off = int(dur_s * SR)
    if off < n:
        g[off:] *= np.exp(-np.arange(n - off) / SR / max(r / 5, 1e-6))  # release falls ~43 dB over its time
        n = min(n, off + int(r * SR))
    return g[:n], n

def main(arg, out):
    root = ET.fromstring(gzip.open(set_path(arg)).read())
    spb = 60 / (val(root, './/MainTrack/DeviceChain/Mixer/Tempo') or 120)
    buf = np.zeros((int(SR * 600), 2)); length = 0
    for tr in root.iter('MidiTrack'):
        dg = tr.find('.//DrumGroupDevice')
        if dg is None: continue
        pads = {p['note']: p for p in map(pad, dg.find('Branches'))}
        fader = val(tr, 'DeviceChain/Mixer/Volume')
        hits = []
        for t0, dur, key, vel in arranged(tr): hits.append((t0, dur, key, vel))
        hits.sort()
        heard = {}
        print(f'{tr.find("Name/EffectiveName").get("Value")}: {len(pads)} pads, {len(hits)} hits, fader {20 * math.log10(fader):+.1f} dB')
        for k, (t, dur, key, vel) in enumerate(hits):
            p = pads.get(key)
            if p is None: print(f'  beat {t:g}: key {key} has no pad, silent'); continue
            part = next((z for z in p['parts'] if z['lo'] <= vel <= z['hi']), None)
            if part is None: print(f'  beat {t:g}: {p["name"]} has no layer at velocity {vel:g}, silent'); continue
            src = audio(part['path']); ratio = 2 ** ((p['sending'] - part['root']) / 12)
            n = int(len(src) / ratio); idx = np.minimum((np.arange(n) * ratio).astype(int), len(src) - 1)
            g, n = gate(n, dur * spb, p['env'], p['one_shot'], p.get('cell'))
            if p['choke']:  # the next hit on any pad of the same choke group cuts this one
                nxt = next((h[0] for h in hits[k + 1:] if h[0] > t and pads.get(h[2], {}).get('choke') == p['choke']), None)
                if nxt is not None:
                    cut = int((nxt - t) * spb * SR)
                    if cut < n:
                        f = max(1, int(p['fade'] * SR)); g = g[:cut + f].copy(); g[cut:] *= np.linspace(1, 0, len(g) - cut); n = len(g)
            vg = 1 - p['velscale'] * (1 - vel / 127)
            y = src[idx[:n]] * (g[:n] * vg * part['gain'] * p['gain'] * fader)[:, None]
            s = int(t * spb * SR); buf[s:s + n] += y[:len(buf) - s]; length = max(length, s + n)
            h = heard.setdefault(p['name'], [p, len(src) / SR, []]); h[2].append(n / SR)
        for name, (p, full, ns) in heard.items():
            mode = 'One-Shot' if p['one_shot'] else 'Drum Sampler' if p['device'] == 'DrumCell' else ('Classic' if p['device'] == 'OriginalSimpler' else 'Sampler, held')
            print(f'  {name:12s} {mode:14s} sample {full * 1000:6.0f} ms · Live plays {min(ns) * 1000:6.0f}–{max(ns) * 1000:6.0f} ms · {len(ns)} hits')
    y = buf[:length + SR // 2]
    peak = 20 * math.log10(np.abs(y).max() + 1e-12)
    print(f'{len(y) / SR:.1f} s, peak {peak:+.1f} dBFS' + ("  (the Set's Limiter would be working here)" if peak > 0 else ''))
    _write(out, y); print('wrote', out)

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
