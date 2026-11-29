// writer-cli — the writer under a stand-in host, so check-writer.mjs can hold it to ltc-cli encode and
// read it back with the careful reader.
//
//   writer-cli <rate> <sampleRate> <block> <offset hh:mm:ss:ff> [deadbandBits]
//              [trimMax] seg <blocks> <playing 0|1> <fromSeconds> <speed> [jitterSamples] ...
//       trimMax 0 turns the speed trim off (every error of a bit or more is then a move).
//       Each segment is a stretch of host blocks: the playhead starts at fromSeconds and advances
//       speed × block/sampleRate a block (1 is a host whose seconds are its samples; 1.0005 a host
//       whose clock runs a hair fast), reported with ± up to jitterSamples of noise (seeded). A
//       segment with playing 0 reports the same seconds, stopped.
//       float32 samples to stdout; to stderr one line per move, "move at <sample> by <frames> <bits>
//       err <frames>", then "moves <n> frame <f> phase <p>".
#include "writer.hpp"
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>

int main (int argc, char** argv)
{
    if (argc < 6) { std::fprintf (stderr, "usage: see writer-cli.cpp\n"); return 2; }
    const ltc::Rate* rate = ltc::rateNamed (argv[1]);
    if (! rate) { std::fprintf (stderr, "no rate %s\n", argv[1]); return 2; }
    const double sr = std::atof (argv[2]);
    const int block = std::atoi (argv[3]);
    int h, m, s, f;
    if (std::sscanf (argv[4], "%d:%d:%d:%d", &h, &m, &s, &f) != 4 && std::sscanf (argv[4], "%d:%d:%d;%d", &h, &m, &s, &f) != 4)
    { std::fprintf (stderr, "bad offset %s\n", argv[4]); return 2; }
    int i = 5;
    double deadband = 1;
    double trimMax = 0.001;
    if (i < argc && std::strcmp (argv[i], "seg")) deadband = std::atof (argv[i++]);
    if (i < argc && std::strcmp (argv[i], "seg")) trimMax = std::atof (argv[i++]);
    ltc::Writer w = ltc::newWriter (*rate, sr, ltc::Tc { h, m, s, f, rate->drop }, deadband);
    w.trimMax = trimMax;
    double maxSpeed = 1, minSpeed = 1;

    std::vector<float> out ((size_t) block);
    unsigned long long seed = 0x9E3779B97F4A7C15ull;
    auto noise = [&] (double amp) { seed ^= seed << 13; seed ^= seed >> 7; seed ^= seed << 17; return amp * (((double) (seed % 20001) / 10000.0) - 1.0); };
    long at = 0;
    while (i < argc)
    {
        if (std::strcmp (argv[i], "seg")) { std::fprintf (stderr, "expected seg at %s\n", argv[i]); return 2; }
        const long blocks = std::atol (argv[i + 1]);
        const bool playing = std::atoi (argv[i + 2]) != 0;
        double seconds = std::atof (argv[i + 3]);
        const double speed = std::atof (argv[i + 4]);
        double jitter = 0;
        i += 5;
        if (i < argc && std::strcmp (argv[i], "seg")) jitter = std::atof (argv[i++]);
        for (long b = 0; b < blocks; b++)
        {
            ltc::followPlayhead (w, ltc::Playhead { seconds + noise (jitter) / sr, playing });
            maxSpeed = w.enc.speed > maxSpeed ? w.enc.speed : maxSpeed; minSpeed = w.enc.speed < minSpeed ? w.enc.speed : minSpeed;
            if (w.moved) std::fprintf (stderr, "move at %ld by %.0f %.4f err %.6f\n", at, w.movedFrames, w.movedBits, w.lastError);
            for (int n = 0; n < block; n++) out[(size_t) n] = (float) ltc::writeSample (w);
            std::fwrite (out.data(), sizeof (float), (size_t) block, stdout);
            at += block;
            if (playing) seconds += speed * block / sr;
        }
    }
    std::fprintf (stderr, "moves %ld frame %.0f phase %.6f speed %.6f..%.6f err %.6f\n", w.moves, w.enc.frame, w.enc.phase, minSpeed, maxSpeed, w.lastError);
    return 0;
}
