// leveled.cpp — plugin/live/preview.cpp with one change: the dish's wet gain also follows the colony's size.
// gain = (threads / 170) ^ e, smoothed over 200 ms, so a full dish is untouched and a newborn one is
// quieter. e comes from level.jsonl: the dish loses about 6 dB of loudness per tenfold more threads,
// so e = 0.30 cancels it; e = 0 is the plugin as it is. Extra last argument: e.
//
// (what follows is preview.cpp's own header)
// preview.cpp — the ear check's ride through the plugin's own processBlock, without a host.
//
// Processor::processBlock (plugin/src/PluginProcessor.cpp) with the host taken out: the same Dish
// (Algorithm.h), the same dry and wet smoothing, the same guard on the dish alone. The knobs come
// from a file, one row per host block, as automation would set them. The knock is left out: it is a
// click on the dish, not a knob, and the ride never presses it.
//
//   preview colony <seed>                       the newborn colony's saved text, for the Set's state
//   preview render <seed> <sr> <block> <in.f32> <knobs.f32> <out.f32> <counts.tsv>
//
// in.f32: mono float32. knobs.f32: five float32 per block (carry, wetness, dry, level, hold), in the
// plugin's units. out.f32: interleaved stereo float32. counts.tsv: the colony after each block.
// Build: clang++ -std=c++20 -O2 -ffp-contract=off -I ../src -I "../../../VST Template/machinery/src" preview.cpp -o preview
#include "Algorithm.h"
#include <cmath>
#include <cstdio>
#include <cstring>
#include <memory>
#include <string>
#include <vector>
using namespace algo;

static std::vector<float> slurp (const char* path)
{
    std::vector<float> v; FILE* f = std::fopen (path, "rb"); if (! f) { std::perror (path); std::exit (1); }
    std::fseek (f, 0, SEEK_END); const long n = std::ftell (f) / 4; std::fseek (f, 0, SEEK_SET);
    v.resize ((size_t) n); if (std::fread (v.data(), 4, (size_t) n, f) != (size_t) n) std::exit (1); std::fclose (f);
    return v;
}

int main (int argc, char** argv)
{
    if (argc < 3) { std::fprintf (stderr, "preview colony <seed> | preview render ...\n"); return 2; }
    const uint32_t seed = (uint32_t) std::atoll (argv[2]);
    auto d = std::make_unique<Dish>();
    d->col.reset (seed, kDishW, kDishH);

    if (std::strcmp (argv[1], "colony") == 0)
    {
        std::string text; d->col.save (text);
        std::fwrite (text.data(), 1, text.size(), stdout);
        return 0;
    }
    if (argc < 10) return 2;
    const double e = std::atof (argv[9]);
    const double sr = std::atof (argv[3]); const int block = std::atoi (argv[4]);
    const auto x = slurp (argv[5]); const auto knobs = slurp (argv[6]);
    FILE* out = std::fopen (argv[7], "wb"); FILE* cnt = std::fopen (argv[8], "w");
    std::fprintf (cnt, "sample\tthreads\tloops\ttips\tfruit\tguard_db\n");

    // prepareToPlay
    double carry = knobs[0], wetness = knobs[1];
    d->prepare (sr, carry, wetness);
    double lastCarry = carry, lastWetness = wetness;
    const double smooth = std::exp (-1.0 / (0.02 * sr));
    const double guardAtk = std::exp (-1.0 / (0.003 * sr)), guardRel = std::exp (-1.0 / (0.2 * sr));
    double guardEnv = 0.0, dryNow = knobs[2];
    double wetNow = Dish::wetGain (carry) * std::pow (10.0, knobs[3] / 20.0);
    const double sizeSmooth = std::exp (-1.0 / (0.2 * sr));
    double sizeNow = std::pow (d->col.counts().threads / 170.0, e);
    constexpr double guardAt = 0.31622776601683794;   // −10 dBFS

    std::vector<float> wl ((size_t) block), wr ((size_t) block), o ((size_t) block * 2);
    const size_t blocks = knobs.size() / 5;
    for (size_t b = 0; b < blocks && (b + 1) * (size_t) block <= x.size(); ++b)
    {
        const float* k = knobs.data() + 5 * b;
        carry = k[0]; wetness = k[1];
        const bool hold = k[4] > 0.5f;
        if (carry != lastCarry || wetness != lastWetness) { d->net.par (carry, wetness, d->tipKeep); lastCarry = carry; lastWetness = wetness; }
        d->col.hold = hold;
        const float* in = x.data() + b * (size_t) block;
        d->process (in, wl.data(), wr.data(), block);
        const double dryTarget = k[2], wetTarget = Dish::wetGain (carry) * std::pow (10.0, k[3] / 20.0);
        double guardMin = 1.0;
        const double sizeTarget = std::pow (std::max (1, d->col.counts().threads) / 170.0, e);
        for (int i = 0; i < block; ++i)
        {
            dryNow = dryTarget + smooth * (dryNow - dryTarget);
            wetNow = wetTarget + smooth * (wetNow - wetTarget);
            sizeNow = sizeTarget + sizeSmooth * (sizeNow - sizeTarget);
            double l = wetNow * sizeNow * wl[(size_t) i], r = wetNow * sizeNow * wr[(size_t) i];
            const double pk = std::max (std::fabs (l), std::fabs (r));
            guardEnv = pk + (pk > guardEnv ? guardAtk : guardRel) * (guardEnv - pk);
            if (guardEnv > guardAt) { const double gr = std::pow (guardEnv / guardAt, 1.0 / 12.0 - 1.0); l *= gr; r *= gr; if (gr < guardMin) guardMin = gr; }
            o[(size_t) (2 * i)] = (float) (dryNow * in[i] + l);       // the loop is mono: left and right are the same
            o[(size_t) (2 * i + 1)] = (float) (dryNow * in[i] + r);
        }
        std::fwrite (o.data(), 4, o.size(), out);
        const auto c = d->col.counts();
        std::fprintf (cnt, "%zu\t%d\t%d\t%d\t%d\t%.2f\n", (b + 1) * (size_t) block, c.threads, c.loops, c.tips, c.fruit, 20.0 * std::log10 (guardMin));
    }
    std::fclose (out); std::fclose (cnt);
    return 0;
}
