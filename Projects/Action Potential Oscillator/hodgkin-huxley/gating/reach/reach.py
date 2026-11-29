"""reach.py — how far does Gating reach? The installed engine (render.cpp, src/Algorithm.h)
at six notes (A1 to A6) and seven spike lengths, a lone neuron and the default crowd of 32,
Gating 0 and 1, every other knob at its default, 48 kHz. Measured on the last second:
  cut_4k   — how much quieter Gating 1 is than Gating 0 above 4 kHz, dB re each one's total
  alias    — energy away from the note's harmonics (the folded-back fizz), dB re total
  centroid — brightness, Hz
  overshoot — the gated voltage's highest point over the spike peak (0 means none)
Writes reach.json."""
import json, os, subprocess, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); SR = 48000
NOTES = [33, 45, 57, 69, 81, 93]; SPIKES = [0.1, 0.2, 0.3, 0.5, 1.0, 2.0, 5.0]; SIZES = [(0, 1), (3, 32)]

def render(note, spike, size, g):
    out = f"/tmp/apo_reach_{note}_{spike}_{size}_{g}.f32"
    r = subprocess.run([os.path.join(HERE, "render"), str(note), str(spike), str(size), str(g), str(SR), "2", out],
                       capture_output=True, text=True, check=True)
    wmax, peak = map(float, r.stdout.split())
    return np.fromfile(out, np.float32)[SR:].astype(float), wmax - peak

def measure(y, f0):
    y = y - y.mean(); spec = np.abs(np.fft.rfft(y * np.hanning(len(y)))) ** 2
    fr = np.fft.rfftfreq(len(y), 1 / SR); tot = spec.sum() + 1e-30
    hf = 10 * np.log10(spec[fr >= 4000].sum() / tot + 1e-20)
    # the note's harmonics: refine f0 by the harmonic sum near the nominal pitch
    cands = f0 * (1 + np.linspace(-0.03, 0.03, 601))
    def hsum(c):
        k = np.arange(1, int(min(20, 20000 / c)) + 1); idx = np.round(k * c).astype(int)
        return spec[idx[idx < len(spec)]].sum()
    best = max(cands, key=hsum)
    d = np.abs(fr / best - np.round(fr / best)) * best      # Hz to the nearest harmonic
    al = 10 * np.log10(spec[(d > 6) & (fr > best / 2)].sum() / tot + 1e-20)
    return hf, al, float((fr * spec).sum() / tot), float(best)

rows = []
for size, n in SIZES:
    for note in NOTES:
        f0 = 440 * 2 ** ((note - 69) / 12)
        for spike in SPIKES:
            r = dict(crowd=n, note=note, f0=round(f0, 1), spike_ms=spike)
            for g in (0, 1):
                y, over = render(note, spike, size, g)
                hf, al, cent, fm = measure(y, f0)
                r.update({f"hf_{g}": round(hf, 1), f"alias_{g}": round(al, 1), f"centroid_{g}": round(cent), f"f0_measured_{g}": round(fm, 1), f"overshoot_{g}": round(over, 5)})
            r["cut_4k"] = round(r["hf_0"] - r["hf_1"], 1); r["alias_cut"] = round(r["alias_0"] - r["alias_1"], 1)
            # samples the eased rise gets: the rise share of the spike (Algorithm.h's riseS)
            r["rise_samples"] = round(max(1.0, spike * 1e-3 * SR * 0.3), 1)
            rows.append(r); print(n, note, spike, r["rise_samples"], r["cut_4k"], r["alias_0"], r["alias_1"], r["centroid_0"], r["centroid_1"], r["overshoot_1"], r["f0_measured_0"], r["f0_measured_1"])
json.dump(dict(note="installed engine, every knob at its default but Spike length and Gating, 48 kHz, last 1 s of 2; dB re each render's total",
               rows=rows), open(os.path.join(HERE, "reach.json"), "w"), indent=1)
