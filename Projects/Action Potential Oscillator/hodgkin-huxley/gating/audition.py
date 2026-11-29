"""audition.py — the squid, Stage 4, and Stage 4 gated, side by side. At three states (one
neuron, a scattered crowd, a locked crowd) two seconds each of Hodgkin-Huxley, Stage 4 at
Gating 0, Stage 4 at Gating 1, loudness matched; then the single neurons again with
everything below 2 kHz taken away, where the gating works. Run measure.py first. Writes
squid-stage4-gated.wav (48 kHz stereo), .m4a, and audition.json."""
import json, subprocess, wave, numpy as np
SR = 44100
H = "../sweep/"; G = "/tmp/apo_gating/"
STATES = [("one neuron", H + "hh-1-0", G + "1-0-0", G + "1-0-1"),
          ("scattered crowd", H + "hh-32-0", G + "32-0-0", G + "32-0-1"),
          ("locked crowd", H + "hh-32-50", G + "32-0.9-0", G + "32-0.9-1")]

def clip(name, hp=None):
    y = np.load(name + ".npy").astype(float)[int(0.8 * SR):int(2.8 * SR)]
    y = y - y.mean(); y = y / (np.sqrt(np.mean(y ** 2)) + 1e-12)
    if hp:
        Y = np.fft.rfft(y); f = np.fft.rfftfreq(len(y), 1 / SR); Y[f < hp] = 0; y = np.fft.irfft(Y, len(y)) * 8.0
    r = np.ones(len(y)); a, b = int(0.002 * SR), int(0.012 * SR)
    r[:a] = np.linspace(0, 1, a); r[-b:] = np.linspace(1, 0, b)
    return y * r

gap = np.zeros(int(0.35 * SR)); parts, marks, t = [], [], 0.0
def put(y, label):
    global t
    marks.append(dict(start_s=round(t, 2), what=label)); parts.extend([y, gap]); t += (len(y) + len(gap)) / SR
for title, hh, g0, g1 in STATES:
    put(clip(hh), f"{title}: Hodgkin-Huxley"); put(clip(g0), f"{title}: Stage 4, Gating 0"); put(clip(g1), f"{title}: Stage 4, Gating 1")
for nm, lab in ((STATES[0][1], "Hodgkin-Huxley"), (STATES[0][2], "Stage 4, Gating 0"), (STATES[0][3], "Stage 4, Gating 1")):
    put(clip(nm, 2000), f"one neuron, only what lies above 2 kHz, raised 18 dB: {lab}")
y = np.concatenate(parts) * 0.1
open("/tmp/apo_gaud.raw", "wb").write(y.astype(np.float32).tobytes())
out = "squid-stage4-gated.wav"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "/tmp/apo_gaud.raw",
                "-af", "loudnorm=I=-16:TP=-1.5:LRA=20:linear=true,aresample=48000", "-ac", "2", "-c:a", "pcm_s24le", out], check=True)
m = subprocess.run(["ffmpeg", "-nostats", "-i", out, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
I = float(m.split("Integrated loudness:")[1].split("I:")[1].split("LUFS")[0]); P = float(m.split("True peak:")[1].split("Peak:")[1].split("dBFS")[0])
subprocess.run(["afconvert", "-f", "m4af", "-d", "aac", "-b", "160000", out, out.replace(".wav", ".m4a")], check=True)
w = wave.open(out); dur = w.getnframes() / w.getframerate()
json.dump(dict(file=out, seconds=round(dur, 2), lufs=I, true_peak_dbtp=P, sections=marks, heard_by="nobody yet"), open("audition.json", "w"), indent=1)
print(I, P, dur)
