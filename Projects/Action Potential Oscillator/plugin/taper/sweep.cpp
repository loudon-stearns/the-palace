// sweep.cpp — where the crowd locks. Holds every knob still, a note held, and
// measures the crowd's agreement (the sync probe) after it settles, for a fine
// grid of coupling values. One line per (case, K): case fields, K, mean sync, min sync.
// Build: clang++ -std=c++17 -O3 -DNDEBUG -I../src -I"../../../VST Template/machinery/src" sweep.cpp -o sweep
#include "Algorithm.h"
#include <cstdio>
#include <cstdlib>
#include <cstring>

static void measure (double sr, int sizeIdx, double spread, int note, double leak, double spike,
                     double refr, double damp, double K, double settle, double secs,
                     double& mean, double& lo)
{
    double v[algo::kNumParams];
    for (int p = 0; p < algo::kNumParams; ++p) v[p] = algo::kParams[p].def;
    v[algo::Size] = sizeIdx; v[algo::Spread] = spread; v[algo::Leak] = leak;
    v[algo::Spike] = spike; v[algo::Refr] = refr; v[algo::Damp] = damp; v[algo::Couple] = K;
    algo::Algorithm a; a.prepare (sr); a.reset (v); a.noteOn (note, 1.0);
    float out[1];
    const long w = (long) (sr * settle), N = (long) (sr * secs);
    for (long i = 0; i < w; ++i) a.step (v, nullptr, out);
    double s = 0; long c = 0; lo = 1;
    for (long i = 0; i < N; ++i)
    {
        a.step (v, nullptr, out);
        if (i % 32 == 31) { s += a.sync; ++c; lo = std::min (lo, a.sync); }
    }
    mean = s / c;
}

int main (int argc, char** argv)
{
    // args: sr size spread note leak spike refr damp Kmax steps
    if (argc < 11) { std::fprintf (stderr, "usage\n"); return 1; }
    const double sr = atof (argv[1]); const int size = atoi (argv[2]);
    const double spread = atof (argv[3]); const int note = atoi (argv[4]);
    const double leak = atof (argv[5]), spike = atof (argv[6]), refr = atof (argv[7]), damp = atof (argv[8]);
    const double Kmax = atof (argv[9]); const int steps = atoi (argv[10]);
    for (int k = 0; k <= steps; ++k)
    {
        const double K = Kmax * k / steps;
        double m, lo;
        measure (sr, size, spread, note, leak, spike, refr, damp, K, 3.0, 2.0, m, lo);
        std::printf ("%g\t%d\t%g\t%d\t%g\t%g\t%g\t%g\t%.6f\t%.4f\t%.4f\n", sr, size, spread, note, leak, spike, refr, damp, K, m, lo);
    }
}
