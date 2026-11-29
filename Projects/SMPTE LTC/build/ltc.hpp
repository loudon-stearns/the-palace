// ltc.hpp — the third copy: GoButton's ltc.js (sections 1 to 5) in C++, and the careful reader.
//
// The method is GoButton's: every algorithm exists twice, and the second copy is held to the
// first sample for sample. The first is ltc.js (the rich face's byte-for-byte copy,
// "../SMPTE LTC — rich — ltc.js"); this is a port of it, line for line, in the same order, with
// the same names, so the two can be read side by side. check.mjs holds it to ltc.js.
//
// Every number is a double, as in JavaScript. Math.floor is std::floor. The bits are an array of
// 80, shifted the way ltc.js shifts them. Nothing here allocates once a reader or encoder is
// made, so the plugin can call encodeSample and decodeSample on the audio thread.
//
// The careful reader (hostile/careful-reader.mjs) is GoButton's reader with three changes:
// hysteresis, a gap is a gap, and trust only a checked frame. It is what the plugin listens with.
#pragma once

#include <array>
#include <cmath>
#include <cstdlib>
#include <cstring>

namespace ltc
{
    // ====================================================================
    // 1. RATES
    // ====================================================================
    struct Rate { const char* name; double fps; int count; bool drop; };

    // In ltc.js's key order: nameRate walks them in this order.
    inline const Rate RATES[6] = {
        { "23.976",     24000.0 / 1001.0, 24, false },
        { "24",         24.0,             24, false },
        { "25",         25.0,             25, false },
        { "29.97",      30000.0 / 1001.0, 30, false },
        { "29.97 drop", 30000.0 / 1001.0, 30, true  },
        { "30",         30.0,             30, false },
    };

    inline const Rate* rateNamed (const char* name)
    {
        for (const Rate& r : RATES) if (std::strcmp (r.name, name) == 0) return &r;
        return nullptr;
    }

    // ====================================================================
    // 2. COUNTING
    // ====================================================================
    struct Tc { int h = 0, m = 0, s = 0, f = 0; bool drop = false; };

    inline constexpr double DROP_MINUTE = 1798;
    inline constexpr double DROP_TEN_MINUTES = 17982;

    inline double toFrames (const Tc& tc, const Rate& rate)
    {
        const double minutes = tc.h * 60 + tc.m;
        const double plain = (minutes * 60 + tc.s) * rate.count + tc.f;
        if (! rate.drop) return plain;
        return plain - 2 * (minutes - std::floor (minutes / 10));
    }

    inline double dayFrames (const Rate& rate)
    {
        return rate.drop ? 24 * 6 * DROP_TEN_MINUTES : 24.0 * 3600 * rate.count;
    }

    inline Tc fromFrames (double n, const Rate& rate)
    {
        const double day = dayFrames (rate);
        n = std::fmod (std::fmod (std::floor (n), day) + day, day);   // JS % on doubles is fmod
        if (rate.drop)
        {
            const double tens = std::floor (n / DROP_TEN_MINUTES);
            const double rest = std::fmod (n, DROP_TEN_MINUTES);
            const double minutesIn = rest < 1800 ? 0 : 1 + std::floor ((rest - 1800) / DROP_MINUTE);
            n += 2 * (tens * 9 + minutesIn);
        }
        Tc tc;
        tc.f = (int) std::fmod (n, rate.count);
        const double seconds = std::floor (n / rate.count);
        tc.h = (int) std::floor (seconds / 3600);
        tc.m = (int) std::fmod (std::floor (seconds / 60), 60);
        tc.s = (int) std::fmod (seconds, 60);
        return tc;
    }

    // ====================================================================
    // 3. THE FRAME
    // ====================================================================
    inline constexpr int SYNC[16] = { 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1 };
    struct Place { int first, n; };
    inline constexpr Place frameUnits { 0, 4 },  frameTens { 8, 2 },
                           secondUnits { 16, 4 }, secondTens { 24, 3 },
                           minuteUnits { 32, 4 }, minuteTens { 40, 3 },
                           hourUnits { 48, 4 },   hourTens { 56, 2 };
    inline constexpr int DROP_BIT = 10;
    using Bits = std::array<int, 80>;

    inline Bits frameBits (const Tc& tc, const Rate& rate)
    {
        Bits bits {};
        auto put = [&] (Place p, int digit) { for (int i = 0; i < p.n; i++) bits[p.first + i] = (digit >> i) & 1; };
        put (frameUnits, tc.f % 10);  put (frameTens, tc.f / 10);
        put (secondUnits, tc.s % 10); put (secondTens, tc.s / 10);
        put (minuteUnits, tc.m % 10); put (minuteTens, tc.m / 10);
        put (hourUnits, tc.h % 10);   put (hourTens, tc.h / 10);
        if (rate.drop) bits[DROP_BIT] = 1;
        for (int i = 0; i < 16; i++) bits[64 + i] = SYNC[i];
        int zeros = 0;
        for (int b : bits) if (b == 0) zeros++;
        if (zeros % 2 == 1) bits[rate.count == 25 ? 59 : 27] = 1;
        return bits;
    }

    inline Tc readBits (const Bits& bits)
    {
        auto get = [&] (Place p) { int digit = 0; for (int i = 0; i < p.n; i++) digit += bits[p.first + i] << i; return digit; };
        Tc tc;
        tc.h = get (hourTens) * 10 + get (hourUnits);
        tc.m = get (minuteTens) * 10 + get (minuteUnits);
        tc.s = get (secondTens) * 10 + get (secondUnits);
        tc.f = get (frameTens) * 10 + get (frameUnits);
        tc.drop = bits[DROP_BIT] == 1;
        return tc;
    }

    // ====================================================================
    // 4. THE ENCODER
    // ====================================================================
    inline constexpr double TINY = 1e-9;
    inline constexpr double FOREVER = 100000000;
    struct Place2 { double frame, phase; };

    struct Encoder
    {
        const Rate* rate;
        double sampleRate, frame, phase, level = 1, speed = 1;
        Bits bits {};
        bool run = true;
        Place2 from { 0, 0 }, to { FOREVER, 0 };
    };

    inline Encoder newEncoder (const Rate& rate, double sampleRate, double startFrame = 0, double startPhase = 0)
    {
        Encoder e { &rate, sampleRate, startFrame, startPhase };
        e.bits = frameBits (fromFrames (e.frame, rate), rate);
        return e;
    }

    inline void setEncoder (Encoder& e, double frame, double phase = 0)
    {
        e.frame = frame;
        e.phase = phase;
        e.bits = frameBits (fromFrames (e.frame, *e.rate), *e.rate);
    }

    inline void nudgeEncoder (Encoder& e, double frames, double phase = 0)
    {
        e.phase += phase;
        const double extra = std::floor (e.phase / 80);
        e.phase -= extra * 80;
        e.frame += std::floor (frames) + extra;
        e.bits = frameBits (fromFrames (e.frame, *e.rate), *e.rate);
    }

    inline bool sounding (const Encoder& e)
    {
        const double p = e.phase + TINY;
        const bool reached = e.frame > e.from.frame || (e.frame == e.from.frame && p >= e.from.phase);
        const bool ended = e.frame > e.to.frame || (e.frame == e.to.frame && p >= e.to.phase);
        return e.run && e.frame >= 0 && reached && ! ended;
    }

    inline double encodeSample (Encoder& e)
    {
        const double step = (80 * e.rate->fps * e.speed) / e.sampleRate;
        const double before = e.phase + TINY;
        const int bit = (int) std::floor (before);
        if (before - step < bit) e.level = -e.level;
        const double half = bit + 0.5;
        if (e.bits[bit] == 1 && before >= half && before - step < half) e.level = -e.level;
        const double out = sounding (e) ? e.level : 0;
        e.phase += step;
        if (e.phase + TINY >= 80)
        {
            e.phase = std::fmax (0, e.phase - 80);
            e.frame += 1;
            e.bits = frameBits (fromFrames (e.frame, *e.rate), *e.rate);
        }
        return out;
    }

    // ====================================================================
    // 5. THE DECODER
    // ====================================================================
    inline constexpr double SMOOTH_BIT = 0.25;
    inline constexpr double SMOOTH_FRAME = 0.2;
    inline constexpr double LOCK_FRAMES = 3;

    // A frame read: what readBits gives, the measured rate, its name, and the time now.
    struct Frame { Tc tc; double fps; const char* rate; Tc now; };

    inline int countFor (double fps)
    {
        if (fps < 24.5) return 24;
        if (fps < 27.5) return 25;
        return 30;
    }

    inline const char* nameRate (double fps, bool drop)
    {
        for (const Rate& r : RATES)
            if (r.drop == drop && std::fabs (fps / r.fps - 1) < 0.0005) return r.name;
        return "";
    }

    inline Tc nextFrame (const Tc& tc, int count, bool drop)
    {
        int f = tc.f + 1, s = tc.s, m = tc.m, h = tc.h;
        if (f >= count) { f = 0; s += 1; }
        if (s >= 60) { s = 0; m += 1; }
        if (m >= 60) { m = 0; h += 1; }
        if (h >= 24) h = 0;
        if (drop && s == 0 && f < 2 && m % 10 != 0) f = 2;
        Tc out; out.h = h; out.m = m; out.s = s; out.f = f;
        return out;
    }

    inline bool sameTime (const Tc& a, const Tc& b) { return a.h == b.h && a.m == b.m && a.s == b.s && a.f == b.f; }

    // GoButton's reader. decodeSample returns true when this sample completed a frame, in d.out.
    struct Decoder
    {
        double sampleRate, last = 0, count = 0, bit = 0, half = 0;
        Bits bits {};
        double fresh = 0, since = 0, frameLen = 0, frames = 0;
        Frame out {};
    };

    inline Decoder newDecoder (double sampleRate) { Decoder d; d.sampleRate = sampleRate; return d; }

    inline void shiftIn (Bits& bits, int bit)
    {
        std::memmove (bits.data(), bits.data() + 1, 79 * sizeof (int));
        bits[79] = bit;
    }

    inline bool syncAtEnd (const Bits& bits)
    {
        for (int i = 0; i < 16; i++) if (bits[64 + i] != SYNC[i]) return false;
        return true;
    }

    // heard()'s shared middle: measure the frame and read it. The caller has found the sync word
    // with 80 fresh bits behind it.
    template <typename D>
    inline void readFrame (D& d)
    {
        if (d.frames > 0 && d.since < d.bit * 80 * 1.5)
            d.frameLen = d.frameLen == 0 ? d.since : d.frameLen + (d.since - d.frameLen) * SMOOTH_FRAME;
        d.since = 0;
        d.frames += 1;
        Frame& fr = d.out;
        fr.tc = readBits (d.bits);
        fr.fps = d.frameLen > 0 ? d.sampleRate / d.frameLen : d.sampleRate / (d.bit * 80);
        fr.rate = nameRate (fr.fps, fr.tc.drop);
        fr.now = nextFrame (fr.tc, countFor (fr.fps), fr.tc.drop);
    }

    inline bool heard (Decoder& d, int bit)
    {
        shiftIn (d.bits, bit);
        d.fresh += 1;
        if (! syncAtEnd (d.bits)) return false;
        if (d.fresh < 80) { d.since = 0; return false; }
        readFrame (d);
        return true;
    }

    inline bool decodeSample (Decoder& d, double x)
    {
        d.count += 1;
        d.since += 1;
        const double sign = x >= 0 ? 1 : -1;
        if (d.last == 0) { d.last = sign; return false; }
        if (sign == d.last) return false;
        d.last = sign;
        const double pulse = d.count;
        d.count = 0;
        if (d.bit == 0) { d.bit = pulse; d.half = 0; d.fresh = 0; return false; }
        if (pulse > d.bit * 1.5) { d.bit = pulse; d.half = 0; d.fresh = 0; return false; }
        if (pulse < d.bit * 0.75)
        {
            if (d.half == 0) { d.half = pulse; return false; }
            d.bit += (d.half + pulse - d.bit) * SMOOTH_BIT;
            d.half = 0;
            return heard (d, 1);
        }
        d.half = 0;
        d.bit += (pulse - d.bit) * SMOOTH_BIT;
        return heard (d, 0);
    }

    inline bool locked (const Decoder& d)
    {
        return d.frames > 0 && d.bit > 0 && d.since < d.bit * 80 * LOCK_FRAMES;
    }

    // ====================================================================
    // THE CAREFUL READER (hostile/careful-reader.mjs), the plugin's ears
    // ====================================================================
    inline constexpr double BAND = 0.2;      // CHANGE 1: hysteresis, a share of the half-height
    inline constexpr double FOLLOW = 0.002;  // CHANGE 1: how fast top and bottom sag back
    inline constexpr double GAP_BITS = 4;    // CHANGE 2: a pulse this many bits long is silence

    struct Careful
    {
        double sampleRate, last = 0, count = 0, bit = 0, half = 0;
        Bits bits {};
        double fresh = 0, since = 0, frameLen = 0, frames = 0, hi = 0, lo = 0;
        bool hasPrev = false;
        Tc prev {};
        Frame out {};
    };

    inline Careful newCareful (double sampleRate) { Careful d; d.sampleRate = sampleRate; return d; }

    inline bool heardCareful (Careful& d, int bit)
    {
        shiftIn (d.bits, bit);
        d.fresh += 1;
        if (! syncAtEnd (d.bits)) return false;
        if (d.fresh < 80) { d.since = 0; return false; }
        readFrame (d);
        const Tc& tc = d.out.tc;
        // CHANGE 3: the two checks.
        int zeros = 0;
        for (int b : d.bits) if (b == 0) zeros++;
        if (zeros % 2 == 1) { d.hasPrev = false; return false; }
        bool follows = false;
        if (d.hasPrev && d.prev.drop == tc.drop)
            for (int n : { 24, 25, 30 }) if (sameTime (nextFrame (d.prev, n, tc.drop), tc)) follows = true;
        d.prev = tc;
        d.hasPrev = true;
        return follows;
    }

    inline bool readSample (Careful& d, double x)
    {
        d.count += 1;
        d.since += 1;
        d.hi = x > d.hi ? x : d.hi - (d.hi - x) * FOLLOW;
        d.lo = x < d.lo ? x : d.lo - (d.lo - x) * FOLLOW;
        const double mid = (d.hi + d.lo) / 2, band = ((d.hi - d.lo) / 2) * BAND;
        double sign = d.last;
        if (x > mid + band) sign = 1; else if (x < mid - band) sign = -1;
        if (sign == 0) return false;
        if (d.last == 0) { d.last = sign; return false; }
        if (sign == d.last) return false;
        d.last = sign;
        const double pulse = d.count;
        d.count = 0;
        if (d.bit == 0) { d.bit = pulse; d.half = 0; d.fresh = 0; return false; }
        if (pulse > d.bit * GAP_BITS) { d.bit = 0; d.half = 0; d.fresh = 0; d.hasPrev = false; return false; }
        if (pulse > d.bit * 1.5) { d.bit = pulse; d.half = 0; d.fresh = 0; return false; }
        if (pulse < d.bit * 0.75)
        {
            if (d.half == 0) { d.half = pulse; return false; }
            d.bit += (d.half + pulse - d.bit) * SMOOTH_BIT;
            d.half = 0;
            return heardCareful (d, 1);
        }
        d.half = 0;
        d.bit += (pulse - d.bit) * SMOOTH_BIT;
        return heardCareful (d, 0);
    }
}
