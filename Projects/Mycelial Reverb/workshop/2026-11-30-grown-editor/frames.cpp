// frames.cpp — grown dishes, written as the frames the plugin's editor receives.
//
// The plugin's editor (plugin/ui/index.html) keeps no colony; the processor sends it one JSON
// "frame" about 30 times a second. Until now it had only ever drawn a newborn dish. This grows
// colonies with the plugin's own Dish (Algorithm.h, 512-sample feeds, the check script's plucked
// notes) and writes each stage's frame with the same format strings as Editor::timerCallback
// (plugin/src/PluginEditor.cpp), so the page can be shown a grown dish without a host.
// Build: clang++ -std=c++20 -O2 -ffp-contract=off -I ../../plugin/src -I "../../../VST Template/machinery/src" frames.cpp -o frames
#include "Algorithm.h"
#include <cstdio>
#include <cmath>
#include <memory>
#include <string>
#include <vector>
using namespace algo;

static std::vector<float> phrase (double sr, double seconds, uint32_t seed)
{   // the check script's plucked notes (as in workshop/2026-11-30-rates/rates.cpp)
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
// Editor::timerCallback's body, with the knobs passed in instead of read from the host.
static std::string frame (const MycelColony& c, const double* par, double guard)
{
    std::string json; char b[160];
    std::snprintf (b, sizeof b, "{\"time\":%.3f,\"in\":%d,\"seed\":%u,\"ev\":%u,\"sr\":%.0f,\"max\":%d,\"name\":\"%s\",\"version\":\"%s\",\"tier\":\"%s\",\"par\":{",
                   c.time, c.inNode, (unsigned) c.seed, (unsigned) c.eventCount, c.sr, c.maxSegs, "Mycelial Reverb", "0.1.0", "sketch");
    json += b;
    for (int i = 0; i < kNumParams; ++i) { std::snprintf (b, sizeof b, "%s\"%s\":%.5g", i ? "," : "", kParams[i].id, par[i]); json += b; }
    std::snprintf (b, sizeof b, ",\"guard\":%.2f", guard); json += b;
    json += "},\"nodes\":[";
    for (int i = 0; i < c.nNodes; ++i)
    {
        const auto& n = c.nodes[(size_t) i];
        if (! n.used) { json += i ? ",0" : "0"; continue; }
        std::snprintf (b, sizeof b, "%s[%.1f,%.1f,%d,%d]", i ? "," : "", n.x, n.y, (int) n.nsegs, (n.tip && ! n.dormant) ? 1 : 0); json += b;
    }
    json += "],\"segs\":[";
    for (int i = 0; i < c.nSegs; ++i)
    {
        const auto& s = c.segs[(size_t) i];
        if (! s.used) { json += i ? ",0" : "0"; continue; }
        std::snprintf (b, sizeof b, "%s[%d,%d,%.3f,%.3g,%.3f,%.1f]", i ? "," : "", (int) s.a, (int) s.b, s.y, s.e, s.born, s.px); json += b;
    }
    json += "],\"fruit\":[";
    for (int i = 0; i < c.nFruit; ++i) { std::snprintf (b, sizeof b, "%s[%d,%.3f]", i ? "," : "", (int) c.fruit[(size_t) i].n, c.fruit[(size_t) i].born); json += b; }
    json += "],\"events\":[";
    const uint32_t count = std::min ((uint32_t) MycelColony::kEvents, (uint32_t) c.eventCount);
    for (uint32_t i = 0; i < count; ++i)
    {
        const auto idx = c.eventCount - count + i; const auto& e = c.events[idx % MycelColony::kEvents];
        std::snprintf (b, sizeof b, "%s[%u,%d,%d]", i ? "," : "", (unsigned) idx, (int) e.k, (int) e.n); json += b;
    }
    json += "]}";
    return json;
}
int main (int argc, char** argv)
{
    const uint32_t seed = argc > 1 ? (uint32_t) std::atoi (argv[1]) : 41;
    const double sr = 48000, par[] = { 3.0, 0.25, 0.6, 0.0, 0.0 };
    auto d = std::make_unique<Dish>(); d->col.reset (seed, kDishW, kDishH); d->prepare (sr, 3, 0.25);
    const auto x = phrase (sr, 240, 3); std::vector<float> L (x.size()), R (x.size());
    // Feed a little at a time and write a frame the first time the colony passes each size.
    const int targets[] = { 3, 20, 80, 170 }; int next = 0, o = 0; const int step = 512 * 8;
    std::printf ("{\"stage\":\"newborn\",\"frame\":%s}\n", frame (d->col, par, 0).c_str()); next = 1;
    while (o + step <= (int) x.size() && next < 4)
    {
        d->process (x.data() + o, L.data() + o, R.data() + o, step); o += step;
        const auto c = d->col.counts();
        if (c.threads >= targets[next]) { std::printf ("{\"stage\":\"%d\",\"seconds\":%.2f,\"frame\":%s}\n", targets[next], o / sr, frame (d->col, par, 0).c_str()); next++; }
    }
    const auto c = d->col.counts();
    if (next < 4) std::printf ("{\"stage\":\"end\",\"threads\":%d,\"seconds\":%.2f,\"frame\":%s}\n", c.threads, o / sr, frame (d->col, par, 0).c_str());
    // A frost on the grown dish, then held still with the guard working: every status-line clause at once.
    d->col.frost();
    const double held[] = { 3.0, 0.25, 0.6, 0.0, 1.0 };
    std::printf ("{\"stage\":\"frosted-held\",\"frame\":%s}\n", frame (d->col, held, -7.4).c_str());
    return 0;
}
