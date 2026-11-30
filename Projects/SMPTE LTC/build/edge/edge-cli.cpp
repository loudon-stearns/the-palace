// edge-cli — edge.hpp on the command line, for check-edge.mjs and for making files.
//
//   edge-cli <rate> <sampleRate> <startFrame> <n> <riseMicros> [speed]
//       n shaped float32 samples to stdout. To stderr: "delay D sigma S" then one line per step,
//       "t dv", t in samples before the delay. riseMicros 0 means the sample rate's clean rise.
//   edge-cli clean <sampleRate>
//       the clean rise for that sample rate, in microseconds.
#include "edge.hpp"
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>

int main (int argc, char** argv)
{
    using namespace ltc;
    if (argc >= 3 && ! std::strcmp (argv[1], "clean")) { std::printf ("%.6g\n", cleanRise (std::atof (argv[2])) * 1e6); return 0; }
    if (argc < 6) { std::fprintf (stderr, "edge-cli <rate> <sampleRate> <startFrame> <n> <riseMicros> [speed]\n"); return 2; }
    const Rate* rate = rateNamed (argv[1]);
    if (! rate) { std::fprintf (stderr, "no rate %s\n", argv[1]); return 2; }
    const double sr = std::atof (argv[2]);
    double rise = std::atof (argv[5]) * 1e-6;
    if (rise <= 0) rise = cleanRise (sr);
    Edged s = newEdged (*rate, sr, rise, std::atof (argv[3]));
    if (argc > 6) s.enc.speed = std::atof (argv[6]);
    const long n = std::atol (argv[4]);
    std::fprintf (stderr, "delay %d sigma %.17g\n", s.delay, s.sigmaSamples);
    std::vector<float> y ((size_t) n);
    for (long i = 0; i < n; i++)
    {
        double at;
        y[(size_t) i] = (float) edgedSample (s, &at);
        if (at >= 0) std::fprintf (stderr, "%.17g %.17g\n", at, s.dv[(s.head + s.count - 1) % Edged::MAX_STEPS]);
    }
    std::fwrite (y.data(), sizeof (float), y.size(), stdout);
    return 0;
}
