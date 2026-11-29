// Algorithm.h — Shimmer Cloud: the prism as a plugin. Ported line for line from
// reference/sketch.py; read its docstring for what each knob does.
//
// The input jumps once at the door (a two-tap pitch shifter), splits into 16
// bands, and each band runs into its own delay line with its tail fed back in.
// Every lens reads one band at its own delay, breathing a few cents, panned:
// each frequency leaves at its own time.
#pragma once

#include "ParamSpec.h"
#include "Constants.h"
#include <cmath>
#include <vector>
#include <algorithm>

namespace algo
{
    using tpl::ParamSpec;
    using tpl::Taper;

    enum Param { Spread, Bend, Lenses, Drift, Interval, Tail, Mix, kNumParams };

    inline constexpr ParamSpec kParams[kNumParams] = {
        //  id          name        unit   min    max      default taper          smooth choices               auto   group    hero
        { "spread",   "Spread",   "ms",  1.0,   8000.0,  300.0,  Taper::Log,    80.0, "",                  true,  "Prism", true },
        { "bend",     "Bend",     "",   -1.0,   1.0,     0.7,    Taper::Linear, 80.0, "",                  true,  "Prism", true },
        { "lenses",   "Lenses",   "",    0.0,   4.0,     3.0,    Taper::Choice, 0.0,  "16|32|64|128|256",  false, "Prism" },
        { "drift",    "Drift",    "ct",  0.01,  100.0,   3.0,    Taper::Log,    50.0, "",                  true,  "Prism" },
        { "interval", "Interval", "st", -12.0,  24.0,    0.0,    Taper::Linear, 20.0, "",                  true,  "Door" },
        { "tail",     "Tail",     "s",   0.05,  60.0,    3.0,    Taper::Log,    50.0, "",                  true,  "Cloud" },
        { "mix",      "Mix",      "%",   0.0,   100.0,   50.0,   Taper::Linear, 20.0, "",                  true,  "Cloud" },
    };

    inline constexpr int kInputs  = 2;
    inline constexpr int kOutputs = 2;
    // g_lo, g_hi: the lowest and highest band's feedback gain. Then, for the face,
    // the light entering each band (i0..i15) and leaving it through its lenses
    // (o0..o15), as peak followers that fall 60 dB in 0.6 s. Nothing reads them back.
    inline constexpr const char* kProbes[] = { "g_lo", "g_hi",
        "i0", "i1", "i2", "i3", "i4", "i5", "i6", "i7", "i8", "i9", "i10", "i11", "i12", "i13", "i14", "i15",
        "o0", "o1", "o2", "o3", "o4", "o5", "o6", "o7", "o8", "o9", "o10", "o11", "o12", "o13", "o14", "o15" };
    inline constexpr int kNumProbes = 34;

    inline constexpr int    NB = 16, NL = 256;
    inline constexpr double F_LO = 80.0, F_HI = 11000.0, Q = 2.2;
    inline constexpr double DOOR_S = 0.05, MAX_SPREAD_MS = 8000.0, MAX_DRIFT_S = 0.2;

    struct Algorithm
    {
        double sr = 44100.0;
        double probes[kNumProbes] {};

        double a1[NB] {}, a2[NB] {}, a3[NB] {}, ic1[NB] {}, ic2[NB] {}, bxc[NB] {}, fb[NB] {};
        double kq = 1.0 / Q;
        int    band[NL] {};
        double xpos[NL] {}, pl[NL] {}, pr[NL] {}, ph[NL] {};

        double W = 0.0; int ND = 0; std::vector<double> dbuf; int wd = 0; double dp = 0.0;
        int N = 0; std::vector<double> bbuf; int w = 0;
        double envIn[NB] {}, envOut[NB] {}, envRel = 0.0;

        void prepare (double sampleRate)
        {
            sr = sampleRate;
            for (int b = 0; b < NB; ++b)
            {
                const double fc = F_LO * std::pow (F_HI / F_LO, (double) b / (NB - 1));
                const double g = std::tan (M_PI * fc / sr);
                a1[b] = 1.0 / (1.0 + g * (g + kq));
                a2[b] = g * a1[b];
                a3[b] = g * a2[b];
                bxc[b] = (double) b / (NB - 1);
            }
            W = DOOR_S * sr;
            ND = (int) W + 4;
            dbuf.assign ((size_t) ND, 0.0);
            N = (int) ((MAX_SPREAD_MS / 1000.0 + MAX_DRIFT_S) * sr) + 8;
            bbuf.assign ((size_t) NB * (size_t) N, 0.0);
            envRel = std::pow (10.0, -3.0 / (0.6 * sr));
        }

        void reset (const double* /*v*/)
        {
            using namespace constants;
            for (int k = 0; k < NL; ++k)
            {
                band[k] = k % NB;
                xpos[k] = std::clamp ((double) band[k] / (NB - 1) + lens_jit[k] / (NB - 1), 0.0, 1.0);
                pl[k] = std::cos (0.5 * M_PI * lens_pan[k]);
                pr[k] = std::sin (0.5 * M_PI * lens_pan[k]);
                ph[k] = lens_phase[k];
            }
            for (int b = 0; b < NB; ++b) { ic1[b] = 0.0; ic2[b] = 0.0; fb[b] = 0.0; envIn[b] = 0.0; envOut[b] = 0.0; }
            std::fill (dbuf.begin(), dbuf.end(), 0.0);
            std::fill (bbuf.begin(), bbuf.end(), 0.0);
            wd = 0; dp = 0.0; w = 0;
        }

        static int wrap (double f, int n) { long long i = (long long) f % n; return (int) (i < 0 ? i + n : i); }

        void step (const double* v, const float* in, float* out)
        {
            using namespace constants;
            const double inl = in[0], inr = in[1];
            const double x = 0.5 * (inl + inr);

            // the door
            const double r = std::pow (2.0, v[Interval] / 12.0);
            dbuf[(size_t) wd] = x;
            double y = 0.0;
            for (int tap = 0; tap < 2; ++tap)
            {
                double p = dp + 0.5 * tap;
                p -= std::floor (p);
                const double d = p * W;
                const double pos = wd - d;
                const double i0 = std::floor (pos);
                const double fr = pos - i0;
                const int j0 = wrap (i0, ND);
                const int j1 = (j0 + 1) % ND;
                const double s = dbuf[(size_t) j0] + fr * (dbuf[(size_t) j1] - dbuf[(size_t) j0]);
                const double wgt = std::sin (M_PI * p);
                y += wgt * wgt * s;
            }
            dp += (1.0 - r) / W;
            dp -= std::floor (dp);
            wd = (wd + 1) % ND;

            // the bands
            const double be = v[Bend], ab = std::fabs (be);
            double g0 = 0.0, g15 = 0.0;
            for (int b = 0; b < NB; ++b)
            {
                const double side = be >= 0.0 ? bxc[b] : 1.0 - bxc[b];
                const double meanpos = (1.0 - ab) * 0.5 + ab * side;
                const double tau = (1.0 + v[Spread] * meanpos) / 1000.0;
                const double gfb = std::min (0.97, std::pow (10.0, -3.0 * tau / v[Tail]));
                const double v3 = y - ic2[b];
                const double v1 = a1[b] * ic1[b] + a2[b] * v3;
                const double v2 = ic2[b] + a2[b] * ic1[b] + a3[b] * v3;
                ic1[b] = 2.0 * v1 - ic1[b];
                ic2[b] = 2.0 * v2 - ic2[b];
                bbuf[(size_t) b * (size_t) N + (size_t) w] = std::sqrt (1.0 - gfb * gfb) * (kq * v1) + gfb * fb[b];
                envIn[b] = std::max (std::fabs (kq * v1), envIn[b] * envRel);
                if (b == 0) g0 = gfb;
                if (b == NB - 1) g15 = gfb;
            }

            // the lenses
            const int n = 16 << (int) v[Lenses];
            const double ln2 = std::log (2.0);
            double wl = 0.0, wr = 0.0, fbs[NB] {};
            for (int k = 0; k < n; ++k)
            {
                const double lp = be >= 0.0 ? xpos[k] : 1.0 - xpos[k];
                const double posn = (1.0 - ab) * lens_u[k] + ab * lp;
                const double depth = v[Drift] * ln2 / 1200.0 / (2.0 * M_PI * lens_rate[k]) * sr;
                const double dl = (1.0 + v[Spread] * posn) / 1000.0 * sr + depth * (1.0 + std::sin (2.0 * M_PI * ph[k]));
                const double rp = w - dl;
                const double f0 = std::floor (rp);
                const double fr = rp - f0;
                const int j0 = wrap (f0, N);
                const int j1 = (j0 + 1) % N;
                const double* bb = bbuf.data() + (size_t) band[k] * (size_t) N;
                const double o = bb[j0] + fr * (bb[j1] - bb[j0]);
                ph[k] += lens_rate[k] / sr;
                ph[k] -= std::floor (ph[k]);
                wl += o * pl[k];
                wr += o * pr[k];
                fbs[band[k]] += o;
            }
            const int per = n / NB;
            for (int b = 0; b < NB; ++b) { fb[b] = fbs[b] / per; envOut[b] = std::max (std::fabs (fb[b]), envOut[b] * envRel); }
            const double norm = 4.0 / std::sqrt ((double) n);
            const double m = v[Mix] / 100.0;
            out[0] = (float) ((1.0 - m) * inl + m * norm * wl);
            out[1] = (float) ((1.0 - m) * inr + m * norm * wr);
            w = (w + 1) % N;
            probes[0] = g0; probes[1] = g15;
            for (int b = 0; b < NB; ++b) { probes[2 + b] = envIn[b]; probes[2 + NB + b] = envOut[b]; }
        }
    };
}
