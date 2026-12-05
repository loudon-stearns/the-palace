// Algorithm.h — Transport Click: the template's worked example of following the
// host's playhead, as Simple Synth is of playing notes.
//
// A click on every beat while the host plays, counted from the host's zero at
// its own tempo knob, the bar's first beat higher by the host's time signature;
// silent while the host is stopped. transport() is handed
// the playhead once a block (machinery/src/Playhead.h). Between calls the click
// counts its own time a sample at a time, and a block's call only resets the
// beat when the host has jumped (a locate) or started, so a hair of difference
// between the two clocks never clicks twice.
#pragma once

#include "ParamSpec.h"
#include "Playhead.h"
#include <cmath>

namespace algo
{
    using tpl::ParamSpec;
    using tpl::Taper;

    enum Param { Bpm, Level, Accent, kNumParams };

    inline constexpr ParamSpec kParams[kNumParams] = {
        //  id        name      unit   min    max    default taper          smooth ms
        { "bpm",    "Tempo",  "bpm",  40.0, 240.0, 120.0, Taper::Linear,  0.0,  "", true, "", true },
        { "level",  "Level",  "dB",  -60.0,   0.0,  -6.0, Taper::Linear, 20.0,  "", true, "", true },
        { "accent", "Accent", "",      0.0,   1.0,   1.0, Taper::Toggle,  0.0,  "", true, "Bar" },
    };

    inline constexpr int kInputs  = 0;
    inline constexpr int kOutputs = 1;
    inline constexpr const char* kProbes[] = { "seconds", "env" };
    inline constexpr int kNumProbes = 2;

    inline constexpr double kJump = 1e-3;     // seconds: a playhead further than this from our own count is a locate
    inline constexpr double kClickSecs = 0.012;

    struct Algorithm
    {
        double sr = 44100.0, decay = 0.0;
        double pos = 0.0, bpm = 120.0, lastBeat = -1.0;
        int    beatsPerBar = 4;
        bool   playing = false;
        double env = 0.0, cphase = 0.0, cfreq = 1000.0;
        double probes[kNumProbes] {};

        void prepare (double sampleRate) { sr = sampleRate; decay = std::exp (-1.0 / (kClickSecs * sr)); }

        void reset (const double* v)
        {
            pos = 0.0; playing = false; lastBeat = -1.0; bpm = v[Bpm]; beatsPerBar = 4;
            env = 0.0; cphase = 0.0; cfreq = 1000.0;
        }

        void transport (const tpl::Playhead& p)
        {
            const bool jumped  = std::abs (p.seconds - pos) > kJump;
            const bool started = p.playing && ! playing;
            pos = p.seconds;
            playing = p.playing;
            beatsPerBar = p.numerator > 0 ? p.numerator : 4;
            if (jumped || started)
                lastBeat = std::ceil (pos * bpm / 60.0) - 1.0;   // on a beat: click now; between: wait for the next
        }

        void step (const double* v, const float*, float* out)
        {
            bpm = v[Bpm];
            if (playing)
            {
                const double b = std::floor (pos * bpm / 60.0);
                if (b > lastBeat)
                {
                    lastBeat = b;
                    env = 1.0; cphase = 0.0;
                    const bool downbeat = std::fmod (b, (double) beatsPerBar) == 0.0;
                    cfreq = (v[Accent] > 0.5 && downbeat) ? 2000.0 : 1000.0;
                }
                pos += 1.0 / sr;
            }
            out[0] = (float) (std::pow (10.0, v[Level] / 20.0) * env * std::sin (2.0 * M_PI * cphase));
            cphase += cfreq / sr;
            cphase -= std::floor (cphase);
            env *= decay;
            probes[0] = pos;
            probes[1] = env;
        }
    };
}
