// bench_pull.cpp — cost of four crowds holding open fifths, chord pull off and on (cycle 20).
//   c++ -O2 -std=c++17 -I ../../src -I "../../../../VST Template/machinery/src" bench_pull.cpp -o /tmp/ngpull && /tmp/ngpull
#include "../../src/Algorithm.h"
#include <chrono>
#include <cstdio>
int main() {
    for (int size = 2; size <= 3; ++size)
        for (double pull : { 0.0, 1.0 }) {
            algo::Algorithm a; a.prepare (44100.0);
            double v[algo::kNumParams]; for (int i = 0; i < algo::kNumParams; ++i) v[i] = algo::kParams[i].def;
            v[algo::Size] = size; v[algo::Tight] = 0.9; v[algo::Life] = 0.1; v[algo::Chord] = pull;
            a.reset (v); for (int n : { 45, 52, 57, 64 }) a.noteOn (n, 0.8);
            float out[1]; const int N = 44100 * 10;
            const auto t0 = std::chrono::steady_clock::now();
            for (int i = 0; i < N; ++i) a.step (v, nullptr, out);
            const double s = std::chrono::duration<double> (std::chrono::steady_clock::now() - t0).count();
            std::printf ("crowds of %d · chord pull %.0f · %.1f %% of one core\n", algo::kSizes[size], pull, 100.0 * s / 10.0);
        }
}
