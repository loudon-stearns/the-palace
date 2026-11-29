#!/usr/bin/env python3
"""Synth Templates — the second card, Pluck Bass, made into real presets on Vital and Serum 2, rendered and set beside the reference.

usage: ~/.venvs/palace-vital/bin/python on-plugins.py pluck-bass [--fit]
  needs the palace-vital venv (as on-vital.py and on-serum.py) and both plug-ins in /Library/Audio/Plug-Ins/VST3.
  writes proofs/<date>-pluck-bass/: Pluck Bass (Synth Templates).vital and .SerumPreset, pluck-bass-<synth>.wav,
  pluck-bass-compare.png (both synths against the reference), pluck-bass-compare.json, pluck-bass-pattern.mid

The house bass scripts (on-vital.py, on-serum.py) stay as they were, so their proofs still rebuild; this one borrows their
units, state codec, contour and compare by import. What the pluck bass adds is velocity: in the site's voice a note's filter
envelope opens 1.05 + 0.035 x velocity octaves above the resting cutoff ('generous' 3.5 oct, plus 'generous' 3.5 x (vel/100 - 0.7)),
and its level is 0.4 + 0.006 x velocity of full, so velocity 120 against 60 is 2.1 octaves brighter and 3.4 dB louder.
  Vital:   Env 2 -> Filter 1 cutoff (the floor), velocity -> that modulation's amount (the rise), Velocity Track for the level.
  Serum 2: two matrix slots on Filter 1 Freq, Env 2 alone (the floor) and Env 2 with velocity as its aux (the rise), and a third,
           velocity -> Osc A level. Code 16 is velocity: of the aux codes swept on 2026-11-29 only 16 made the onset brighter
           with velocity (122 Hz centroid at velocity 30, 177 Hz at 120, a held note); 0 is no aux.
Each saw restarts on every note with its jump at the half cycle, falling, as the reference's Web Audio saw does (Vital
osc_1_phase 0 with random phase off; Serum 2 a_phase 0 deg with a_rand_phase 0, its default being 100 % random). Measured on
2026-11-29: the reference's first step falls at 7.8 ms on C2, Vital's at 7.7, Serum's at 7.7.
Keytracking is left out on both: the reference tracks the cutoff at half (centred on C4) and Serum 2 has no keytrack knob, only a
matrix route. The cutoff is set where the reference's sits at C2, 150 Hz; across the line's G1 to Eb2 that is at most 2.5
semitones off.
--fit sweeps on each synth, in order: the level's velocity (to the reference's hard-minus-soft dB), then the filter envelope's
decay, floor and rise (to each note's flash, the share of its first 20 ms above 600 Hz), then the amp's decay = release (to the loudness
line). Start points, finished by ear.
"""
import sys, json, math, copy, datetime, pathlib, importlib.util
import numpy as np, yaml, mido, pedalboard
from scipy.io import wavfile
from scipy.signal import butter, sosfilt
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = pathlib.Path(__file__).parent
SR = 48000
CARD = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else "pluck-bass"
FIT = "--fit" in sys.argv
OUT = HERE / "proofs" / f"{datetime.date.today().isoformat()}-{CARD}"
NAME = "Pluck Bass (Synth Templates)"


def borrow(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


ov = borrow("on_vital", "on-vital.py")
os_ = borrow("on_serum", "on-serum.py")
vh = ov.vh
contour, compare, feats, read = ov.contour, ov.compare, ov.feats, ov.read


# ---- the schedule: the site voice's mono line (playDemo's last branch) ---------------------------------------------------
NOTE = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}


def midi(n):
    s = 12 * (int(n[-1]) + 1) + NOTE[n[0]]; return s + (1 if "#" in n else -1 if n[1:2] == "b" else 0)


def schedule(card):
    """one note per eighth, each held to 10 ms before the next (the voice's noteOff(prev, t - 0.01)); the last 0.95 of an eighth"""
    r = card["render"]; unit = 60 / r["tempo"] / 2; t0 = 0.05; ns = [midi(n) for n in r["note"]]; vs = r["velocity"]
    out = []
    for i, (n, v) in enumerate(zip(ns, vs)):
        on = t0 + i * unit; off = on + unit - 0.01 if i < len(ns) - 1 else on + unit * 0.95
        out.append((on, off, n, v))
    return out


def render(plugin, notes, dur=2.5):
    lead = 0.5; msgs = []
    for on, off, n, v in notes:
        msgs.append(mido.Message("note_on", note=n, velocity=v, time=on + lead))
        msgs.append(mido.Message("note_off", note=n, velocity=0, time=off + lead))
    plugin.reset()
    return plugin(msgs, duration=dur + lead, sample_rate=SR, num_channels=2)[:, int(lead * SR):]


HP = butter(4, 600, "highpass", fs=SR, output="sos")


def per_note(x, notes):
    """each note's flash and level. The flash is the share of the note's first 20 ms that lies above 600 Hz, in dB: the take
    high-passed at 600 Hz over the whole file, against the take, both summed square over the window with no taper. It rises with how
    far the filter opens. (A centroid over a few ms of a 65 Hz saw is mostly window leakage, and a tapered 20 ms window erased the
    saw's jump when a G1 cycle put it on the edges, 2026-11-29.) The level is the peak, in dB, over the first 120 ms."""
    m = x.mean(axis=0); h = sosfilt(HP, m); rows = []
    for on, off, n, v in notes:
        a, b = int(on * SR), int((on + 0.02) * SR)
        c = 10 * math.log10((h[a:b] ** 2).sum() / ((m[a:b] ** 2).sum() + 1e-12) + 1e-9)
        pk = float(np.abs(m[a:int((on + 0.12) * SR)]).max())
        rows.append((round(c, 2), round(20 * math.log10(pk + 1e-9), 2), v))
    return rows


def touch(rows):
    """what velocity does, in two numbers: hard notes over soft ones, in dB of flash and in dB of level"""
    hard = [r for r in rows if r[2] >= 100]; soft = [r for r in rows if r[2] < 80]
    b = np.mean([r[0] for r in hard]) - np.mean([r[0] for r in soft]); l = np.mean([r[1] for r in hard]) - np.mean([r[1] for r in soft])
    return round(float(b), 3), round(float(l), 2)


def score(ref, x, notes, rref):
    """brightness line (oct RMS); each note's flash against the reference's (dB RMS); loudness line (dB RMS)"""
    e = compare(ref, x); rx = per_note(x, notes)
    flash = math.sqrt(np.mean([(a[0] - b[0]) ** 2 for a, b in zip(rx, rref)]))
    return {"brightness_oct": round(e[0], 3), "flash_db": round(flash, 2), "loudness_db": round(e[1], 2), "touch": touch(rx)}


# ---- Vital --------------------------------------------------------------------------------------------------------------
def vital_preset(base, voc, k):
    s = copy.deepcopy(base["settings"]); tpl = s["wavetables"][0]; q = ov.quart; T = lambda w: float(voc["time"][w])
    s.update({
        "polyphony": 1.0, "legato": 0.0, "portamento_time": -10.0, "velocity_track": k["veltrack"],
        "osc_1_on": 1.0, "osc_1_level": 0.7071, "osc_1_destination": 0.0, "osc_1_wave_frame": 0.0,
        "osc_1_unison_voices": 1.0, "osc_1_random_phase": 0.0, "osc_1_phase": k["phase"], "osc_1_stereo_spread": 0.0,
        "osc_2_on": 0.0, "osc_3_on": 0.0,
        "filter_1_on": 1.0, "filter_1_model": 0.0, "filter_1_style": 1.0, "filter_1_blend": 0.0,     # Analog, 24 dB, low pass
        "filter_1_cutoff": ov.st(150.0), "filter_1_resonance": k["res"], "filter_1_keytrack": 0.0,
        "env_1_attack": q(T("instant")), "env_1_decay": q(k["adecay"]), "env_1_sustain": 0.0, "env_1_release": q(k["adecay"]),
        "env_2_attack": q(T("instant")), "env_2_decay": q(k["fdecay"]), "env_2_sustain": 0.0, "env_2_release": q(k["fdecay"]),
    })
    s["wavetables"][0] = ov.wavetable("Saw", lambda p: 1.0 - 2.0 * p, tpl)
    mods = [{"source": "", "destination": ""} for _ in range(len(s["modulations"]))]
    mods[0] = {"source": "env_2", "destination": "filter_1_cutoff"}
    mods[1] = {"source": "velocity", "destination": "modulation_1_amount"}
    s["modulations"] = mods
    s["modulation_1_amount"] = k["floor_oct"] * 12 / ov.CUT_RANGE; s["modulation_1_bipolar"] = 0.0
    s["modulation_2_amount"] = k["vel"]; s["modulation_2_bipolar"] = 0.0
    p = {kk: v for kk, v in base.items() if kk != "settings"}
    p.update({"preset_name": NAME, "author": "Synth Templates", "preset_style": "Bass", "settings": s,
              "comments": "The pluck bass card's Vital rows. Saw into a 24 dB analog low pass at 150 Hz, a little resonance; Env 2 plucks the cutoff "
                          "in a few tens of milliseconds and velocity sets how far (velocity -> the Env 2 route's amount); the amp is plucked too, "
                          "no sustain, and Velocity Track makes hard notes louder; mono. Compare it against the card's reference render."})
    return p


# ---- Serum 2 ------------------------------------------------------------------------------------------------------------
CUT = {"destModuleID": 0, "destModuleParamID": 3, "destModuleParamName": "kParamFreq", "destModuleTypeString": "VoiceFilter"}
OSC_A_LEVEL = {"destModuleID": 0, "destModuleParamID": 1, "destModuleParamName": "kParamVolume", "destModuleTypeString": "Oscillator"}
ENV2, VEL = 3, 16


def serum_slots(plugin, slots):
    meta, ver, obj = os_.xfer_unpack(os_.get_chunk(plugin))
    for i, (src, dest, pct) in enumerate(slots):
        obj[f"ModSlot{i}"] = dict(dest, plainParams={"kParamAmount": float(pct)}, source=list(src))
    os_.put_chunk(plugin, os_.xfer_pack(meta, ver, obj))


def serum_set(s, voc, k):
    # the slots first: writing the state resets every knob to what the state held, so the knobs are set after it
    oct_pct = lambda o: 100 * o / os_.CUT_OCT
    serum_slots(s, [([ENV2, 0], CUT, oct_pct(k["floor_oct"])), ([ENV2, VEL], CUT, oct_pct(k["vel"])), ([VEL, 0], OSC_A_LEVEL, k["velamp"])])
    P = s.parameters; T = lambda w: float(voc["time"][w])
    v = {
        "mono_toggle": 1.0, "legato": 0.0, "porta_time": 0.0,
        "a_enable": 1.0, "a_level": k["alevel"], "a_wt_pos": 0.0, "a_rand_phase": 0.0, "a_phase": k["phase"], "a_unison": 0.0, "a_octave_oct": 0.5,   # Default Shapes frame 1, the saw
        "b_enable": 0.0, "c_enable": 0.0, "noise_enable": 0.0, "sub_enable": 0.0,
        "a_filter_balance": 0.0,
        "filter_1_on": 1.0, "filter_1_type": os_.MG24, "filter_1_freq_hz": os_.hz_raw(150.0), "filter_1_res": k["res"],
        "filter_1_drive": 0.0, "filter_1_wet": 1.0, "filter_2_on": 0.0,
        "env_1_attack": os_.t_raw(T("instant")), "env_1_hold": 0.0, "env_1_decay": os_.t_raw(k["adecay"]),
        "env_1_sustain": 0.0, "env_1_release": os_.t_raw(k["adecay"]),
        "env_2_attack": 0.0, "env_2_hold": 0.0, "env_2_decay": os_.t_raw(k["fdecay"]), "env_2_sustain": 0.0, "env_2_release": os_.t_raw(k["fdecay"]),
    }
    for kk, x in v.items(): P[kk].raw_value = float(x)
    return {kk: P[kk].string_value.strip() for kk in ["mono_toggle", "a_wt_pos", "a_level", "filter_1_type", "filter_1_freq_hz", "filter_1_res",
            "env_1_attack", "env_1_decay", "env_1_sustain", "env_1_release", "env_2_decay", "env_2_sustain", "mod_1_amount", "mod_2_amount", "mod_3_amount"]}


# ---- the fit ------------------------------------------------------------------------------------------------------------
def fit(make, ref, notes, rref, k, level_key, level_grid):
    """coordinate search: the level's velocity, then the pluck (decay x floor x rise), then the amp's decay; returns k and the trail"""
    trail = {}
    want_l = touch(rref)[1]
    g = []
    for lv in level_grid:
        kk = dict(k, **{level_key: lv}); r = touch(per_note(make(kk), notes)); g.append({level_key: lv, "touch": r})
    best = min(g, key=lambda r: abs(r["touch"][1] - want_l)); k = dict(k, **{level_key: best[level_key]}); trail["level"] = g
    g = []
    for fd in k["fdecay_grid"]:
        for fl in k["floor_grid"]:
            for vv in k["vel_grid"]:
                kk = dict(k, fdecay=fd, floor_oct=fl, vel=vv); sc = score(ref, make(kk), notes, rref)
                g.append({"fdecay": fd, "floor_oct": fl, "vel": vv, **sc})
    # the flash first, each note's; the brightness line after it at 3 dB an octave, so the dull body after the flash counts too
    best = min(g, key=lambda r: r["flash_db"] + 3 * r["brightness_oct"]); k = dict(k, fdecay=best["fdecay"], floor_oct=best["floor_oct"], vel=best["vel"])
    trail["pluck"] = g
    g = []
    for ad in [0.0986, 0.12, 0.15, 0.18, 0.22, 0.27]:
        kk = dict(k, adecay=ad); sc = score(ref, make(kk), notes, rref); g.append({"adecay": ad, **sc})
    best = min(g, key=lambda r: r["loudness_db"]); k = dict(k, adecay=best["adecay"]); trail["amp"] = g
    return k, trail


def norm(x):
    pk = float(np.abs(x).max()); return x / pk * 0.89 if pk > 0.89 else x


def write_mid(notes, tempo, path):
    mf = mido.MidiFile(ticks_per_beat=480); tr = mido.MidiTrack(); mf.tracks.append(tr)
    tr.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(tempo))); ev = []
    for on, off, n, v in notes:
        ev += [(on, mido.Message("note_on", note=n, velocity=v)), (off, mido.Message("note_off", note=n, velocity=0))]
    t = 0
    for at, m in sorted(ev, key=lambda e: e[0]):
        tick = round(mido.second2tick(at, 480, mido.bpm2tempo(tempo))); tr.append(m.copy(time=tick - t)); t = tick
    mf.save(path)


def main():
    assert CARD == "pluck-bass", "only the pluck bass is built here so far"
    OUT.mkdir(parents=True, exist_ok=True)
    card = yaml.safe_load(open(HERE / "cards" / f"{CARD}.yaml")); voc = yaml.safe_load(open(HERE / "vocabulary.yaml"))
    ref, rsr = read(HERE / "renders" / f"{CARD}.wav"); assert rsr == SR
    notes = schedule(card); rref = per_note(ref, notes); T = lambda w: float(voc["time"][w])
    side = {"card": CARD, "schedule": notes, "reference": {"per_note": rref, "touch": touch(rref), "features": feats(ref)}, "synths": {}}
    takes = {}

    # Vital
    vp = pedalboard.load_plugin(vh.VST); vbase = vh.current(vp)
    kv = {"phase": 0.0, "veltrack": 0.65, "res": 0.15, "adecay": T("short"), "fdecay": T("fast"), "floor_oct": 1.05, "vel": 0.3,
          "fdecay_grid": [0.025, 0.04, 0.06, 0.1], "floor_grid": [2.0, 4.0, 6.0, 8.0], "vel_grid": [0.0, 0.3, 0.6, 1.0]}
    vmake = lambda k: (vh.load(vp, vital_preset(vbase, voc, k)), render(vp, notes))[1]
    first = score(ref, vmake(kv), notes, rref); trail = None
    if FIT: kv, trail = fit(vmake, ref, notes, rref, kv, "veltrack", [0.0, 0.3, 0.5, 0.65, 0.8, 1.0])
    pv = vital_preset(vbase, voc, kv); vh.load(vp, pv); xv = norm(render(vp, notes))
    json.dump(pv, open(OUT / f"{NAME}.vital", "w"), separators=(",", ":"))
    wavfile.write(OUT / f"{CARD}-vital.wav", SR, (xv.T * 32767).astype(np.int16)); takes["Vital"] = xv
    side["synths"]["vital"] = {"as_mapped": first, "chose": {k: v for k, v in kv.items() if not k.endswith("_grid")}, "fitted": score(ref, xv, notes, rref),
                               "per_note": per_note(xv, notes), "features": feats(xv), "trail": trail}
    print("vital", side["synths"]["vital"]["chose"], side["synths"]["vital"]["fitted"], flush=True)

    # Serum 2
    s = pedalboard.load_plugin(os_.VST, plugin_name=os_.PLUG); os_.MG24 = os_.find_raw(s.parameters["filter_1_type"], "MG Low 24")
    ks = {"phase": 0.0, "alevel": 0.6, "velamp": 30.0, "res": 0.2, "adecay": T("short"), "fdecay": T("fast"), "floor_oct": 1.05, "vel": 4.45,
          "fdecay_grid": [0.0154, 0.025, 0.04, 0.06], "floor_grid": [1.05, 2.0, 4.0, 6.0], "vel_grid": [2.0, 4.45, 6.0, 8.0]}
    def smake(k):
        serum_set(s, voc, k); return render(s, notes)
    first = score(ref, smake(ks), notes, rref); trail = None
    if FIT: ks, trail = fit(smake, ref, notes, rref, ks, "velamp", [0.0, 15.0, 25.0, 35.0, 50.0, 70.0])
    shows = serum_set(s, voc, ks); xs = norm(render(s, notes))
    meta, ver, obj = os_.xfer_unpack(os_.get_chunk(s))
    pmeta = {"fileType": "SerumPreset", "hash": meta.get("hash", ""), "presetAuthor": "Synth Templates",
             "presetDescription": "The pluck bass card's Serum rows: a saw (Default Shapes, frame 1) into MG Low 24 at 150 Hz; Env 2 plucks the cutoff "
                                  "and velocity sets how far (a second Env 2 slot with velocity as its aux); the amp is plucked, no sustain, and velocity "
                                  "raises Osc A's level; mono. Compare it against the card's reference render.",
             "presetName": NAME, "product": "Serum2", "productVersion": meta.get("productVersion", "2"),
             "tags": ["Bass", "Mono", "Pluck"], "url": "https://xferrecords.com/", "vendor": "Xfer Records", "version": 7.0}
    pfile = OUT / f"{NAME}.SerumPreset"; pfile.write_bytes(os_.xfer_pack(pmeta, ver, obj))
    s2 = pedalboard.load_plugin(os_.VST, plugin_name=os_.PLUG); _, _, pobj = os_.xfer_unpack(pfile.read_bytes())
    os_.put_chunk(s2, os_.xfer_pack(meta, ver, pobj)); xb = norm(render(s2, notes))
    back_db = round(20 * math.log10(float(np.sqrt(np.mean((xb - xs) ** 2))) / float(np.sqrt(np.mean(xs ** 2))) + 1e-12), 1)
    wavfile.write(OUT / f"{CARD}-serum.wav", SR, (xs.T * 32767).astype(np.int16)); takes["Serum 2"] = xs
    side["synths"]["serum"] = {"as_mapped": first, "chose": {k: v for k, v in ks.items() if not k.endswith("_grid")}, "as_serum_shows": shows,
                               "fitted": score(ref, xs, notes, rref), "per_note": per_note(xs, notes), "features": feats(xs),
                               "read_back_rms_diff_db": back_db, "trail": trail}
    print("serum", side["synths"]["serum"]["chose"], shows, side["synths"]["serum"]["fitted"], "read back", back_db, flush=True)

    write_mid(notes, card["render"]["tempo"], OUT / f"{CARD}-pattern.mid")
    side["err_units"] = ("brightness: RMS octaves between the centroid lines; flash: RMS dB between each note's share of its first 20 ms above 600 Hz; loudness: RMS dB "
                         "between the level lines (each against its own peak); touch: hard notes (velocity 100+) over soft (under 80), dB of flash "
                         "and dB of peak level")
    json.dump(side, open(OUT / f"{CARD}-compare.json", "w"), indent=1)

    # the picture: brightness and loudness lines, the reference against each synth, and the per-note onset brightness
    fig, ax = plt.subplots(3, 1, figsize=(9, 7.4), dpi=110, sharex=True); fig.patch.set_facecolor("#f0eee5")
    for a in ax: a.set_facecolor("#f7f5ee")
    t, lr, cr = contour(ref.mean(axis=0)); col = {"Vital": "#c8261a", "Serum 2": "#2a5d8f"}
    ax[0].plot(t[lr > -40], cr[lr > -40], ".", ms=2.5, color="#1d1d1b", label="reference (the site's voice)")
    ax[1].plot(t, lr, color="#1d1d1b", lw=1.1)
    for name, x in takes.items():
        t2, lg, cg = contour(x.mean(axis=0)); ax[0].plot(t2[lg > -40], cg[lg > -40], ".", ms=2.2, color=col[name], label=name); ax[1].plot(t2, lg, color=col[name], lw=0.9)
    on = [n[0] for n in notes]
    ax[2].plot(on, [r[0] for r in rref], "s", color="#1d1d1b", ms=6, label="reference")
    for name, key in [("Vital", "vital"), ("Serum 2", "serum")]:
        ax[2].plot(on, [r[0] for r in side["synths"][key]["per_note"]], "o", color=col[name], ms=5, label=name)
    for i, n in enumerate(notes): ax[2].annotate(f"v{n[3]}", (n[0], rref[i][0]), textcoords="offset points", xytext=(4, 6), fontsize=7)
    ax[0].set_yscale("log"); ax[0].set_ylabel("brightness, Hz"); ax[0].legend(fontsize=8, loc="upper right", frameon=False)
    ax[1].set_ylim(-50, 3); ax[1].set_ylabel("loudness, dB")
    ax[2].set_ylabel("flash: first 20 ms above 600 Hz, dB"); ax[2].set_xlabel("s"); ax[2].legend(fontsize=8, loc="upper right", frameon=False)
    for on_, off, *_ in notes:
        for a in ax: a.axvspan(on_, off, color="#d9d4c3", alpha=0.25, lw=0)
    fv, fs = side["synths"]["vital"]["fitted"], side["synths"]["serum"]["fitted"]
    ax[0].set_title(f"Pluck Bass — reference vs Vital and Serum 2 · hard over soft, flash / level: reference {touch(rref)[0]:+.1f} / {touch(rref)[1]:+.1f} dB · "
                    f"Vital {fv['touch'][0]:+.1f} / {fv['touch'][1]:+.1f} · Serum {fs['touch'][0]:+.1f} / {fs['touch'][1]:+.1f}", fontsize=8, loc="left")
    fig.tight_layout(); fig.savefig(OUT / f"{CARD}-compare.png"); plt.close(fig)
    print("reference", side["reference"]["touch"], rref)


if __name__ == "__main__":
    main()
