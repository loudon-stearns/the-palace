// climb.cpp — the Coupling knob turned slowly from 0 to 1 on one held note.
// Writes mono float32 to stdout and, on stderr, the knob and the crowd's agreement
// every half second. Build like sweep.cpp.
#include "Algorithm.h"
#include <cstdio>
#include <cstdlib>
int main (int argc, char** argv)
{
    const int note = atoi (argv[1]); const double secs = atof (argv[2]), sr = 44100;
    double v[algo::kNumParams];
    for (int p = 0; p < algo::kNumParams; ++p) v[p] = algo::kParams[p].def;
    algo::Algorithm a; a.prepare (sr); v[algo::Couple] = 0; a.reset (v);
    float out[1];
    for (long i = 0; i < (long) sr; ++i) a.step (v, nullptr, out);   // the crowd already moving
    a.noteOn (note, 1.0);
    const long N = (long) (sr * secs);
    for (long i = 0; i < N; ++i)
    {
        v[algo::Couple] = (double) i / N;
        if (i == N - (long) (0.4 * sr)) a.noteOff (note);
        a.step (v, nullptr, out);
        fwrite (out, 4, 1, stdout);
        if (i % (long) (sr / 2) == 0) fprintf (stderr, "%d\t%.3f\t%.3f\n", note, v[algo::Couple], a.sync);
    }
}
