"""model.py — where the crowd should lock, predicted from the knobs.

A slow neuron keeps up with the crowd only if the kicks it gets each cycle make
up the charge it falls behind by. It falls behind by about (rate spread x period)
samples, and a sample's worth of charge at the top of the ramp is the slope there:
the drive minus the leak, thr/leakTau. The kick it gets is K for each sample the
crowd spends rising, riseS in all. So

    K_lock ~ C * spread * period * slope_at_threshold / riseS

C is fitted once from the measured sweeps (grid.tsv)."""
import math

def k_lock(sr, spread, note, leak_ms, spike_ms, refr_ms, rise=0.3, anchor=1.0, top=None, C=1.0):
    f0 = 440.0 * 2 ** ((note - 69) / 12)
    period = sr / f0
    spikeS = max(2.0, spike_ms * 1e-3 * sr)
    riseS = max(1.0, spikeS * rise)
    refrS = max(1.0, refr_ms * 1e-3 * sr)
    leakTau = max(2.0, leak_ms * 1e-3 * sr)
    a = 1 - 1 / leakTau
    m = max(1.0, period - spikeS - refrS)
    c = a ** m
    drive = 1.0 / (leakTau * (1 - c))
    slope = max(drive - 1.0 / leakTau, 0.1 / m)    # a curve that flattens onto threshold still needs a push
    ksr = 44100.0 / sr                               # the kick is scaled so a spike gives the same push at any rate
    return C * spread * period * slope / (riseS * ksr)


def spread_eff(spread, leak_spread=0.05, thr_spread=0.02):
    """The crowd's rates differ through all three spreads; at Rate spread 0 the
    leak and threshold spreads alone still keep it apart (it locks near 0.002)."""
    return math.sqrt(spread ** 2 + thr_spread ** 2 + (0.3 * leak_spread) ** 2)
