// wash.cpp — does the tail turn to a wash sooner as the colony grows?  (the plan's open finding)
// The piece's check measured it with Abel & Huang's echo density on the *damped* output and left it
// unsettled. Damping colours the tail into a ringing that density reads as "dense", so this measures
// the network's arrivals with damping off (each thread a pure delay and gain), where every echo is a
// separate sample and can be counted exactly. Three readings per colony, from one click at the way in:
//   arrivals/s   samples carrying an echo within 60 dB of their 10 ms neighbourhood's loudest
//   t2k, t24k    first time a 10 ms window holds 2,000 and 24,000 echoes a second (24k = half the samples)
//   ned          Abel & Huang, 20 ms window: first time it reaches 0.9 and stays there 50 ms
// Each with the engine's own listening points (as built) and with the spore alone (one ear), so more
// ears can't pass for more mixing. Seeds 21-32 and stages 3, 10, 25, 60, 110, 170 as the piece check,
// then frosted to no dead ends. Carry 3 s, tips 0.8. Reads plugin/src/Algorithm.h; changes nothing.
#include "Algorithm.h"
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <memory>
#include <string>
#include <vector>
using namespace algo;
static const double SR = 48000.0; static const int BLOCK = 512;

static std::vector<float> phrase (double seconds, uint32_t seed)   // engine_gate.cpp's food, unchanged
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
static std::vector<double> click (const MycelColony& col, bool sporeOnly, double damp, double secs)
{
    auto net = std::make_unique<MycelNet>(); net->prepare (SR); net->par (3, damp, 0.8); col.buildNet (*net);
    if (sporeOnly) { MycelNet::Tap t { 0, 0.7071, 0.7071 }; net->taps (&t, 1); }
    const int N = (int) (secs * SR); std::vector<double> m ((size_t) N);
    std::vector<float> x (BLOCK, 0.0f), l (BLOCK), r (BLOCK);
    for (int o = 0; o < N; o += BLOCK) { x[0] = o == 0 ? 1.0f : 0.0f; net->process (x.data(), l.data(), r.data(), BLOCK); for (int i = 0; i < BLOCK && o + i < N; i++) m[(size_t) (o + i)] = (double) l[(size_t) i] + r[(size_t) i]; }
    return m;
}
struct Read { double first, t2k, t24k, ned, dens50, dens200; };
static Read measure (const std::vector<double>& x)
{
    const int N = (int) x.size(), W = (int) (0.01 * SR); Read R { NAN, NAN, NAN, NAN, 0, 0 };
    int first = 0; while (first < N && x[(size_t) first] == 0) first++; R.first = first / SR;
    auto dens = [&] (int a) { double pk = 0; for (int k = a; k < a + W; k++) pk = std::max (pk, std::fabs (x[(size_t) k])); if (pk == 0) return 0.0; int c = 0; for (int k = a; k < a + W; k++) if (std::fabs (x[(size_t) k]) > pk * 1e-3) c++; return c / 0.01; };
    for (int a = first; a + W < N; a += W / 2)
    {
        const double d = dens (a), t = (a - first) / SR;
        if (std::isnan (R.t2k) && d >= 2000) R.t2k = t; if (std::isnan (R.t24k) && d >= 24000) R.t24k = t;
    }
    { const int a50 = first + (int) (0.05 * SR), a200 = first + (int) (0.2 * SR); if (a50 + W < N) R.dens50 = dens (a50); if (a200 + W < N) R.dens200 = dens (a200); }
    const int W2 = (int) (0.02 * SR), hop = W2 / 4, need = (int) std::ceil (0.05 * SR / hop); int run = 0;
    for (int a = first; a + W2 < N; a += hop)
    {
        double s2 = 0; for (int k = a; k < a + W2; k++) s2 += x[(size_t) k] * x[(size_t) k]; const double sd = std::sqrt (s2 / W2); if (sd == 0) break;
        int c = 0; for (int k = a; k < a + W2; k++) if (std::fabs (x[(size_t) k]) > sd) c++;
        if (c / (double) W2 / 0.3173 >= 0.9) { if (++run == 1) R.ned = (a - first) / SR; if (run >= need) break; } else { run = 0; R.ned = NAN; }
    }
    if (run < need) R.ned = NAN;
    return R;
}
static void row (uint32_t seed, const char* stage, const MycelColony& c)
{
    const auto k = c.counts(); std::vector<int> L; for (int s = 0; s < c.nSegs; s++) if (c.segs[(size_t) s].used) L.push_back (c.segs[(size_t) s].L);
    std::sort (L.begin(), L.end()); const double medL = L.empty() ? 0 : L[L.size() / 2] / SR * 1000;
    auto p = [] (double v) { return std::isnan (v) ? std::string ("null") : std::to_string (v); };
    std::printf ("{\"seed\":%u,\"stage\":\"%s\",\"threads\":%d,\"loops\":%d,\"ends\":%d,\"fruit\":%d,\"thread_ms_median\":%.2f", seed, stage, k.threads, k.loops, k.ends, k.fruit, medL);
    for (int ears = 0; ears < 2; ears++)
    {
        const Read dry = measure (click (c, ears == 1, 0.0, 1.5)), wet = measure (click (c, ears == 1, 0.25, 1.5));
        std::printf (",\"%s\":{\"first_ms\":%.2f,\"t2k\":%s,\"t24k\":%s,\"ned\":%s,\"dens50\":%.0f,\"dens200\":%.0f,\"ned_damped\":%s}", ears ? "spore" : "built",
                     dry.first * 1000, p (dry.t2k).c_str(), p (dry.t24k).c_str(), p (dry.ned).c_str(), dry.dens50, dry.dens200, p (wet.ned).c_str());
    }
    std::printf ("}\n"); std::fflush (stdout);
}
static int curves = 0, wavs = 0; static FILE* wavf = nullptr;
static void curve (uint32_t seed, const char* stage, const MycelColony& c)
{
    const auto x = click (c, false, 0.0, 0.6); const int W = (int) (0.01 * SR); int first = 0; while (first < (int) x.size() && x[(size_t) first] == 0) first++;
    std::printf ("{\"seed\":%u,\"stage\":\"%s\",\"first_ms\":%.2f,\"dens\":[", seed, stage, first / SR * 1000);
    for (int a = 0, j = 0; a + W <= (int) x.size(); a += W, j++) { double pk = 0; for (int k = a; k < a + W; k++) pk = std::max (pk, std::fabs (x[(size_t) k])); int n = 0; if (pk > 0) for (int k = a; k < a + W; k++) if (std::fabs (x[(size_t) k]) > pk * 1e-3) n++; std::printf ("%s%d", j ? "," : "", n * 100); }
    long odd = 0, even = 0; for (int k = first; k < (int) x.size(); k++) if (x[(size_t) k] != 0) ((k - first) & 1 ? odd : even)++;
    const auto kk = c.counts(); std::printf ("],\"loops\":%d,\"fruit\":%d,\"even_arrivals\":%ld,\"odd_arrivals\":%ld}\n", kk.loops, kk.fruit, even, odd);
}
static void wav (const MycelColony& c)   // 2 s of the click as heard (house damping 0.25), appended raw float32
{
    const auto x = click (c, false, 0.25, 2.0); for (double v : x) { const float f = (float) v; std::fwrite (&f, 4, 1, wavf); }
}
int main (int argc, char** argv)
{
    if (argc > 1 && std::string (argv[1]) == "curves") curves = 1;
    if (argc > 2 && std::string (argv[1]) == "wav") { wavs = 1; wavf = std::fopen (argv[2], "wb"); }
    const std::vector<float> food = phrase (40, 3);
    for (uint32_t seed = 21; seed <= 32; seed++)
    {
        auto net = std::make_unique<MycelNet>(); auto col = std::make_unique<MycelColony>();
        net->prepare (SR); col->net = net.get(); col->sr = SR; col->maxSegs = kMaxSegs; col->block = BLOCK; col->reset (seed, 1000, 600);
        std::vector<float> l (BLOCK), r (BLOCK); size_t o = 0; double t = 0;
        for (int target : { 3, 10, 25, 60, 110, kMaxSegs })
        {
            while (col->nseg < target && t < 400) { net->process (food.data() + o, l.data(), r.data(), BLOCK); col->feed (net->en.data()); net->en.fill (0); o += BLOCK; if (o + BLOCK > food.size()) o = 0; t += BLOCK / SR; }
            if (wavs) { if (seed == 21 && (target == 10 || target == 25 || target == kMaxSegs)) wav (*col); }
            else if (curves) curve (seed, std::to_string (target).c_str(), *col); else row (seed, std::to_string (target).c_str(), *col);
        }
        int f = 0; while (col->frost() && f < 40) f++;
        if (wavs) { if (seed == 21) { wav (*col); break; } }
        else if (curves) curve (seed, "frosted", *col); else row (seed, "frosted", *col);
    }
    if (wavf) std::fclose (wavf);
}
