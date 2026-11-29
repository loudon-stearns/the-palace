"""scaled.py — the same renders as crossover.py, measured above a cutoff that moves with the
spike: 4 kHz for a 1 ms spike, 16 kHz for a quarter-millisecond one (4 kHz × 1 ms / spike),
held below 90 % of Nyquist. Also the band just under it, where the spike's own body sits.
Run crossover.py first (it leaves the renders in /tmp). Writes scaled.json."""
import json, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); rows = []
for x in json.load(open(os.path.join(HERE, "crossover.json"))):
    sr, spike = x["sr"], x["spike_ms"]; fc = 4000 / spike
    if fc > 0.9 * sr / 2: continue
    r = dict(sr=sr, spike_ms=spike, cutoff_hz=round(fc))
    for g in (0, 1):
        y = np.fromfile(f"/tmp/apo_x_{sr}_{spike}_{g}.f32", np.float32)[sr:].astype(float); y -= y.mean()
        s = np.abs(np.fft.rfft(y * np.hanning(len(y)))) ** 2; fr = np.fft.rfftfreq(len(y), 1 / sr)
        r[f"above_{g}"] = 10 * np.log10(s[fr >= fc].sum() / s.sum())
        r[f"body_{g}"] = 10 * np.log10(s[(fr >= fc / 4) & (fr < fc)].sum() / s.sum())
    r["cut_above"] = round(r.pop("above_0") - r.pop("above_1"), 1); r["cut_body"] = round(r.pop("body_0") - r.pop("body_1"), 1)
    rows.append(r); print(sr, spike, r["cutoff_hz"], r["cut_above"], r["cut_body"])
json.dump(rows, open(os.path.join(HERE, "scaled.json"), "w"), indent=1)
