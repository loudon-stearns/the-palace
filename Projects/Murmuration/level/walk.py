"""One voice walks Murmuration's field at 110 Hz, round the four edges and across the middle,
three ways: as the instrument is now, with the Gram gain, and with the saw turned over plus the gain.
Writes level_walk.wav (the three walks in a row, one scale, 1 s apart) and walk.json (power per 50 ms)."""
import json, math, wave, numpy as np, gram as g
SR, F0, SEG = 44100, 110.0, 4.0
route = [(0,0),(1,0),(1,1),(0,1),(0,0),(1,1)]   # sine→saw→bell→square→sine, then the diagonal through the centre
names = ["sine→saw", "saw→bell", "bell→square", "square→sine", "sine→bell, through the centre"]
def walk(C, level):
    G = C @ C.T / g.L; P = np.diag(G)
    n = int(SEG*SR); out = []; uv = []
    for (a, b) in zip(route[:-1], route[1:]):
        s = np.arange(n) / n
        u = a[0] + s*(b[0]-a[0]); v = a[1] + s*(b[1]-a[1])
        w = np.stack([(1-u)*(1-v), u*(1-v), (1-u)*v, u*v])
        ph = (np.arange(n) * F0 / SR) % 1.0; idx = (ph * g.L).astype(int)
        x = (w * C[:, idx]).sum(0)
        if level: x = x * np.sqrt((w*P[:,None]).sum(0) / np.einsum('in,ij,jn->n', w, G, w))
        out.append(x); uv.append(np.stack([u, v]))
    return np.concatenate(out), np.concatenate(uv, 1)
flip = np.array([1,-1,1,1])[:,None]
takes = {"now": walk(g.C, False), "gram": walk(g.C, True), "flip+gram": walk(g.C*flip, True)}
def pw(x, hop=2205): return [round(10*math.log10(np.mean(x[i:i+hop]**2)+1e-12), 2) for i in range(0, len(x)-hop+1, hop)]
res = {k: {"power_db_50ms": pw(x), "swing_db": None} for k, (x, _) in takes.items()}
for k in res:
    p = np.array(res[k]["power_db_50ms"]); res[k]["min_db"], res[k]["max_db"] = float(p.min()), float(p.max())
    # the target: the straight line in power between the ends (Σ wᵢPᵢ); the error against it
    x, uv = takes[k]; C = g.C*flip if k == "flip+gram" else g.C; P = np.diag(C @ C.T / g.L)
    u, v = uv; w = np.stack([(1-u)*(1-v), u*(1-v), (1-u)*v, u*v]); tgt = (w*P[:,None]).sum(0)
    hop = 2205; err = [10*math.log10(np.mean(x[i:i+hop]**2)/np.mean(tgt[i:i+hop])) for i in range(0, len(x)-hop+1, hop)]
    res[k]["worst_below_line_db"] = round(min(err), 2); res[k]["worst_above_line_db"] = round(max(err), 2)
    res[k]["peak"] = round(float(np.abs(x).max()), 3)
    del res[k]["swing_db"]
res["route"] = names; res["seconds_per_leg"] = SEG; res["level_means"] = "power (mean square), not loudness as the ear weighs it"
json.dump(res, open("walk.json", "w"), indent=1)
gap = np.zeros(SR); allx = np.concatenate([np.concatenate([x, gap]) for x, _ in takes.values()])
sc = 0.5 / np.abs(allx).max(); fade = np.minimum(1, np.minimum(np.arange(len(allx)), np.arange(len(allx))[::-1]) / 441)
pcm = (allx*sc*fade*32767).astype('<i2')
with wave.open("level_walk.wav", "wb") as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes(pcm.tobytes())
for k in takes: print(k, {q: res[k][q] for q in ("min_db","max_db","worst_below_line_db","worst_above_line_db","peak")})
np.savez("walk.npz", **{k.replace('+','_'): np.array(res[k]["power_db_50ms"]) for k in takes})
