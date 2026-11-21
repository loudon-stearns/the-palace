// Algorithm.h — Retrospective Delay. Ported line for line from reference/sketch.py,
// which is the séance of stage-5-portal/portal.codebox: one measure of tape, always
// listening; silence keeps; one knob summons the past back.
//
// Speed (2026-11-03) is the page's first forward vector made a knob: the read head
// runs at its own rate, so the past comes back slower and lower, faster and higher, or
// backwards. Each read head keeps how far behind the planchette it sits, as a fraction
// of the measure; at Speed 1 that never moves and the device is the séance as it was.
//
// Wear (2026-11-21) is the dub tape loop: while the tape holds, every pass of the
// planchette re-records the measure through a little tape, a low-pass that closes as
// Wear rises, a soft saturation and a small loss. So a held ghost darkens, thickens
// and fades lap by lap, the way a King Tubby loop wears out, and fresh playing writes
// it bright again. At Wear 0 the held measure is kept exactly, as before.
//
// On cue (2026-11-21) is the page's third forward vector, a first ear for phrases: the
// tape keeps a coarse map of itself, 32 cells to the measure, and the phrase begins at
// the cell just after the longest quiet stretch on the ring. With On cue set, a ghost
// summoned from zero waits shut until the read head reaches that cell, then opens over
// 5 ms: the past comes back on its first note, still on the beat. Off, nothing changes.
//
// Audio-thread rules: the tape is sized once in prepare() for the slowest tempo at
// this sample rate; step() and reset() allocate nothing and take no locks.
#pragma once

#include "ParamSpec.h"
#include <algorithm>
#include <cmath>
#include <vector>

namespace algo
{
    using tpl::ParamSpec;
    using tpl::Taper;

    // ── 1. Parameters. ────────────────────────────────────────────────────────
    enum Param { Gain, Lag, Bpm, Thresh, Dry, Speed, Wear, Cue, kNumParams };

    inline constexpr ParamSpec kParams[kNumParams] = {
        //  id        name         unit   min     max     default taper          smooth  choices                  auto  group       hero
        { "gain",   "Summon",    "",    0.0,    1.0,    0.6,    Taper::Linear, 20.0,   "",                      true, "Séance",   true },
        { "lag",    "Lag",       "",    0.0,    2.0,    1.0,    Taper::Choice, 0.0,    "quarter|half|whole",    true, "Séance" },
        { "bpm",    "Tempo",     "bpm", 30.0,   300.0,  120.0,  Taper::Linear, 0.0,    "",                      true, "Measure" },
        { "thresh", "Listen above", "dB", -80.0, -20.0, -50.0,  Taper::Linear, 20.0,   "",                      true, "Measure" },
        { "dry",    "Dry",       "",    0.0,    1.0,    1.0,    Taper::Toggle, 0.0,    "",                      true, "Output" },
        { "speed",  "Speed",     "x",   -2.0,   2.0,    1.0,    Taper::Linear, 60.0,   "",                      true, "Séance" },
        { "wear",   "Wear",      "",    0.0,    1.0,    0.0,    Taper::Linear, 20.0,   "",                      true, "Séance" },
        { "cue",    "On cue",    "",    0.0,    1.0,    0.0,    Taper::Toggle, 0.0,    "",                      true, "Séance" },
    };

    // ── 2. Audio in and out, and probes. ──────────────────────────────────────
    inline constexpr int kInputs  = 2;
    inline constexpr int kOutputs = 2;
    inline constexpr const char* kProbes[] = { "knob", "presence", "holding", "head", "lag", "level", "ghost", "speed", "wear", "cue", "door" };
    inline constexpr int kNumProbes = 11;

    inline constexpr double kLags[3] = { 0.25, 0.5, 1.0 };
    inline constexpr double kMinBpm  = 30.0;
    inline constexpr double kPScale  = 4.0;
    inline constexpr double kHome    = 1e-3;   // within this of 1, Speed is home: the heads stop drifting
    inline constexpr double kPi      = 3.141592653589793;
    inline constexpr double kWearHz  = 16000.0; // the tape's low-pass at the lightest wear ...
    inline constexpr double kWearLow = 0.08;    // ... closes by this factor at full wear (1280 Hz)
    inline constexpr double kWearLoss = 0.08;   // the level a lap loses at full wear (0.72 dB)
    inline constexpr int    kCells   = 32;      // the tape's map of itself: cells to the measure
    inline constexpr double kArm     = 0.02;    // Summon below this re-arms the cue

    // ── 3. State and the per-sample update. ───────────────────────────────────
    struct Algorithm
    {
        double sr = 44100.0;
        std::vector<double> tl, tr;
        int T = 1;
        int w = 0;
        double env = 0.0, listen = 0.0, penv = 0.0, genv = 0.0;
        double lagA = 0.5, lagB = 0.5, fade = 0.0, target = 0.0;   // each head: measures behind the planchette
        double duck = 1.0, ducks = 0.0;
        int last = 1;
        double wl = 0.0, wr = 0.0;                                 // the wearing tape's low-pass, run along the tape
        double cellPk[kCells] {};                                  // On cue: each cell's loudest sample this lap
        int cell = -1, start = -1, rPrev = -1;
        double cPk = 0.0, door = 1.0;
        bool waiting = false;
        double rel = 0.0, prel = 0.0, grel = 0.0, xstep = 0.0, lstep = 0.0;
        double probes[kNumProbes] {};

        void prepare (double sampleRate)
        {
            sr = sampleRate;
            T = (int) std::floor (sr * 240.0 / kMinBpm + 0.5) + 1;
            tl.assign ((size_t) T, 0.0);
            tr.assign ((size_t) T, 0.0);
            rel   = std::exp (-1.0 / (sr * 0.1));
            prel  = std::exp (-1.0 / sr);
            grel  = std::exp (-1.0 / (sr * 0.05));
            xstep = 1000.0 / (30.0 * sr);
            ducks = 0.005 * sr;                    // a moving head fades out over the last 5 ms before the planchette
            lstep = 1000.0 / (5.0 * sr);
        }

        void reset (const double* v)
        {
            std::fill (tl.begin(), tl.end(), 0.0);
            std::fill (tr.begin(), tr.end(), 0.0);
            w = 0;
            env = listen = penv = genv = 0.0;
            last = (int) v[Lag];
            lagA = lagB = kLags[last];
            fade = target = 0.0;
            duck = 1.0;
            wl = wr = 0.0;
            std::fill (cellPk, cellPk + kCells, 0.0);
            cell = start = rPrev = -1;
            cPk = 0.0;
            waiting = v[Cue] > 0.5 && v[Gain] < kArm;
            door = waiting ? 0.0 : 1.0;
        }

        // The cell just after the longest run of quiet cells round the ring; -1 when the
        // ring is all quiet or never quiet. A tie goes to the run that ends first from cell 0.
        int phraseStart (double quiet) const
        {
            int best = 0, run = 0, at = -1;
            for (int k = 0; k < 2 * kCells; ++k)
            {
                if (cellPk[k % kCells] < quiet)
                {
                    if (++run > best && run <= kCells) { best = run; at = (k + 1) % kCells; }
                }
                else run = 0;
            }
            return best == 0 || best >= kCells ? -1 : at;
        }

        static double clampStep (double d, double s) { return d > s ? s : (d < -s ? -s : d); }

        // The tape at a fractional slot, between samples linearly; slot M-1 runs on to 0.
        static double at (const std::vector<double>& t, double pos, int M)
        {
            const int i = std::min ((int) pos, M - 1);
            const double f = pos - i;
            const double a = t[(size_t) i];
            return f == 0.0 ? a : a + (t[(size_t) (i + 1 < M ? i + 1 : 0)] - a) * f;
        }

        double readPos (double lag, int M) const
        {
            double r = w - lag * M;
            r = r - std::floor (r / M) * M;
            return r >= M ? r - M : r;
        }

        static double wrap (double d) { return d > 1.0 ? d - 1.0 : (d < 0.0 ? d + 1.0 : d); }
        static double turns (double a, double b) { const double d = std::abs (a - b); return std::min (d, 1.0 - d); }

        void step (const double* v, const float* in, float* out)
        {
            const int M = std::min ((int) std::floor (sr * 240.0 / v[Bpm] + 0.5), T);
            if (w >= M) w = 0;
            const int li = (int) v[Lag];
            const double sp = std::abs (v[Speed] - 1.0) < kHome ? 1.0 : v[Speed];
            const bool home = sp == 1.0;
            // Speed home again with the heads drifted off the grid: fade back to the lag.
            if (home && li == last && fade == target && turns (target < 0.5 ? lagA : lagB, kLags[li]) > 1e-9)
                last = -1;
            if (li != last)
            {
                if (target < 0.5) { lagB = kLags[li]; target = 1.0; }
                else              { lagA = kLags[li]; target = 0.0; }
                last = li;
            }
            fade = fade + clampStep (target - fade, xstep);

            // READ FIRST
            const double pa = readPos (lagA, M), pb = readPos (lagB, M);
            double a0 = at (tl, pa, M);
            double gl = a0 + (at (tl, pb, M) - a0) * fade;
            a0 = at (tr, pa, M);
            double gr = a0 + (at (tr, pb, M) - a0) * fade;

            // A moving head crosses the planchette, where now meets a measure ago: it
            // fades out there, and a stalled head (Speed near 0) fades rather than hum.
            if (! home || duck < 1.0)
            {
                const double near = turns (fade < 0.5 ? lagA : lagB, 0.0) * M;   // the head you mostly hear
                const double want = home ? 1.0 : std::min ({ 1.0, near / ducks, std::abs (sp) * 20.0 });
                duck = duck + clampStep (want - duck, lstep);
                gl *= duck; gr *= duck;
            }
            // On cue: a ghost summoned from zero waits for the read head to reach the phrase's start.
            const int rc = std::min ((int) ((fade < 0.5 ? pa : pb) * kCells / M), kCells - 1);
            const double g = v[Gain];
            if (v[Cue] <= 0.5) waiting = false;
            else if (g < kArm) waiting = true;
            else if (waiting && (start < 0 || (rc == start && rPrev != start))) waiting = false;
            rPrev = rc;
            door = door + clampStep ((waiting ? 0.0 : 1.0) - door, lstep);
            if (! home)
            {
                const double dd = (1.0 - sp) / M;
                lagA = wrap (lagA + dd); lagB = wrap (lagB + dd);
            }

            // THEN WRITE. Silence keeps.
            const double sl = (double) in[0], sR = (double) in[1];
            const double ax = std::max (std::abs (sl), std::abs (sR));
            env = ax > env ? ax : env * rel;
            const double want = env > std::pow (10.0, v[Thresh] / 20.0) ? 1.0 : 0.0;
            listen = listen + clampStep (want - listen, lstep);
            // Wear: what the tape holds is re-recorded through a little tape as it passes.
            const double wv = v[Wear];
            const double wc = 1.0 - std::exp (-2.0 * kPi * kWearHz * std::pow (kWearLow, wv) / sr);
            const double wk = 1.0 + 2.0 * wv, wloss = 1.0 - kWearLoss * wv;
            double old = tl[(size_t) w];
            wl = wl + wc * (old - wl);
            old = old + wv * (wloss * std::tanh (wk * wl) / wk - old);
            tl[(size_t) w] = old + listen * (sl - old);
            old = tr[(size_t) w];
            wr = wr + wc * (old - wr);
            old = old + wv * (wloss * std::tanh (wk * wr) / wk - old);
            tr[(size_t) w] = old + listen * (sR - old);

            // the map: each cell as loud as the loudest sample written there this lap
            const int c = std::min ((int) ((long long) w * kCells / M), kCells - 1);
            if (c != cell)
            {
                cell = c;
                cPk = 0.0;
                start = phraseStart (std::pow (10.0, v[Thresh] / 20.0));
            }
            cPk = std::max ({ cPk, std::abs (tl[(size_t) w]), std::abs (tr[(size_t) w]) });
            cellPk[c] = cPk;

            out[0] = (float) (v[Dry] * sl + g * door * gl);
            out[1] = (float) (v[Dry] * sR + g * door * gr);

            const double ga = std::max (std::abs (gl), std::abs (gr));
            penv = ga > penv ? ga : penv * prel;
            genv = ga > genv ? ga : genv * grel;
            probes[0] = g;
            probes[1] = std::min (std::max (penv * kPScale, 0.0), 1.0);
            probes[2] = 1.0 - listen;
            probes[3] = (double) w / M;
            probes[4] = lagA + (lagB - lagA) * fade;
            probes[5] = env;
            probes[6] = genv * g * door;
            probes[7] = sp;
            probes[8] = wv;
            probes[9] = v[Cue] > 0.5 ? (start >= 0 ? (double) start / kCells : -1.0) : -1.0;
            probes[10] = door;
            w = w + 1;
            if (w >= M) w = 0;
        }
    };
}
