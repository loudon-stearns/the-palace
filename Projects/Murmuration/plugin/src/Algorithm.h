// Algorithm.h — Murmuration: a flock walks a 2D wavetable, and every bird is a grain.
// reference/sketch.py says what each part does; this follows it operation for operation.
// Mono, last note priority; the flock runs between notes, silent. Stereo out.
#pragma once
// The flock is chaotic, so a fused multiply-add here, absent in the sketch, would part the
// two within a second. Keep every a*b+c as two roundings, the way numpy does it.
#pragma clang fp contract(off)

#include "ParamSpec.h"

#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <limits>

namespace algo
{
    using tpl::ParamSpec;
    using tpl::Taper;

    // ── 1. Parameters ──────────────────────────────────────────────────────────
    enum Param { Disorder, Cohere, Align, Separate, Birds, HawkX, HawkY, Hunt, Strike, Startle,
                 Grains, Pad, Spread, Doppler, Shimmer, Glide, Attack, Release, Level, Hand, kNumParams };

    inline constexpr ParamSpec kParams[kNumParams] = {
        //  id          name            unit  min     max    default taper          smooth choices          auto   group        hero
        { "disorder", "Disorder",     "",   0.0,    1.0,   0.4,    Taper::Linear, 20.0, "",              true,  "Flock",     true },
        { "cohere",   "Cohesion",     "",   0.0,    3.0,   1.0,    Taper::Linear, 20.0, "",              true,  "Flock",     true },
        { "align",    "Alignment",    "",   0.0,    3.0,   1.0,    Taper::Linear, 20.0, "",              true,  "Flock" },
        { "separate", "Separation",   "",   0.0,    3.0,   1.5,    Taper::Linear, 20.0, "",              true,  "Flock" },
        { "birds",    "Birds",        "",   0.0,    3.0,   3.0,    Taper::Choice, 0.0,  "16|32|48|64",   false, "Flock" },
        { "hawk_x",   "Hawk X",       "",   0.0,    1.0,   0.5,    Taper::Linear, 40.0, "",              true,  "Hawk" },
        { "hawk_y",   "Hawk Y",       "",   0.0,    1.0,   0.5,    Taper::Linear, 40.0, "",              true,  "Hawk" },
        { "hunt",     "Hunt",         "",   0.0,    1.0,   0.0,    Taper::Linear, 40.0, "",              true,  "Hawk" },
        { "strike",   "Strike",       "",   0.0,    1.0,   0.6,    Taper::Linear, 20.0, "",              true,  "Hawk" },
        { "startle",  "Startle",      "",   0.0,    1.0,   1.0,    Taper::Toggle, 0.0,  "",              true,  "Hawk" },
        { "grains",   "Grains",       "",   0.0,    1.0,   1.0,    Taper::Linear, 20.0, "",              true,  "Listen by" },
        { "pad",      "Pad",          "",   0.0,    1.0,   0.0,    Taper::Linear, 20.0, "",              true,  "Listen by" },
        { "spread",   "Pitch spread", "st", 0.0,    24.0,  12.0,   Taper::Linear, 20.0, "",              true,  "Voice" },
        { "doppler",  "Doppler",      "",   0.0,    1.0,   0.5,    Taper::Linear, 20.0, "",              true,  "Voice" },
        { "shimmer",  "Shimmer",      "",   0.0,    1.0,   0.55,   Taper::Linear, 20.0, "",              true,  "Voice" },
        { "glide",    "Glide",        "s",  0.001,  2.0,   0.05,   Taper::Log,    0.0,  "",              true,  "Voice" },
        { "attack",   "Attack",       "s",  0.001,  5.0,   0.02,   Taper::Log,    0.0,  "",              true,  "Amp" },
        { "release",  "Release",      "s",  0.005,  10.0,  1.2,    Taper::Log,    0.0,  "",              true,  "Amp" },
        { "level",    "Level",        "dB", -60.0,  6.0,   -6.0,   Taper::Linear, 20.0, "",              true,  "Amp" },
        // the wager's control: the voices fed by a cloud dialed by hand (sketch.py § HAND)
        { "hand",     "Hand",         "",   0.0,    1.0,   0.0,    Taper::Toggle, 0.0,  "",              true,  "Flock" },
    };

    // ── 2. Audio in and out, and probes ────────────────────────────────────────
    // The probes feed the screen. phi = the flock's order, hd = its mean heading,
    // sT / sx / sy = the strike. Every bird is packed into two probes that stay exact as
    // float32: a = x + 4096·y (each 0..4095), b = altitude + 256·alarm + 65536·heading
    // (each 0..255). Every pad cell is c = level + 4096·pitch class (each 0..4095).
    inline constexpr int kInputs  = 0;
    inline constexpr int kOutputs = 2;
    inline constexpr const char* kProbes[] = {
        "phi", "env", "hd", "base", "sT", "sx", "sy", "n", "a00", "a01", "a02", "a03",
        "a04", "a05", "a06", "a07", "a08", "a09", "a10", "a11", "a12", "a13", "a14", "a15",
        "a16", "a17", "a18", "a19", "a20", "a21", "a22", "a23", "a24", "a25", "a26", "a27",
        "a28", "a29", "a30", "a31", "a32", "a33", "a34", "a35", "a36", "a37", "a38", "a39",
        "a40", "a41", "a42", "a43", "a44", "a45", "a46", "a47", "a48", "a49", "a50", "a51",
        "a52", "a53", "a54", "a55", "a56", "a57", "a58", "a59", "a60", "a61", "a62", "a63",
        "b00", "b01", "b02", "b03", "b04", "b05", "b06", "b07", "b08", "b09", "b10", "b11",
        "b12", "b13", "b14", "b15", "b16", "b17", "b18", "b19", "b20", "b21", "b22", "b23",
        "b24", "b25", "b26", "b27", "b28", "b29", "b30", "b31", "b32", "b33", "b34", "b35",
        "b36", "b37", "b38", "b39", "b40", "b41", "b42", "b43", "b44", "b45", "b46", "b47",
        "b48", "b49", "b50", "b51", "b52", "b53", "b54", "b55", "b56", "b57", "b58", "b59",
        "b60", "b61", "b62", "b63", "c00", "c01", "c02", "c03", "c04", "c05", "c06", "c07",
        "c08", "c09", "c10", "c11", "c12", "c13", "c14", "c15", "c16", "c17", "c18", "c19",
        "c20", "c21", "c22", "c23", "c24", "c25", "c26", "c27", "c28", "c29", "c30", "c31",
        "c32", "c33", "c34", "c35", "c36", "c37", "c38", "c39",
    };
    inline constexpr int kNumProbes = 8 + 64 + 64 + 40;
    inline constexpr int kPA = 8, kPB = 72, kPC = 136;

    // ── 3. State and the per-sample update ─────────────────────────────────────
    inline constexpr double kW = 920.0, kH = 520.0, kNR2 = 56.0 * 56.0;
    inline constexpr double kMaxS = 3.0, kMaxF = 0.05, kSeeR = 150.0;
    inline constexpr int kKnn = 7;
    inline constexpr double kPass = 0.88, kFloor = 0.2, kRise = 0.12, kDecay = 0.985, kDash = 0.3;
    inline constexpr int kL = 2048, kLMask = kL - 1;
    inline constexpr int kSizes[4] = { 16, 32, 48, 64 };
    inline constexpr int kMax = 64;
    inline constexpr int kFGX = 8, kFGY = 5, kFNC = kFGX * kFGY;
    inline constexpr double kFSig2 = 2.0 * 80.0 * 80.0, kFSmooth = 0.85;
    inline constexpr double kTwoPi = 2.0 * M_PI;
    inline constexpr double kInf = std::numeric_limits<double>::infinity();
    // the flock's settled order, mean speed and speed spread at Disorder 0, 0.1, ... 1 (sketch.py)
    inline constexpr double kHandPhi[11] = { 0.965, 0.961, 0.949, 0.903, 0.840, 0.483, 0.358, 0.212, 0.145, 0.131, 0.131 };
    inline constexpr double kHandSp[11]  = { 2.208, 2.170, 2.178, 2.025, 1.884, 1.602, 1.370, 1.140, 0.921, 0.767, 0.647 };
    inline constexpr double kHandSd[11]  = { 0.453, 0.465, 0.473, 0.489, 0.487, 0.523, 0.495, 0.462, 0.402, 0.351, 0.302 };

    struct Mulberry
    {
        uint32_t a = 0;
        double operator()()
        {
            a += 0x6D2B79F5u;
            uint32_t t = (a ^ (a >> 15)) * (1u | a);
            t = (t + ((t ^ (t >> 7)) * (61u | t))) ^ t;
            return (double) (t ^ (t >> 14)) / 4294967296.0;
        }
    };

    inline void tor (double ax, double ay, double bx, double by, double& dx, double& dy)
    {
        dx = bx - ax; dy = by - ay;
        if (dx > kW * 0.5) dx -= kW; else if (dx < -kW * 0.5) dx += kW;
        if (dy > kH * 0.5) dy -= kH; else if (dy < -kH * 0.5) dy += kH;
    }
    inline void setMag (double x, double y, double m, double& ox, double& oy)
    {
        const double n = std::sqrt (x * x + y * y);
        if (n > 0) { ox = x / n * m; oy = y / n * m; } else { ox = 0.0; oy = 0.0; }
    }
    inline void limit (double x, double y, double mx, double& ox, double& oy)
    {
        const double n = std::sqrt (x * x + y * y);
        if (n > mx && n > 0) { ox = x / n * mx; oy = y / n * mx; } else { ox = x; oy = y; }
    }
    inline double wrapPi (double d) { return d - kTwoPi * std::floor ((d + M_PI) / kTwoPi); }
    inline double q (double x, double scale) { return std::round (std::min (1.0, std::max (0.0, x)) * scale); }

    struct Algorithm
    {
        double sr = 44100.0, kgain = 0.0, kpad = 0.0;
        int period = 735, count = 0;
        std::array<double, kL> TL {}, TR {}, BL {}, BR {}, HN {};
        double G[4][4] {};
        Mulberry rng, grng, hrng;
        // the hand-dialed cloud
        std::array<double, kMax> hhx {}, hhy {}, hdx {}, hdy {}, ha {}, hX {}, hY {}, hVX {}, hVY {};
        std::array<std::array<double, 4>, kMax> hz {};
        std::array<int, kMax> hNb {};
        double hH = 0.0, hzH = 0.0, hCx = 0.0, hCy = 0.0;
        // the flock
        int n = 0;
        std::array<double, kMax> x {}, y {}, vx {}, vy {}, al {}, mx {}, my {}, qv {};
        std::array<int, kMax> nb {};
        std::array<double, kMax> nvx {}, nvy {}, na {};
        std::array<int, kMax> nbn {};
        // the grain voices
        std::array<double, kMax> ph {}, gp {}, g {}, gt {}, ratio {}, ghz {}, u {}, vv {}, pl {}, pr {};
        // the pad
        std::array<double, kFNC> cu {}, cv {}, cpl {}, cpr {}, pc {}, fD {}, fHx {}, fHy {}, fA {};
        std::array<std::array<double, kFNC>, 2> pph {}, pg {}, pt {}, prat {};
        bool ffirst = true;
        // the note and the predators
        double f0 = 110.0, f0s = 110.0, vel = 0.0, env = 0.0;
        bool gate = false;
        std::array<int, 16> held {};
        int numHeld = 0;
        double pending = 0.0, sT = 0.0, sx = kW * 0.5, sy = kH * 0.5;
        double phi = 0.0, hd = 0.0;
        double probes[kNumProbes] {};

        void prepare (double sampleRate)
        {
            sr = sampleRate;
            for (int i = 0; i < kL; ++i)
            {
                const double p = (double) i / kL, t = p * kTwoPi;
                TL[(size_t) i] = std::sin (t);
                TR[(size_t) i] = 1.0 - 2.0 * p;   // falling, so its fundamental is in phase with the other three (level/, 2026-12-01)
                BL[(size_t) i] = p < 0.5 ? 1.0 : -1.0;
                BR[(size_t) i] = 0.6 * std::sin (t) + 0.4 * std::sin (2.76 * t) + 0.28 * std::sin (5.4 * t) + 0.18 * std::sin (8.93 * t);
                HN[(size_t) i] = 0.5 - 0.5 * std::cos (t);
            }
            double m = 0.0;
            for (int i = 0; i < kL; ++i) m = std::max (m, std::abs (BR[(size_t) i]));
            for (int i = 0; i < kL; ++i) BR[(size_t) i] = BR[(size_t) i] / m;
            // the corners' Gram matrix: each corner's samples times each other corner's, averaged
            const std::array<double, kL>* C[4] = { &TL, &TR, &BL, &BR };
            for (int a = 0; a < 4; ++a)
                for (int b = 0; b < 4; ++b)
                {
                    double acc = 0.0;
                    for (int i = 0; i < kL; ++i) acc += (*C[a])[(size_t) i] * (*C[b])[(size_t) i];
                    G[a][b] = acc / kL;
                }
            for (int c = 0; c < kFNC; ++c)
            {
                cu[(size_t) c] = ((c % kFGX) + 0.5) / kFGX;
                cv[(size_t) c] = ((c / kFGX) + 0.5) / kFGY;
                cpl[(size_t) c] = std::cos (cu[(size_t) c] * M_PI * 0.5);
                cpr[(size_t) c] = std::sin (cu[(size_t) c] * M_PI * 0.5);
            }
        }

        void seedFlock (int count_)
        {
            n = count_;
            rng.a = 7u;
            for (int i = 0; i < n; ++i)
            {
                x[(size_t) i] = rng() * kW;
                y[(size_t) i] = rng() * kH;
                const double a = rng() * kTwoPi;
                const double sp = 0.5 * kMaxS + rng() * 0.5 * kMaxS;
                vx[(size_t) i] = std::cos (a) * sp;
                vy[(size_t) i] = std::sin (a) * sp;
                nb[(size_t) i] = 0; al[(size_t) i] = 0.0;
                const double m = std::sqrt (vx[(size_t) i] * vx[(size_t) i] + vy[(size_t) i] * vy[(size_t) i]);
                mx[(size_t) i] = vx[(size_t) i] / m;
                my[(size_t) i] = vy[(size_t) i] / m;
            }
            ffirst = true;
            seedHand();
        }

        // ── the hand-dialed cloud ──────────────────────────────────────────────
        double gauss()
        {
            double uu = 0.0;
            while (uu == 0.0) uu = hrng();
            return std::sqrt (-2.0 * std::log (uu)) * std::cos (kTwoPi * hrng());
        }

        void seedHand()
        {
            hrng.a = 107u;
            for (int i = 0; i < n; ++i)
            {
                const size_t k = (size_t) i;
                hhx[k] = hrng() * kW;
                hhy[k] = hrng() * kH;
                for (int q2 = 0; q2 < 4; ++q2) hz[k][(size_t) q2] = gauss();
            }
            hH = hrng() * kTwoPi;
            hzH = 0.0; hCx = 0.0; hCy = 0.0;
            for (int i = 0; i < n; ++i)
            {
                const size_t k = (size_t) i;
                hdx[k] = 0.0; hdy[k] = 0.0; ha[k] = 0.0;
                hX[k] = hhx[k]; hY[k] = hhy[k];
                hVX[k] = std::cos (hH); hVY[k] = std::sin (hH);
                hNb[k] = 0;
            }
        }

        void handFrame (const double* v, const double* prx, const double* pry, const double* prT, int np, bool st)
        {
            const double f = v[Disorder] * 10.0;
            const int i0 = std::min (9, (int) std::floor (f));
            const double fr = f - i0;
            const double phiT = kHandPhi[i0] + fr * (kHandPhi[i0 + 1] - kHandPhi[i0]);
            const double spm = kHandSp[i0] + fr * (kHandSp[i0 + 1] - kHandSp[i0]);
            const double spsd = kHandSd[i0] + fr * (kHandSd[i0 + 1] - kHandSd[i0]);
            const double sig = std::sqrt (-2.0 * std::log (phiT));
            const double a = std::exp (-1.0 / (0.3 * (1.0 + v[Align]) * 60.0));
            const double k = std::sqrt (1.0 - a * a);
            const double R = 60.0 / (0.5 + v[Cohere]);
            const double aH = std::exp (-1.0 / 120.0);
            hzH = aH * hzH + std::sqrt (1.0 - aH * aH) * gauss();
            hH = hH + 0.02 * hzH;
            hCx = std::fmod (hCx + std::cos (hH) * spm + kW, kW);
            hCy = std::fmod (hCy + std::sin (hH) * spm + kH, kH);
            for (int i = 0; i < n; ++i)
            {
                const size_t ik = (size_t) i;
                auto& z = hz[ik];
                for (int q2 = 0; q2 < 4; ++q2) z[(size_t) q2] = a * z[(size_t) q2] + k * gauss();
                const double bx = std::fmod (hhx[ik] + hCx + R * z[0] + 2.0 * kW, kW);
                const double by = std::fmod (hhy[ik] + hCy + R * z[1] + 2.0 * kH, kH);
                double tdx = 0.0, tdy = 0.0, see = 0.0;
                for (int p = 0; p < np; ++p)
                {
                    double dx, dy;
                    tor (prx[p], pry[p], bx, by, dx, dy);
                    const double dd = std::sqrt (dx * dx + dy * dy) + 1e-6;
                    if (dd < 200.0)
                    {
                        const double gg = prT[p] * (1.0 - dd / 200.0);
                        tdx += 90.0 * gg * dx / dd; tdy += 90.0 * gg * dy / dd;
                    }
                    if (dd < kSeeR) see = std::max (see, std::min (1.0, 1.6 * prT[p] * (1.0 - dd / kSeeR)));
                }
                hdx[ik] += 0.15 * (tdx - hdx[ik]);
                hdy[ik] += 0.15 * (tdy - hdy[ik]);
                if (st)
                {
                    const double a0 = ha[ik];
                    ha[ik] = see > a0 ? a0 + kRise * (see - a0) : a0 * kDecay;
                }
                else ha[ik] = 0.0;
                const double al_ = ha[ik];
                const double head = hH + (sig + 2.0 * sT + 1.5 * al_) * z[3];
                const double sp = std::min (kMaxS, std::max (0.0, spm + spsd * z[2])) * (1.0 + 0.8 * al_);
                hX[ik] = std::fmod (bx + hdx[ik] + 2.0 * kW, kW);
                hY[ik] = std::fmod (by + hdy[ik] + 2.0 * kH, kH);
                hVX[ik] = std::cos (head) * sp;
                hVY[ik] = std::sin (head) * sp;
            }
            for (int i = 0; i < n; ++i)
            {
                int c = 0;
                for (int j = 0; j < n; ++j)
                {
                    if (i == j) continue;
                    double dx, dy;
                    tor (hX[(size_t) i], hY[(size_t) i], hX[(size_t) j], hY[(size_t) j], dx, dy);
                    const double d2 = dx * dx + dy * dy;
                    if (d2 > 0 && d2 < kNR2) ++c;
                }
                hNb[(size_t) i] = c;
            }
        }

        void reset (const double* v)
        {
            period = (int) std::lround (sr / 60.0);
            kgain = 1.0 - std::exp (-1.0 / (0.008 * sr));
            kpad = 1.0 - std::exp (-1.0 / (0.03 * sr));
            grng.a = 1007u;
            for (int i = 0; i < kMax; ++i) { ph[(size_t) i] = grng(); gp[(size_t) i] = grng(); }
            g.fill (0.0); gt.fill (0.0); ratio.fill (1.0); ghz.fill (40.0);
            u.fill (0.5); vv.fill (0.5); pl.fill (0.0); pr.fill (0.0);
            for (int j = 0; j < 2; ++j)
            {
                pph[(size_t) j].fill (j == 0 ? 0.0 : 0.5);
                pg[(size_t) j].fill (0.0); pt[(size_t) j].fill (0.0); prat[(size_t) j].fill (1.0);
            }
            pc.fill (-1.0); fD.fill (0.0); fHx.fill (0.0); fHy.fill (0.0); fA.fill (0.0);
            count = 0;
            f0 = 110.0; f0s = 110.0; vel = 0.0; env = 0.0; gate = false; numHeld = 0;
            pending = 0.0; sT = 0.0; sx = kW * 0.5; sy = kH * 0.5;
            phi = 0.0; hd = 0.0;
            for (auto& p : probes) p = 0.0;
            seedFlock (kSizes[(int) v[Birds]]);
        }

        static double noteHz (int note) { return 440.0 * std::pow (2.0, (note - 69) / 12.0); }

        void removeHeld (int note)
        {
            int w = 0;
            for (int r = 0; r < numHeld; ++r) if (held[(size_t) r] != note) held[(size_t) w++] = held[(size_t) r];
            numHeld = w;
        }

        void noteOn (int note, double velocity)
        {
            removeHeld (note);
            if (numHeld == (int) held.size())
            {
                for (int r = 1; r < numHeld; ++r) held[(size_t) r - 1] = held[(size_t) r];
                --numHeld;
            }
            held[(size_t) numHeld++] = note;
            f0 = noteHz (note);
            if (! gate) f0s = f0;
            vel = velocity;
            gate = true;
            pending = std::max (pending, velocity);
        }

        void noteOff (int note)
        {
            removeHeld (note);
            if (numHeld > 0) f0 = noteHz (held[(size_t) numHeld - 1]);
            else gate = false;
        }

        // ── the flock, once a frame ────────────────────────────────────────────
        void frame (const double* v)
        {
            const int want = kSizes[(int) v[Birds]];
            if (want != n) seedFlock (want);
            const bool st = v[Startle] > 0.5;
            const double d = v[Disorder];
            const double eta = 0.25 * d * d;
            const double wsep = v[Separate], wali = v[Align], wcoh = v[Cohere];
            const bool hand = v[Hand] > 0.5;
            if (pending > 0.0)
            {
                const double* CX = hand ? hX.data() : x.data();
                const double* CY = hand ? hY.data() : y.data();
                double cx = 0.0, sxx = 0.0, cy = 0.0, syy = 0.0;
                for (int i = 0; i < n; ++i)
                {
                    const double ax = CX[i] / kW * kTwoPi, ay = CY[i] / kH * kTwoPi;
                    cx += std::cos (ax); sxx += std::sin (ax); cy += std::cos (ay); syy += std::sin (ay);
                }
                sx = std::fmod (std::atan2 (sxx, cx) / kTwoPi + 1.0, 1.0) * kW;
                sy = std::fmod (std::atan2 (syy, cy) / kTwoPi + 1.0, 1.0) * kH;
                sT = std::max (sT, v[Strike] * pending);
                pending = 0.0;
            }
            double prx[2], pry[2], prT[2];
            int np = 0;
            if (v[Hunt] > 0.0) { prx[np] = v[HawkX] * kW; pry[np] = v[HawkY] * kH; prT[np] = v[Hunt]; ++np; }
            if (sT > 0.0) { prx[np] = sx; pry[np] = sy; prT[np] = sT; ++np; }

            for (int i = 0; i < n; ++i)
            {
                const double bx = x[(size_t) i], by = y[(size_t) i], bvx = vx[(size_t) i], bvy = vy[(size_t) i];
                double sepX = 0.0, sepY = 0.0, aliX = 0.0, aliY = 0.0, cohX = 0.0, cohY = 0.0;
                int cnt = 0;
                double kd[kKnn], ka[kKnn], kx[kKnn], ky[kKnn];
                for (int k = 0; k < kKnn; ++k) { kd[k] = kInf; ka[k] = 0.0; kx[k] = 0.0; ky[k] = 0.0; }
                for (int j = 0; j < n; ++j)
                {
                    if (i == j) continue;
                    double dx, dy;
                    tor (bx, by, x[(size_t) j], y[(size_t) j], dx, dy);
                    const double d2 = dx * dx + dy * dy;
                    if (d2 > 0 && d2 < kNR2)
                    {
                        sepX -= dx / d2; sepY -= dy / d2;
                        aliX += vx[(size_t) j]; aliY += vy[(size_t) j];
                        cohX += dx; cohY += dy;
                        ++cnt;
                    }
                    if (st && d2 > 0 && d2 < kd[kKnn - 1])
                    {
                        int qq = kKnn - 1;
                        while (qq > 0 && kd[qq - 1] > d2) { kd[qq] = kd[qq - 1]; ka[qq] = ka[qq - 1]; kx[qq] = kx[qq - 1]; ky[qq] = ky[qq - 1]; --qq; }
                        kd[qq] = d2; ka[qq] = al[(size_t) j]; kx[qq] = dx; ky[qq] = dy;
                    }
                }
                double ga = 0.0, kS = 1.0, kA = 1.0, kC = 1.0, spMax = kMaxS, upX = 0.0, upY = 0.0;
                if (st)
                {
                    double mxA = 0.0;
                    const double a0 = al[(size_t) i];
                    for (int k = 0; k < kKnn; ++k)
                    {
                        if (kd[k] == kInf) break;
                        if (ka[k] > mxA) mxA = ka[k];
                        if (ka[k] > a0) { upX += (ka[k] - a0) * kx[k]; upY += (ka[k] - a0) * ky[k]; }
                    }
                    double see = 0.0;
                    for (int p = 0; p < np; ++p)
                    {
                        double dx, dy;
                        tor (prx[p], pry[p], bx, by, dx, dy);
                        const double dd = std::sqrt (dx * dx + dy * dy);
                        if (dd < kSeeR) see = std::max (see, std::min (1.0, 1.6 * prT[p] * (1.0 - dd / kSeeR)));
                    }
                    const double tgt = std::max (see, mxA > kFloor ? kPass * mxA : 0.0);
                    const double a = tgt > a0 ? a0 + kRise * (tgt - a0) : a0 * kDecay;
                    na[(size_t) i] = a;
                    ga = a;
                    kS = 1.0 + 1.5 * a; kA = 1.0 - 0.5 * a; kC = 1.0 - 0.7 * a; spMax = kMaxS * (1.0 + 0.8 * a);
                }
                double fx = 0.0, fy = 0.0, dx, dy, sx_, sy_;
                if (cnt > 0)
                {
                    setMag (sepX, sepY, kMaxS, dx, dy);
                    limit (dx - bvx, dy - bvy, kMaxF, sx_, sy_);
                    fx += kS * wsep * sx_; fy += kS * wsep * sy_;
                    setMag (aliX / cnt, aliY / cnt, kMaxS, dx, dy);
                    limit (dx - bvx, dy - bvy, kMaxF, sx_, sy_);
                    fx += kA * wali * sx_; fy += kA * wali * sy_;
                    setMag (cohX / cnt, cohY / cnt, kMaxS, dx, dy);
                    limit (dx - bvx, dy - bvy, kMaxF, sx_, sy_);
                    fx += kC * wcoh * sx_; fy += kC * wcoh * sy_;
                }
                if (st && ga > 0.02 && (upX != 0.0 || upY != 0.0))
                {
                    setMag (-upX, -upY, spMax, dx, dy);
                    limit (dx - bvx, dy - bvy, kMaxF * 3.0, sx_, sy_);
                    fx += 3.0 * ga * sx_; fy += 3.0 * ga * sy_;
                }
                for (int p = 0; p < np; ++p)
                {
                    tor (prx[p], pry[p], bx, by, dx, dy);
                    const double dd = std::sqrt (dx * dx + dy * dy) + 1e-6;
                    if (dd < 200.0)
                    {
                        const double gg = prT[p] * (1.0 - dd / 200.0);
                        setMag (dx, dy, kMaxS, sx_, sy_);
                        fx += 4.0 * gg * sx_; fy += 4.0 * gg * sy_;
                    }
                }
                double nx = bvx + fx, ny = bvy + fy;
                if (st && ga > 0.02)
                {
                    double m = std::sqrt (nx * nx + ny * ny);
                    if (m == 0.0) m = 1.0;
                    nx += nx / m * kDash * ga; ny += ny / m * kDash * ga;
                }
                if (eta > 0.0)
                {
                    const double ang = (rng() * 2.0 - 1.0) * eta * M_PI;
                    const double c = std::cos (ang), s = std::sin (ang);
                    const double rx = nx * c - ny * s, ry = nx * s + ny * c;
                    nx = rx; ny = ry;
                }
                double lx, ly;
                limit (nx, ny, spMax, lx, ly);
                nvx[(size_t) i] = lx; nvy[(size_t) i] = ly; nbn[(size_t) i] = cnt;
            }
            for (int i = 0; i < n; ++i)
            {
                vx[(size_t) i] = nvx[(size_t) i]; vy[(size_t) i] = nvy[(size_t) i]; nb[(size_t) i] = nbn[(size_t) i];
                al[(size_t) i] = st ? na[(size_t) i] : 0.0;
                x[(size_t) i] = std::fmod (x[(size_t) i] + vx[(size_t) i] + kW, kW);
                y[(size_t) i] = std::fmod (y[(size_t) i] + vy[(size_t) i] + kH, kH);
            }
            handFrame (v, prx, pry, prT, np, st);
            if (sT > 0.0) sT = std::max (0.0, sT - 0.045);
            // whichever is playing feeds the voices, the pad and the screen
            const double* X = hand ? hX.data() : x.data();
            const double* Y = hand ? hY.data() : y.data();
            const double* VX = hand ? hVX.data() : vx.data();
            const double* VY = hand ? hVY.data() : vy.data();
            const double* AL = hand ? ha.data() : al.data();
            const int* NB = hand ? hNb.data() : nb.data();

            double hx = 0.0, hy = 0.0;
            for (int i = 0; i < n; ++i)
            {
                const double m = std::sqrt (VX[i] * VX[i] + VY[i] * VY[i]);
                if (m > 0) { hx += VX[i] / m; hy += VY[i] / m; }
            }
            phi = std::sqrt (hx * hx + hy * hy) / n;
            hd = std::atan2 (hy, hx);

            // reading one: each bird → a grain voice
            const double spread = v[Spread], dop = v[Doppler];
            for (int i = 0; i < n; ++i)
            {
                const size_t k = (size_t) i;
                double m = std::sqrt (VX[k] * VX[k] + VY[k] * VY[k]);
                if (m == 0.0) m = 1.0;
                const double head = std::atan2 (VY[k], VX[k]);
                const double semis = spread * wrapPi (head - hd) / kTwoPi;
                const double rdx = X[k] - kW * 0.5, rdy = Y[k] - kH * 0.5;
                const double rd = std::sqrt (rdx * rdx + rdy * rdy) + 1e-6;
                const double vrad = (VX[k] * rdx + VY[k] * rdy) / rd;
                ratio[k] = std::pow (2.0, semis / 12.0) * (1.0 - 0.024 * dop * vrad);
                mx[k] = 0.93 * mx[k] + 0.07 * VX[k] / m;
                my[k] = 0.93 * my[k] + 0.07 * VY[k] / m;
                const double pers = std::min (1.0, std::sqrt (mx[k] * mx[k] + my[k] * my[k]));
                const double qq = std::pow (pers, 6.0);
                qv[k] = qq;
                ghz[k] = 4.0 + (1.0 - qq) * 100.0;
                gt[k] = (0.55 + 0.45 * std::min (1.0, NB[k] / 6.0)) * (1.0 + 1.5 * AL[k]);
                const double uu = X[k] / kW;
                u[k] = uu;
                vv[k] = Y[k] / kH;
                pl[k] = std::cos (uu * M_PI * 0.5);
                pr[k] = std::sin (uu * M_PI * 0.5);
                probes[kPA + i] = q (X[k] / kW, 4095.0) + 4096.0 * q (Y[k] / kH, 4095.0);
                probes[kPB + i] = q (qq, 255.0) + 256.0 * q (AL[k], 255.0) + 65536.0 * q (head / kTwoPi + (head < 0 ? 1.0 : 0.0), 255.0);
            }

            // reading two: the flock's density over the grid
            const double a = ffirst ? 0.0 : kFSmooth;
            double s2 = 0.0;
            for (int c = 0; c < kFNC; ++c)
            {
                const size_t ck = (size_t) c;
                const double x0 = cu[ck] * kW, y0 = cv[ck] * kH;
                double dd = 0.0, hx_ = 0.0, hy_ = 0.0, alc = 0.0;
                for (int i = 0; i < n; ++i)
                {
                    const size_t k = (size_t) i;
                    double dx = X[k] - x0, dy = Y[k] - y0;
                    if (dx > kW * 0.5) dx -= kW; else if (dx < -kW * 0.5) dx += kW;
                    if (dy > kH * 0.5) dy -= kH; else if (dy < -kH * 0.5) dy += kH;
                    const double kk = std::exp (-(dx * dx + dy * dy) / kFSig2);
                    double m = std::sqrt (VX[k] * VX[k] + VY[k] * VY[k]);
                    if (m == 0.0) m = 1.0;
                    dd += kk; hx_ += kk * VX[k] / m; hy_ += kk * VY[k] / m; alc += kk * AL[k];
                }
                fD[ck] = a * fD[ck] + (1.0 - a) * dd;
                fHx[ck] = a * fHx[ck] + (1.0 - a) * hx_;
                fHy[ck] = a * fHy[ck] + (1.0 - a) * hy_;
                fA[ck] = a * fA[ck] + (1.0 - a) * alc;
                s2 += fD[ck] * fD[ck];
            }
            ffirst = false;
            double s = std::sqrt (s2);
            if (s == 0.0) s = 1.0;
            for (int c = 0; c < kFNC; ++c)
            {
                const size_t ck = (size_t) c;
                const double amp = fD[ck] / s * (1.0 + 1.5 * fA[ck] / (fD[ck] + 1e-9));
                const double p = wrapPi (std::atan2 (fHy[ck], fHx[ck]) - hd) / kTwoPi + 0.5;
                if (pc[ck] >= 0.0 && std::abs (p - pc[ck]) > 0.5)
                {
                    std::swap (pph[0][ck], pph[1][ck]);
                    std::swap (pg[0][ck], pg[1][ck]);
                }
                pc[ck] = p;
                const double co = std::cos (M_PI * p * 0.5), sn = std::sin (M_PI * p * 0.5);
                pt[0][ck] = amp * co * co;
                pt[1][ck] = amp * sn * sn;
                prat[0][ck] = std::pow (2.0, p - 0.5);
                prat[1][ck] = std::pow (2.0, p - 1.5);
                probes[kPC + c] = q (amp / 1.5, 4095.0) + 4096.0 * q (p, 4095.0);
            }
            probes[0] = phi; probes[2] = hd; probes[4] = sT; probes[5] = sx; probes[6] = sy; probes[7] = n;
        }

        double read (double p, double uu, double vvv) const
        {
            const double idx = p * kL;
            const int i0 = (int) idx;
            const double fr = idx - i0;
            const int i1 = (i0 + 1) & kLMask;
            const size_t a = (size_t) i0, b = (size_t) i1;
            const double stl = TL[a] + fr * (TL[b] - TL[a]);
            const double str = TR[a] + fr * (TR[b] - TR[a]);
            const double sbl = BL[a] + fr * (BL[b] - BL[a]);
            const double sbr = BR[a] + fr * (BR[b] - BR[a]);
            const double top = stl + uu * (str - stl);
            const double bot = sbl + uu * (sbr - sbl);
            return (top + vvv * (bot - top)) * level (uu, vvv);
        }

        // the Gram gain: holds the blend's power on the straight line between the corners' powers,
        // g = sqrt(sum w_i P_i / w^T G w). Power, not loudness as the ear weighs it.
        double level (double uu, double vvv) const
        {
            const double w0 = (1.0 - uu) * (1.0 - vvv), w1 = uu * (1.0 - vvv), w2 = (1.0 - uu) * vvv, w3 = uu * vvv;
            const double num = w0 * G[0][0] + w1 * G[1][1] + w2 * G[2][2] + w3 * G[3][3];
            const double den = w0 * (w0 * G[0][0] + w1 * G[0][1] + w2 * G[0][2] + w3 * G[0][3])
                             + w1 * (w0 * G[1][0] + w1 * G[1][1] + w2 * G[1][2] + w3 * G[1][3])
                             + w2 * (w0 * G[2][0] + w1 * G[2][1] + w2 * G[2][2] + w3 * G[2][3])
                             + w3 * (w0 * G[3][0] + w1 * G[3][1] + w2 * G[3][2] + w3 * G[3][3]);
            return std::sqrt (num / den);
        }

        void step (const double* v, const float* /*in*/, float* out)
        {
            if (count == 0) frame (v);
            if (++count >= period) count = 0;
            const double inv = 1.0 / sr;
            f0s += (f0 - f0s) * (1.0 - std::exp (-1.0 / (v[Glide] * sr)));
            const double tgt = gate ? (0.3 + 0.7 * vel) : 0.0;
            const double tc = tgt > env ? v[Attack] : v[Release];
            env += (tgt - env) * (1.0 - std::exp (-1.0 / (tc * sr)));
            const double base = f0s;

            double gl = 0.0, gr = 0.0;
            const double sh = v[Shimmer];
            for (int i = 0; i < n; ++i)
            {
                const size_t k = (size_t) i;
                g[k] += (gt[k] - g[k]) * kgain;
                const double eidx = gp[k] * kL;
                const int e0 = (int) eidx;
                const double efr = eidx - e0;
                const double e = HN[(size_t) e0] + efr * (HN[(size_t) ((e0 + 1) & kLMask)] - HN[(size_t) e0]);
                const double smp = read (ph[k], u[k], vv[k]) * e * g[k];
                gl += smp * pl[k];
                gr += smp * pr[k];
                ph[k] += base * ratio[k] * inv;
                if (ph[k] >= 1.0) ph[k] -= 1.0;
                gp[k] += ghz[k] * inv;
                if (gp[k] >= 1.0)
                {
                    gp[k] -= 1.0;
                    ph[k] = (1.0 - sh) * ph[k] + sh * grng();
                }
            }
            const double norm = 0.7 / std::sqrt ((double) std::max (1, n));
            gl *= norm; gr *= norm;

            double pL = 0.0, pR = 0.0;
            for (int j = 0; j < 2; ++j)
                for (int c = 0; c < kFNC; ++c)
                    pg[(size_t) j][(size_t) c] += (pt[(size_t) j][(size_t) c] - pg[(size_t) j][(size_t) c]) * kpad;
            for (int j = 0; j < 2; ++j)
            {
                auto& P = pph[(size_t) j];
                for (int c = 0; c < kFNC; ++c)
                {
                    const size_t ck = (size_t) c;
                    const double s = read (P[ck], cu[ck], cv[ck]) * pg[(size_t) j][ck];
                    pL += s * cpl[ck];
                    pR += s * cpr[ck];
                    P[ck] += base * prat[(size_t) j][ck] * inv;
                    if (P[ck] >= 1.0) P[ck] -= 1.0;
                }
            }
            pL *= 0.7; pR *= 0.7;
            const double og = env * std::pow (10.0, v[Level] / 20.0);
            out[0] = (float) ((gl * v[Grains] + pL * v[Pad]) * og);
            out[1] = (float) ((gr * v[Grains] + pR * v[Pad]) * og);
            probes[1] = env;
            probes[3] = base;
        }
    };
}
