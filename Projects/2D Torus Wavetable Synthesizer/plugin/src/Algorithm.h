// Algorithm.h — Torus Singer, ported line for line from reference/sketch.py.
//
// A surface W(phi, psi) on the torus, read by two phases whose rates split one
// budget: w1 = base*(1-h), w2 = base*(1+h). A Kuramoto pull of strength K holds
// them on a lock a:b; let go, and they slip into shimmer. The note you press is
// the note you hear on any lock: base = note * (a+b) / (2*k*), where k* is the
// lowest strong partial that surface puts on that lock (Constants.h, computed by
// the sketch from the surface's own coefficients).
//
// The surfaces are built once per process in prepare(), 1024 x 1024 each, and
// shared by every instance (24 MB). Nothing is allocated in step().
#pragma once

#include "ParamSpec.h"
#include "Constants.h"
#include <array>
#include <cmath>
#include <memory>
#include <mutex>
#include <numeric>
#include <vector>

namespace algo
{
    using tpl::ParamSpec;
    using tpl::Taper;

    enum Param { Lon, Slip, Surface, Lock, LetGo, Level,
                 Grip, Drift, Het,
                 BendX, BendY, Shear,
                 Scoop, Glide, Leap, Vib, VibRate, VibDelay, Swell,
                 Attack, Release, kNumParams };

    inline constexpr const char* kSurfaceNames = "Penrose Lattice|Knot Shadow|Membrane|Chladni Ghost|Theta Surface|Kuramoto Bloom";
    inline constexpr const char* kLockNames    = "pole|1:1|3:2|2:3|2:1|1:2|3:1|4:3|5:4|5:3";

    inline constexpr ParamSpec kParams[kNumParams] = {
        //  id           name            unit     min     max    default taper          smooth choices         auto  group         hero
        { "lon",       "Longitude",     "cyc",   0.0,    1.0,   0.25,  Taper::Linear,  0.0, "",             true, "",           true },
        { "slip",      "Slip",          "Hz",    0.0,   20.0,   0.0,   Taper::Linear,  0.0, "",             true, "",           true },
        { "surface",   "Surface",       "",      0.0,    5.0,   0.0,   Taper::Choice,  0.0, kSurfaceNames,  true, "Voice" },
        { "lock",      "Lock",          "",      0.0,    9.0,   1.0,   Taper::Choice,  0.0, kLockNames,     true, "Voice" },
        { "let_go",    "Let go",        "",      0.0,    1.0,   0.0,   Taper::Toggle,  0.0, "",             true, "Voice" },
        { "level",     "Level",         "",      0.0,    1.0,   0.45,  Taper::Linear,  0.0, "",             true, "Voice" },
        { "grip",      "Grip",          "Hz",    0.0,   20.0,   6.0,   Taper::Linear,  0.0, "",             true, "Threshold" },
        { "drift",     "Drift",         "Hz",    0.0,   20.0,   1.5,   Taper::Linear,  0.0, "",             true, "Threshold" },
        { "het",       "Dead line",     "",      0.0,    1.0,   0.0,   Taper::Linear,  0.0, "",             true, "Threshold" },
        { "bend_x",    "Bend X",        "",     -1.0,    1.0,   0.0,   Taper::Linear,  0.0, "",             true, "Hands" },
        { "bend_y",    "Bend Y",        "",     -1.0,    1.0,   0.0,   Taper::Linear,  0.0, "",             true, "Hands" },
        { "shear",     "Shear",         "",     -0.5,    0.5,   0.0,   Taper::Linear,  0.0, "",             true, "Hands" },
        { "scoop",     "Scoop",         "ct", -100.0,    0.0, -40.0,   Taper::Linear,  0.0, "",             true, "Expression" },
        { "glide",     "Glide",         "s",     0.0,    0.5,   0.06,  Taper::Linear,  0.0, "",             true, "Expression" },
        { "leap",      "Leap glide",    "s",     0.0,    0.6,   0.15,  Taper::Linear,  0.0, "",             true, "Expression" },
        { "vib",       "Vibrato",       "ct",    0.0,   60.0,  20.0,   Taper::Linear,  0.0, "",             true, "Expression" },
        { "vib_rate",  "Vib rate",      "Hz",    2.0,    9.0,   5.4,   Taper::Linear,  0.0, "",             true, "Expression" },
        { "vib_delay", "Vib delay",     "s",     0.0,    1.0,   0.25,  Taper::Linear,  0.0, "",             true, "Expression" },
        { "swell",     "Swell",         "",      0.0,    0.6,   0.15,  Taper::Linear,  0.0, "",             true, "Expression" },
        { "attack",    "Attack",        "s",   0.002,    1.0,   0.012, Taper::Log,     0.0, "",             true, "Envelope" },
        { "release",   "Release",       "s",    0.02,    3.0,   0.2,   Taper::Log,     0.0, "",             true, "Envelope" },
    };

    inline constexpr int kInputs  = 0;
    inline constexpr int kOutputs = 1;
    inline constexpr const char* kProbes[] = { "p1", "p2", "lock_a", "lock_b", "locked", "beat", "heard", "amp", "k", "h" };
    inline constexpr int kNumProbes = 10;

    inline constexpr int N = 1024, kNumSurfaces = 6, KMAX = 12;
    inline constexpr double TWO_PI = 2.0 * M_PI;
    inline constexpr int kLocks[10][2] = { {0,1},{1,1},{3,2},{2,3},{2,1},{1,2},{3,1},{4,3},{5,4},{5,3} };

    // ── the surfaces, built once and shared ─────────────────────────────────────
    struct Surfaces
    {
        std::vector<float> W[kNumSurfaces];

        static const Surfaces& get()
        {
            static std::once_flag once;
            static std::unique_ptr<Surfaces> s;
            std::call_once (once, [] { s.reset (new Surfaces()); s->build(); });
            return *s;
        }

    private:
        std::vector<double> C[2 * KMAX + 1], S[2 * KMAX + 1];
        const std::vector<double>& c (int k) const { return C[k + KMAX]; }
        const std::vector<double>& s (int k) const { return S[k + KMAX]; }

        void addCos (std::vector<double>& A, int m, int n, double amp) const
        {
            const auto &cm = c (m), &sm = s (m), &cn = c (n), &sn = s (n);
            for (int y = 0; y < N; ++y)
                for (int x = 0; x < N; ++x)
                    A[(size_t) y * N + x] += amp * (cm[x] * cn[y] - sm[x] * sn[y]);
        }

        void build()
        {
            for (int k = -KMAX; k <= KMAX; ++k)
            {
                C[k + KMAX].resize (N); S[k + KMAX].resize (N);
                for (int i = 0; i < N; ++i)
                {
                    const double ang = k * TWO_PI * i / N;
                    C[k + KMAX][i] = std::cos (ang); S[k + KMAX][i] = std::sin (ang);
                }
            }
            std::vector<double> A ((size_t) N * N);
            for (int idx = 0; idx < kNumSurfaces; ++idx)
            {
                std::fill (A.begin(), A.end(), 0.0);
                if (idx == 0)        // Penrose Lattice
                    for (int k = 0; k < 5; ++k)
                    {
                        const double th = TWO_PI * k / 5;
                        addCos (A, (int) std::lround (11 * std::cos (th)), (int) std::lround (11 * std::sin (th)), 1.0);
                    }
                else if (idx == 1)   // Knot Shadow
                {
                    addCos (A, 2, -3, 1.0); addCos (A, 4, -6, 0.45); addCos (A, 6, -9, 0.25); addCos (A, 3, 2, 0.15);
                }
                else if (idx == 2)   // Membrane
                {
                    const double modes[13][3] = { {1,1,1},{2,1,.55},{1,2,.55},{2,2,.4},{3,1,.3},{1,3,.3},{3,2,.22},
                                                  {2,3,.22},{3,3,.15},{4,1,.12},{1,4,.12},{4,2,.09},{2,4,.09} };
                    for (auto& m : modes)
                    {
                        const auto &smv = s ((int) m[0]), &snv = s ((int) m[1]);
                        for (int y = 0; y < N; ++y)
                            for (int x = 0; x < N; ++x)
                                A[(size_t) y * N + x] += m[2] * smv[x] * snv[y];
                    }
                }
                else if (idx == 3)   // Chladni Ghost
                {
                    const auto &s3 = s (3), &s5 = s (5);
                    for (int y = 0; y < N; ++y)
                        for (int x = 0; x < N; ++x)
                        {
                            const double v = s3[x] * s5[y] + s5[x] * s3[y];
                            A[(size_t) y * N + x] = (v < 0 ? -1.0 : 1.0) * std::sqrt (std::abs (v));
                        }
                }
                else if (idx == 4)   // Theta Surface
                {
                    for (int m = -6; m <= 6; ++m)
                        for (int n = -6; n <= 6; ++n)
                            if (m != 0 || n != 0)
                                addCos (A, m, n, std::pow (0.55, (double) (m * m + n * n)));
                }
                else                 // Kuramoto Bloom
                {
                    const double modes[9][3] = { {1,1,1},{2,1,.55},{1,2,.55},{3,2,.4},{2,3,.4},{3,1,.28},{1,3,.28},{4,3,.2},{3,4,.2} };
                    for (int y = 0; y < N; ++y)
                        for (int x = 0; x < N; ++x)
                        {
                            const double ph = TWO_PI * x / N, ps = TWO_PI * y / N, lock = 1.6 * std::sin (ph - ps);
                            double v = 0.0;
                            for (auto& m : modes)
                                v = v + m[2] * std::cos (m[0] * ph + m[1] * ps + lock);
                            A[(size_t) y * N + x] = v + 0.5 * std::cos (ph - ps);
                        }
                }
                double peak = 0.0;
                for (double v : A) peak = std::max (peak, std::abs (v));
                const double g = peak > 0 ? 0.98 / peak : 1.0;
                W[idx].resize ((size_t) N * N);
                for (size_t i = 0; i < A.size(); ++i) W[idx][i] = (float) (A[i] * g);
            }
        }
    };

    inline double bend (double p, double b)
    {
        const double k = 4.0 * b, u = 2.0 * p - 1.0;
        return 0.5 * (std::tanh (k * u) / std::tanh (k) + 1.0);
    }

    inline double lerp2 (const float* T, double p1, double p2)
    {
        const double xf = p1 * N, yf = p2 * N;
        const int x0 = (int) std::floor (xf), y0 = (int) std::floor (yf);
        const double fx = xf - x0, fy = yf - y0;
        const int x1 = x0 + 1 >= N ? 0 : x0 + 1, y1 = y0 + 1 >= N ? 0 : y0 + 1;
        const double a0 = T[y0 * N + x0], a1 = T[y0 * N + x1], b0 = T[y1 * N + x0], b1 = T[y1 * N + x1];
        const double r0 = a0 + fx * (a1 - a0), r1 = b0 + fx * (b1 - b0);
        return r0 + fy * (r1 - r0);
    }

    struct Algorithm
    {
        double sr = 48000.0;
        double probes[kNumProbes] {};
        const Surfaces* surf = nullptr;
        double sm = 0, r = 0, xd = 0, dtc = 0;
        static constexpr int CH = 32;

        // engine
        double t_base, t_h, t_lon, t_K, t_gain, t_het, t_bX, t_bY, t_shear;
        double s_base, s_h, s_lon, s_K, s_gain, s_het, s_bX, s_bY, s_shear;
        double phi1, phi2, dcX, dcY, xo;
        int la, lb, pa, pb;
        long count;
        // singer
        std::array<int, 16> stack {}; int nStack = 0;
        double st, pitch, frm, to, gT0, gDur, noteT0, vibFrom, amp, vel, kh;
        bool gate, legatoStart;
        int cc;
        const double* lastV = nullptr;

        void prepare (double sampleRate)
        {
            sr = sampleRate;
            surf = &Surfaces::get();
            sm  = 1.0 - std::exp (-1.0 / (0.015 * sr));
            r   = 1.0 - TWO_PI * 10.0 / sr;
            xd  = std::exp (-1.0 / (0.006 * sr));
            dtc = CH / sr;
        }

        void reset (const double* /*v*/)
        {
            t_base = 220.0; t_h = -0.6; t_lon = 0.0; t_K = 3.0; t_gain = 0.35; t_het = 0.0; t_bX = t_bY = t_shear = 0.0;
            s_base = 220.0; s_h = -0.6; s_lon = 0.0; s_K = 3.0; s_gain = 0.0;  s_het = 0.0; s_bX = s_bY = s_shear = 0.0;
            phi1 = phi2 = dcX = dcY = xo = 0.0;
            la = lb = pa = pb = 1; count = 0;
            nStack = 0; st = 0.0;
            pitch = frm = to = std::log2 (220.0); gT0 = gDur = noteT0 = vibFrom = amp = 0.0; vel = 1.0; kh = 1.0;
            gate = legatoStart = false; cc = 0;
        }

        double vibAmt (double vib, double vdelay) const
        {
            const double u = (st - noteT0 - vdelay) / 0.45;
            if (u <= 0) return vibFrom;
            if (u >= 1) return vib;
            return vibFrom + (vib - vibFrom) * u;
        }

        void go (int note, bool legato, const double* v)
        {
            const double tgt = std::log2 (440.0) + (note - 69) / 12.0;
            if (legato)
            {
                const bool big = std::abs (tgt - pitch) * 12.0 >= 5.0;
                vibFrom = (v ? vibAmt (v[Vib], v[VibDelay]) : 0.0) * 0.35;
                frm = pitch; to = tgt; gT0 = st;
                gDur = v ? (big ? v[Leap] : v[Glide]) : 0.0;
            }
            else { frm = to = pitch = tgt; gDur = 0.0; vibFrom = 0.0; }
            noteT0 = st; legatoStart = legato; gate = true;
        }

        void remove (int note)
        {
            int j = 0;
            for (int i = 0; i < nStack; ++i) if (stack[(size_t) i] != note) stack[(size_t) j++] = stack[(size_t) i];
            nStack = j;
        }

        // Notes land before the sample's step(); the glide and vibrato read the
        // knobs as they stood at the last step (the sketch reads this sample's,
        // which differ only while those knobs move).
        void noteOn (int note, double velocity)
        {
            const bool legato = nStack > 0 && gate;
            remove (note);
            if (nStack == (int) stack.size()) { for (int i = 1; i < nStack; ++i) stack[(size_t) i - 1] = stack[(size_t) i]; --nStack; }
            stack[(size_t) nStack++] = note;
            go (note, legato, lastV);
            vel = velocity;
        }

        void noteOff (int note)
        {
            const int top = nStack > 0 ? stack[(size_t) nStack - 1] : -1;
            remove (note);
            if (nStack == 0) { gate = false; return; }
            if (note != top) return;
            go (stack[(size_t) nStack - 1], true, lastV);
        }

        void control (const double* v, int surfIdx)
        {
            const int lk = (int) v[Lock];
            const int a = kLocks[lk][0], b = kLocks[lk][1], s = a + b;
            if (gDur > 0 && st < gT0 + gDur) pitch = frm + (to - frm) * (st - gT0) / gDur;
            else pitch = to;
            const double since = st - noteT0;
            double cents = 0.0;
            if (! legatoStart && since < 0.08) cents += v[Scoop] * (1.0 - since / 0.08);
            cents += vibAmt (v[Vib], v[VibDelay]) * std::sin (TWO_PI * v[VibRate] * st);
            const double hz = std::pow (2.0, pitch + cents / 1200.0);
            kh = constants::KSTAR[surfIdx * 10 + lk];
            const double base = hz * s / (2.0 * kh);
            double h = (double) (a - b) / s;
            const double gp = constants::GAP[lk];
            const bool letgo = v[LetGo] > 0.5;
            const double K = (letgo || a == 0) ? 0.0 : std::min (v[Grip], 0.4 * gp * base);
            double dlt = 0.0;
            if (a > 0)
            {
                if (letgo) dlt = v[Drift];
                else if (v[Slip] > 0) dlt = std::sqrt (v[Slip] * v[Slip] + (s * K) * (s * K));
            }
            h += std::min (dlt / (base * s), 0.45 * gp);
            const double target = gate ? vel * (1.0 + v[Swell] * std::min (1.0, since / 1.5)) : 0.0;
            const double tau = gate ? v[Attack] : v[Release] / 4.0;
            amp += (target - amp) * (1.0 - std::exp (-dtc / tau));
            t_base = base; t_h = h; t_K = K; t_lon = v[Lon]; t_het = v[Het];
            t_gain = v[Level] * amp;
            t_bX = v[BendX]; t_bY = v[BendY]; t_shear = v[Shear];
        }

        void step (const double* v, const float* /*in*/, float* out)
        {
            lastV = v;
            const int si = (int) v[Surface];
            const float* W = surf->W[si].data();
            if (cc == 0) control (v, si);

            s_base += (t_base - s_base) * sm; s_h += (t_h - s_h) * sm; s_K += (t_K - s_K) * sm; s_gain += (t_gain - s_gain) * sm;
            s_bX += (t_bX - s_bX) * sm; s_bY += (t_bY - s_bY) * sm; s_shear += (t_shear - s_shear) * sm; s_het += (t_het - s_het) * sm;
            double dl = t_lon - s_lon;
            dl -= std::floor (dl + 0.5);
            s_lon += dl * sm;
            s_lon -= std::floor (s_lon);
            if ((count & 31) == 0)
            {
                const double w1 = s_base * (1.0 - s_h), w2 = s_base * (1.0 + s_h);
                double best = 1e9; int na = la, nb = lb;
                for (int ra = 1; ra <= 5; ++ra)
                    for (int rb = 1; rb <= 5; ++rb)
                    {
                        if (std::gcd (ra, rb) != 1) continue;
                        const double ks = std::abs (rb * w2 - ra * w1) / (ra + rb);
                        if (ks < best) { best = ks; na = ra; nb = rb; }
                    }
                if (na != la || nb != lb) { pa = la; pb = lb; xo = 1.0; }
                la = na; lb = nb;
            }
            ++count;
            const double w1 = s_base * (1.0 - s_h), w2 = s_base * (1.0 + s_h);
            const double c = s_K * std::sin (TWO_PI * (lb * phi2 - la * phi1));
            phi1 += (w1 + c) / sr; phi2 += (w2 - c) / sr;
            phi1 -= std::floor (phi1); phi2 -= std::floor (phi2);
            double p1 = phi1, p2 = phi2 + s_lon; p2 -= std::floor (p2);
            if (std::abs (s_bX) > 1e-6) p1 = bend (p1, s_bX);
            if (std::abs (s_bY) > 1e-6) p2 = bend (p2, s_bY);
            if (std::abs (s_shear) > 1e-6) { p2 += s_shear * std::sin (TWO_PI * p1); p2 -= std::floor (p2); }
            if (p1 >= 1) p1 = 0.0;
            if (p2 >= 1) p2 = 0.0;
            double y = lerp2 (W, p1, p2);
            if (s_het > 1e-6)
            {
                const double hr = constants::HETROW[si];
                double u = lb * phi2 - la * phi1; u -= std::floor (u);
                if (u >= 1) u = 0.0;
                double g = lerp2 (W, u, hr);
                if (xo > 1e-4)
                {
                    double uo = pb * phi2 - pa * phi1; uo -= std::floor (uo);
                    if (uo >= 1) uo = 0.0;
                    g = g * (1.0 - xo) + lerp2 (W, uo, hr) * xo;
                    xo *= xd;
                }
                y += s_het * g;
            }
            dcY = y - dcX + r * dcY; dcX = y;
            out[0] = (float) (std::tanh (dcY * s_gain * 1.4) / 1.4);

            const double delta = lb * w2 - la * w1, kst = std::abs (delta) / (la + lb);
            const bool locked = s_K >= kst;
            probes[0] = p1; probes[1] = p2; probes[2] = la; probes[3] = lb;
            probes[4] = locked ? 1.0 : 0.0;
            probes[5] = locked ? 0.0 : std::sqrt (delta * delta - ((la + lb) * s_K) * ((la + lb) * s_K));
            probes[6] = std::pow (2.0, pitch); probes[7] = amp; probes[8] = kh; probes[9] = s_h;

            if (++cc == CH) { cc = 0; st += dtc; }
        }
    };
}
