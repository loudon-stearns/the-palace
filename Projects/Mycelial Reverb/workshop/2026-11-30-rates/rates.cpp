// rates.cpp — the dish at 44.1, 48 and 96 kHz, as the plugin runs it (Dish, 512-sample feeds).
//
//   1. The same spore and the same music, grown 30 s at each rate: what room grows?
//   2. A room grown and saved at 48 kHz, reopened at 44.1 and 96 kHz: does it keep its size?
//
// Each room is measured by its impulse response with growth held: RT60 from the
// Schroeder curve (−5 to −35 dB, doubled), and echo density (when half of all
// samples in a 10 ms window carry an echo, the lesson of workshop/2026-11-29-wash).
// Build: clang++ -std=c++20 -O2 -ffp-contract=off -I ../../plugin/src -I <VST Template/machinery/src> rates.cpp -o rates
#include "Algorithm.h"
#include <cstdio>
#include <cmath>
#include <memory>
#include <string>
#include <vector>
using namespace algo;

static std::vector<float> phrase (double sr, double seconds, uint32_t seed)
{   // the check script's plucked notes, written at any rate
    const int N = (int) std::floor (seconds * sr + 0.5);
    std::vector<float> x ((size_t) N, 0.0f); MycelRng r; r.a = seed;
    const double notes[] = { 146.8, 174.6, 196, 220, 261.6, 293.7 };
    for (double t = 0; t < seconds; t += 0.6)
    {
        const double f = notes[(int) std::floor (r() * 6)]; const int P = (int) std::floor (sr / f + 0.5);
        std::vector<float> d ((size_t) P); for (int i = 0; i < P; i++) d[(size_t) i] = (float) (r() * 2 - 1);
        const int o = (int) std::floor (t * sr + 0.5); int p = 0; double prev = 0;
        const int n = std::min (N - o, (int) std::floor (0.5 * sr + 0.5));
        for (int i = 0; i < n; i++) { const double v = d[(size_t) p]; d[(size_t) p] = (float) (0.996 * 0.5 * (v + prev)); prev = v; p = (p + 1) % P; x[(size_t) (o + i)] += (float) (0.4 * v); }
    }
    return x;
}
struct Room { int threads, loops, fruit; double meanMs, rt60, washMs; };
static Room measure (Dish& d, double sr)
{
    const auto c = d.col.counts(); double ms = 0; int n = 0;
    for (int i = 0; i < d.col.nSegs; i++) if (d.col.segs[(size_t) i].used) { ms += 1000.0 * d.col.segs[(size_t) i].L / sr; n++; }
    const bool h = d.col.hold; d.col.hold = true; d.net.reset(); d.col.buildNet (d.net); d.fed = 0;
    const int N = (int) (8 * sr); std::vector<float> x ((size_t) N, 0.0f), L ((size_t) N), R ((size_t) N); x[0] = 1;
    d.process (x.data(), L.data(), R.data(), N); d.col.hold = h;
    std::vector<double> E ((size_t) N + 1, 0.0);                    // Schroeder: energy still to come
    for (int i = N - 1; i >= 0; i--) E[(size_t) i] = E[(size_t) i + 1] + (double) L[(size_t) i] * L[(size_t) i] + (double) R[(size_t) i] * R[(size_t) i];
    double t5 = -1, t35 = -1;
    for (int i = 0; i < N; i++) { const double db = 10 * std::log10 (E[(size_t) i] / E[0] + 1e-300); if (t5 < 0 && db <= -5) t5 = i / sr; if (t35 < 0 && db <= -35) { t35 = i / sr; break; } }
    const int W = (int) std::floor (0.010 * sr + 0.5); double wash = -1;
    for (int o = 0; o + W <= N && wash < 0; o += W / 2) { int k = 0; for (int i = o; i < o + W; i++) if (L[(size_t) i] != 0 || R[(size_t) i] != 0) k++; if (k * 2 >= W) wash = 1000.0 * o / sr; }
    return { c.threads, c.loops, c.fruit, n ? ms / n : 0, t35 > 0 && t5 >= 0 ? 2 * (t35 - t5) : -1, wash };
}
static void grow (Dish& d, double sr, double seconds, uint32_t food)
{
    const auto x = phrase (sr, seconds, food); std::vector<float> L (x.size()), R (x.size());
    d.process (x.data(), L.data(), R.data(), (int) x.size());
}
static void row (const char* what, double sr, uint32_t seed, const Room& r)
{
    std::printf ("{\"case\":\"%s\",\"sr\":%g,\"seed\":%u,\"threads\":%d,\"loops\":%d,\"fruit\":%d,\"meanThreadMs\":%.4f,\"rt60\":%.4f,\"washMs\":%.2f}\n", what, sr, seed, r.threads, r.loops, r.fruit, r.meanMs, r.rt60, r.washMs);
}
int main()
{
    const double rates[] = { 44100, 48000, 96000 };
    for (uint32_t seed = 41; seed <= 48; seed++)
        for (double sr : rates)
        {
            auto d = std::make_unique<Dish>(); d->col.reset (seed, kDishW, kDishH); d->prepare (sr, 3, 0.25);
            grow (*d, sr, 30, 3); row ("grown", sr, seed, measure (*d, sr));
        }
    for (uint32_t seed = 41; seed <= 48; seed++)
    {   // grown and saved at 48 kHz, reopened at each rate the way the plugin does: load, adopt
        auto a = std::make_unique<Dish>(); a->col.reset (seed, kDishW, kDishH); a->prepare (48000, 3, 0.25); grow (*a, 48000, 30, 3);
        std::string text; a->col.save (text);
        for (double sr : rates)
        {
            MycelColony c; if (! c.load (text.c_str())) { std::printf ("{\"case\":\"load-failed\"}\n"); return 1; }
            auto d = std::make_unique<Dish>(); d->prepare (sr, 3, 0.25); d->adopt (c);
            double worst = 0; for (int i = 0; i < d->col.nSegs; i++) { const auto& s = d->col.segs[(size_t) i]; if (s.used) worst = std::max (worst, std::fabs (s.L / sr - s.px * d->col.msPerPx / 1000.0) * sr); }
            row ("reopened", sr, seed, measure (*d, sr));
            std::printf ("{\"case\":\"reopened-length\",\"sr\":%g,\"seed\":%u,\"worstSamplesOff\":%.4f}\n", sr, seed, worst);
        }
    }
    return 0;
}
