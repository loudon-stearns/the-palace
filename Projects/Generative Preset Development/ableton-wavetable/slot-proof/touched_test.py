"""Second test: a designer who routes a source has usually also set that source up.

For each preset, mark which modulators differ from the factory init (Env 2, Env 3,
LFO 1, LFO 2: any of their own parameters moved off the init value; an LFO whose
Shape_Amount is 0 is silent). Then for each slot, among presets that route it, what share
have each modulator 'touched'. The slot that is LFO 1 should show LFO 1 touched in
nearly every preset that uses it. Run: python3 touched_test.py -> touched_test.json
"""
import glob, gzip, re, json, collections
ROOT = "/Applications/Ableton Live 12 Suite.app/Contents/App-Resources/Core Library"
files = sorted(glob.glob(ROOT + "/Devices/Instruments/Wavetable/**/*.adv", recursive=True))
init = gzip.open(ROOT + "/Defaults/Instruments/Wavetable.adv").read().decode()
blk = re.compile(r'<ModulationConnectionsForInstrumentVector Id="\d+" TargetId="([^"]+)">(.*?)</ModulationConnectionsForInstrumentVector>', re.S)
amt = re.compile(r'<ModulationAmounts\.(\d+) Value="([^"]+)"')
MODS = {"AmpEnv": "Voice_Modulators_AmpEnvelope_", "Env2": "Voice_Modulators_Envelope2_",
        "Env3": "Voice_Modulators_Envelope3_", "LFO1": "Voice_Modulators_Lfo1_", "LFO2": "Voice_Modulators_Lfo2_"}
def params(x, prefix):
    out = {}
    for name in set(re.findall(r'<(' + prefix + r'[A-Za-z_]+)>', x)):
        m = re.search(r'<' + name + r'>.*?<Manual Value="([^"]+)"', x, re.S)
        if m: out[name] = m.group(1)
    return out
base = {k: params(init, p) for k, p in MODS.items()}
def touched(x):
    t = {}
    for k, p in MODS.items():
        cur = params(x, p)
        t[k] = any(cur.get(n) != v for n, v in base[k].items())
        if k.startswith("LFO"):
            a = cur.get(p + "Shape_Amount")
            if a is not None and float(a) == 0: t[k] = False
    return t
rows = collections.defaultdict(lambda: collections.Counter()); used = collections.Counter(); n = 0
for f in files:
    x = gzip.open(f).read().decode("utf-8", "replace"); n += 1
    t = touched(x); slots = set()
    for tid, body in blk.findall(x):
        for s, v in amt.findall(body):
            if abs(float(v)) > 1e-9: slots.add(int(s))
    for s in slots:
        used[s] += 1
        for k, on in t.items(): rows[s][k] += on
    used["_all"] += 1
    for k, on in t.items(): rows["_all"][k] += on
out = {"presets": n, "share_of_presets_using_slot_with_modulator_set_up":
       {str(s): {k: round(rows[s][k] / used[s], 2) for k in MODS} | {"n": used[s]} for s in list(range(13)) + ["_all"]}}
json.dump(out, open("touched_test.json", "w"), indent=1)
print("slot   n   " + "  ".join("%6s" % k for k in MODS))
for s, r in out["share_of_presets_using_slot_with_modulator_set_up"].items():
    print("%4s %4d  " % (s, r["n"]) + "  ".join("%6.2f" % r[k] for k in MODS))
