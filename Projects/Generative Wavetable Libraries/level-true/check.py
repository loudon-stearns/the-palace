#!/usr/bin/env python3
"""check.py — the level baton's checks, asserted, and the files to hear.

  1. The crystal generator with --as-accepted gives back the accepted table.
  2. With the level held, every crystal frame sits on the straight line in
     power between its keyframes (within 0.01 dB).
  3. The packer's switch off gives back every shipped table (compare.json).
  4. With the level held, every blurred frame's power is the weighted mean
     of the powers it blends (within 0.01 dB), on the FM and AI cycles.
  5. Holding the level changes no frame's shape, only its gain (compare.json).
  6. The scale-up dip measure, old against new, on the unblurred FM orders.

Writes check.json, the leveled crystal table into crystal/, and the A/B.
    /usr/local/bin/python3 check.py      (run rebuild_beside.py and compare.py first)
"""
import json, sys
from pathlib import Path
import numpy as np, soundfile as sf

LT = Path(__file__).resolve().parent
B = LT.parent
sys.path[:0] = [str(LT), str(B / "crystal-bravais"), str(B / "akwf-import-pipeline"),
                str(B / "akwf-scale-up-fmsynth")]
import generate as G                     # noqa: E402
import pack_wavetable as PW              # noqa: E402
import scale_up as S                     # noqa: E402
from clm_writer import write_clm_wav     # noqa: E402

R, fails = {}, []


def ok(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        fails.append(msg)


def pdb(x):
    return 10 * np.log10(np.mean(np.asarray(x, float) ** 2, axis=-1))


# 1-2. crystal
K = G.build_keyframes(G.SERUM_SAMPLES_PER_FRAME)
acc = G.interpolate_table(K, G.N_FRAMES, level=False)
shipped, _ = sf.read(B / "crystal-bravais/crystal_bravais.wav")
d1 = float(np.abs(acc.astype(np.float32).ravel() - shipped).max())
ok(d1 < 1e-7, f"crystal --as-accepted gives back the shipped table (worst sample {d1:.1e})")
lev = G.interpolate_table(K, G.N_FRAMES, level=True)
kp, op = np.linspace(0, 1, 7), np.linspace(0, 1, G.N_FRAMES)
line = 10 * np.log10(np.interp(op, kp, np.mean(K ** 2, 1)))
off_acc, off_lev = pdb(acc) - line, pdb(lev) - line
off_lev -= np.median(off_lev)            # the table's one overall scale aside
off_acc -= np.median(off_acc)
ok(np.abs(off_lev).max() < 0.01, f"crystal, level held: frames on the power line within {np.abs(off_lev).max():.4f} dB")
R["crystal"] = {"accepted_off_line_db": [round(float(off_acc.min()), 2), round(float(off_acc.max()), 2)],
                "level_off_line_db": round(float(np.abs(off_lev).max()), 4)}
(LT / "crystal").mkdir(exist_ok=True)
write_clm_wav(lev.astype(np.float32), str(LT / "crystal/crystal_bravais_level.wav"), sample_rate=G.SAMPLE_RATE)
G.write_ableton_wav(G.interpolate_table(G.build_keyframes(G.SAMPLES_PER_FRAME), G.N_FRAMES, level=True),
                    str(LT / "crystal/crystal_bravais_level_ableton.wav"))

# 3, 5. compare.json
C = json.loads((LT / "compare.json").read_text())
ok(C.get("switch_off_vs_shipped_worst_sample", 1) == 0.0, "packer switch off gives back all 29 shipped tables, sample for sample")
ok(all(r["timbre_changed_db"] <= -100 for r in C["tables"]), "level held changes no frame's shape (all ≤ −100 dB)")

# 4. the blur's level, on two sources
def blur_target_db(fr, level):
    fr = np.asarray(fr, float); al = PW.align_rotations(fr); al = al - al.mean(1, keepdims=True)
    k = np.exp(-0.5 * (np.arange(-3, 4)) ** 2); k /= k.sum()
    pad = np.concatenate([al[:1].repeat(3, 0), al, al[-1:].repeat(3, 0)])
    target = np.convolve(np.mean(pad ** 2, 1), k[::-1], "valid")
    return pdb(PW.smooth_along_position(fr, 1.0, level=level)) - 10 * np.log10(target)

stems, cyc = S.load(S.DEFAULT_SRC)
cents = np.array([S.spectral_centroid(c, S.SR) for c in cyc])
ai = np.load(B / "ai-cycles/cycles.npz")
ai_fr = ai[ai.files[0]] if ai[ai.files[0]].ndim == 2 else None
srcs = {"akwf_fmsynth centroid": cyc[np.argsort(cents, kind="stable")]}
if ai_fr is not None:
    srcs["ai_cycles as stored"] = ai_fr
for nm, fr in srcs.items():
    b0, b1 = blur_target_db(fr, False), blur_target_db(fr, True)
    R[f"blur {nm}"] = {"old_median_db": round(float(np.median(b0)), 2), "old_worst_db": round(float(b0.min()), 2),
                       "old_best_db": round(float(b0.max()), 2), "level_worst_db": round(float(np.abs(b1).max()), 4)}
    ok(np.abs(b1).max() < 0.01, f"blur on {nm}: held within {np.abs(b1).max():.4f} dB "
       f"(was median {np.median(b0):.2f}, worst {b0.min():.2f} dB)")

# 6. the scale-up dip measure, old and new
o = np.argsort(cents, kind="stable")
old, new = S.morph_dips_db(cyc[o]), S.level_dips_db(cyc[o])
R["scale_up_dip_measure_fm_centroid_unblurred"] = {"old_mean_of_rms_worst_db": round(float(old.min()), 2),
                                                   "power_line_worst_db": round(float(new.min()), 2)}
print(f"     scale-up dip measure, FM centroid unblurred: old {old.min():.2f} dB, power line {new.min():.2f} dB")

# the A/B: the AI family chain, which moved most
a, sr = sf.read(B / "ai-cycles/tables/ai_cycles_family_chain_audition_sweep.wav")
b, _ = sf.read(LT / "tables/ai_cycles/tables/ai_cycles_family_chain_audition_sweep.wav")
sf.write(LT / "ai_cycles_family_chain_AB_shipped_then_level.wav",
         np.concatenate([a, np.zeros(sr), b]).astype(np.float32), sr, subtype="PCM_16")

R["fails"] = fails
(LT / "check.json").write_text(json.dumps(R, indent=1))
print("all pass" if not fails else f"{len(fails)} FAILED")
