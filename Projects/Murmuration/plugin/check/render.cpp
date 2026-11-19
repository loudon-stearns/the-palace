// render.cpp — renders a long performance through the plugin's own engine (src/Algorithm.h),
// without the harness's per-sample probe dump, so a minute of sound costs a minute of memory.
//   render <steps> <sr> <params.f64> <notes.f64|-> <out.f32> <frames.f32>
// params.f64: parameter-major rows like the harness. out.f32: interleaved stereo.
// frames.f32: every probe once per flock frame (60 a second), for drawing the performance.
#include "Algorithm.h"
#include <cstdio>
#include <cstdlib>
#include <vector>

int main (int argc, char** argv)
{
    if (argc < 7) { std::fprintf (stderr, "usage: render steps sr params.f64 notes.f64|- out.f32 frames.f32\n"); return 1; }
    const long steps = std::atol (argv[1]);
    const double sr = std::atof (argv[2]);
    std::vector<double> rows ((size_t) algo::kNumParams * (size_t) steps);
    FILE* f = std::fopen (argv[3], "rb");
    if (! f || std::fread (rows.data(), sizeof (double), rows.size(), f) != rows.size()) { std::fprintf (stderr, "params\n"); return 1; }
    std::fclose (f);
    std::vector<double> notes;
    if (std::string (argv[4]) != "-")
    {
        f = std::fopen (argv[4], "rb"); double x;
        while (std::fread (&x, sizeof (double), 1, f) == 1) notes.push_back (x);
        std::fclose (f);
    }
    static algo::Algorithm a;
    a.prepare (sr);
    double v[algo::kNumParams];
    for (int j = 0; j < algo::kNumParams; ++j) v[j] = rows[(size_t) j * (size_t) steps];
    a.reset (v);
    FILE* fo = std::fopen (argv[5], "wb");
    FILE* ff = std::fopen (argv[6], "wb");
    size_t e = 0;
    float out[2];
    std::vector<float> fr (algo::kNumProbes);
    for (long i = 0; i < steps; ++i)
    {
        while (e + 3 < notes.size() && notes[e] <= (double) i)
        {
            if (notes[e + 1] > 0.5) a.noteOn ((int) notes[e + 2], notes[e + 3] / 127.0);
            else a.noteOff ((int) notes[e + 2]);
            e += 4;
        }
        for (int j = 0; j < algo::kNumParams; ++j) v[j] = rows[(size_t) j * (size_t) steps + (size_t) i];
        const bool frameNow = a.count == 0;
        a.step (v, nullptr, out);
        std::fwrite (out, sizeof (float), 2, fo);
        if (frameNow)
        {
            for (int j = 0; j < algo::kNumProbes; ++j) fr[(size_t) j] = (float) a.probes[j];
            std::fwrite (fr.data(), sizeof (float), fr.size(), ff);
        }
    }
    std::fclose (fo); std::fclose (ff);
    return 0;
}
