"""crossover.py — where does Gating stop helping? A lone neuron at A2, spike length swept finely
at 44.1, 48 and 96 kHz, so the eased rise gets from 1 to 30 samples. Prints the cut above 4 kHz
(Gating 0 minus Gating 1, dB re total) against the rise's length in samples. Writes crossover.json."""
import json, os, subprocess, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); rows = []
for sr in (44100, 48000, 96000):
    for spike in np.round(np.geomspace(0.1, 2.0, 16), 3):
        hf = []
        for g in (0, 1):
            out = f"/tmp/apo_x_{sr}_{spike}_{g}.f32"
            subprocess.run([os.path.join(HERE, "render"), "45", str(spike), "0", str(g), str(sr), "2", out], capture_output=True, check=True)
            y = np.fromfile(out, np.float32)[sr:].astype(float); y -= y.mean()
            s = np.abs(np.fft.rfft(y * np.hanning(len(y)))) ** 2; fr = np.fft.rfftfreq(len(y), 1 / sr)
            hf.append(10 * np.log10(s[fr >= 4000].sum() / s.sum()))
        rs = max(1.0, spike * 1e-3 * sr * 0.3)
        rows.append(dict(sr=sr, spike_ms=float(spike), rise_samples=round(rs, 2), cut_4k=round(hf[0] - hf[1], 2)))
        print(sr, spike, round(rs, 1), round(hf[0] - hf[1], 2))
json.dump(rows, open(os.path.join(HERE, "crossover.json"), "w"), indent=1)
