// jam-cli — the regenerator on the command line. float32 in, float32 out; one line a change on stderr.
//   jam-cli <sampleRate> [startRate=30] [freewheelFrames=30] [level=1]
#include "jam.hpp"
#include <cstdio>
#include <cstdlib>
#include <cstring>

using namespace ltc;

int main (int argc, char** argv)
{
    if (argc < 2) { std::fprintf (stderr, "jam-cli <sampleRate> [startRate] [freewheelFrames] [level]\n"); return 2; }
    const double sr = std::atof (argv[1]);
    const Rate* rate = rateNamed (argc > 2 ? argv[2] : "30");
    if (! rate) { std::fprintf (stderr, "no rate %s\n", argv[2]); return 2; }
    Jam j = newJam (sr, *rate, argc > 3 ? std::atof (argv[3]) : 30);
    const double level = argc > 4 ? std::atof (argv[4]) : 1;
    float in[4096], out[4096];
    long at = 0;
    size_t got;
    while ((got = std::fread (in, sizeof (float), 4096, stdin)) > 0)
    {
        for (size_t i = 0; i < got; i++, at++)
        {
            out[i] = (float) (level * jamSample (j, in[i]));
            if (j.event != JamEvent::none)
            {
                const char* name = j.event == JamEvent::lock ? "lock" : j.event == JamEvent::move ? "move" : j.event == JamEvent::rerate ? "rerate"
                                 : j.event == JamEvent::freewheel ? "freewheel" : j.event == JamEvent::doubt ? "doubt" : "silent";
                const Tc t = fromFrames (j.enc.frame, *j.rate);
                std::fprintf (stderr, "%ld %s %s %02d:%02d:%02d:%02d speed %.6g err %.6g frames %.0f bits %.3f phase %.17g\n", at, name, std::strcmp (j.rate->name, "29.97 drop") == 0 ? "29.97_drop" : j.rate->name,
                              t.h, t.m, t.s, t.f, j.sourceSpeed, j.lastError, j.eventFrames, j.eventBits, j.enc.phase);
            }
        }
        std::fwrite (out, sizeof (float), got, stdout);
    }
    return 0;
}
