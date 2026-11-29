// ltc-cli — ltc.hpp on the command line, so check.mjs can hold it to ltc.js and the gauntlet can
// score it. Samples go in and out as raw float32, the way the gauntlet's WAVs hold them.
//
//   ltc-cli encode <rate> <sampleRate> <startFrame> <startPhase> <n> <speed>
//                  [from <frame> <phase>] [to <frame> <phase>]
//                  [nudge <atSample> <frames> <phase>] [set <atSample> <frame> <phase>]
//       n samples of encodeSample to stdout; the end state (frame, phase, level) to stderr.
//   ltc-cli decode <sampleRate> gobutton|careful
//       float32 samples on stdin; one line per frame read: at h m s f drop fps rate|- now
//       ("29.97 drop" is written 29.97_drop)
//   ltc-cli frames <rate> <first> <last> <step>
//       fromFrames for every step-th frame number: "h m s f" a line, for check.mjs
//   ltc-cli count <rate> <first> <last>
//       fromFrames then toFrames for every frame number in [first, last]: "n h m s f back"
//       for each, printed only where it disagrees with itself, then one line of totals.
#include "ltc.hpp"
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>

using namespace ltc;

static int encode (int argc, char** argv)
{
    const Rate* rate = rateNamed (argv[2]);
    if (! rate) { std::fprintf (stderr, "no rate %s\n", argv[2]); return 2; }
    Encoder e = newEncoder (*rate, std::atof (argv[3]), std::atof (argv[4]), std::atof (argv[5]));
    const long n = std::atol (argv[6]);
    e.speed = std::atof (argv[7]);
    long nudgeAt = -1, setAt = -1;
    double nudgeF = 0, nudgeP = 0, setF = 0, setP = 0;
    for (int i = 8; i < argc; i++)
    {
        if (! std::strcmp (argv[i], "from"))  { e.from = { std::atof (argv[i + 1]), std::atof (argv[i + 2]) }; i += 2; }
        else if (! std::strcmp (argv[i], "to")) { e.to = { std::atof (argv[i + 1]), std::atof (argv[i + 2]) }; i += 2; }
        else if (! std::strcmp (argv[i], "nudge")) { nudgeAt = std::atol (argv[i + 1]); nudgeF = std::atof (argv[i + 2]); nudgeP = std::atof (argv[i + 3]); i += 3; }
        else if (! std::strcmp (argv[i], "set")) { setAt = std::atol (argv[i + 1]); setF = std::atof (argv[i + 2]); setP = std::atof (argv[i + 3]); i += 3; }
    }
    std::vector<float> y ((size_t) n);
    for (long i = 0; i < n; i++)
    {
        if (i == nudgeAt) nudgeEncoder (e, nudgeF, nudgeP);
        if (i == setAt) setEncoder (e, setF, setP);
        y[(size_t) i] = (float) encodeSample (e);
    }
    std::fwrite (y.data(), sizeof (float), y.size(), stdout);
    std::fprintf (stderr, "%.17g %.17g %.17g\n", e.frame, e.phase, e.level);
    return 0;
}

// "29.97 drop" as one word, "29.97_drop", so a line splits on spaces; none as "-".
static const char* word (const char* rate)
{
    if (! rate[0]) return "-";
    return std::strcmp (rate, "29.97 drop") == 0 ? "29.97_drop" : rate;
}

static void print (long at, const Frame& fr)
{
    std::printf ("%ld %d %d %d %d %d %.17g %s %d %d %d %d\n", at, fr.tc.h, fr.tc.m, fr.tc.s, fr.tc.f, fr.tc.drop ? 1 : 0,
                 fr.fps, word (fr.rate), fr.now.h, fr.now.m, fr.now.s, fr.now.f);
}

static int decode (char** argv)
{
    const double sr = std::atof (argv[2]);
    const bool careful = ! std::strcmp (argv[3], "careful");
    Decoder d = newDecoder (sr);
    Careful c = newCareful (sr);
    float buf[4096];
    long at = 0;
    size_t got;
    while ((got = std::fread (buf, sizeof (float), 4096, stdin)) > 0)
        for (size_t i = 0; i < got; i++, at++)
        {
            if (careful) { if (readSample (c, buf[i])) print (at, c.out); }
            else if (decodeSample (d, buf[i])) print (at, d.out);
        }
    return 0;
}

static int count (char** argv)
{
    const Rate* rate = rateNamed (argv[2]);
    const double first = std::atof (argv[3]), last = std::atof (argv[4]);
    long bad = 0, n = 0;
    for (double i = first; i <= last; i++, n++)
    {
        const Tc tc = fromFrames (i, *rate);
        const double back = toFrames (tc, *rate);
        const double want = std::fmod (std::fmod (i, dayFrames (*rate)) + dayFrames (*rate), dayFrames (*rate));
        if (back != want) { bad++; if (bad < 20) std::printf ("%.0f %d %d %d %d %.0f\n", i, tc.h, tc.m, tc.s, tc.f, back); }
    }
    const Tc end = fromFrames (last, *rate);
    std::printf ("counted %ld, %ld back wrong, last %02d:%02d:%02d:%02d\n", n, bad, end.h, end.m, end.s, end.f);
    return 0;
}

static int frames (char** argv)
{
    const Rate* rate = rateNamed (argv[2]);
    const double first = std::atof (argv[3]), last = std::atof (argv[4]), step = std::atof (argv[5]);
    for (double i = first; i <= last; i += step) { const Tc t = fromFrames (i, *rate); std::printf ("%d %d %d %d\n", t.h, t.m, t.s, t.f); }
    return 0;
}

int main (int argc, char** argv)
{
    if (argc >= 8 && ! std::strcmp (argv[1], "encode")) return encode (argc, argv);
    if (argc >= 4 && ! std::strcmp (argv[1], "decode")) return decode (argv);
    if (argc >= 6 && ! std::strcmp (argv[1], "frames")) return frames (argv);
    if (argc >= 5 && ! std::strcmp (argv[1], "count")) return count (argv);
    std::fprintf (stderr, "ltc-cli encode … | decode <sr> gobutton|careful | count <rate> <first> <last>\n");
    return 2;
}
