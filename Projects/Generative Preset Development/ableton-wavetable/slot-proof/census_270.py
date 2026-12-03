"""Which modulation slot is which source? Read every factory Wavetable preset on this Mac.

Test: a source in Wavetable's Matrix cannot modulate its own parameters (the cell is
greyed out). So for each slot, count how often it is routed to each modulator's own
parameters. The slot that NEVER touches 'LFO 1 *' targets across 800 presets is LFO 1.
Run:  python3 census_270.py   -> census_270.json
"""
import glob, gzip, re, json, collections
files = sorted(glob.glob("/Applications/Ableton Live 12 Suite.app/Contents/App-Resources/Core Library/Devices/Instruments/Wavetable/**/*.adv", recursive=True))
blk = re.compile(r'<ModulationConnectionsForInstrumentVector Id="\d+" TargetId="([^"]+)">(.*?)</ModulationConnectionsForInstrumentVector>', re.S)
amt = re.compile(r'<ModulationAmounts\.(\d+) Value="([^"]+)"')
OWNERS = {"AmpEnv": "Voice_Modulators_AmpEnvelope", "Env2": "Voice_Modulators_Envelope2",
          "Env3": "Voice_Modulators_Envelope3", "LFO1": "Voice_Modulators_Lfo1", "LFO2": "Voice_Modulators_Lfo2"}
own = collections.defaultdict(lambda: collections.Counter())   # slot -> owner -> routings
use = collections.Counter(); amp_target = collections.Counter(); n = 0; nslots = set()
for f in files:
    try: x = gzip.open(f).read().decode("utf-8", "replace")
    except Exception: continue
    if "Voice_Modulators_Lfo1" not in x: continue
    n += 1; seen = set()
    for tid, body in blk.findall(x):
        for s, v in amt.findall(body):
            s = int(s); nslots.add(s)
            if abs(float(v)) < 1e-9: continue
            seen.add(s)
            for k, p in OWNERS.items():
                if tid.startswith(p): own[s][k] += 1
            if tid == "Voice_Global_AmpModulation": amp_target[s] += 1
    for s in seen: use[s] += 1
out = {"presets": n, "slots_seen": sorted(nslots),
       "presets_using_slot": {s: use[s] for s in sorted(use)},
       "routed_to_a_modulators_own_params": {s: dict(own[s]) for s in sorted(nslots)},
       "routed_to_amp": {s: amp_target[s] for s in sorted(amp_target)}}
json.dump(out, open("census_270.json", "w"), indent=1)
print(json.dumps(out, indent=1))
