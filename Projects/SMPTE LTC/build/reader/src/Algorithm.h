// Algorithm.h — LTC Reader: the careful reader (../../ltc.hpp) listening on the audio thread.
//
// Nothing here reads timecode. ltc.hpp does, and check.mjs holds it to GoButton's ltc.js; this
// file only hands it one sample at a time and lays out what it heard as probes, the way a desk
// would see it. The plugin adds three things a desk has and a reader does not:
//
//   run      checked frames heard in a row. A frame that fails a check, a gap, or three frames
//            of silence set it back to 0.
//   trust    how many in a row before the clock is trusted (a desk's setting, not the reader's).
//   show     the time now (the frame read, plus the one every reader is late) or as read.
//
// The signal passes through unless listen is off. On by default: put on the timecode track as an
// insert, a reader that muted would cut the clock to every desk downstream. Off is for a monitor
// mix, where LTC is a harsh buzz.
#pragma once

#include "ParamSpec.h"
#include "../../ltc.hpp"

#include <cmath>

namespace algo
{
    using tpl::ParamSpec;
    using tpl::Taper;

    // ── 1. Parameters ──────────────────────────────────────────────────────────
    enum Param { Listen, Show, Trust, kNumParams };

    inline constexpr ParamSpec kParams[kNumParams] = {
        //  id        name                 unit      min   max   default taper          smooth choices        auto   group     hero
        { "listen", "Pass LTC through",  "",       0.0,  1.0,  1.0,    Taper::Toggle, 0.0,   "",            true,  "Output" },
        { "show",   "Show",              "",       0.0,  1.0,  0.0,    Taper::Choice, 0.0,   "now|as read", true,  "Clock",  true },
        { "trust",  "Trust after",       "frames", 1.0,  10.0, 3.0,    Taper::Linear, 0.0,   "",            true,  "Clock",  true },
    };

    // ── 2. Audio in and out, and probes ────────────────────────────────────────
    inline constexpr int kInputs  = 1;
    inline constexpr int kOutputs = 1;
    // heard: 1 on the sample a checked frame completes, else 0. h m s f: the frame as read.
    // now_h..now_f: the time now. drop: 0/1. fps: measured. rate: index into ltc::RATES, -1 none.
    // run: checked frames in a row. trusted: run >= trust. bit: samples a bit, 0 when lost.
    inline constexpr const char* kProbes[] = { "heard", "h", "m", "s", "f", "now_h", "now_m", "now_s", "now_f",
                                               "drop", "fps", "rate", "run", "trusted", "bit" };
    inline constexpr int kNumProbes = 15;
    enum Probe { PHeard, PH, PM, PS, PF, PNowH, PNowM, PNowS, PNowF, PDrop, PFps, PRate, PRun, PTrusted, PBit };

    inline int rateIndex (const char* name)
    {
        for (int i = 0; i < 6; ++i)
            if (std::strcmp (ltc::RATES[i].name, name) == 0) return i;
        return -1;
    }

    // ── 3. State and the per-sample update ─────────────────────────────────────
    struct Algorithm
    {
        double sr = 48000.0;
        ltc::Careful reader {};
        double framesSeen = 0, run = 0;
        double probes[kNumProbes] {};

        void prepare (double sampleRate) { sr = sampleRate; }

        void reset (const double*)
        {
            reader = ltc::newCareful (sr);
            framesSeen = 0; run = 0;
            for (double& p : probes) p = 0;
            probes[PRate] = -1;
        }

        void step (const double* v, const float* in, float* out)
        {
            const bool got = ltc::readSample (reader, in[0]);
            const ltc::Careful& d = reader;

            if (got) run += 1;
            else if (d.frames != framesSeen) run = 0;   // a sync word came, but the frame failed a check
            framesSeen = d.frames;
            if (d.bit == 0 || d.since > d.bit * 80 * ltc::LOCK_FRAMES) run = 0;   // a gap, or silence

            probes[PHeard] = got ? 1 : 0;
            if (got)
            {
                const ltc::Frame& fr = d.out;
                probes[PH] = fr.tc.h; probes[PM] = fr.tc.m; probes[PS] = fr.tc.s; probes[PF] = fr.tc.f;
                probes[PNowH] = fr.now.h; probes[PNowM] = fr.now.m; probes[PNowS] = fr.now.s; probes[PNowF] = fr.now.f;
                probes[PDrop] = fr.tc.drop ? 1 : 0;
                probes[PFps] = fr.fps;
                probes[PRate] = rateIndex (fr.rate);
            }
            probes[PRun] = run;
            probes[PTrusted] = run >= std::round (v[Trust]) ? 1 : 0;
            probes[PBit] = d.bit;
            (void) v[Show];   // the editor's: which time the clock shows

            out[0] = v[Listen] > 0.5 ? in[0] : 0.0f;
        }
    };
}
