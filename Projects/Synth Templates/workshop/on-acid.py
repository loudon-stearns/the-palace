#!/usr/bin/env python3
"""Synth Templates — the third card, Acid Bass, made into real presets on Vital and Serum 2, rendered and set beside the reference.

usage: ~/.venvs/palace-vital/bin/python on-acid.py acid-bass [--fit]
  needs the palace-vital venv (as on-plugins.py) and both plug-ins in /Library/Audio/Plug-Ins/VST3.
  writes proofs/<date>-acid-bass/: Acid Bass (Synth Templates).vital and .SerumPreset, acid-bass-<synth>.wav,
  acid-bass-compare.png (both synths against the reference), acid-bass-compare.json, acid-bass-pattern.mid, pattern.json (for on-live.mjs)

The pluck bass script (on-plugins.py) stays as it was; this one borrows its schedule shape, its flash measure and its fit by import,
and the house bass scripts' units and state codec through it. What the acid bass adds, on top of velocity to the filter envelope:
  * mono legato with glide: a tied note retunes the running voice over the 'short' glide word (60 ms) and starts no new envelope.
    In the site's voice the tied notes are the third and fifth of the line (readPattern's "tied / slide"). On the plugins the tie is
    MIDI: the new note goes on while the old is held, the old comes off 2 ms later, and a mono-legato synth glides without retriggering.
      Vital:   polyphony 1, legato on, portamento_time log2(seconds), portamento_force off (glide only on tied notes).
      Serum 2: Mono on, Legato on, Porta set to 60 ms, Porta Always off.
  * high resonance: the sweep sings a partial at a time. Our 'high' is a biquad Q of 10 on the first of two stages. Neither synth's
    resonance knob shares a unit with it, so it is fitted to the whistle: how far the spectrum's peak stands above its median between
    300 Hz and 5 kHz, 30–70 ms into each note: each harmonic's height over the harmonics four above and four below, the largest taken.
  * the 303's 18 dB slope: Serum 2 has MG Low 18; Vital's analog model has 12 or 24, so Vital takes 24, as the site's voice does
    (two biquads: it rounds 18 to 24 too).
  * accent: velocity → envelope amount, 'accent' 1.5 octaves, so a note at velocity 110 sweeps 4.1 octaves and one at 70 sweeps 3.5.
  * keytracking: the reference tracks the cutoff at half (centred on C4). Vital's Key Track is set to 0.5; Serum 2 has no knob (its
    matrix source for the note is unknown here), so its cutoff is set where the reference's sits at C2 and a G2 is 1.5 semitones darker.
--fit sweeps on each synth, in order: the level's velocity (to the reference's hard-minus-soft dB), then the filter envelope's decay,
floor and rise (to each note's flash and the brightness line), then the resonance (to the whistle), then the amp's decay = release (to
the loudness line). Start points, finished by ear.
"""
import sys, json, math, copy, datetime, pathlib, importlib.util
import numpy as np, yaml, mido, pedalboard
from scipy.io import wavfile
from scipy.signal import butter, sosfilt
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = pathlib.Path(__file__).parent
SR = 48000
CARD = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else "acid-bass"
FIT = "--fit" in sys.argv
OUT = HERE / "proofs" / f"{datetime.date.today().isoformat()}-{CARD}"
NAME = "Acid Bass (Synth Templates)"


def borrow(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


op = borrow("on_plugins", "on-plugins.py")
ov, os_ = op.ov, op.os_
vh = ov.vh
contour, compare, feats, read = ov.contour, ov.compare, ov.feats, ov.read
midi, per_note, touch, norm, write_mid = op.midi, op.per_note, op.touch, op.norm, op.write_mid
TIED = (2, 4)      # the voice's readPattern: with "tied / slide" in the pattern, the third and fifth notes slide


# ---- the schedule: the voice's mono line with ties ------------------------------------------------------------------------
def schedule(card):
    """(on, off, note, velocity, tied). A sixteenth a unit; an untied note's off is 10 ms before the next untied note (the voice's
    noteOff(prev, t - 0.01)), the last 0.95 of a unit; a tied note goes on at its time and shares the previous note's off."""
    r = card["render"]; unit = 60 / r["tempo"] / 4; t0 = 0.05; ns = [midi(n) for n in r["note"]]; vs = r["velocity"]; n = len(ns)
    starts = [t0 + i * unit for i in range(n)]
    def off_after(i):
        j = i + 1
        while j < n and j in TIED: j += 1
        return starts[j] - 0.01 if j < n else starts[n - 1] + unit * 0.95
    return [(starts[i], off_after(i), ns[i], vs[i], i in TIED) for i in range(n)]


def render(plugin, notes, dur=2.5):
    lead = 0.5; msgs = []
    for i, (on, off, n, v, tied) in enumerate(notes):
        msgs.append(mido.Message("note_on", note=n, velocity=v, time=on + lead))
        if tied: msgs.append(mido.Message("note_off", note=notes[i - 1][2], velocity=0, time=on + lead + 0.002))   # the old key lifts after the new is down
        if not (i + 1 < len(notes) and notes[i + 1][4]): msgs.append(mido.Message("note_off", note=n, velocity=0, time=off + lead))
    msgs.sort(key=lambda m: m.time)
    plugin.reset()
    return plugin(msgs, duration=dur + lead, sample_rate=SR, num_channels=2)[:, int(lead * SR):]


# ---- measures -------------------------------------------------------------------------------------------------------------
def attacks(notes):
    """the notes that start a voice (per_note judges a flash only there)"""
    return [(on, off, n, v) for on, off, n, v, tied in notes if not tied]


def whistle(x, notes, a=0.03, b=0.07):
    """per attacked note: how far the resonance lifts the harmonics under it, dB, a..b s into the note. The saw's harmonics are sampled at
    multiples of the note's pitch between 300 Hz and 5 kHz, and each one is set against the mean of the harmonics four above and four below;
    the largest such prominence is the whistle. (A plain peak over the band's median measures the comb of harmonics, not the resonance:
    it read 15–30 dB on every take whatever the knob, 2026-11-29.) A smooth low-pass slope scores near 0; a resonant bump scores its height."""
    m = x.mean(axis=0); out = []
    for on, off, n, v in attacks(notes):
        seg = m[int((on + a) * SR):int((on + b) * SR)]; w = np.hanning(len(seg)); S = np.abs(np.fft.rfft(seg * w, 4 * len(seg))); f = np.fft.rfftfreq(4 * len(seg), 1 / SR)
        hz = 440 * 2 ** ((n - 69) / 12); ks = range(max(1, math.ceil(300 / hz)), int(5000 // hz) + 1)
        h = {k: 20 * math.log10(S[(f >= k * hz - hz / 3) & (f <= k * hz + hz / 3)].max() + 1e-9) for k in ks}
        prom = [h[k] - 0.5 * (h[k - 4] + h[k + 4]) for k in ks if k - 4 in h and k + 4 in h]
        out.append(round(float(max(prom)) if prom else 0.0, 2))
    return out


def f0(seg):
    """autocorrelation pitch of a short low segment, Hz"""
    seg = seg - seg.mean(); ac = np.correlate(seg, seg, "full")[len(seg) - 1:]; lo, hi = int(SR / 400), int(SR / 40)
    k = lo + int(np.argmax(ac[lo:hi])); return SR / k


def slides(x, notes):
    """for each tied note: the pitch 8 ms in and 90 ms in (semitones from the new note), and the level step at the tie (dB, peak over the
    20 ms before against the 20 ms after, a cycle or more of the low saw). A slide arrives at the new pitch and shows no new attack."""
    m = x.mean(axis=0); lp = sosfilt(butter(4, 400, "lowpass", fs=SR, output="sos"), m); out = []
    for i, (on, off, n, v, tied) in enumerate(notes):
        if not tied: continue
        hz = 440 * 2 ** ((n - 69) / 12); st = lambda t: round(12 * math.log2(f0(lp[int((on + t) * SR):int((on + t + 0.03) * SR)]) / hz), 2)
        before = np.abs(m[int((on - 0.02) * SR):int(on * SR)]).max(); after = np.abs(m[int((on + 0.002) * SR):int((on + 0.022) * SR)]).max()
        out.append({"note": i + 1, "from": notes[i - 1][2], "to": n, "st_at_8ms": st(0.008), "st_at_90ms": st(0.09), "dip_db": round(20 * math.log10((after + 1e-9) / (before + 1e-9)), 1)})
    return out


def score(ref, x, notes, rref, wref):
    e = compare(ref, x); at = attacks(notes); rx = per_note(x, at); wx = whistle(x, notes)
    flash = math.sqrt(np.mean([(a[0] - b[0]) ** 2 for a, b in zip(rx, rref)]))
    return {"brightness_oct": round(e[0], 3), "flash_db": round(flash, 2), "loudness_db": round(e[1], 2), "touch": touch(rx),
            "whistle_db": round(float(np.mean(wx) - np.mean(wref)), 2)}


# ---- Vital ----------------------------------------------------------------------------------------------------------------
def vital_preset(base, voc, k):
    s = copy.deepcopy(base["settings"]); tpl = s["wavetables"][0]; q = ov.quart; T = lambda w: float(voc["time"][w])
    s.update({
        "polyphony": 1.0, "legato": 1.0, "portamento_time": math.log2(k["glide"]), "portamento_force": 0.0, "portamento_scale": 0.0, "portamento_slope": 0.0,
        "velocity_track": k["veltrack"],
        "osc_1_on": 1.0, "osc_1_level": 0.7071, "osc_1_destination": 0.0, "osc_1_wave_frame": 0.0,
        "osc_1_unison_voices": 1.0, "osc_1_random_phase": 0.0, "osc_1_phase": 0.0, "osc_1_stereo_spread": 0.0,
        "osc_2_on": 0.0, "osc_3_on": 0.0,
        "filter_1_on": 1.0, "filter_1_model": 0.0, "filter_1_style": 1.0, "filter_1_blend": 0.0,     # Analog, 24 dB (no 18), low pass
        "filter_1_cutoff": ov.st(150.0), "filter_1_resonance": k["res"], "filter_1_keytrack": 0.5, "filter_1_drive": 0.0,
        "env_1_attack": q(T("instant")), "env_1_decay": q(k["adecay"]), "env_1_sustain": 0.0, "env_1_release": q(k["arelease"]),
        "env_2_attack": q(T("instant")), "env_2_decay": q(k["fdecay"]), "env_2_sustain": 0.0, "env_2_release": q(k["frelease"]),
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
              "comments": "The acid bass card's Vital rows. Saw into a 24 dB analog low pass at 150 Hz with high resonance, Key Track at half; Env 2 sweeps "
                          "the cutoff down over a medium decay and velocity sets how far (the accent: velocity -> the Env 2 route's amount); the amp "
                          "has no sustain; mono legato, 60 ms glide on tied notes only. Compare it against the card's reference render."})
    return p


# ---- Serum 2 --------------------------------------------------------------------------------------------------------------
CUT, OSC_A_LEVEL, ENV2, VEL = op.CUT, op.OSC_A_LEVEL, op.ENV2, op.VEL
MG18 = None; PORTA = None


def serum_set(s, voc, k):
    # the slots first: writing the state resets every knob to what the state held, so the knobs are set after it
    oct_pct = lambda o: 100 * o / os_.CUT_OCT
    op.serum_slots(s, [([ENV2, 0], CUT, oct_pct(k["floor_oct"])), ([ENV2, VEL], CUT, oct_pct(k["vel"])), ([VEL, 0], OSC_A_LEVEL, k["velamp"])])
    P = s.parameters; T = lambda w: float(voc["time"][w])
    v = {
        "mono_toggle": 1.0, "legato": 1.0, "porta_time": PORTA, "porta_always": 0.0, "porta_scaled": 0.0,
        "a_enable": 1.0, "a_level": k["alevel"], "a_wt_pos": 0.0, "a_rand_phase": 0.0, "a_phase": 0.0, "a_unison": 0.0, "a_octave_oct": 0.5,   # Default Shapes frame 1, the saw
        "b_enable": 0.0, "c_enable": 0.0, "noise_enable": 0.0, "sub_enable": 0.0,
        "a_filter_balance": 0.0,
        "filter_1_on": 1.0, "filter_1_type": MG18, "filter_1_freq_hz": os_.hz_raw(150.0), "filter_1_res": k["res"],
        "filter_1_drive": 0.0, "filter_1_wet": 1.0, "filter_2_on": 0.0,
        "env_1_attack": os_.t_raw(T("instant")), "env_1_hold": 0.0, "env_1_decay": os_.t_raw(k["adecay"]), "env_1_sustain": 0.0, "env_1_release": os_.t_raw(k["arelease"]),
        "env_2_attack": 0.0, "env_2_hold": 0.0, "env_2_decay": os_.t_raw(k["fdecay"]), "env_2_sustain": 0.0, "env_2_release": os_.t_raw(k["frelease"]),
    }
    for kk, x in v.items(): P[kk].raw_value = float(x)
    return {kk: P[kk].string_value.strip() for kk in ["mono_toggle", "legato", "porta_time", "a_wt_pos", "a_level", "filter_1_type", "filter_1_freq_hz", "filter_1_res",
            "env_1_decay", "env_1_release", "env_2_decay", "env_2_release", "mod_1_amount", "mod_2_amount", "mod_3_amount"]}


# ---- the fit --------------------------------------------------------------------------------------------------------------
def fit(make, ref, notes, rref, wref, k, level_key, level_grid):
    trail = {}; at = attacks(notes); want_l = touch(rref)[1]
    g = []
    for lv in level_grid:
        kk = dict(k, **{level_key: lv}); r = touch(per_note(make(kk), at)); g.append({level_key: lv, "touch": r})
    best = min(g, key=lambda r: abs(r["touch"][1] - want_l)); k = dict(k, **{level_key: best[level_key]}); trail["level"] = g
    g = []
    for fd in k["fdecay_grid"]:
        for fl in k["floor_grid"]:
            for vv in k["vel_grid"]:
                kk = dict(k, fdecay=fd, floor_oct=fl, vel=vv); sc = score(ref, make(kk), notes, rref, wref); g.append({"fdecay": fd, "floor_oct": fl, "vel": vv, **sc})
    best = min(g, key=lambda r: r["flash_db"] + 3 * r["brightness_oct"] + 2 * abs(r["touch"][0] - touch(rref)[0]))
    k = dict(k, fdecay=best["fdecay"], floor_oct=best["floor_oct"], vel=best["vel"]); trail["sweep"] = g
    g = []
    for rs in k["res_grid"]:
        kk = dict(k, res=rs); sc = score(ref, make(kk), notes, rref, wref); g.append({"res": rs, **sc})
    best = min(g, key=lambda r: abs(r["whistle_db"])); k = dict(k, res=best["res"]); trail["whistle"] = g
    g = []
    for ad, ar in [(0.575, 0.0986), (0.575, 0.15), (0.575, 0.2), (0.4, 0.15), (0.8, 0.15), (0.8, 0.2), (1.0, 0.2)]:
        kk = dict(k, adecay=ad, arelease=ar); sc = score(ref, make(kk), notes, rref, wref); g.append({"adecay": ad, "arelease": ar, **sc})
    best = min(g, key=lambda r: r["loudness_db"]); k = dict(k, adecay=best["adecay"], arelease=best["arelease"]); trail["amp"] = g
    return k, trail


def pattern_json(card, notes, path):
    """the line in beats for on-live.mjs: a tied note begins at its time and the note before it reaches 0.02 beats past it, so Live's
    mono synths glide into it as the plugins did"""
    bps = card["render"]["tempo"] / 60; out = []
    for i, (on, off, n, v, tied) in enumerate(notes):
        end = off
        if i + 1 < len(notes) and notes[i + 1][4]: end = notes[i + 1][0] + 0.02 / bps
        out.append({"time": round(on * bps, 4), "duration": round((end - on) * bps, 4), "pitch": n, "velocity": v, **({"tied": True} if tied else {})})
    json.dump({"card": card["name"], "tempo": card["render"]["tempo"], "notes": out,
               "from": f"cards/{CARD}.yaml render, read as the site voice reads a tied mono line (on-acid.py schedule): seconds times tempo/60; a tied note overlaps the one before"},
              open(path, "w"), indent=1)


def main():
    global MG18, PORTA
    assert CARD == "acid-bass", "only the acid bass is built here so far"
    OUT.mkdir(parents=True, exist_ok=True)
    card = yaml.safe_load(open(HERE / "cards" / f"{CARD}.yaml")); voc = yaml.safe_load(open(HERE / "vocabulary.yaml"))
    ref, rsr = read(HERE / "renders" / f"{CARD}.wav"); assert rsr == SR
    notes = schedule(card); at = attacks(notes); rref = per_note(ref, at); wref = whistle(ref, notes); T = lambda w: float(voc["time"][w])
    glide = float(voc["glide"]["short"])
    side = {"card": CARD, "schedule": notes, "reference": {"per_note": rref, "touch": touch(rref), "whistle": wref, "slides": slides(ref, notes), "features": feats(ref)}, "synths": {}}
    takes = {}

    # Vital
    vp = pedalboard.load_plugin(vh.VST); vbase = vh.current(vp)
    kv = {"glide": glide, "veltrack": 0.3, "res": 0.7, "adecay": T("medium"), "arelease": T("short"), "fdecay": T("medium"), "frelease": T("short"), "floor_oct": 2.45, "vel": 0.14,
          "fdecay_grid": [0.3, 0.575, 0.9], "floor_grid": [2.45, 3.5, 4.5], "vel_grid": [0.0, 0.14, 0.3], "res_grid": [0.4, 0.55, 0.7, 0.85]}
    vmake = lambda k: (vh.load(vp, vital_preset(vbase, voc, k)), render(vp, notes))[1]
    first = score(ref, vmake(kv), notes, rref, wref); trail = None
    if FIT: kv, trail = fit(vmake, ref, notes, rref, wref, kv, "veltrack", [0.0, 0.15, 0.3, 0.5, 0.7])
    pv = vital_preset(vbase, voc, kv); vh.load(vp, pv); xv = norm(render(vp, notes))
    json.dump(pv, open(OUT / f"{NAME}.vital", "w"), separators=(",", ":"))
    wavfile.write(OUT / f"{CARD}-vital.wav", SR, (xv.T * 32767).astype(np.int16)); takes["Vital"] = xv
    side["synths"]["vital"] = {"as_mapped": first, "chose": {k: v for k, v in kv.items() if not k.endswith("_grid")}, "fitted": score(ref, xv, notes, rref, wref),
                               "per_note": per_note(xv, at), "whistle": whistle(xv, notes), "slides": slides(xv, notes), "features": feats(xv), "trail": trail}
    print("vital", side["synths"]["vital"]["chose"], side["synths"]["vital"]["fitted"], side["synths"]["vital"]["slides"], flush=True)

    # Serum 2
    s = pedalboard.load_plugin(os_.VST, plugin_name=os_.PLUG); MG18 = os_.find_raw(s.parameters["filter_1_type"], "MG Low 18")
    PORTA = os_.find_raw(s.parameters["porta_time"], f"{round(glide * 1000)} ms")
    ks = {"glide": glide, "alevel": 0.6, "velamp": 30.0, "res": 0.5, "adecay": T("medium"), "arelease": T("short"), "fdecay": T("medium"), "frelease": T("short"), "floor_oct": 2.45, "vel": 1.5,
          "fdecay_grid": [0.3, 0.575, 0.9], "floor_grid": [2.45, 3.5, 4.5], "vel_grid": [0.0, 1.5, 3.0], "res_grid": [0.3, 0.45, 0.6, 0.75, 0.9]}
    def smake(k):
        serum_set(s, voc, k); return render(s, notes)
    first = score(ref, smake(ks), notes, rref, wref); trail = None
    if FIT: ks, trail = fit(smake, ref, notes, rref, wref, ks, "velamp", [0.0, 15.0, 30.0, 50.0, 70.0])
    shows = serum_set(s, voc, ks); xs = norm(render(s, notes))
    meta, ver, obj = os_.xfer_unpack(os_.get_chunk(s))
    pmeta = {"fileType": "SerumPreset", "hash": meta.get("hash", ""), "presetAuthor": "Synth Templates",
             "presetDescription": "The acid bass card's Serum rows: a saw (Default Shapes, frame 1) into MG Low 18 at 150 Hz with high resonance; Env 2 sweeps the "
                                  "cutoff down and velocity sets how far (a second Env 2 slot with velocity as its aux: the accent); the amp has no sustain; Mono, "
                                  "Legato, Porta 60 ms on tied notes only. Compare it against the card's reference render.",
             "presetName": NAME, "product": "Serum2", "productVersion": meta.get("productVersion", "2"),
             "tags": ["Bass", "Mono", "Acid"], "url": "https://xferrecords.com/", "vendor": "Xfer Records", "version": 7.0}
    pfile = OUT / f"{NAME}.SerumPreset"; pfile.write_bytes(os_.xfer_pack(pmeta, ver, obj))
    s2 = pedalboard.load_plugin(os_.VST, plugin_name=os_.PLUG); _, _, pobj = os_.xfer_unpack(pfile.read_bytes())
    os_.put_chunk(s2, os_.xfer_pack(meta, ver, pobj)); xb = norm(render(s2, notes))
    back_db = round(20 * math.log10(float(np.sqrt(np.mean((xb - xs) ** 2))) / float(np.sqrt(np.mean(xs ** 2))) + 1e-12), 1)
    wavfile.write(OUT / f"{CARD}-serum.wav", SR, (xs.T * 32767).astype(np.int16)); takes["Serum 2"] = xs
    side["synths"]["serum"] = {"as_mapped": first, "chose": {k: v for k, v in ks.items() if not k.endswith("_grid")}, "as_serum_shows": shows,
                               "fitted": score(ref, xs, notes, rref, wref), "per_note": per_note(xs, at), "whistle": whistle(xs, notes), "slides": slides(xs, notes),
                               "features": feats(xs), "read_back_rms_diff_db": back_db, "trail": trail}
    print("serum", side["synths"]["serum"]["chose"], shows, side["synths"]["serum"]["fitted"], side["synths"]["serum"]["slides"], "read back", back_db, flush=True)

    write_mid(at, card["render"]["tempo"], OUT / f"{CARD}-pattern.mid")   # the attacked notes; the ties are in pattern.json
    pattern_json(card, notes, OUT / "pattern.json")
    side["err_units"] = ("brightness: RMS octaves between the centroid lines; flash: RMS dB between each attacked note's share of its first 20 ms above 600 Hz; "
                         "loudness: RMS dB between the level lines; touch: hard notes (velocity 100+) over soft (under 80), dB of flash and dB of peak level; "
                         "whistle: the largest prominence of a harmonic over the harmonics four above and four below, 300 Hz–5 kHz, 30–70 ms into each attacked note, the synth's mean minus the reference's, dB; "
                         "slides: per tied note, semitones from the new pitch 8 and 90 ms in, and the level step at the tie")
    json.dump(side, open(OUT / f"{CARD}-compare.json", "w"), indent=1)

    # the picture: brightness and loudness lines, each attacked note's flash, each note's whistle
    fig, ax = plt.subplots(4, 1, figsize=(9, 9.2), dpi=110, sharex=True); fig.patch.set_facecolor("#f0eee5")
    for a in ax: a.set_facecolor("#f7f5ee")
    t, lr, cr = contour(ref.mean(axis=0)); col = {"Vital": "#c8261a", "Serum 2": "#2a5d8f"}
    ax[0].plot(t[lr > -40], cr[lr > -40], ".", ms=2.5, color="#1d1d1b", label="reference (the site's voice)")
    ax[1].plot(t, lr, color="#1d1d1b", lw=1.1)
    for name, x in takes.items():
        t2, lg, cg = contour(x.mean(axis=0)); ax[0].plot(t2[lg > -40], cg[lg > -40], ".", ms=2.2, color=col[name], label=name); ax[1].plot(t2, lg, color=col[name], lw=0.9)
    on = [n[0] for n in at]
    ax[2].plot(on, [r[0] for r in rref], "s", color="#1d1d1b", ms=6, label="reference"); ax[3].plot(on, wref, "s", color="#1d1d1b", ms=6, label="reference")
    for name, key in [("Vital", "vital"), ("Serum 2", "serum")]:
        ax[2].plot(on, [r[0] for r in side["synths"][key]["per_note"]], "o", color=col[name], ms=5, label=name)
        ax[3].plot(on, side["synths"][key]["whistle"], "o", color=col[name], ms=5, label=name)
    for i, n in enumerate(at): ax[2].annotate(f"v{n[3]}", (n[0], rref[i][0]), textcoords="offset points", xytext=(4, 6), fontsize=7)
    ax[0].set_yscale("log"); ax[0].set_ylabel("brightness, Hz"); ax[0].legend(fontsize=8, loc="upper right", frameon=False)
    ax[1].set_ylim(-50, 3); ax[1].set_ylabel("loudness, dB")
    ax[2].set_ylabel("flash: first 20 ms above 600 Hz, dB"); ax[2].legend(fontsize=8, loc="upper right", frameon=False)
    ax[3].set_ylabel("whistle: resonant bump over its neighbours, dB"); ax[3].set_xlabel("s")
    for on_, off, n, v, tied in notes:
        for a in ax: a.axvspan(on_, on_ + 0.11, color="#b9c7d9" if tied else "#d9d4c3", alpha=0.3, lw=0)
    fv, fs = side["synths"]["vital"]["fitted"], side["synths"]["serum"]["fitted"]
    ax[0].set_title(f"Acid Bass — reference vs Vital and Serum 2 · blue bands are the tied notes (slides) · whistle vs reference: Vital {fv['whistle_db']:+.1f} dB, Serum {fs['whistle_db']:+.1f} dB · "
                    f"hard over soft, flash / level: reference {touch(rref)[0]:+.1f} / {touch(rref)[1]:+.1f} dB · Vital {fv['touch'][0]:+.1f} / {fv['touch'][1]:+.1f} · Serum {fs['touch'][0]:+.1f} / {fs['touch'][1]:+.1f}", fontsize=7, loc="left")
    fig.tight_layout(); fig.savefig(OUT / f"{CARD}-compare.png"); plt.close(fig)
    print("reference", side["reference"]["touch"], rref, "whistle", wref, "slides", side["reference"]["slides"])


if __name__ == "__main__":
    main()
