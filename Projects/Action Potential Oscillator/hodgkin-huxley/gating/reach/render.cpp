// render.cpp — the installed engine (src/Algorithm.h) at one setting, Gating 0 and 1,
// written as raw float32 for reach.py. Also reports the gated voltage's highest point
// against the spike peak, so an overshoot would show.
// Build: clang++ -std=c++17 -O3 -DNDEBUG -I../../../plugin/src -I"../../../../VST Template/machinery/src" render.cpp -o render
// Run:   ./render <note> <spikeMs> <sizeIdx> <gating> <sr> <seconds> <out.f32>
#include "Algorithm.h"
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
int main (int argc, char** argv)
{
    if (argc < 8) { std::fprintf (stderr, "usage\n"); return 1; }
    const int note = std::atoi (argv[1]); const double spike = std::atof (argv[2]);
    const int size = std::atoi (argv[3]); const double gating = std::atof (argv[4]);
    const double sr = std::atof (argv[5]), secs = std::atof (argv[6]);
    double v[algo::kNumParams];
    for (int p = 0; p < algo::kNumParams; ++p) v[p] = algo::kParams[p].def;
    v[algo::Size] = size; v[algo::Spike] = spike; v[algo::Gating] = gating; v[algo::Level] = -24.0;
    algo::Algorithm a; a.prepare (sr); a.reset (v); a.noteOn (note, 1.0);
    const long N = (long) (sr * secs);
    std::vector<float> y ((size_t) N);
    float out[1]; double wmax = -1e9;
    const int n = algo::kSizes[size];
    for (long i = 0; i < N; ++i)
    {
        a.step (v, nullptr, out); y[(size_t) i] = out[0];
        for (int u = 0; u < n; ++u) wmax = std::max (wmax, a.W[(size_t) u]);
    }
    std::printf ("%.6f %.6f\n", wmax, v[algo::Peak]);
    FILE* f = std::fopen (argv[7], "wb"); std::fwrite (y.data(), sizeof (float), y.size(), f); std::fclose (f);
    return 0;
}
