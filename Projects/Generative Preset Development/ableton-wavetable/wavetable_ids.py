"""What Wavetable's hidden numbers mean: modulation source slots and filter switches.

One place for every reader and writer in this folder (generator, reshaper, describer,
ear kit). Before 2026-12-03 each kept its own guess, and the guess was one slot off.

Source slots. Each modulation target in an .adv carries ModulationAmounts.0 … .12,
one per source column of the Matrix. The order below is the Matrix's own column
order (Matrix tab, then MIDI, then MPE). Evidence, strongest first:
  - Synth Templates' steward read it from factory presets (board, 2026-11-17).
  - slot-proof/touched_test.py over Live 12's 270 factory Wavetable presets: when a
    preset routes slot 2 its Env 3 is set up in 95% of them (80% across all
    presets); slot 3, LFO 1 in 99%; slot 4, LFO 2 in 96%. Under the old guess
    (slot 1 = Env 3, slot 2 = LFO 1, slot 3 = LFO 2) the "own source" was left
    untouched 18%, 4% and 9% of the time — no better than chance for Env 3.
  - slot 9 drives an LFO's amount in 139 of 270 presets: the mod wheel fading
    vibrato in. Slot 7 only ever lands on pitch: pitch bend.
  - the init patch: slot 5 -> Amp 50% (velocity), 7 -> Pitch 1/24 (bend ±2 of 48),
    11 -> Pitch 100% (MPE per-note bend), 12 -> Osc 1 Pos 33% (slide), 8 -> Osc 1
    FX 7% (pressure), 9 -> Osc 1 Pos 100% (mod wheel, which rests at 0).
Still to confirm by eye: open audition-kit/Z decoder/Z00 in Live, Matrix tab.
Slot 10 is used by 8 presets of 270; "Random" is the best guess and the least sure.
"""

SOURCES = {
    0: "Amp Env",
    1: "Env 2",
    2: "Env 3",
    3: "LFO 1",
    4: "LFO 2",
    5: "Velocity",
    6: "Note",
    7: "Pitch Bend",
    8: "Aftertouch",
    9: "Mod Wheel",
    10: "Random",
    11: "MPE Note PB",
    12: "MPE Slide",
}
SURE = {i: "factory evidence" for i in SOURCES}
SURE[10] = "guess"

PERFORMANCE = {"Velocity", "Note", "Pitch Bend", "Aftertouch", "Mod Wheel",
               "MPE Note PB", "MPE Slide"}

# the names recipes use
SLOT = {"amp_env": 0, "env": 1, "env2": 1, "env3": 2, "env_other": 2,
        "lfo1": 3, "lfo2": 4, "velocity": 5, "note": 6, "mod_wheel": 9}

# Filter switches. Type, circuit and slope are three separate parameters.
# Type follows the filter menu. Live 12's factory presets use 0-4 often and 5 once.
FILTER_TYPE = {"0": "low-pass", "1": "high-pass", "2": "band-pass", "3": "notch",
               "4": "morphing"}
# Voice_FilterN_CircuitLpHp: the circuit for low-pass and high-pass (5 values seen)
CIRCUIT_LPHP = {"0": "clean", "1": "OSR", "2": "MS2", "3": "SMP", "4": "PRD"}
# Voice_FilterN_CircuitBpNoMo: the circuit for band-pass, notch and morph
CIRCUIT_BPNOMO = {"0": "clean", "1": "OSR"}
# Voice_FilterN_Slope: its own switch, 0 or 1 (both seen with every circuit).
# 0 = 12 dB is menu order and the init's value, not yet read off the device.
SLOPE = {"0": "12 dB", "1": "24 dB"}


def filter_words(ftype, lphp, bpnomo, slope):
    """'clean 24 dB low-pass', 'OSR band-pass' — the words a synthesist would use."""
    t = FILTER_TYPE.get(str(ftype), "filter")
    if str(ftype) in ("0", "1"):
        circ = CIRCUIT_LPHP.get(str(lphp), "")
    else:
        circ = CIRCUIT_BPNOMO.get(str(bpnomo), "")
    sl = SLOPE.get(str(slope), "") if str(ftype) in ("0", "1") else ""
    return " ".join(w for w in (circ, sl, t) if w)
