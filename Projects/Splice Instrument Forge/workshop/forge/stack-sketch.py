# stack-sketch -- a rough bounce of a stack recipe's Arrangement, so a Set can be heard before Live opens it.
# The kit's sketch-render.py, for stacks. It follows forge-session.mjs's own rules: each layer warped from its native bpm to
# the Set's, keyed layers moved to the Set's key by the shortest road (relative major and minor as one, the vocal never moved),
# each track at its ground (foreground -4, middleground -8, background -12, or the layer's own db), clip gain 0 dB, and each
# scene laid as a section of `bars` (8 unless named) with every loop restarting at the section's start, as the Set lays them.
# Not Live's sound: rubberband stands in for Live's Beats and Complex warping, there is no master limiter, and only the
# main take plays (the alternates are take lanes in the Set). Peaks over -1 dBFS are scaled down and the scale is printed.
# A layer that names a forge Set (move eight) is a MIDI track in the Set: its part is bounced from the built .als by
# kit-sketch.py (a Drum Rack) or instrument-sketch.py (a Sampler), along the Arrangement, and mixed in before the scaling.
#   python3 stack-sketch.py <stack.json> <out.wav>
import json, re, sys, os, subprocess, tempfile, numpy as np
# audio in and out through ffmpeg (soundfile is not installed on this Mac): float32, stereo, 44.1 kHz
def read(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-f', 'f32le', '-ac', '2', '-ar', '44100', '-'], check=True, capture_output=True).stdout, np.float32).reshape(-1, 2).astype(np.float64)
def write(f, a, codec='pcm_s24le'): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '2', '-ar', '44100', '-i', '-', '-c:a', codec, f], input=a.astype(np.float32).tobytes(), check=True)
stack = json.load(open(sys.argv[1])); here = os.path.dirname(os.path.abspath(sys.argv[1])); SR = 44100; T = stack['tempo']
PC = {'c': 0, 'c#': 1, 'db': 1, 'd': 2, 'd#': 3, 'eb': 3, 'e': 4, 'f': 5, 'f#': 6, 'gb': 6, 'g': 7, 'g#': 8, 'ab': 8, 'a': 9, 'a#': 10, 'bb': 10, 'b': 11}
def parse_key(k):
    m = re.match(r'^([a-g][#b]?)\s*(min|minor|m\b|maj|major)?', str(k or '').strip().lower())
    if not m or m[1] not in PC: return None
    return {'pc': PC[m[1]], 'mode': None if not m[2] else ('major' if 'maj' in m[2] else 'minor')}
def semitones_to(f, t):
    root = lambda k: k['pc'] if k['mode'] == 'minor' else (k['pc'] + 9) % 12
    both = f['mode'] and t['mode'] and f['mode'] != t['mode']
    d = ((root(t) if both else t['pc']) - (root(f) if both else f['pc'])) % 12
    return d - 12 if d > 6 else d
def ground_db(l):
    if l.get('db') is not None: return l['db']
    g = l.get('ground'); r = l['role'].lower()
    if not g: g = 'foreground' if re.search(r'drum|kick|beat|groove|bass|sub|808', r) else 'middleground' if re.search(r'voc|vox|lead|hook|melod|synth|keys|chord|guitar|piano', r) else 'background'
    return {'foreground': -4, 'middleground': -8, 'background': -12}[g]
target = parse_key(stack.get('key')); report = []
def warped(l):
    """the layer's loop at the Set's tempo and key, as one cycle of its own length in beats"""
    a = read(os.path.join(here, l['file'])); sr = SR; bpm = l.get('bpm') or T; beats = max(1, round(len(a) / sr * bpm / 60))
    k = parse_key(l.get('key')); vocal = bool(re.search(r'voc|vox', l['role'].lower()))
    st = semitones_to(k, target) if (k and target and not vocal) else 0
    drums = bool(re.search(r'drum|beat|groove|perc', l['role'].lower()))
    want = int(round(beats * 60 / T * SR))
    with tempfile.TemporaryDirectory() as d:
        i, o = os.path.join(d, 'i.wav'), os.path.join(d, 'o.wav'); write(i, a, 'pcm_f32le')
        cmd = ['rubberband', '-q', '-D', str(want / SR), '-p', str(st), '--crisp', '6' if drums else '4']
        subprocess.run(cmd + [i, o], check=True, capture_output=True)
        b = read(o)
    b = np.pad(b, ((0, max(0, want - len(b))), (0, 0)))[:want]
    report.append(f"{l['role']:<20} {beats:>3} beats, {'native' if abs(bpm - T) <= 0.5 else f'stretched {bpm}->{T}'}, {'untransposed' if not st else f'{st:+d} st'}, {ground_db(l)} dB")
    return b * 10 ** (ground_db(l) / 20)
loops = {l['role']: warped(l) for l in stack['layers'] if not l.get('set')}
bar = 4 * 60 / T; total = sum(sc.get('bars', 8) for sc in stack['scenes']); out = np.zeros((int(total * bar * SR) + SR, 2)); at = 0; marks = []
for sc in stack['scenes']:
    t0 = int(round(at * bar * SR)); n = int(round(sc.get('bars', 8) * bar * SR)); marks.append(f"{sc['name']} @ {at * bar:.1f}s")
    for role in sc['play']:
        if role not in loops: continue   # a MIDI layer: bounced from the Set below
        lp = loops[role]; reps = -(-n // len(lp)); out[t0:t0 + n] += np.tile(lp, (reps, 1))[:n]
    at += sc.get('bars', 8)
if any(l.get('set') for l in stack['layers']):
    als = os.path.join(here, stack['name'] + '.als'); tools = os.path.dirname(os.path.abspath(__file__))
    for tool in (os.path.join(tools, '..', 'move-3-drum-rack', 'kit-sketch.py'), os.path.join(tools, 'instrument-sketch.py')):
        with tempfile.TemporaryDirectory() as d:
            o = os.path.join(d, 'm.wav'); r = subprocess.run([sys.executable, tool, als, o], capture_output=True, text=True, check=True)
            heads = [x for x in r.stdout.splitlines() if not x.startswith(' ') and ('pads' in x or 'zones' in x)]
            if not os.path.exists(o) or not heads: continue
            m = read(o)[:len(out)]; out[:len(m)] += m; report.extend('MIDI ' + h for h in heads)
peak = np.abs(out).max(); scale = min(1.0, 0.891 / peak) if peak else 1.0; out *= scale
write(sys.argv[2], out)
print('\n'.join(report)); print('sections:', ' | '.join(marks))
print(f"wrote {sys.argv[2]}, {len(out) / SR:.1f} s, raw peak {20 * np.log10(peak):+.1f} dBFS, scaled {20 * np.log10(scale):+.1f} dB to sit at -1 dBFS" if scale < 1 else f"wrote {sys.argv[2]}, {len(out) / SR:.1f} s, peak {20 * np.log10(peak):+.1f} dBFS, unscaled")
