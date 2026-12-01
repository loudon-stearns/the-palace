#!/usr/bin/env python3
"""Synth Templates — the fourth card, Moog Bass, made into real presets on Vital and Serum 2, rendered and set beside the reference.

usage: ~/.venvs/palace-vital/bin/python on-moog.py moog-bass [--fit] [--tag=<suffix for the proofs folder>]
  needs the palace-vital venv (as on-plugins.py) and both plug-ins in /Library/Audio/Plug-Ins/VST3.
  writes proofs/<date>-moog-bass/: Moog Bass (Synth Templates).vital and .SerumPreset, moog-bass-<synth>.wav,
  moog-bass-compare.png (both synths against the reference), moog-bass-compare.json, moog-bass-pattern.mid, pattern.json (for on-live.mjs)

The pluck bass script (on-plugins.py) stays as it was; this one borrows its flash measure, its norm and its MIDI writer by import, and
the house bass scripts' units and state codec through it. What the Moog bass adds, one idea past the first three cards:
  * two oscillators that interlock: a saw, and a square an octave under it at equal level. The square has only odd partials, so its
    harmonics land on the saw's half-steps and the two read as one fat wave (Loudon's notes: the zipper). Measured as the zipper: in the
    held part of each note, the square's fundamental (the note's pitch over two) against the saw's (the note's pitch), dB. The second
    oscillator's level is fitted to it, since a synth's level knob and our mixer gain share no unit.
  * the filter envelope holds: a short decay onto a low sustain, so the filter settles slightly open rather than shut (the first three
    cards all fell to zero). In the site's voice the sustain is 'low' (0.3) of the way from the cutoff to the peak in Hz; at C2 that is
    285 Hz of a 150 to 600 Hz sweep, 0.93 of its 2 octaves, about half the sweep in pitch. A synth's envelope moves the cutoff in pitch,
    so its sustain starts near 0.46 and is fitted to the brightness line.
  * the amp holds too: medium decay onto 'held' (0.7), released short.
  * the ladder: Vital's Ladder model at 24 dB, Serum 2's MG Low 24 (its Moog ladder), each with light drive. The site's voice has no
    drive in its filter (it draws drive only as an fx block), so the reference carries none: each synth's take is rendered with the
    card's light drive and once with none, and both are scored, so the ear can hear what the drive adds over the reference.
The render pattern is read as the site's voice reads it. Until 2026-12-01 the voice heard 'quarter, quarter, eighth, eighth' as four
eighths, and the first proof (proofs/2026-12-01-moog-bass/) was made that way; the voice now plays the written rhythm, quarter, quarter,
a beat's rest, eighth, eighth, each lifted at 80 % ('slightly short'), and schedule() reads it with the same rules.
--fit sweeps on each synth, in order: the second oscillator's level (to the zipper), then the cutoff (to the brightness line), then the filter envelope's decay, depth and
sustain (to each note's flash and the brightness line), then the amp's decay and release (to the loudness line). Start points, finished by ear.
"""
import sys, re, json, math, copy, datetime, pathlib, importlib.util
import numpy as np, yaml, mido, pedalboard
from scipy.io import wavfile
from scipy.signal import butter, sosfilt
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = pathlib.Path(__file__).parent
SR = 48000
CARD = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else "moog-bass"
FIT = "--fit" in sys.argv
TAG = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--tag=")), "")
OUT = HERE / "proofs" / f"{datetime.date.today().isoformat()}-{CARD}{'-' + TAG if TAG else ''}"
NAME = "Moog Bass (Synth Templates)"


def borrow(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


op = borrow("on_plugins", "on-plugins.py")
ov, os_ = op.ov, op.os_
vh = ov.vh
feats, read = ov.feats, ov.read
midi, per_note, norm, write_mid = op.midi, op.per_note, op.norm, op.write_mid


# ---- the schedule: the voice's reading of the pattern ---------------------------------------------------------------------
LEN = {"whole": 4, "half": 2, "quarter": 1, "eighth": 0.5, "8th": 0.5, "sixteenth": 0.25, "16th": 0.25}
NUM = {"a": 1, "an": 1, "one": 1, "two": 2, "three": 3, "four": 4}


def rhythm(txt):
    """readPattern's written rhythm (build-site.py, 2026-12-01), the same rules: the note lengths listed before the first ';', in beats,
    read when there are three or more and two differ; a bar's shortfall goes where the length first changes if the pattern says
    'a rest between'. Returns [(beats, rest_after)] or None."""
    body = re.sub(r"^[^:]*:", "", txt.lower()).split(";")[0]; out = []; named = {}
    for piece in re.split(r",|\bthen\b|\band\b", body):
        m = re.search(r"(?:\b(a|an|one|two|three|four)\s+)?(dotted\s+)?(whole|half|quarter|eighth|8th|sixteenth|16th)(?:[\s-]notes?|s)?\b", piece)
        if not m: continue
        d = LEN[m[3]] * (1.5 if m[2] else 1); n = NUM[m[1]] if m[1] else 1
        if re.match(r"\s*rests?\b", piece[m.end():]):    # "an eighth rest": silence after the note before
            if out: named[len(out) - 1] = named.get(len(out) - 1, 0) + n * d
            continue
        out += [d] * n
    if len(out) < 3 or len(set(out)) < 2: return None
    gap = max(0, 4 - sum(out) - sum(named.values())); at = next((i for i in range(1, len(out)) if out[i] != out[i - 1]), -1) if "rest between" in body and gap > 0 else -1
    return [(d, named.get(i, 0) + (gap if i == at - 1 else 0)) for i, d in enumerate(out)]


def schedule(card):
    """the notes as the site's voice plays them: a written rhythm when it names one length per note ('slightly short' lifts each at 80 %),
    otherwise a mono line of eighths, each held to 10 ms before the next (the reading before 2026-12-01)."""
    r = card["render"]; beat = 60 / r["tempo"]; t0 = 0.05; ns = [midi(n) for n in r["note"]]
    vs = r["velocity"] if isinstance(r["velocity"], list) else [r["velocity"]] * len(ns); R = rhythm(r["pattern"])
    if R and len(R) == len(ns):
        short = "slightly short" in r["pattern"]; t = t0; out = []
        for (d, rest), n, v in zip(R, ns, vs):
            dd = d * beat; out.append((t, t + (dd * 0.8 if short else dd - 0.01), n, v)); t += dd + rest * beat
        return out
    unit = beat / 2
    return [(t0 + i * unit, t0 + i * unit + (unit - 0.01 if i < len(ns) - 1 else unit * 0.95), n, v) for i, (n, v) in enumerate(zip(ns, vs))]


def render(plugin, notes, dur=3.0):
    lead = 0.5; msgs = []
    for on, off, n, v in notes:
        msgs += [mido.Message("note_on", note=n, velocity=v, time=on + lead), mido.Message("note_off", note=n, velocity=0, time=off + lead)]
    msgs.sort(key=lambda m: (m.time, m.type == "note_on"))
    plugin.reset()
    return plugin(msgs, duration=dur + lead, sample_rate=SR, num_channels=2)[:, int(lead * SR):]


# ---- measures -------------------------------------------------------------------------------------------------------------
def zipper(x, notes, a=0.08, b=0.24):
    """per note: the square's fundamental (the note's pitch / 2) over the saw's (the note's pitch), dB, a..b s into the note (the held part,
    after the filter's bite). Each read as the largest bin within a sixth of the pitch around it, a Hann window zero-padded four times."""
    m = x.mean(axis=0); out = []
    for on, off, n, v in notes:
        seg = m[int((on + a) * SR):int((on + min(b, off - on)) * SR)]; w = np.hanning(len(seg))
        S = np.abs(np.fft.rfft(seg * w, 4 * len(seg))); f = np.fft.rfftfreq(4 * len(seg), 1 / SR); hz = 440 * 2 ** ((n - 69) / 12)
        pk = lambda c: S[(f >= c * (1 - 1 / 6)) & (f <= c * (1 + 1 / 6))].max() + 1e-12
        out.append(round(20 * math.log10(pk(hz / 2) / pk(hz)), 2))
    return out


HP400 = butter(4, 400, "highpass", fs=SR, output="sos")


def lines(x, win=0.04, hop=0.01):
    """the level line (RMS dB against its own top) and the brightness line (dB of the energy above 400 Hz over all of it), in 40 ms square
    windows: a window holds a whole cycle of the square at G1 / 2 (24.5 Hz). The house bass's 5 ms contour reads a sub this low as ripple
    and leakage, 2026-12-01: 5 dB of loudness error and an octave of brightness on takes that sit on the reference by eye."""
    m = x.mean(axis=0); h = sosfilt(HP400, m); n, k = int(win * SR), int(hop * SR); t, lv, br = [], [], []
    for i in range(0, len(m) - n, k):
        e = (m[i:i + n] ** 2).sum(); t.append((i + n / 2) / SR); lv.append(10 * math.log10(e / n + 1e-12)); br.append(10 * math.log10((h[i:i + n] ** 2).sum() / (e + 1e-12) + 1e-9))
    lv = np.array(lv); return np.array(t), lv - lv.max(), np.array(br)


def compare(ref, x):
    """RMS dB between the brightness lines and between the level lines, where the reference stands above -40 dB"""
    _, lr, br = lines(ref); _, lx, bx = lines(x); n = min(len(lr), len(lx)); on = lr[:n] > -40
    return float(np.sqrt(np.mean((br[:n][on] - bx[:n][on]) ** 2))), float(np.sqrt(np.mean((lr[:n][on] - lx[:n][on]) ** 2)))


def score(ref, x, notes, rref, zref):
    e = compare(ref, x); rx = per_note(x, notes); zx = zipper(x, notes)
    flash = math.sqrt(np.mean([(p[0] - q[0]) ** 2 for p, q in zip(rx, rref)]))
    return {"brightness_db": round(e[0], 2), "flash_db": round(flash, 2), "loudness_db": round(e[1], 2),
            "zipper_db": round(float(np.mean(zx) - np.mean(zref)), 2)}


# ---- Vital ----------------------------------------------------------------------------------------------------------------
def vital_preset(base, voc, k):
    s = copy.deepcopy(base["settings"]); tpl = s["wavetables"][0]; q = ov.quart; T = lambda w: float(voc["time"][w])
    s.update({
        "polyphony": 1.0, "legato": 0.0, "portamento_time": -10.0, "velocity_track": 0.0,
        "osc_1_on": 1.0, "osc_1_level": 0.7071, "osc_1_destination": 0.0, "osc_1_wave_frame": 0.0, "osc_1_transpose": 0.0,
        "osc_1_unison_voices": 1.0, "osc_1_random_phase": 0.0, "osc_1_phase": 0.0, "osc_1_stereo_spread": 0.0,
        "osc_2_on": 1.0, "osc_2_level": k["lvl2"], "osc_2_destination": 0.0, "osc_2_wave_frame": 0.0, "osc_2_transpose": -12.0,
        "osc_2_unison_voices": 1.0, "osc_2_random_phase": 0.0, "osc_2_phase": 0.0, "osc_2_stereo_spread": 0.0,
        "osc_3_on": 0.0,
        "filter_1_on": 1.0, "filter_1_model": 2.0, "filter_1_style": 1.0, "filter_1_blend": 0.0,     # Ladder, 24 dB, low pass
        "filter_1_cutoff": ov.st(k["cut"]), "filter_1_resonance": k["res"], "filter_1_keytrack": 0.5, "filter_1_drive": k["drive"],
        "env_1_attack": q(T("instant")), "env_1_decay": q(k["adecay"]), "env_1_sustain": 0.7, "env_1_release": q(k["arelease"]),
        "env_2_attack": q(T("instant")), "env_2_decay": q(k["fdecay"]), "env_2_sustain": k["fsus"], "env_2_release": q(k["arelease"]),
    })
    s["wavetables"][0] = ov.wavetable("Saw", lambda p: 1.0 - 2.0 * p, tpl)
    s["wavetables"][1] = ov.wavetable("Square", lambda p: 1.0 if p < 0.5 else -1.0, tpl)
    mods = [{"source": "", "destination": ""} for _ in range(len(s["modulations"]))]
    mods[0] = {"source": "env_2", "destination": "filter_1_cutoff"}
    s["modulations"] = mods
    s["modulation_1_amount"] = k["depth_oct"] * 12 / ov.CUT_RANGE; s["modulation_1_bipolar"] = 0.0
    p = {kk: v for kk, v in base.items() if kk != "settings"}
    p.update({"preset_name": NAME, "author": "Synth Templates", "preset_style": "Bass", "settings": s,
              "comments": "The Moog bass card's Vital rows. A saw on Oscillator 1 and a square an octave down on Oscillator 2 (the zipper: odd and even "
                          "partials interlock), into the Ladder filter at 24 dB, 150 Hz, Key Track at half, a little resonance and light drive; Env 2 "
                          "bites the cutoff open and settles it slightly open on a low sustain; the amp holds at 70 %; mono. Compare it against the card's reference render."})
    return p


# ---- Serum 2 --------------------------------------------------------------------------------------------------------------
CUT = op.CUT
MG24 = None; OCT_DOWN = None; OCT_0 = None


def serum_state(s, k):
    """what Serum 2 keeps only in its state, written first, since writing the state resets every knob: matrix slot 1 (Env 2 -> Filter 1
    Freq), Osc B's route into Filter 1 (RoutingSlot1; left alone it goes to the master, unfiltered, and no knob moves it), and the filter's
    key tracking (VoiceFilter0 kParamKeyTrack, which no knob reaches either; 35 of 300 of Loudon's presets carry it, all at 1.0)"""
    meta, ver, obj = os_.xfer_unpack(os_.get_chunk(s))
    obj["ModSlot0"] = dict(CUT, plainParams={"kParamAmount": float(100 * k["depth_oct"] / os_.CUT_OCT)}, source=[op.ENV2, 0])
    obj["RoutingSlot1"] = {"plainParams": {"kParamRoutingDest": "kRoutingDestFilter"}}
    if k.get("keytrack") is not None:
        obj["VoiceFilter0"] = {"plainParams": dict(obj.get("VoiceFilter0", {}).get("plainParams") or {}, kParamKeyTrack=float(k["keytrack"]))}
    os_.put_chunk(s, os_.xfer_pack(meta, ver, obj))


def serum_set(s, voc, k):
    serum_state(s, k)
    P = s.parameters; T = lambda w: float(voc["time"][w])
    v = {
        "mono_toggle": 1.0, "legato": 0.0, "porta_time": 0.0,
        "a_enable": 1.0, "a_level": 0.6, "a_wt_pos": 0.0, "a_rand_phase": 0.0, "a_phase": 0.0, "a_unison": 0.0, "a_octave_oct": OCT_0,          # Default Shapes frame 1, the saw
        "b_enable": 1.0, "b_level": k["lvl2"], "b_wt_pos": os_.SQUARE, "b_rand_phase": 0.0, "b_phase": 0.0, "b_unison": 0.0, "b_octave_oct": OCT_DOWN,   # frame 5, the square, -1 oct
        "c_enable": 0.0, "noise_enable": 0.0, "sub_enable": 0.0,
        "a_filter_balance": 0.0, "b_filter_balance": 0.0,                     # both into Filter 1 only
        "filter_1_on": 1.0, "filter_1_type": MG24, "filter_1_freq_hz": os_.hz_raw(k["cut"]), "filter_1_res": k["res"],
        "filter_1_drive": k["drive"], "filter_1_wet": 1.0, "filter_2_on": 0.0,
        "env_1_attack": os_.t_raw(T("instant")), "env_1_hold": 0.0, "env_1_decay": os_.t_raw(k["adecay"]), "env_1_sustain": os_.gain_raw(0.7), "env_1_release": os_.t_raw(k["arelease"]),
        "env_2_attack": 0.0, "env_2_hold": 0.0, "env_2_decay": os_.t_raw(k["fdecay"]), "env_2_sustain": math.sqrt(k["fsus"]), "env_2_release": os_.t_raw(k["arelease"]),
    }
    for kk, x in v.items(): P[kk].raw_value = float(x)
    return {kk: P[kk].string_value.strip() for kk in ["mono_toggle", "a_wt_pos", "a_level", "a_octave_oct", "b_wt_pos", "b_level", "b_octave_oct", "filter_1_type",
            "filter_1_freq_hz", "filter_1_res", "filter_1_drive", "env_1_decay", "env_1_sustain", "env_1_release", "env_2_decay", "env_2_sustain", "mod_1_amount"]}


# ---- the fit --------------------------------------------------------------------------------------------------------------
def fit(make, ref, notes, rref, zref, k):
    trail = {}; g = []
    for lv in k["lvl2_grid"]:
        kk = dict(k, lvl2=lv); sc = score(ref, make(kk), notes, rref, zref); g.append({"lvl2": lv, **sc})
    best = min(g, key=lambda r: abs(r["zipper_db"])); k = dict(k, lvl2=best["lvl2"]); trail["zipper"] = g
    g = []
    for c in k["cut_grid"]:
        kk = dict(k, cut=c); sc = score(ref, make(kk), notes, rref, zref); g.append({"cut": c, **sc})
    best = min(g, key=lambda r: r["brightness_db"]); k = dict(k, cut=best["cut"]); trail["cutoff"] = g
    g = []
    for fd in k["fdecay_grid"]:
        for dp in k["depth_grid"]:
            for fs in k["fsus_grid"]:
                kk = dict(k, fdecay=fd, depth_oct=dp, fsus=fs); sc = score(ref, make(kk), notes, rref, zref); g.append({"fdecay": fd, "depth_oct": dp, "fsus": fs, **sc})
    best = min(g, key=lambda r: r["flash_db"] + r["brightness_db"]); k = dict(k, fdecay=best["fdecay"], depth_oct=best["depth_oct"], fsus=best["fsus"]); trail["bite"] = g
    g = []
    for ad, ar in [(0.575, 0.0986), (0.575, 0.15), (0.4, 0.0986), (0.8, 0.0986), (0.8, 0.15), (1.0, 0.18), (0.575, 0.2), (0.575, 0.27)]:
        kk = dict(k, adecay=ad, arelease=ar); sc = score(ref, make(kk), notes, rref, zref); g.append({"adecay": ad, "arelease": ar, **sc})
    best = min(g, key=lambda r: r["loudness_db"]); k = dict(k, adecay=best["adecay"], arelease=best["arelease"]); trail["amp"] = g
    return k, trail


def pattern_json(card, notes, path):
    bps = card["render"]["tempo"] / 60
    json.dump({"card": card["name"], "tempo": card["render"]["tempo"],
               "notes": [{"time": round(on * bps, 4), "duration": round((off - on) * bps, 4), "pitch": n, "velocity": v} for on, off, n, v in notes],
               "from": f"cards/{CARD}.yaml render, read as the site voice reads it (on-moog.py schedule): seconds times tempo/60"},
              open(path, "w"), indent=1)


def main():
    global MG24, OCT_DOWN, OCT_0
    assert CARD == "moog-bass", "only the Moog bass is built here so far"
    OUT.mkdir(parents=True, exist_ok=True)
    card = yaml.safe_load(open(HERE / "cards" / f"{CARD}.yaml")); voc = yaml.safe_load(open(HERE / "vocabulary.yaml"))
    ref, rsr = read(HERE / "renders" / f"{CARD}.wav"); assert rsr == SR
    notes = schedule(card); rref = per_note(ref, notes); zref = zipper(ref, notes); T = lambda w: float(voc["time"][w])
    side = {"card": CARD, "schedule": notes, "reference": {"per_note": rref, "zipper": zref, "features": feats(ref)}, "synths": {}}
    takes = {}

    # Vital
    vp = pedalboard.load_plugin(vh.VST); vbase = vh.current(vp)
    kv = {"cut": 150.0, "cut_grid": [150.0, 220.0, 320.0, 460.0, 650.0], "lvl2": 0.7071, "res": 0.15, "drive": 3.0, "adecay": T("medium"), "arelease": T("short"), "fdecay": T("short"), "depth_oct": 2.0, "fsus": 0.46,
          "lvl2_grid": [0.35, 0.5, 0.7071, 0.85, 1.0], "fdecay_grid": [0.0986, 0.15, 0.25], "depth_grid": [2.0, 3.0, 4.5, 6.0], "fsus_grid": [0.3, 0.46, 0.6]}
    vmake = lambda k: (vh.load(vp, vital_preset(vbase, voc, k)), render(vp, notes))[1]
    first = score(ref, vmake(kv), notes, rref, zref); trail = None
    if FIT: kv, trail = fit(vmake, ref, notes, rref, zref, kv)
    undriven = score(ref, vmake(dict(kv, drive=0.0)), notes, rref, zref)
    pv = vital_preset(vbase, voc, kv); vh.load(vp, pv); xv = norm(render(vp, notes))
    json.dump(pv, open(OUT / f"{NAME}.vital", "w"), separators=(",", ":"))
    wavfile.write(OUT / f"{CARD}-vital.wav", SR, (xv.T * 32767).astype(np.int16)); takes["Vital"] = xv
    side["synths"]["vital"] = {"as_mapped": first, "chose": {k: v for k, v in kv.items() if not k.endswith("_grid")}, "fitted": score(ref, xv, notes, rref, zref),
                               "without_drive": undriven, "per_note": per_note(xv, notes), "zipper": zipper(xv, notes), "features": feats(xv), "trail": trail}
    print("vital", side["synths"]["vital"]["chose"], side["synths"]["vital"]["fitted"], "no drive", undriven, flush=True)

    # Serum 2
    s = pedalboard.load_plugin(os_.VST, plugin_name=os_.PLUG); MG24 = os_.find_raw(s.parameters["filter_1_type"], "MG Low 24")
    OCT_DOWN = os_.find_raw(s.parameters["b_octave_oct"], "-1"); OCT_0 = os_.find_raw(s.parameters["a_octave_oct"], "0")
    ks = {"cut": 150.0, "cut_grid": [100.0, 150.0, 220.0, 320.0, 460.0], "lvl2": 0.6, "res": 0.2, "drive": 0.15, "adecay": T("medium"), "arelease": T("short"), "fdecay": T("short"), "depth_oct": 2.0, "fsus": 0.46,
          "lvl2_grid": [0.4, 0.5, 0.6, 0.7, 0.8], "fdecay_grid": [0.0986, 0.15, 0.25], "depth_grid": [2.0, 3.0, 4.5, 6.0], "fsus_grid": [0.3, 0.46, 0.6]}
    def smake(k):
        serum_set(s, voc, k); return render(s, notes)
    first = score(ref, smake(ks), notes, rref, zref); trail = None
    if FIT: ks, trail = fit(smake, ref, notes, rref, zref, ks)
    undriven = score(ref, smake(dict(ks, drive=0.0)), notes, rref, zref)
    shows = serum_set(s, voc, ks); xs = norm(render(s, notes))
    meta, ver, obj = os_.xfer_unpack(os_.get_chunk(s))
    pmeta = {"fileType": "SerumPreset", "hash": meta.get("hash", ""), "presetAuthor": "Synth Templates",
             "presetDescription": "The Moog bass card's Serum rows: a saw on Osc A (Default Shapes, frame 1) and a square an octave down on Osc B (frame 5), "
                                  "both into MG Low 24, the ladder, at 150 Hz with a little resonance and light drive; Env 2 bites the cutoff open and settles "
                                  "it slightly open on a low sustain; the amp holds at 70 %; mono. Compare it against the card's reference render.",
             "presetName": NAME, "product": "Serum2", "productVersion": meta.get("productVersion", "2"),
             "tags": ["Bass", "Mono", "Moog"], "url": "https://xferrecords.com/", "vendor": "Xfer Records", "version": 7.0}
    pfile = OUT / f"{NAME}.SerumPreset"; pfile.write_bytes(os_.xfer_pack(pmeta, ver, obj))
    s2 = pedalboard.load_plugin(os_.VST, plugin_name=os_.PLUG); _, _, pobj = os_.xfer_unpack(pfile.read_bytes())
    os_.put_chunk(s2, os_.xfer_pack(meta, ver, pobj)); xb = norm(render(s2, notes))
    back_db = round(20 * math.log10(float(np.sqrt(np.mean((xb - xs) ** 2))) / float(np.sqrt(np.mean(xs ** 2))) + 1e-12), 1)
    wavfile.write(OUT / f"{CARD}-serum.wav", SR, (xs.T * 32767).astype(np.int16)); takes["Serum 2"] = xs
    side["synths"]["serum"] = {"as_mapped": first, "chose": {k: v for k, v in ks.items() if not k.endswith("_grid")}, "as_serum_shows": shows,
                               "fitted": score(ref, xs, notes, rref, zref), "without_drive": undriven, "per_note": per_note(xs, notes), "zipper": zipper(xs, notes),
                               "features": feats(xs), "read_back_rms_diff_db": back_db, "trail": trail}
    print("serum", side["synths"]["serum"]["chose"], shows, side["synths"]["serum"]["fitted"], "no drive", undriven, "read back", back_db, flush=True)

    write_mid(notes, card["render"]["tempo"], OUT / f"{CARD}-pattern.mid")
    pattern_json(card, notes, OUT / "pattern.json")
    side["err_units"] = ("brightness: RMS dB between the lines of energy above 400 Hz, 40 ms windows; flash: RMS dB between each note's share of its first 20 ms above 600 Hz; "
                         "loudness: RMS dB between the level lines, 40 ms windows; zipper: the square's fundamental (pitch/2) over the saw's (pitch), 80–240 ms into each "
                         "note, the synth's mean minus the reference's, dB; without_drive: the same take scored with the filter's drive at zero")
    json.dump(side, open(OUT / f"{CARD}-compare.json", "w"), indent=1)

    # the picture: brightness and loudness lines, each note's bite, each note's zipper
    fig, ax = plt.subplots(4, 1, figsize=(9, 9.2), dpi=110, sharex=True); fig.patch.set_facecolor("#f0eee5")
    for a in ax: a.set_facecolor("#f7f5ee")
    t, lr, br = lines(ref); col = {"Vital": "#c8261a", "Serum 2": "#2a5d8f"}
    ax[0].plot(t[lr > -40], br[lr > -40], color="#1d1d1b", lw=1.3, label="reference (the site's voice)")
    ax[1].plot(t, lr, color="#1d1d1b", lw=1.1)
    for name, x in takes.items():
        t2, lg, bg = lines(x); ax[0].plot(t2[lg > -40], bg[lg > -40], color=col[name], lw=1.0, label=name); ax[1].plot(t2, lg, color=col[name], lw=0.9)
    on = [n[0] for n in notes]
    ax[2].plot(on, [r[0] for r in rref], "s", color="#1d1d1b", ms=6, label="reference"); ax[3].plot(on, zref, "s", color="#1d1d1b", ms=6, label="reference")
    for name, key in [("Vital", "vital"), ("Serum 2", "serum")]:
        ax[2].plot(on, [r[0] for r in side["synths"][key]["per_note"]], "o", color=col[name], ms=5, label=name)
        ax[3].plot(on, side["synths"][key]["zipper"], "o", color=col[name], ms=5, label=name)
    ax[0].set_ylabel("brightness: share above 400 Hz, dB"); ax[0].legend(fontsize=8, loc="upper right", frameon=False)
    ax[1].set_ylim(-50, 3); ax[1].set_ylabel("loudness, dB")
    ax[2].set_ylabel("bite: first 20 ms above 600 Hz, dB"); ax[2].legend(fontsize=8, loc="upper right", frameon=False)
    ax[3].set_ylabel("zipper: square under saw, dB"); ax[3].set_xlabel("s")
    for on_, off, *_ in notes:
        for a in ax: a.axvspan(on_, off, color="#d9d4c3", alpha=0.25, lw=0)
    fv, fs = side["synths"]["vital"]["fitted"], side["synths"]["serum"]["fitted"]
    ax[0].set_title(f"Moog Bass — reference vs Vital and Serum 2 · zipper vs reference: Vital {fv['zipper_db']:+.1f} dB, Serum {fs['zipper_db']:+.1f} dB · "
                    f"brightness off by Vital {fv['brightness_db']:.1f}, Serum {fs['brightness_db']:.1f} dB", fontsize=8, loc="left")
    fig.tight_layout(); fig.savefig(OUT / f"{CARD}-compare.png"); plt.close(fig)
    print("reference", rref, "zipper", zref)


if __name__ == "__main__":
    main()
