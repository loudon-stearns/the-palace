// bench_voices.cpp — what the crowds cost, per crowd size and voice count, every voice holding a note.
//   c++ -O3 -std=c++17 -I src -I "../../VST Template/machinery/src" check/voices/bench_voices.cpp -o /tmp/ngbv && /tmp/ngbv
#include "Algorithm.h"
#include <chrono>
#include <cstdio>
int main() {
    const int chord[4] = { 45, 52, 55, 60 };
    std::printf("crowd\tvoices\tpct_core_44k1\n");
    for (int idx = 0; idx < 4; ++idx) for (int vc = 1; vc <= 4; ++vc) {
        algo::Algorithm a; a.prepare(44100.0);
        double v[algo::kNumParams]; for (int i = 0; i < algo::kNumParams; ++i) v[i] = algo::kParams[i].def;
        v[algo::Size] = idx; v[algo::Voices] = vc - 1; v[algo::Tight] = 1.2; a.reset(v);
        for (int k = 0; k < vc; ++k) a.noteOn(chord[k], 0.8);
        float out[1]; const int n = 44100 * 4; double best = 1e9;
        for (int rep = 0; rep < 3; ++rep) {
            auto t0 = std::chrono::steady_clock::now();
            for (int i = 0; i < n; ++i) a.step(v, nullptr, out);
            best = std::min(best, std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count());
        }
        std::printf("%d\t%d\t%.2f\n", algo::kSizes[idx], vc, 100.0 * best / 4.0);
    }
}
