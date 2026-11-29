"""tour.py — the A/B tour: at each of four states, two seconds of the Hodgkin-Huxley crowd,
then two of the Stage-4 crowd dressed as it, loudness matched; then the single neurons again
with everything below 2 kHz taken away, which is the only place they differ. Writes
hh-vs-stage4-tour.wav (48 kHz stereo) and .m4a, and tour.json, measured on the saved file."""
import json, subprocess, numpy as np, wave
SR = 44100
STATES = [("one neuron", "hh-1-0", "s4-1-0"), ("scattered crowd, no coupling", "hh-32-0", "s4-32-0"),
          ("pulling in, at the edge of the lock", "hh-32-30", "s4-32-0.6"), ("locked", "hh-32-50", "s4-32-0.9")]

def clip(name, hp=None):
    y = np.load(f"sweep/{name}.npy").astype(float)[int(0.8 * SR):int(2.8 * SR)]
    y = y - y.mean()
    y = y / (np.sqrt(np.mean(y ** 2)) + 1e-12)
    if hp:  # after the level match, keep only what lies above hp Hz: what is left is each one's own top
        Y = np.fft.rfft(y); f = np.fft.rfftfreq(len(y), 1 / SR); Y[f < hp] = 0; y = np.fft.irfft(Y, len(y)) * 8.0
    n = len(y); r = np.ones(n); a, b = int(0.002 * SR), int(0.012 * SR)
    r[:a] = np.linspace(0, 1, a); r[-b:] = np.linspace(1, 0, b)
    return y * r

gap = np.zeros(int(0.35 * SR)); parts, marks, t = [], [], 0.0
def put(y, label):
    global t
    marks.append(dict(start_s=round(t, 2), what=label)); parts.extend([y, gap]); t += (len(y) + len(gap)) / SR
for title, a, b in STATES:
    put(clip(a), f"{title}: Hodgkin-Huxley"); put(clip(b), f"{title}: Stage-4 dressed as it")
put(clip("hh-1-0", 2000), "one neuron, only what lies above 2 kHz, raised 18 dB: Hodgkin-Huxley")
put(clip("s4-1-0", 2000), "one neuron, only what lies above 2 kHz, raised 18 dB: Stage-4")
y = np.concatenate(parts) * 0.1
open("/tmp/apo_tour.raw", "wb").write(y.astype(np.float32).tobytes())
out = "hh-vs-stage4-tour.wav"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "/tmp/apo_tour.raw",
                "-af", "loudnorm=I=-16:TP=-1.5:LRA=20:linear=true,aresample=48000", "-ac", "2", "-c:a", "pcm_s24le", out], check=True)
m = subprocess.run(["ffmpeg", "-nostats", "-i", out, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
I = float(m.split("Integrated loudness:")[1].split("I:")[1].split("LUFS")[0]); P = float(m.split("True peak:")[1].split("Peak:")[1].split("dBFS")[0])
subprocess.run(["afconvert", "-f", "m4af", "-d", "aac", "-b", "160000", out, out.replace(".wav", ".m4a")], check=True)
w = wave.open(out); dur = w.getnframes() / w.getframerate()
json.dump(dict(file=out, seconds=round(dur, 2), lufs=I, true_peak_dbtp=P, rate=w.getframerate(), channels=w.getnchannels(),
               sections=marks, heard_by="nobody yet"), open("tour.json", "w"), indent=1)
print(I, P, dur)
