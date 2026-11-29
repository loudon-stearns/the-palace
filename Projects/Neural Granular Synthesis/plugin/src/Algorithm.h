// Algorithm.h — Neural Granular: a crowd of neurons whose agreement is the timbre.
// reference/sketch.py says what each part does; this follows it operation for
// operation. One to four crowds, one per held note; one voice is mono, last note
// priority. Every crowd runs between notes, silent.
#pragma once

#include "ParamSpec.h"
#include "Constants.h"

#include <algorithm>
#include <array>
#include <cmath>

namespace algo
{
    using tpl::ParamSpec;
    using tpl::Taper;

    // ── 1. Parameters ──────────────────────────────────────────────────────────
    enum Param { Tight, Life, Spread, Lump, Size, Voices, Width, Glide, Attack, Release, Velocity, Even, Level, Chord, kNumParams };

    inline constexpr ParamSpec kParams[kNumParams] = {
        //  id          name          unit   min     max     default taper          smooth choices              auto   group     hero
        { "tight",    "Tightness",  "",    0.0,    3.0,    0.8,    Taper::Linear, 20.0, "",                 true,  "Crowd",  true },
        { "life",     "Life",       "",    0.0,    0.75,   0.2,    Taper::Linear, 20.0, "",                 true,  "Crowd",  true },
        { "spread",   "Spread",     "",    0.01,   0.4,    0.1,    Taper::Log,    20.0, "",                 true,  "Crowd" },
        { "lump",     "Lumpiness",  "",    0.0,    1.0,    0.5,    Taper::Linear, 50.0, "",                 true,  "Crowd" },
        { "size",     "Crowd",      "",    0.0,    3.0,    2.0,    Taper::Choice, 0.0,  "32|64|128|256",    false, "Crowd" },
        { "voices",   "Voices",     "",    0.0,    3.0,    3.0,    Taper::Choice, 0.0,  "1|2|3|4",          false, "Crowd" },
        { "width",    "Spike width","x",   0.5,    3.0,    1.0,    Taper::Log,    0.0,  "",                 true,  "Voice" },
        { "glide",    "Glide",      "s",   0.001,  2.0,    0.06,   Taper::Log,    0.0,  "",                 true,  "Voice" },
        { "attack",   "Attack",     "s",   0.001,  5.0,    0.01,   Taper::Log,    0.0,  "",                 true,  "Voice" },
        { "release",  "Release",    "s",   0.005,  10.0,   0.6,    Taper::Log,    0.0,  "",                 true,  "Voice" },
        { "velocity", "Velocity",   "",    0.0,    1.0,    0.5,    Taper::Linear, 20.0, "",                 true,  "Output" },
        { "even",     "Even level", "",    0.0,    1.0,    1.0,    Taper::Toggle, 0.0,  "",                 true,  "Output" },
        { "level",    "Level",      "dB",  -60.0,  6.0,    -6.0,   Taper::Linear, 20.0, "",                 true,  "Output" },
        { "chord",    "Chord pull", "",    0.0,    1.0,    0.0,    Taper::Linear, 20.0, "",                 true,  "Crowd" },
    };

    // ── 2. Audio in and out, and probes ────────────────────────────────────────
    inline constexpr int kInputs  = 0;
    inline constexpr int kOutputs = 1;
    inline constexpr int kBins = 24;
    inline constexpr const char* kProbes[] = {
        "sync", "core", "f0", "env", "fire",
        "f00", "f01", "f02", "f03", "f04", "f05", "f06", "f07", "f08", "f09", "f10", "f11",
        "f12", "f13", "f14", "f15", "f16", "f17", "f18", "f19", "f20", "f21", "f22", "f23",
        "p00", "p01", "p02", "p03", "p04", "p05", "p06", "p07", "p08", "p09", "p10", "p11",
        "p12", "p13", "p14", "p15", "p16", "p17", "p18", "p19", "p20", "p21", "p22", "p23",
        "voices", "focus",
        "v0s", "v0f", "v0e", "v0b00", "v0b01", "v0b02", "v0b03", "v0b04", "v0b05", "v0b06", "v0b07", "v0b08", "v0b09", "v0b10", "v0b11",
        "v1s", "v1f", "v1e", "v1b00", "v1b01", "v1b02", "v1b03", "v1b04", "v1b05", "v1b06", "v1b07", "v1b08", "v1b09", "v1b10", "v1b11",
        "v2s", "v2f", "v2e", "v2b00", "v2b01", "v2b02", "v2b03", "v2b04", "v2b05", "v2b06", "v2b07", "v2b08", "v2b09", "v2b10", "v2b11",
        "v3s", "v3f", "v3e", "v3b00", "v3b01", "v3b02", "v3b03", "v3b04", "v3b05", "v3b06", "v3b07", "v3b08", "v3b09", "v3b10", "v3b11",
    };
    inline constexpr int kVoices = 4;
    inline constexpr int kVB = 12;
    inline constexpr int kNumProbes = 5 + 2 * kBins + 2 + kVoices * (3 + kVB);

    // ── 3. State and the per-sample update ─────────────────────────────────────
    inline constexpr int kMax = 256;
    inline constexpr int kSizes[4] = { 32, 64, 128, 256 };
    inline constexpr int kRing = 4096;
    inline constexpr double kA1 = 0.8191725133961645, kA2 = 0.6710436067037893, kA3 = 0.5497004779019703;
    inline constexpr double kTwoPi = 2.0 * M_PI;
    inline constexpr double kLn001 = -4.605170185988091;
    inline constexpr int kMeter = 32;

    // the simple ratios a/b, simplest (smallest a·b) first, as the sketch sorts them
    inline constexpr double kTol = 0.025;
    struct Ratio { int h, a, b; };
    inline constexpr Ratio kRatios[] = { { 1, 1, 1 }, { 2, 1, 2 }, { 2, 2, 1 }, { 3, 1, 3 }, { 3, 3, 1 }, { 4, 1, 4 }, { 4, 4, 1 }, { 5, 1, 5 }, { 5, 5, 1 }, { 6, 1, 6 }, { 6, 2, 3 }, { 6, 3, 2 }, { 6, 6, 1 }, { 10, 2, 5 }, { 10, 5, 2 }, { 12, 3, 4 }, { 12, 4, 3 }, { 15, 3, 5 }, { 15, 5, 3 }, { 20, 4, 5 }, { 20, 5, 4 }, { 30, 5, 6 }, { 30, 6, 5 } };
    struct Pair { int a = 0, b = 0; double w = 0.0; };

    inline double fract (double x) { return x - std::floor (x); }

    // one crowd: its phases, its pitch and its amplifier
    struct Voice
    {
        std::array<double, kMax> th {}, c {}, s {};
        double sx = 0.0, sy = 0.0;
        std::array<double, kRing> acc {};
        int pos = 0;
        double f0 = 110.0, f0s = 110.0, vel = 0.0, env = 0.0;
        int note = -1, envStage = 0;   // 0 idle, 1 attack, 3 sustain, 2 release
        long long stamp = 0;
        double lvl = 1e-4, gain = 1.0, dcx = 0.0, dcy = 0.0, fire = 0.0, r = 0.0;
        std::array<double, kVB> hist {};

        void place (int n, double L)
        {
            #pragma clang fp contract(off)
            for (int i = 0; i < n; ++i)
                th[(size_t) i] = kTwoPi * fract (0.5 + i * kA3 + L * (constants::u_phase[i] - 0.5));
            for (int i = 0; i < n; ++i) { c[(size_t) i] = std::cos (th[(size_t) i]); s[(size_t) i] = std::sin (th[(size_t) i]); }
            sx = sy = 0.0;
            for (int i = 0; i < n; ++i) { sx += c[(size_t) i]; sy += s[(size_t) i]; }
        }

        void clear (int n, double L)
        {
            place (n, L);
            acc.fill (0.0); pos = 0;
            f0 = f0s = 110.0; note = -1; vel = 0.0; stamp = 0;
            envStage = 0; env = 0.0;
            lvl = 1e-4; gain = 1.0; dcx = dcy = 0.0; fire = 0.0; r = 0.0;
            hist.fill (0.0);
        }
    };

    struct Algorithm
    {
        double sr = 44100.0, agcA = 0.0, gainA = 0.0, fireA = 0.0;
        int sizeIdx = 2, n = 128;
        double lump = 0.5, width = 1.0;
        std::array<double, kMax> jit {};
        std::array<int, kMax> paceRank {};
        long long clock = 0;
        std::array<double, kRing / 2 + 2> spike {};
        int spikeN = 8;
        std::array<Voice, kVoices> vo {};
        int count = 4, focus = 0;
        long long stampN = 0;
        std::array<int, 16> held {};
        int numHeld = 0;
        double rCore = 0.0;
        int mcount = 0;
        std::array<double, kBins> histF {}, histP {};
        std::array<std::array<Pair, kVoices>, kVoices> pairs {};
        double probes[kNumProbes] {};

        void prepare (double sampleRate)
        {
            sr = sampleRate;
            agcA  = 1.0 - std::exp (-1.0 / (0.3 * sr));
            gainA = 1.0 - std::exp (-1.0 / (0.045 * sr));
            fireA = 1.0 - std::exp (-1.0 / (0.02 * sr));
        }

        void buildSpike (double w)
        {
            #pragma clang fp contract(off)
            int len = std::max (8, (int) std::floor (0.0016 * w * sr + 0.5));
            len = std::min (len, kRing / 2 - 2);
            spike.fill (0.0);
            double mean = 0.0;
            for (int k = 0; k < len; ++k)
            {
                const double t = k / sr / w;
                const double a = (t - 0.00035) / 0.00012;
                const double b = (t - 0.0006) / 0.0002;
                const double cc = (t - 0.0011) / 0.00028;
                spike[(size_t) k] = 0.6 * std::exp (-(a * a)) + 0.5 * std::exp (-(b * b)) - 0.28 * std::exp (-(cc * cc));
                mean += spike[(size_t) k];
            }
            mean /= len;
            for (int k = 0; k < len; ++k) spike[(size_t) k] -= mean;
            spikeN = len;
        }

        void build (int idx, double L)
        {
            #pragma clang fp contract(off)
            sizeIdx = idx; n = kSizes[idx]; lump = L;
            for (int i = 0; i < n; ++i)
                jit[(size_t) i] = 2.0 * fract (0.5 + i * kA1 + L * (constants::u_rate[i] - 0.5)) - 1.0;
            for (int i = 0; i < n; ++i)
            {
                const double pi_ = fract (0.5 + i * kA2);
                int r = 0;
                for (int j = 0; j < n; ++j) if (fract (0.5 + j * kA2) < pi_) ++r;
                paceRank[(size_t) i] = r;
            }
            for (auto& v : vo) v.place (n, L);
            clock = 0;
        }

        void reset (const double* v)
        {
            width = v[Width]; buildSpike (width);
            for (auto& x : vo) x.clear (kSizes[(int) v[Size]], v[Lump]);
            build ((int) v[Size], v[Lump]);
            count = (int) v[Voices] + 1;
            numHeld = 0; focus = 0; stampN = 0;
            mcount = 0; rCore = 0.0; histF.fill (0.0); histP.fill (0.0);
            for (auto& row : pairs) row.fill (Pair {});
        }

        static double noteHz (int note) { return 440.0 * std::pow (2.0, (note - 69.0) / 12.0); }

        void removeHeld (int note)
        {
            const auto end = held.begin() + numHeld;
            const auto it = std::find (held.begin(), end, note);
            if (it != end) { std::move (it + 1, end, it); --numHeld; }
        }

        static bool sounding (const Voice& x) { return x.envStage == 1 || x.envStage == 3; }

        void setCount (int c)
        {
            if (c == count) return;
            count = c;
            numHeld = 0;
            for (int k = 0; k < kVoices; ++k)
                if ((k >= c || c == 1) && sounding (vo[(size_t) k])) vo[(size_t) k].envStage = 2;
            if (focus >= c) focus = 0;
        }

        // a silent crowd, the one silent longest; else the one released longest ago; else the oldest held
        int pick() const
        {
            int best = 0, bc = 3; long long bs = 0;
            for (int k = 0; k < count; ++k)
            {
                const Voice& x = vo[(size_t) k];
                const int cls = x.envStage == 0 ? 0 : x.envStage == 2 ? 1 : 2;
                if (cls < bc || (cls == bc && x.stamp < bs)) { best = k; bc = cls; bs = x.stamp; }
            }
            return best;
        }

        void noteOn (int note, double velocity)
        {
            const double f = noteHz (note);
            ++stampN;
            int k = 0;
            if (count == 1)
            {
                removeHeld (note);
                if (numHeld == (int) held.size()) removeHeld (held[0]);
                held[(size_t) numHeld++] = note;
            }
            else
            {
                k = -1;
                for (int j = 0; j < kVoices; ++j)
                    if (vo[(size_t) j].note == note && vo[(size_t) j].envStage != 0) { k = j; break; }
                if (k < 0 || k >= count)
                {
                    if (k >= 0) vo[(size_t) k].note = -1;
                    k = pick();
                }
            }
            Voice& x = vo[(size_t) k];
            if (count > 1 && x.envStage == 0) x.f0s = f;   // a crowd woken from silence lands on its note
            x.note = note; x.vel = velocity; x.f0 = f; x.stamp = stampN;
            x.envStage = 1;
            focus = k;
        }

        void noteOff (int note)
        {
            if (count == 1)
            {
                Voice& x = vo[0];
                removeHeld (note);
                if (note == x.note)
                {
                    if (numHeld > 0) { x.note = held[(size_t) numHeld - 1]; x.f0 = noteHz (x.note); }
                    else if (x.envStage != 0) x.envStage = 2;
                }
                return;
            }
            for (int k = 0; k < kVoices; ++k)
            {
                Voice& x = vo[(size_t) k];
                if (x.note == note && sounding (x))
                {
                    x.envStage = 2;
                    if (k == focus)
                    {
                        int best = -1; long long st = -1;
                        for (int j = 0; j < count; ++j)
                            if (sounding (vo[(size_t) j]) && vo[(size_t) j].stamp > st) { best = j; st = vo[(size_t) j].stamp; }
                        if (best >= 0) focus = best;
                    }
                }
            }
        }

        // for every pair of crowds, the simplest a/b within 30 cents of f_j / f_i, and its weight
        void readRatios()
        {
            #pragma clang fp contract(off)
            for (int k = 0; k < kVoices; ++k)
                for (int j = 0; j < kVoices; ++j)
                {
                    Pair found {};
                    if (j != k)
                    {
                        const double lr = std::log2 (vo[(size_t) j].f0s / vo[(size_t) k].f0s);
                        for (const auto& q : kRatios)
                            if (std::abs (lr - std::log2 ((double) q.a / q.b)) < kTol)
                            { found = { q.a, q.b, 1.0 / std::sqrt ((double) q.h) }; break; }
                    }
                    pairs[(size_t) k][(size_t) j] = found;
                }
        }

        void meter (int listenM)
        {
            #pragma clang fp contract(off)
            const double w = 1.0 / n;
            for (auto& x : vo)
            {
                const double psi = std::atan2 (x.sy, x.sx);
                x.hist.fill (0.0);
                for (int i = 0; i < n; ++i)
                {
                    double rel = x.th[(size_t) i] - psi;
                    rel -= kTwoPi * std::floor (rel / kTwoPi);
                    int b = (int) (rel * (kVB / kTwoPi));
                    if (b > kVB - 1) b = kVB - 1;
                    x.hist[(size_t) b] += w;
                }
            }
            const Voice& x = vo[(size_t) focus];
            double cx = 0.0, cy = 0.0; int nf = 0;
            for (int i = 0; i < n; ++i)
                if (paceRank[(size_t) i] >= listenM) { cx += x.c[(size_t) i]; cy += x.s[(size_t) i]; ++nf; }
            rCore = nf > 0 ? std::sqrt (cx * cx + cy * cy) / nf : 0.0;
            const double psi = std::atan2 (x.sy, x.sx);
            histF.fill (0.0); histP.fill (0.0);
            for (int i = 0; i < n; ++i)
            {
                double rel = x.th[(size_t) i] - psi;
                rel -= kTwoPi * std::floor (rel / kTwoPi);
                int b = (int) (rel * (kBins / kTwoPi));
                if (b > kBins - 1) b = kBins - 1;
                if (paceRank[(size_t) i] >= listenM) histF[(size_t) b] += w; else histP[(size_t) b] += w;
            }
        }

        void step (const double* v, const float*, float* out)
        {
            #pragma clang fp contract(off)
            setCount ((int) v[Voices] + 1);
            if ((int) v[Size] != sizeIdx) build ((int) v[Size], v[Lump]);
            if (v[Lump] != lump)
            {
                lump = v[Lump];
                for (int i = 0; i < n; ++i)
                    jit[(size_t) i] = 2.0 * fract (0.5 + i * kA1 + lump * (constants::u_rate[i] - 0.5)) - 1.0;
            }
            if (v[Width] != width) { width = v[Width]; buildSpike (width); }

            const double sig = v[Spread];
            const double kk = v[Tight] * 4.0 * sig / M_PI;
            const int listenM = (int) std::floor (v[Life] * n + 0.5);
            const double dt = 1.0 / sr;
            const bool resync = (clock & 63) == 0;
            const double glideA = 1.0 - std::exp (-1.0 / (v[Glide] * sr + 1.0));
            const double relK = std::exp (kLn001 / (v[Release] * sr));
            const bool even = v[Even] > 0.5;
            const double level = std::pow (10.0, v[Level] / 20.0);
            const double velo = v[Velocity];
            const double chord = v[Chord];
            if (resync) readRatios();
            std::array<double, kVoices> snx {}, sny {}, sne {};
            if (chord > 0.0)
                for (int j = 0; j < kVoices; ++j)
                { snx[(size_t) j] = vo[(size_t) j].sx / n; sny[(size_t) j] = vo[(size_t) j].sy / n; sne[(size_t) j] = vo[(size_t) j].env; }
            double mix = 0.0;
            for (int k = 0; k < kVoices; ++k)
            {
                Voice& x = vo[(size_t) k];
                if (k >= count && x.envStage == 0) continue;
                // the chord: each sounding partner a simple ratio away, as (a, b·ψ's sine, its cosine)
                int nd = 0;
                std::array<int, kVoices> da {};
                std::array<double, kVoices> dsb {}, dcb {};
                if (chord > 0.0)
                    for (int j = 0; j < kVoices; ++j)
                    {
                        const Pair& q = pairs[(size_t) k][(size_t) j];
                        const double px = snx[(size_t) j], py = sny[(size_t) j], pe = sne[(size_t) j];
                        if (q.w > 0.0 && pe > 0.0)
                        {
                            const double rj = std::sqrt (px * px + py * py);
                            const double psi = std::atan2 (py, px);
                            const double amp = q.w * rj * pe / q.a;
                            da[(size_t) nd] = q.a; dsb[(size_t) nd] = amp * std::sin (q.b * psi); dcb[(size_t) nd] = amp * std::cos (q.b * psi);
                            ++nd;
                        }
                    }
                if (x.envStage == 1)
                {
                    x.env += 1.0 / (v[Attack] * sr);
                    if (x.env >= 1.0) { x.env = 1.0; x.envStage = 3; }
                }
                else if (x.envStage == 2)
                {
                    x.env *= relK;
                    if (x.env < 1e-5) { x.env = 0.0; x.envStage = 0; }
                }

                x.f0s += (x.f0 - x.f0s) * glideA;
                const double w0 = kTwoPi * x.f0s;
                const double kabs = kk * w0;
                const double kc = chord * 4.0 * sig / M_PI * w0;
                const double zx = x.sx / n, zy = x.sy / n;
                double nsx = 0.0, nsy = 0.0;
                int fired = 0;
                const int pos = x.pos;
                for (int i = 0; i < n; ++i)
                {
                    const size_t u = (size_t) i;
                    double pull = paceRank[u] >= listenM ? kabs * (zy * x.c[u] - zx * x.s[u]) : 0.0;
                    if (nd > 0 && paceRank[u] >= listenM)
                    {
                        const double ci = x.c[u], si = x.s[u];
                        double cr = 0.0;
                        for (int m = 0; m < nd; ++m)
                        {
                            double ca = ci, sa = si;
                            for (int e = 1; e < da[(size_t) m]; ++e)
                            {
                                const double nc = ca * ci - sa * si;
                                sa = ca * si + sa * ci; ca = nc;
                            }
                            cr += dsb[(size_t) m] * ca - dcb[(size_t) m] * sa;
                        }
                        pull = pull + kc * cr;
                    }
                    const double d = (w0 * (1.0 + sig * jit[u]) + pull) * dt;
                    double t = x.th[u] + d;
                    if (t >= kTwoPi)
                    {
                        t -= kTwoPi;
                        const double frac = d > 0.0 ? t / d : 0.0;
                        for (int j = 0; j < spikeN; ++j)
                        {
                            const double xx = j - frac + 1.0;
                            const int x0 = (int) std::floor (xx);
                            const double f = xx - x0;
                            if (x0 >= 0 && x0 + 1 < spikeN + 2)
                                x.acc[(size_t) ((pos + j) & (kRing - 1))] += spike[(size_t) x0] * (1.0 - f) + spike[(size_t) x0 + 1] * f;
                        }
                        ++fired;
                    }
                    x.th[u] = t;
                    if (resync) { x.c[u] = std::cos (t); x.s[u] = std::sin (t); }
                    else
                    {
                        const double d2 = d * d;
                        const double cd = 1.0 - d2 * 0.5;
                        const double sd = d - d2 * d / 6.0;
                        const double ci = x.c[u];
                        x.c[u] = ci * cd - x.s[u] * sd;
                        x.s[u] = ci * sd + x.s[u] * cd;
                    }
                    nsx += x.c[u]; nsy += x.s[u];
                }
                x.sx = nsx; x.sy = nsy;
                x.r = std::sqrt (nsx * nsx + nsy * nsy) / n;

                double y = x.acc[(size_t) pos];
                x.acc[(size_t) pos] = 0.0;
                x.pos = (pos + 1) & (kRing - 1);
                y /= std::sqrt ((double) n);
                const double dc = y - x.dcx + 0.995 * x.dcy;
                x.dcx = y; x.dcy = dc; y = dc;
                x.lvl += (y * y - x.lvl) * agcA;
                const double g = even ? std::min (40.0, 0.16 / std::sqrt (x.lvl + 1e-9)) : 0.35;
                x.gain += (g - x.gain) * gainA;
                const double amp = level * (1.0 - velo * (1.0 - x.vel)) * x.env;
                mix += y * x.gain * amp;
                x.fire += (fired * sr / (n * x.f0s) - x.fire) * fireA;
            }
            out[0] = (float) std::tanh (mix);

            ++clock;
            if (++mcount >= kMeter) { mcount = 0; meter (listenM); }

            const Voice& fo = vo[(size_t) focus];
            probes[0] = fo.r; probes[1] = rCore; probes[2] = fo.f0s; probes[3] = fo.env; probes[4] = fo.fire;
            for (int b = 0; b < kBins; ++b) { probes[5 + b] = histF[(size_t) b]; probes[5 + kBins + b] = histP[(size_t) b]; }
            int sounding_ = 0;
            for (const auto& x : vo) if (x.envStage != 0) ++sounding_;
            probes[5 + 2 * kBins] = sounding_;
            probes[5 + 2 * kBins + 1] = focus;
            for (int k = 0; k < kVoices; ++k)
            {
                const Voice& x = vo[(size_t) k];
                const int o = 5 + 2 * kBins + 2 + k * (3 + kVB);
                probes[o] = x.r; probes[o + 1] = x.f0s; probes[o + 2] = x.env;
                for (int b = 0; b < kVB; ++b) probes[o + 3 + b] = x.hist[(size_t) b];
            }
        }
    };
}
