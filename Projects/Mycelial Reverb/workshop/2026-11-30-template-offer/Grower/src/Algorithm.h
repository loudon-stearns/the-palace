// Algorithm.h — Grower: the smallest plugin that needs the two hooks the offer adds.
// A feedback delay whose length grows by one sample for every block of sound it hears,
// up to 50 ms, the way the dish grows on what is fed to it. Its state is that length,
// which is not a knob. It takes two acts: "knock" (one click in) and "prune" (back to 1 ms).
#pragma once

#include "ParamSpec.h"

#include <array>
#include <cmath>
#include <cstdio>
#include <string>

namespace algo
{
    using tpl::ParamSpec;
    using tpl::Taper;

    enum Param { Feedback, Mix, kNumParams };

    inline constexpr ParamSpec kParams[kNumParams] = {
        { "feedback", "Feedback", "", 0.0, 0.95, 0.6, Taper::Linear, 20.0, "", true, "Grower", true },
        { "mix",      "Mix",      "", 0.0, 1.0,  0.5, Taper::Linear, 20.0, "", true, "Grower", true },
    };

    inline constexpr int kInputs = 1, kOutputs = 1;
    inline constexpr int kNumProbes = 1;
    inline constexpr const char* kProbes[kNumProbes] = { "length" };

    struct Algorithm
    {
        static constexpr int kMax = 2400;   // 50 ms at 48 kHz
        static constexpr const char* kActs[] = { "knock", "prune" };

        // What is grown, not sounding: copied by the wrapper after every block.
        struct Snapshot { int length = 48; unsigned heard = 0; };

        void prepare (double) {}
        void reset (const double*) { line.fill (0.0f); pos = 0; pendingKnock = false; }   // what sounds, not what grew

        void snapshot (Snapshot& s) const { s = grown; }
        void restore (const Snapshot& s) { grown = s; }
        static std::string encode (const Snapshot& s) { return "grower 1 " + std::to_string (s.length) + " " + std::to_string (s.heard); }
        static bool decode (const std::string& t, Snapshot& s)
        {
            int v = 0, len = 0; unsigned heard = 0;
            if (std::sscanf (t.c_str(), "grower %d %d %u", &v, &len, &heard) != 3 || v != 1 || len < 1 || len > kMax) return false;
            s = { len, heard };
            return true;
        }

        void act (int a)
        {
            if (a == 0) pendingKnock = true;
            if (a == 1) grown.length = 48;
        }

        void step (const double* p, const float* in, float* out)
        {
            float x = in[0];
            if (pendingKnock) { x += 0.5f; pendingKnock = false; }
            if (x != 0.0f && ++sinceGrow >= 512) { sinceGrow = 0; ++grown.heard; if (grown.length < kMax) ++grown.length; }
            const int rd = (pos - grown.length + kMax) % kMax;
            const float y = line[(size_t) rd];
            line[(size_t) pos] = x + (float) p[Feedback] * y;
            pos = (pos + 1) % kMax;
            out[0] = (float) ((1.0 - p[Mix]) * in[0] + p[Mix] * y);
            probes[0] = grown.length;
        }

        double probes[kNumProbes] {};

    private:
        Snapshot grown;
        std::array<float, kMax> line {};
        int pos = 0, sinceGrow = 0;
        bool pendingKnock = false;
    };
}
