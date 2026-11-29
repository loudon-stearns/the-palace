// edge.cpp — where the Coupling knob crosses the lock when the spike's shape and
// the recovery move. One line per case: the knob x (0..1, 41 steps) where the
// crowd's agreement first passes 0.5 after settling, plus agreement at x = 0.25 / 0.5 / 0.75.
// Build: clang++ -std=c++17 -O3 -DNDEBUG -I../../src -I"../../../../VST Template/machinery/src" edge.cpp -o edge
// args: note param value   (param = rise | peak | hyp | damp | gating | none)
#include "Algorithm.h"
#include <cstdio>
#include <cstdlib>
#include <cstring>

static double syncAt (int note, int pi, double pv, double x)
{
    double v[algo::kNumParams];
    for (int p = 0; p < algo::kNumParams; ++p) v[p] = algo::kParams[p].def;
    if (pi >= 0) v[pi] = pv;
    v[algo::Couple] = x;
    algo::Algorithm a; a.prepare (44100.0); a.reset (v); a.noteOn (note, 1.0);
    float out[1];
    for (long i = 0; i < 44100L * 3; ++i) a.step (v, nullptr, out);
    double s = 0; long c = 0;
    for (long i = 0; i < 44100L * 2; ++i) { a.step (v, nullptr, out); if (i % 32 == 31) { s += a.sync; ++c; } }
    return s / c;
}

int main (int argc, char** argv)
{
    if (argc < 4) return 1;
    const int note = atoi (argv[1]); const char* pn = argv[2]; const double pv = atof (argv[3]);
    int pi = -1;
    if (!strcmp (pn, "rise")) pi = algo::Rise; else if (!strcmp (pn, "peak")) pi = algo::Peak;
    else if (!strcmp (pn, "hyp")) pi = algo::Hyp; else if (!strcmp (pn, "damp")) pi = algo::Damp;
    else if (!strcmp (pn, "gating")) pi = algo::Gating;
    double edge = -1, prev = 0, s25 = 0, s50 = 0, s75 = 0;
    for (int k = 0; k <= 40; ++k)
    {
        const double x = k / 40.0, s = syncAt (note, pi, pv, x);
        if (k == 10) s25 = s; if (k == 20) s50 = s; if (k == 30) s75 = s;
        if (edge < 0 && s >= 0.5) edge = k == 0 ? 0 : (k - 1 + (0.5 - prev) / (s - prev)) / 40.0;
        prev = s;
    }
    std::printf ("%d\t%s\t%g\t%.3f\t%.3f\t%.3f\t%.3f\n", note, pn, pv, edge, s25, s50, s75);
}
