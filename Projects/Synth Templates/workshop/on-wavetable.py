#!/usr/bin/env python3
"""Synth Templates — a card's Ableton Wavetable mapping, made into a real .adv preset Loudon drops on a track in Live.

usage: ~/.venvs/palace-vital/bin/python on-wavetable.py [house-bass | pluck-bass | acid-bass | moog-bass]
  needs pyyaml and mido (the palace-vital venv has both) and Generative Preset Development's ableton-wavetable/ beside this project.
  writes proofs/<date>-on-wavetable/
    House Bass (Synth Templates).adv   the preset: drag it onto a MIDI track in Live 12
    house-bass-pattern.mid             the reference's own notes (four offbeat eighths, each a 16th long, C2, velocity 100, 124 bpm)
    house-bass-reference.wav           a copy of renders/house-bass.wav, the site voice's take, to set beside Live's
    house-bass-wavetable.json          every value written, its unit, how sure it is, and why

Unlike Vital, Wavetable cannot be hosted here, so nothing is rendered: the proof is the file loading in Live and Loudon's ear.
The preset starts from Live's factory init Wavetable (GPD's decompressed copy), so nothing is inherited from a designed sound.

What this cycle settled from evidence on this Mac, not the manual (2026-11-17):
  * Basic Shapes is four 1024-sample frames, measured from Live's own file
    (App-Resources/Builtin/Samples/Vector/Sprites/Vector_Sprite_Basics Basic Shapes.wav): sine, triangle, saw, square.
    Its harmonics prove it: frame 3 holds only odd harmonics at 1/n, frame 2 every harmonic at 1/n. So the square is Position 1.0.
  * The hidden modulation slots, read from the 14 factory presets' routings: slot 5 sits on Amp at exactly 50 % in 11 of them
    (velocity to volume, Wavetable's default), slot 7 on pitch at 1/24 (bend, ±2 of 48 semitones), slot 6 on pitch at −1 in
    Bunker Kick (key pitch cancelled: a fixed-pitch kick) and on Filter 1 at 1.0 in Vocal Territory (key tracking), slot 9 on
    both LFOs' amount at 100 % (mod wheel fades vibrato in), slot 12 a near-copy of slot 9 (MPE slide). Slot 1 drives Bunker
    Kick's pitch and filter at 100 %, a pitch envelope. So slots 0–4 are the Matrix's rows in order: Amp Env, Env 2, Env 3,
    LFO 1, LFO 2, and the filter pluck is Env 2 on slot 1. Strong, not yet read off the Matrix in Live; GPD's census reads slot 1 as Env 3,
    so Env 3 carries the same pluck and the sound is right under either reading.
  * The filter's slope is its own switch, Voice_Filter1_Slope (1 = 24 dB), apart from the circuit: factory presets pair slope 1
    with circuits 1, 2 and 3. GPD's describer reads the slope from the circuit index instead and calls this preset 12 dB.
  * MonoPoly is 0 for mono: Abdominal Bass, 37th Street and A Wobble Modwheel (bass, lead, mono wobble) carry 0; the init's 1 is poly.
Still a reading, not a sighting: the filter-envelope amount as a share of the knob's ten octaves (20 Hz–20.48 kHz), the
sub's Transpose index (1 = an octave down), and Clean's index (0) in the circuit list.
"""
import sys, os, json, math, datetime, pathlib, shutil, importlib.util
import yaml, mido

HERE = pathlib.Path(__file__).parent
GPD = HERE.parents[1] / "Generative Preset Development" / "ableton-wavetable"
sys.path.insert(0, str(GPD))
from wavetable_writer import read_adv, write_adv, get_param       # noqa: E402
from generate_preset import set_any, set_mod, get_mods, set_text   # noqa: E402

CARD = sys.argv[1] if len(sys.argv) > 1 else "house-bass"
INIT = GPD / "decompressed-samples" / "Instruments__Wavetable.xml"
TAG = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--tag=")), "")
OUT = HERE / "proofs" / f"{datetime.date.today().isoformat()}-on-wavetable{'-' + TAG if TAG else ''}"
KNOB_OCTAVES = math.log2(20480 / 20)          # Filter 1 Freq runs 20 Hz to 20.48 kHz: ten octaves
SLOT = {"amp_env": 0, "env2": 1, "env3": 2, "lfo1": 3, "lfo2": 4, "velocity": 5, "note": 6, "aftertouch": 8, "modwheel": 9, "slide": 12}


def house_bass(voc):
    """The card's mappings.wavetable rows, in Wavetable's own parameter names. Each entry: (param, value, unit, sure, why)."""
    T = lambda w: float(voc["time"][w])
    rel = 0.18   # both releases: Vital measured 1.8x the 'short' word (a stage that ends at its time); assumed the same here
    depth_oct = 3.5
    return [
        ("MonoPoly", 0, "0 mono · 1 poly", "near", "mode: mono; 0 is what the factory mono bass and leads carry"),
        ("Voice_Global_Glide", 0, "s", "exact", "glide: none"),
        ("Voice_Unison_Mode", 0, "0 none", "exact", "one voice, no unison"),
        ("Voice_Oscillator1_On", "true", "", "exact", "osc 1 on"),
        ("SpriteName1", "Basic Shapes", "wavetable name", "exact", "Live's own sine–triangle–saw–square table"),
        ("Voice_Oscillator1_Wavetables_WavePosition", 1.0, "0..1 across 4 frames", "exact", "the square frame, measured from the table's harmonics"),
        ("Voice_Oscillator1_Effects_EffectMode", 0, "0 none", "exact", "no warp or fold on the square"),
        ("Voice_Oscillator1_Gain", 1.0, "linear", "exact", "osc 1 at full"),
        ("Voice_Oscillator2_On", "false", "", "exact", "osc 2 not used"),
        ("Voice_SubOscillator_On", "true", "", "exact", "the sub on"),
        ("Voice_SubOscillator_Tone", 0, "0 = pure sine", "exact", "a sine"),
        ("Voice_SubOscillator_Transpose", 1, "index; 1 = one octave down", "near", "one octave under osc 1; the index's meaning is read, not seen"),
        ("Voice_SubOscillator_Gain", 0.5011875, "linear (−6 dB)", "exact", "half of osc 1"),
        ("Voice_Filter1_On", "true", "", "exact", "filter 1 on"),
        ("Voice_Filter1_Type", 0, "0 lowpass/highpass", "exact", "low pass"),
        ("Voice_Filter1_CircuitLpHp", 0, "0 Clean", "near", "Clean: closest to the reference voice's neutral filter; OSR or MS2 add grit, a taste move"),
        ("Voice_Filter1_Slope", 1, "0 = 12 dB · 1 = 24 dB", "near", "24 dB, the essential slope"),
        ("Voice_Filter1_Frequency", 300.0, "Hz", "exact", "'dark', vocabulary.yaml"),
        ("Voice_Filter1_Resonance", 0.4, "0..1.25 (shown as %)", "near", "a clear vowel, short of a whistle"),
        ("Voice_Filter2_On", "false", "", "exact", "filter 2 off"),
        ("Voice_Modulators_AmpEnvelope_Times_Attack", T("fast"), "s", "near", "'fast'"),
        ("Voice_Modulators_AmpEnvelope_Times_Decay", T("medium"), "s", "near", "'medium'"),
        ("Voice_Modulators_AmpEnvelope_Sustain", 0.7, "linear (−3 dB)", "near", "'held', 70 %"),
        ("Voice_Modulators_AmpEnvelope_Times_Release", rel, "s", "near", "'short', lengthened as Vital needed"),
        ("Voice_Modulators_Envelope2_Times_Attack", T("instant"), "s", "near", "'instant'"),
        ("Voice_Modulators_Envelope2_Times_Decay", T("short"), "s", "near", "'short': the pluck"),
        ("Voice_Modulators_Envelope2_Values_Initial", 0.0, "0..1", "exact", "starts closed"),
        ("Voice_Modulators_Envelope2_Values_Peak", 1.0, "0..1", "exact", "full peak"),
        ("Voice_Modulators_Envelope2_Values_Sustain", 0.0, "0..1", "exact", "'zero': the pluck lives in the filter"),
        ("Voice_Modulators_Envelope2_Values_Final", 0.0, "0..1", "exact", "ends closed"),
        ("Voice_Modulators_Envelope2_Times_Release", rel, "s", "near", "'short'"),
    ] + [  # Env 3 given the same pluck: GPD's census reads slot 1 as Env 3, this file reads it as Env 2; either way the filter plucks
        (n.replace("Envelope2", "Envelope3"), v, u, s, "the same as Env 2, a hedge on which envelope slot 1 is")
        for n, v, u, s, _ in [
            ("Voice_Modulators_Envelope2_Times_Attack", T("instant"), "s", "near", ""),
            ("Voice_Modulators_Envelope2_Times_Decay", T("short"), "s", "near", ""),
            ("Voice_Modulators_Envelope2_Values_Initial", 0.0, "0..1", "exact", ""),
            ("Voice_Modulators_Envelope2_Values_Peak", 1.0, "0..1", "exact", ""),
            ("Voice_Modulators_Envelope2_Values_Sustain", 0.0, "0..1", "exact", ""),
            ("Voice_Modulators_Envelope2_Values_Final", 0.0, "0..1", "exact", ""),
            ("Voice_Modulators_Envelope2_Times_Release", rel, "s", "near", "")]
    ], [
        ("Voice_Filter1_Frequency", SLOT["env2"], round(depth_oct / KNOB_OCTAVES, 4), "near",
         f"Env 2 opens the cutoff about {depth_oct} octaves, near 3.4 kHz, read as {depth_oct} of the knob's ten octaves"),
        ("Voice_Oscillator1_Wavetables_WavePosition", SLOT["modwheel"], 0.0, "exact", "the init's mod wheel on wave position, cleared: the square stays a square"),
        ("Voice_Oscillator1_Wavetables_WavePosition", SLOT["slide"], 0.0, "exact", "its MPE copy, cleared"),
        ("Voice_Oscillator1_Effects_Effect1", SLOT["aftertouch"], 0.0, "exact", "the init's pressure on osc effect, cleared"),
    ]


# Pluck Bass (2026-11-29): the times are the ones fitted on Vital, whose stages, like Wavetable's, end at their time; the reference's
# are Moog 95 % points that ring on. Velocity is hidden slot 5: it scales Env 2's peak (Envelope2_Values_Peak is a Matrix target,
# the mod wheel drives it in one factory preset), so a hard note's pluck opens the filter further and a soft one's less. The rise
# is the site voice's: the filter envelope opens 1.05 + 0.035 x velocity octaves, 1.05 at velocity 0 and 5.5 at 127.
PLUCK = {"fdecay": 0.0154, "adecay": 0.0986}     # overwritten below by the Vital fit's numbers when on-plugins.py has run


def pluck_bass(voc):
    T = lambda w: float(voc["time"][w])
    fit = sorted((HERE / "proofs").glob("*-pluck-bass/pluck-bass-compare.json"))
    k = dict(PLUCK)
    if fit:
        k.update({kk: v for kk, v in json.load(open(fit[-1]))["synths"]["vital"]["chose"].items() if kk in ("fdecay", "adecay")})
    top = 5.5; floor = 1.05
    return [
        ("MonoPoly", 0, "0 mono · 1 poly", "near", "mode: mono"),
        ("Voice_Global_Glide", 0, "s", "exact", "glide: none"),
        ("Voice_Unison_Mode", 0, "0 none", "exact", "one voice, no unison"),
        ("Voice_Oscillator1_On", "true", "", "exact", "osc 1 on"),
        ("SpriteName1", "Basic Shapes", "wavetable name", "exact", "Live's own sine–triangle–saw–square table"),
        ("Voice_Oscillator1_Wavetables_WavePosition", 2 / 3, "0..1 across 4 frames", "exact", "the saw frame, the third of four"),
        ("Voice_Oscillator1_Effects_EffectMode", 0, "0 none", "exact", "no warp or fold on the saw"),
        ("Voice_Oscillator1_Gain", 1.0, "linear", "exact", "osc 1 at full"),
        ("Voice_Oscillator2_On", "false", "", "exact", "osc 2 not used"),
        ("Voice_SubOscillator_On", "false", "", "exact", "no sub: one saw"),
        ("Voice_Filter1_On", "true", "", "exact", "filter 1 on"),
        ("Voice_Filter1_Type", 0, "0 lowpass/highpass", "exact", "low pass"),
        ("Voice_Filter1_CircuitLpHp", 0, "0 Clean", "near", "Clean, the neutral one"),
        ("Voice_Filter1_Slope", 1, "0 = 12 dB · 1 = 24 dB", "near", "24 dB"),
        ("Voice_Filter1_Frequency", 150.0, "Hz", "exact", "'dark' where the reference sits at C2 (300 Hz at middle C, half keytracking)"),
        ("Voice_Filter1_Resonance", 0.15, "0..1.25 (shown as %)", "near", "'little': a 'tk' on the front of the pluck"),
        ("Voice_Filter2_On", "false", "", "exact", "filter 2 off"),
        ("Voice_Modulators_AmpEnvelope_Times_Attack", T("instant"), "s", "near", "'instant'"),
        ("Voice_Modulators_AmpEnvelope_Times_Decay", k["adecay"], "s", "near", "'short', as fitted on Vital"),
        ("Voice_Modulators_AmpEnvelope_Sustain", 0.0, "linear", "exact", "'zero': plucked"),
        ("Voice_Modulators_AmpEnvelope_Times_Release", k["adecay"], "s", "near", "'same as decay'"),
        ("Voice_Modulators_Envelope2_Times_Attack", T("instant"), "s", "near", "'instant'"),
        ("Voice_Modulators_Envelope2_Times_Decay", k["fdecay"], "s", "near", "'fast': the pluck, as fitted on Vital"),
        ("Voice_Modulators_Envelope2_Values_Initial", 0.0, "0..1", "exact", "starts closed"),
        ("Voice_Modulators_Envelope2_Values_Peak", round(floor / top, 4), "0..1", "near", f"the floor: {floor} of {top} octaves, what velocity 0 opens"),
        ("Voice_Modulators_Envelope2_Values_Sustain", 0.0, "0..1", "exact", "'zero': nothing stays open"),
        ("Voice_Modulators_Envelope2_Values_Final", 0.0, "0..1", "exact", "ends closed"),
        ("Voice_Modulators_Envelope2_Times_Release", k["fdecay"], "s", "near", "the same as its decay"),
    ] + [  # the house bass's hedge on which envelope slot 1 is: Env 3 carries the same pluck, and velocity raises its peak too
        (n.replace("Envelope2", "Envelope3"), v, u, s_, "the same as Env 2, a hedge on which envelope slot 1 is")
        for n, v, u, s_, _ in [
            ("Voice_Modulators_Envelope2_Times_Attack", T("instant"), "s", "near", ""),
            ("Voice_Modulators_Envelope2_Times_Decay", k["fdecay"], "s", "near", ""),
            ("Voice_Modulators_Envelope2_Values_Initial", 0.0, "0..1", "exact", ""),
            ("Voice_Modulators_Envelope2_Values_Peak", round(floor / top, 4), "0..1", "near", ""),
            ("Voice_Modulators_Envelope2_Values_Sustain", 0.0, "0..1", "exact", ""),
            ("Voice_Modulators_Envelope2_Values_Final", 0.0, "0..1", "exact", ""),
            ("Voice_Modulators_Envelope2_Times_Release", k["fdecay"], "s", "near", "")]
    ], [
        ("Voice_Modulators_Envelope3_Values_Peak", SLOT["velocity"], round(1 - floor / top, 4), "near", "the same velocity route on Env 3, the hedge"),
        ("Voice_Filter1_Frequency", SLOT["env2"], round(top / KNOB_OCTAVES, 4), "near",
         f"Env 2 at full peak opens the cutoff {top} octaves, read as {top} of the knob's ten; the peak sets how much of it a note gets"),
        ("Voice_Modulators_Envelope2_Values_Peak", SLOT["velocity"], round(1 - floor / top, 4), "near",
         "velocity raises Env 2's peak from the floor to full: a hard note is a brighter note. Read, not seen: a Matrix amount on a 0..1 target"),
        ("Voice_Global_AmpModulation", SLOT["velocity"], 0.5, "near", "velocity on the amp at Wavetable's default 50 %, kept"),
        ("Voice_Oscillator1_Wavetables_WavePosition", SLOT["modwheel"], 0.0, "exact", "the init's mod wheel on wave position, cleared: the saw stays a saw"),
        ("Voice_Oscillator1_Wavetables_WavePosition", SLOT["slide"], 0.0, "exact", "its MPE copy, cleared"),
        ("Voice_Oscillator1_Effects_Effect1", SLOT["aftertouch"], 0.0, "exact", "the init's pressure on osc effect, cleared"),
    ]


# Acid Bass (2026-11-29): the third card. Mono with Glide, so a tied note (one that starts while the one before is held) slides into
# pitch; Wavetable's mono mode glides on overlapping notes and, read from the manual rather than seen, does not retrigger the
# envelopes on a legato note. High resonance, a medium filter decay so each sixteenth is a sweep down, and velocity on Env 2's peak
# as the accent. The times are the ones fitted on Vital when on-acid.py has run. Keytracking at half is the Note row on Filter 1 Freq
# (hidden slot 6, which the factory preset Vocal Territory carries at 1.0 as full key tracking), read, not seen.
ACID = {"fdecay": 0.575, "frelease": 0.0986, "adecay": 0.575, "arelease": 0.0986, "res": 0.7}


def acid_bass(voc):
    T = lambda w: float(voc["time"][w])
    fit = sorted((HERE / "proofs").glob("*-acid-bass/acid-bass-compare.json"))
    k = dict(ACID)
    if fit:
        k.update({kk: v for kk, v in json.load(open(fit[-1]))["synths"]["vital"]["chose"].items() if kk in ("fdecay", "frelease", "adecay", "arelease")})
    floor = 2.45; top = floor + 1.5 * 1.27      # the site voice: 'generous' 3.5 oct + 'accent' 1.5 oct x (velocity/100 - 0.7), velocity 0 to 127
    glide = float(voc["glide"]["short"])
    return [
        ("MonoPoly", 0, "0 mono · 1 poly", "near", "mode: mono legato; Wavetable's mono glides on overlapping notes"),
        ("Voice_Global_Glide", glide, "s", "near", "'short' glide, 60 ms: tied notes slide; whether Wavetable retriggers the envelopes on a tied note is read, not seen"),
        ("Voice_Unison_Mode", 0, "0 none", "exact", "one voice, no unison"),
        ("Voice_Oscillator1_On", "true", "", "exact", "osc 1 on"),
        ("SpriteName1", "Basic Shapes", "wavetable name", "exact", "Live's own sine–triangle–saw–square table"),
        ("Voice_Oscillator1_Wavetables_WavePosition", 2 / 3, "0..1 across 4 frames", "exact", "the saw frame, the third of four"),
        ("Voice_Oscillator1_Effects_EffectMode", 0, "0 none", "exact", "no warp or fold on the saw"),
        ("Voice_Oscillator1_Gain", 1.0, "linear", "exact", "osc 1 at full"),
        ("Voice_Oscillator2_On", "false", "", "exact", "osc 2 not used"),
        ("Voice_SubOscillator_On", "false", "", "exact", "no sub: one saw"),
        ("Voice_Filter1_On", "true", "", "exact", "filter 1 on"),
        ("Voice_Filter1_Type", 0, "0 lowpass/highpass", "exact", "low pass"),
        ("Voice_Filter1_CircuitLpHp", 0, "0 Clean", "near", "Clean, the neutral one; MS2 is the ladder if the ear wants the 303's growl"),
        ("Voice_Filter1_Slope", 1, "0 = 12 dB · 1 = 24 dB", "near", "24 dB: Wavetable has no 18, and the site's voice rounds 18 to 24 too"),
        ("Voice_Filter1_Frequency", 150.0, "Hz", "exact", "'dark' where the reference sits at C2 (300 Hz at middle C, half keytracking)"),
        ("Voice_Filter1_Resonance", k["res"], "0..1.25 (shown as %)", "near", "'high': the whistle on the sweep; Vital's fitted knob carried over as a start"),
        ("Voice_Filter2_On", "false", "", "exact", "filter 2 off"),
        ("Voice_Modulators_AmpEnvelope_Times_Attack", T("instant"), "s", "near", "'instant'"),
        ("Voice_Modulators_AmpEnvelope_Times_Decay", k["adecay"], "s", "near", "'medium', as fitted on Vital"),
        ("Voice_Modulators_AmpEnvelope_Sustain", 0.0, "linear", "exact", "'zero': the body dies with the sweep"),
        ("Voice_Modulators_AmpEnvelope_Times_Release", k["arelease"], "s", "near", "'short', as fitted on Vital"),
        ("Voice_Modulators_Envelope2_Times_Attack", T("instant"), "s", "near", "'instant'"),
        ("Voice_Modulators_Envelope2_Times_Decay", k["fdecay"], "s", "near", "'medium': the sweep, as fitted on Vital"),
        ("Voice_Modulators_Envelope2_Values_Initial", 0.0, "0..1", "exact", "starts closed"),
        ("Voice_Modulators_Envelope2_Values_Peak", round(floor / top, 4), "0..1", "near", f"the floor: {floor} of {round(top, 2)} octaves, what velocity 0 opens"),
        ("Voice_Modulators_Envelope2_Values_Sustain", 0.0, "0..1", "exact", "'zero': every note is a sweep down"),
        ("Voice_Modulators_Envelope2_Values_Final", 0.0, "0..1", "exact", "ends closed"),
        ("Voice_Modulators_Envelope2_Times_Release", k["frelease"], "s", "near", "'short'"),
    ] + [  # the hedge on which envelope slot 1 is: Env 3 carries the same sweep
        (n.replace("Envelope2", "Envelope3"), v, u, s_, "the same as Env 2, a hedge on which envelope slot 1 is")
        for n, v, u, s_, _ in [
            ("Voice_Modulators_Envelope2_Times_Attack", T("instant"), "s", "near", ""),
            ("Voice_Modulators_Envelope2_Times_Decay", k["fdecay"], "s", "near", ""),
            ("Voice_Modulators_Envelope2_Values_Initial", 0.0, "0..1", "exact", ""),
            ("Voice_Modulators_Envelope2_Values_Peak", round(floor / top, 4), "0..1", "near", ""),
            ("Voice_Modulators_Envelope2_Values_Sustain", 0.0, "0..1", "exact", ""),
            ("Voice_Modulators_Envelope2_Values_Final", 0.0, "0..1", "exact", ""),
            ("Voice_Modulators_Envelope2_Times_Release", k["frelease"], "s", "near", "")]
    ], [
        ("Voice_Modulators_Envelope3_Values_Peak", SLOT["velocity"], round(1 - floor / top, 4), "near", "the same accent on Env 3, the hedge"),
        ("Voice_Filter1_Frequency", SLOT["env2"], round(top / KNOB_OCTAVES, 4), "near",
         f"Env 2 at full peak opens the cutoff {round(top, 2)} octaves, read as {round(top, 2)} of the knob's ten; the peak sets how much of it a note gets"),
        ("Voice_Modulators_Envelope2_Values_Peak", SLOT["velocity"], round(1 - floor / top, 4), "near",
         "the accent: velocity raises Env 2's peak from the floor to full, so an accented note is a bigger sweep. Read, not seen"),
        ("Voice_Filter1_Frequency", SLOT["note"], 0.5, "near", "half keytracking, as the reference: the Note row at 50 % (Vocal Territory carries it at 100 % as full tracking). Read, not seen"),
        ("Voice_Global_AmpModulation", SLOT["velocity"], 0.5, "near", "velocity on the amp at Wavetable's default 50 %, kept: the reference's level follows velocity too"),
        ("Voice_Oscillator1_Wavetables_WavePosition", SLOT["modwheel"], 0.0, "exact", "the init's mod wheel on wave position, cleared: the saw stays a saw"),
        ("Voice_Oscillator1_Wavetables_WavePosition", SLOT["slide"], 0.0, "exact", "its MPE copy, cleared"),
        ("Voice_Oscillator1_Effects_Effect1", SLOT["aftertouch"], 0.0, "exact", "the init's pressure on osc effect, cleared"),
    ]


# Moog Bass (2026-12-01): the fourth card. A saw on Osc 1 and a square an octave down on Osc 2 at equal level, the zipper: the square's
# odd partials fall between the saw's, so the two read as one fat wave. The filter envelope bites and then holds slightly open on a low
# sustain, the first card whose filter does not close; the amp holds at 'held' (0.7). The ladder is Wavetable's PRD circuit (Live's
# ladder model, after the Moog Prodigy), read as index 4 of Clean, OSR, MS2, SMP, PRD from the order Live shows them, not seen in the
# file; the light drive is Filter 1 Drive at 3 dB. The times, the sustain and the envelope depth are the ones fitted on Vital when
# on-moog.py has run; the cutoff stays the reference's 150 Hz at C2, since Vital's fitted 460 Hz is its own ladder's offset, not ours.
MOOG = {"fdecay": 0.0986, "adecay": 0.575, "arelease": 0.0986, "depth_oct": 2.0, "fsus": 0.46}


def moog_bass(voc):
    T = lambda w: float(voc["time"][w])
    fit = sorted((HERE / "proofs").glob("*-moog-bass*/moog-bass-compare.json"), key=lambda f: f.stat().st_mtime)   # the newest fit, a tagged folder included
    k = dict(MOOG)
    if fit:
        k.update({kk: v for kk, v in json.load(open(fit[-1]))["synths"]["vital"]["chose"].items() if kk in MOOG})
    return [
        ("MonoPoly", 0, "0 mono · 1 poly", "near", "mode: mono, as a Minimoog"),
        ("Voice_Global_Glide", 0, "s", "exact", "glide: none, the taste default"),
        ("Voice_Unison_Mode", 0, "0 none", "exact", "one voice, no unison"),
        ("Voice_Oscillator1_On", "true", "", "exact", "osc 1 on"),
        ("SpriteName1", "Basic Shapes", "wavetable name", "exact", "Live's own sine–triangle–saw–square table"),
        ("Voice_Oscillator1_Wavetables_WavePosition", 2 / 3, "0..1 across 4 frames", "exact", "the saw frame, the third of four: all the harmonics"),
        ("Voice_Oscillator1_Effects_EffectMode", 0, "0 none", "exact", "no warp or fold on the saw"),
        ("Voice_Oscillator1_Gain", 1.0, "linear", "exact", "osc 1 at full"),
        ("Voice_Oscillator2_On", "true", "", "exact", "osc 2 on: the square under the saw"),
        ("SpriteName2", "Basic Shapes", "wavetable name", "exact", "the same table"),
        ("Voice_Oscillator2_Wavetables_WavePosition", 1.0, "0..1 across 4 frames", "exact", "the square frame, the last of four: odd harmonics only"),
        ("Voice_Oscillator2_Pitch_Transpose", -12, "semitones", "exact", "an octave under the saw: a complete series between them"),
        ("Voice_Oscillator2_Gain", 1.0, "linear", "near", "'equal to osc1'; Vital's fitted level said equal too"),
        ("Voice_SubOscillator_On", "false", "", "exact", "no sub: Osc 2 is the low octave"),
        ("Voice_Filter1_On", "true", "", "exact", "filter 1 on"),
        ("Voice_Filter1_Type", 0, "0 lowpass/highpass", "exact", "low pass"),
        ("Voice_Filter1_CircuitLpHp", 4, "0 Clean · 1 OSR · 2 MS2 · 3 SMP · 4 PRD", "unchecked", "PRD, the ladder: index read from the order Live lists them, not seen in a file"),
        ("Voice_Filter1_Slope", 1, "0 = 12 dB · 1 = 24 dB", "exact", "24 dB: four poles"),
        ("Voice_Filter1_Frequency", 150.0, "Hz", "near", "'dark' where the reference sits at C2 (300 Hz at middle C, half keytracking)"),
        ("Voice_Filter1_Resonance", 0.15, "0..1.25 (shown as %)", "near", "'little'"),
        ("Voice_Filter1_Drive", 3.0, "dB", "near", "'light': warmth in the filter; the reference voice has none, so this is the card's, not the render's"),
        ("Voice_Filter2_On", "false", "", "exact", "filter 2 off"),
        ("Voice_Modulators_AmpEnvelope_Times_Attack", T("instant"), "s", "near", "'instant'"),
        ("Voice_Modulators_AmpEnvelope_Times_Decay", k["adecay"], "s", "near", "'medium', as fitted on Vital"),
        ("Voice_Modulators_AmpEnvelope_Sustain", 0.7, "linear", "near", "'held': the note holds while the key is down"),
        ("Voice_Modulators_AmpEnvelope_Times_Release", k["arelease"], "s", "near", "'short', as fitted on Vital"),
        ("Voice_Modulators_Envelope2_Times_Attack", T("instant"), "s", "near", "'instant'"),
        ("Voice_Modulators_Envelope2_Times_Decay", k["fdecay"], "s", "near", "'short': the bite, as fitted on Vital"),
        ("Voice_Modulators_Envelope2_Values_Initial", 0.0, "0..1", "exact", "starts closed"),
        ("Voice_Modulators_Envelope2_Values_Peak", 1.0, "0..1", "exact", "full peak: no velocity on this card"),
        ("Voice_Modulators_Envelope2_Values_Sustain", round(k["fsus"], 4), "0..1", "near", "'low': the filter settles slightly open, as fitted on Vital"),
        ("Voice_Modulators_Envelope2_Values_Final", 0.0, "0..1", "exact", "ends closed"),
        ("Voice_Modulators_Envelope2_Times_Release", k["arelease"], "s", "near", "'short', with the amp"),
    ] + [  # the hedge on which envelope slot 1 is: Env 3 carries the same bite
        (n.replace("Envelope2", "Envelope3"), v, u, s_, "the same as Env 2, a hedge on which envelope slot 1 is")
        for n, v, u, s_, _ in [
            ("Voice_Modulators_Envelope2_Times_Attack", T("instant"), "s", "near", ""),
            ("Voice_Modulators_Envelope2_Times_Decay", k["fdecay"], "s", "near", ""),
            ("Voice_Modulators_Envelope2_Values_Initial", 0.0, "0..1", "exact", ""),
            ("Voice_Modulators_Envelope2_Values_Peak", 1.0, "0..1", "exact", ""),
            ("Voice_Modulators_Envelope2_Values_Sustain", round(k["fsus"], 4), "0..1", "near", ""),
            ("Voice_Modulators_Envelope2_Values_Final", 0.0, "0..1", "exact", ""),
            ("Voice_Modulators_Envelope2_Times_Release", k["arelease"], "s", "near", "")]
    ], [
        ("Voice_Filter1_Frequency", SLOT["env2"], round(k["depth_oct"] / KNOB_OCTAVES, 4), "near",
         f"Env 2 opens the cutoff {k['depth_oct']} octaves, read as {k['depth_oct']} of the knob's ten"),
        ("Voice_Filter1_Frequency", SLOT["note"], 0.5, "near", "half keytracking, as the reference: the Note row at 50 %. Read, not seen"),
        ("Voice_Global_AmpModulation", SLOT["velocity"], 0.5, "near", "velocity on the amp at Wavetable's default 50 %, kept; the line is all velocity 100"),
        ("Voice_Oscillator1_Wavetables_WavePosition", SLOT["modwheel"], 0.0, "exact", "the init's mod wheel on wave position, cleared: the saw stays a saw"),
        ("Voice_Oscillator1_Wavetables_WavePosition", SLOT["slide"], 0.0, "exact", "its MPE copy, cleared"),
        ("Voice_Oscillator1_Effects_Effect1", SLOT["aftertouch"], 0.0, "exact", "the init's pressure on osc effect, cleared"),
    ]


def midi_tied_line(card, path):
    """the reference's sixteenth line as a clip, the third and fifth notes tied: each begins at its time while the note before holds on
    0.02 beats past it, so a mono synth in Live glides into it; an untied note ends 10 ms before the next"""
    r = card["render"]; tpb = 480; NOTE = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
    num = lambda n: 12 * (int(n[-1]) + 1) + NOTE[n[0]] + (1 if "#" in n else -1 if n[1:2] == "b" else 0)
    ns = [num(n) for n in r["note"]]; vs = r["velocity"]; n = len(ns); unit = tpb // 4; tied = (2, 4)
    gap = round(0.01 / (60 / r["tempo"]) * tpb); ev = []
    for i in range(n):
        on = i * unit; j = i + 1
        while j < n and j in tied: j += 1
        off = (j * unit - gap) if j < n else on + round(unit * 0.95)
        if i + 1 < n and (i + 1) in tied: off = (i + 1) * unit + round(0.02 * tpb)
        ev += [(on, mido.Message("note_on", note=ns[i], velocity=vs[i])), (off, mido.Message("note_off", note=ns[i], velocity=0))]
    mid = mido.MidiFile(ticks_per_beat=tpb); tr = mido.MidiTrack(); mid.tracks.append(tr)
    tr.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(r["tempo"]), time=0))
    tr.append(mido.MetaMessage("track_name", name=f"{card['name']} - reference notes", time=0)); now = 0
    for t, m in sorted(ev, key=lambda e: (e[0], e[1].type == "note_off")):
        tr.append(m.copy(time=t - now)); now = t
    tr.append(mido.MetaMessage("end_of_track", time=4 * tpb - now))
    mid.save(path)


def moog_line(card, path):
    """the Moog bass as the site's voice plays it, read by on-moog.py's schedule (its written rhythm since 2026-12-01), as a clip"""
    spec = importlib.util.spec_from_file_location("on_moog", HERE / "on-moog.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    m.write_mid(m.schedule(card), card["render"]["tempo"], path)


def midi_line(card, path):
    """the reference's mono line as a clip: one note per eighth, each held to 10 ms before the next, at the card's velocities"""
    r = card["render"]; tpb = 480; NOTE = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
    num = lambda n: 12 * (int(n[-1]) + 1) + NOTE[n[0]] + (1 if "#" in n else -1 if n[1:2] == "b" else 0)
    mid = mido.MidiFile(ticks_per_beat=tpb); tr = mido.MidiTrack(); mid.tracks.append(tr)
    tr.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(r["tempo"]), time=0))
    tr.append(mido.MetaMessage("track_name", name=f"{card['name']} - reference notes", time=0))
    gap = round(0.01 / (60 / r["tempo"]) * tpb); now = 0
    vs = r["velocity"] if isinstance(r["velocity"], list) else [r["velocity"]] * len(r["note"])   # one velocity for every note (the Moog bass)
    for i, (n, v) in enumerate(zip(r["note"], vs)):
        on = i * tpb // 2; off = on + tpb // 2 - gap
        tr.append(mido.Message("note_on", note=num(n), velocity=v, time=on - now)); now = on
        tr.append(mido.Message("note_off", note=num(n), velocity=0, time=off - now)); now = off
    tr.append(mido.MetaMessage("end_of_track", time=4 * tpb - now))
    mid.save(path)


def midi_pattern(card, path):
    """One bar of the reference's notes as a clip: four offbeat eighths, each a 16th long (the site voice's reading)."""
    r = card["render"]; tpb = 480
    mid = mido.MidiFile(ticks_per_beat=tpb); tr = mido.MidiTrack(); mid.tracks.append(tr)
    tr.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(r["tempo"]), time=0))
    tr.append(mido.MetaMessage("track_name", name=f"{card['name']} - reference notes", time=0))
    note = 36  # C2 in the site's naming; Live names MIDI 36 'C1'
    now = 0
    for i in range(4):
        on = i * tpb + tpb // 2; off = on + tpb // 4
        tr.append(mido.Message("note_on", note=note, velocity=r.get("velocity", 100), time=on - now)); now = on
        tr.append(mido.Message("note_off", note=note, velocity=0, time=off - now)); now = off
    tr.append(mido.MetaMessage("end_of_track", time=4 * tpb - now))
    mid.save(path)


def main():
    assert CARD in ("house-bass", "pluck-bass", "acid-bass", "moog-bass"), "only the house, pluck, acid and Moog basses have Wavetable builders so far"
    card = yaml.safe_load(open(HERE / "cards" / f"{CARD}.yaml")); voc = yaml.safe_load(open(HERE / "vocabulary.yaml"))
    OUT.mkdir(parents=True, exist_ok=True)
    xml = read_adv(str(INIT)); params, mods = {"pluck-bass": pluck_bass, "acid-bass": acid_bass, "moog-bass": moog_bass}.get(CARD, house_bass)(voc); log = []
    for name, val, unit, sure, why in params:
        if name.startswith("SpriteName"):
            xml = set_text(xml, name, val)
        else:
            xml = set_any(xml, name, val)
        log.append({"param": name, "value": val, "unit": unit, "sure": sure, "why": why})
    for target, slot, amt, sure, why in mods:
        xml = set_mod(xml, target, slot, amt)
        log.append({"param": f"{target} ← slot {slot}", "value": amt, "unit": "share of the knob's range", "sure": sure, "why": why})
    name = f"{card['name']} (Synth Templates)"
    xml = set_text(xml, "UserName", name)
    # read every written value back from the XML before it goes out
    for e in log:
        if "←" in e["param"] or e["param"] in ("MonoPoly", "SpriteName1", "SpriteName2", "Voice_Unison_Mode", "Voice_Oscillator1_Effects_EffectMode"):
            continue
        got = get_param(xml, e["param"])
        want = e["value"]
        ok = (str(got).lower() == str(want).lower()) if isinstance(want, str) else abs(float(got) - float(want)) < 1e-6
        assert ok, (e["param"], got, want)
    adv = OUT / f"{name}.adv"; size = write_adv(xml, str(adv))
    {"pluck-bass": midi_line, "acid-bass": midi_tied_line, "moog-bass": moog_line}.get(CARD, midi_pattern)(card, OUT / f"{CARD}-pattern.mid")
    shutil.copy(HERE / "renders" / f"{CARD}.wav", OUT / f"{CARD}-reference.wav")
    mods_after = {k: v for k, v in get_mods(xml).items()}
    json.dump({"card": CARD, "preset": adv.name, "bytes": size, "from": "Live 12 factory init Wavetable",
               "written": log, "routings_after": mods_after,
               "slots": {"0": "Amp Env", "1": "Env 2", "2": "Env 3", "3": "LFO 1", "4": "LFO 2", "5": "Velocity", "6": "Note",
                         "7": "Pitch Bend", "8": "Aftertouch (pressure)", "9": "Mod Wheel", "12": "MPE Slide (copy of 9)",
                         "how": "read from the 14 factory presets' routings, 2026-11-17; not yet read off the Matrix in Live"},
               "basic_shapes_frames": ["sine", "triangle", "saw", "square"]},
              open(OUT / f"{CARD}-wavetable.json", "w"), indent=1)
    print(f"wrote {adv} ({size} B); routings now: {mods_after}")


if __name__ == "__main__":
    main()
