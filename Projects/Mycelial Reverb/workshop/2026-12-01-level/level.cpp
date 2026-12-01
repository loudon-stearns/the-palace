// level.cpp — how loud is the dish at each size, and what predicts it?  (the plan's move: judge the guard)
// The ear check found the newborn dish ~15 dB louder than the grown one. This grows colonies for
// seeds 21-32 to 3, 10, 25, 60, 110 and 170 threads (then frosted), as wash.cpp does, and feeds each,
// held still, 8 s of the same plucked phrase at carry 3 s, soil 0.25, taps as built. It reports the
// dish's RMS over the last 6 s, beside three things the plugin could compute when the graph changes:
// thread count, total delay length, and the summed squared tap gains. Reads Algorithm.h; changes nothing.
#include "Algorithm.h"
#include <cmath>
#include <cstdio>
#include <memory>
#include <vector>
using namespace algo;
static const double SR = 48000.0; static const int BLOCK = 512;
static std::vector<float> phrase (double seconds, uint32_t seed)
{
    const int N = (int) std::floor (seconds * SR + 0.5); std::vector<float> x ((size_t) N, 0.0f);
    MycelRng r; r.a = seed; const double notes[] = { 146.8, 174.6, 196, 220, 261.6, 293.7 };
    for (double t = 0; t < seconds; t += 0.6)
    {
        const double f = notes[(int) std::floor (r() * 6)]; const int P = (int) std::floor (SR / f + 0.5);
        std::vector<float> d ((size_t) P); for (int i = 0; i < P; i++) d[(size_t) i] = (float) (r() * 2 - 1);
        const int o = (int) std::floor (t * SR + 0.5); int p = 0; double prev = 0;
        const int n = std::min (N - o, (int) std::floor (0.5 * SR + 0.5));
        for (int i = 0; i < n; i++) { const double v = d[(size_t) p]; d[(size_t) p] = (float) (0.996 * 0.5 * (v + prev)); prev = v; p = (p + 1) % P; x[(size_t) (o + i)] = (float) ((double) x[(size_t) (o + i)] + 0.4 * v); }
    }
    return x;
}
static void row (uint32_t seed, const char* stage, const MycelColony& c, const std::vector<float>& food)
{
    auto net = std::make_unique<MycelNet>(); net->prepare (SR); net->par (3, 0.25, 0.8); c.buildNet (*net);
    const int N = (int) (8 * SR), skip = (int) (2 * SR); std::vector<float> l (BLOCK), r (BLOCK);
    double s2 = 0, x2 = 0; long n = 0;
    for (int o = 0; o + BLOCK <= N; o += BLOCK)
    {
        net->process (food.data() + o, l.data(), r.data(), BLOCK);
        if (o >= skip) for (int i = 0; i < BLOCK; i++) { s2 += 0.5 * ((double) l[(size_t) i] * l[(size_t) i] + (double) r[(size_t) i] * r[(size_t) i]); x2 += (double) food[(size_t) (o + i)] * food[(size_t) (o + i)]; n++; }
    }
    long totL = 0; for (int s = 0; s < c.nSegs; s++) if (c.segs[(size_t) s].used) totL += c.segs[(size_t) s].L;
    double tap2 = 0; for (int i = 0; i < kMaxNodes; i++) tap2 += (double) net->tapL[(size_t) i] * net->tapL[(size_t) i] + (double) net->tapR[(size_t) i] * net->tapR[(size_t) i];
    const auto k = c.counts();
    std::printf ("{\"seed\":%u,\"stage\":\"%s\",\"threads\":%d,\"loops\":%d,\"ends\":%d,\"fruit\":%d,\"total_ms\":%.1f,\"tap2\":%.4f,\"dish_db\":%.2f,\"food_db\":%.2f}\n",
                 seed, stage, k.threads, k.loops, k.ends, k.fruit, totL / SR * 1000, tap2, 10 * std::log10 (s2 / n), 10 * std::log10 (x2 / n));
    std::fflush (stdout);
}
int main()
{
    const std::vector<float> food = phrase (40, 3), probe = phrase (8, 5);
    for (uint32_t seed = 21; seed <= 32; seed++)
    {
        auto net = std::make_unique<MycelNet>(); auto col = std::make_unique<MycelColony>();
        net->prepare (SR); col->net = net.get(); col->sr = SR; col->maxSegs = kMaxSegs; col->block = BLOCK; col->reset (seed, 1000, 600);
        std::vector<float> l (BLOCK), r (BLOCK); size_t o = 0; double t = 0;
        for (int target : { 3, 10, 25, 60, 110, kMaxSegs })
        {
            while (col->nseg < target && t < 400) { net->process (food.data() + o, l.data(), r.data(), BLOCK); col->feed (net->en.data()); net->en.fill (0); o += BLOCK; if (o + BLOCK > food.size()) o = 0; t += BLOCK / SR; }
            row (seed, std::to_string (target).c_str(), *col, probe);
        }
        int f = 0; while (col->frost() && f < 40) f++;
        row (seed, "frosted", *col, probe);
    }
}
