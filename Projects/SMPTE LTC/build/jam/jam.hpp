// jam.hpp — jam sync: a reader feeding an encoder, so a damaged signal leaves clean and the clock
// runs on through a dropout.
//
// The regenerator listens with the careful reader (../ltc.hpp: hysteresis, a gap is a gap, only a
// checked frame) and sounds with GoButton's encoder. Every checked frame the reader names tells it
// two things: where the source is (the frame that begins at this sample) and how fast it runs (the
// samples since the last frame). It follows the speed outright, so varispeed passes through, and it
// steers its count by the writer's law (../writer-core/writer.hpp): never set, only move by the
// difference when off by a frame or more, and lean the speed when off by less, so no frame on the
// wire is torn once it has locked. When the source goes quiet it keeps counting at the speed it last
// heard, for as many of its own frames as the freewheel allows, and then falls silent: a desk behind
// it hears a clock that never dropped out, and a stop that was a stop.
//
// It knows the rate from the bits, not from a setting: the drop flag is in the frame, and the count
// (24, 25 or 30) from the frame length; 30 against 29.97 and 24 against 23.976 are told apart only
// once the reader's smoothed rate name settles, and until then the integer rate stands. The wire
// does not care: the frames it writes come at the speed it heard, whatever name they carry.
#pragma once
#include "../ltc.hpp"
#include <algorithm>
#include <cmath>

namespace ltc
{
    enum class JamEvent { none, lock, move, rerate, freewheel, silent, doubt };

    struct Jam
    {
        Careful ear;
        Encoder enc;
        const Rate* rate;
        double sampleRate;
        double freewheelFrames = 30;   // its own frames it runs on alone before going silent
        double deadbandBits = 0.5;     // under this, no lean
        double leanMax = 0.1;          // the most the speed leans either way to close an error
        bool   locked = false, wheeling = false;
        int    countSeen = 0;          // the frame count a roll has shown (24, 25 or 30); 0 until one has
        int    countAtLeast = 0;       // what the numbers alone have shown: a frame 24 means 25 or 30
        double pendingFrames = 0;      // whole frames to add at the next frame boundary
        const Rate* pendingRate = nullptr;   // a rate to take at the next boundary
        Tc     lastTc {};              // the last checked frame's time, for the roll
        bool   haveLast = false;
        double sinceHeard = 0;         // samples since the last checked frame
        double sourceSpeed = 1;        // the source against its nominal rate, from the last two frames
        double lastError = 0;          // frames, before this frame's move or lean
        long   locks = 0, moves = 0, rerates = 0, wheels = 0, doubts = 0;
        JamEvent event = JamEvent::none;   // what this sample did, for a log
        double  eventFrames = 0, eventBits = 0;
    };

    inline Jam newJam (double sampleRate, const Rate& startRate, double freewheelFrames = 30)
    {
        Jam j { newCareful (sampleRate), newEncoder (startRate, sampleRate, 0, 0), &startRate, sampleRate, freewheelFrames };
        j.enc.run = false;
        return j;
    }

    // the rate the bits, the numbers and the frame length say, given the rate standing now. The drop
    // flag is in the bits. The count is exact once a roll has been seen (…:24 → …:00 says 25), and
    // until then the frame length says it, which a tape at the wrong speed can fool: 25 fps at 4× is
    // 100 frames a second, and nothing but the roll tells it from 30.
    inline const Rate* rateHeard (const Frame& fr, const Rate* now, int& countSeen, int& countAtLeast, bool locked)
    {
        if (fr.tc.f >= 25) countAtLeast = 30; else if (fr.tc.f == 24 && countAtLeast < 25) countAtLeast = 25;
        // once locked, the smoothed frame length no longer gets a vote: a damaged tape makes it wander, and only
        // the numbers themselves (a roll, a frame 24 or above) may change the count
        const int count = countSeen ? countSeen : std::max (countAtLeast, locked ? now->count : countFor (fr.fps));
        if (fr.tc.drop) return rateNamed ("29.97 drop");
        if (fr.rate[0] && rateNamed (fr.rate)->count == count && ! rateNamed (fr.rate)->drop) return rateNamed (fr.rate);
        if (now->count == count && ! now->drop) return now;
        return count == 24 ? rateNamed ("24") : count == 25 ? rateNamed ("25") : rateNamed ("30");
    }

    // within 0.1 % of nominal, the speed is nominal: one frame's measure is quantized to 0.06 % at 29.97
    inline double snapSpeed (double s) { return std::fabs (s - 1) < 1e-3 ? 1 : s; }

    inline double jamSample (Jam& j, double x)
    {
        j.event = JamEvent::none;
        j.sinceHeard += 1;
        if (readSample (j.ear, x))
        {
            const Frame& fr = j.ear.out;
            const bool adjacent = j.locked && j.sinceHeard < 1.5 * j.sampleRate / (j.rate->fps * j.sourceSpeed);
            // the roll: the frame before was 23, 24 or 29 and this one is 0, so the count is known exactly.
            // The reader's own `now` is not used: it counts with the smoothed frame length, which a tape
            // at the wrong speed fools, so the frame that begins now is counted here in the rate chosen.
            if (j.haveLast && adjacent && fr.tc.f == 0 && j.lastTc.f >= 23 && fr.tc.s != j.lastTc.s) j.countSeen = j.lastTc.f + 1;
            j.lastTc = fr.tc; j.haveLast = true;
            const Rate* heard = rateHeard (fr, j.rate, j.countSeen, j.countAtLeast, j.locked);
            const bool rerate = heard != j.rate;
            // the speed against the rate heard, from the samples between this checked frame and the last. A
            // frame is a whole number of samples only at some rates (1601.6 at 29.97), so one frame's measure
            // is quantized to about 0.06 %; within 0.1 % of nominal the speed is taken as exactly nominal, and
            // the lean carries anything real that hides under that (a card clock 0.05 % fast is heard as a
            // phase that keeps growing, and leaned away)
            if (adjacent) j.sourceSpeed = snapSpeed ((j.sampleRate / j.sinceHeard) / heard->fps);
            else if (fr.fps > 0) j.sourceSpeed = snapSpeed (fr.fps / heard->fps);
            const Tc beginsNow = nextFrame (fr.tc, heard->count, heard->drop);
            if (! j.locked)
            {
                // the first lock: silent until now, so there is nothing to tear. Set the rate, move to the place.
                if (rerate) { j.rate = heard; j.enc.rate = heard; }
                const double err = toFrames (beginsNow, *j.rate) - (j.enc.frame + j.enc.phase / 80);
                j.lastError = err;
                const double frames = std::floor (err), bits = (err - frames) * 80;
                nudgeEncoder (j.enc, frames, bits);
                j.eventFrames = frames; j.eventBits = bits;
                j.event = JamEvent::lock; j.locks++;
                j.locked = true; j.enc.run = true;
                j.enc.speed = j.sourceSpeed;
            }
            else
            {
                // locked: no frame on the wire is torn. Whole frames, and a new rate, wait for the frame
                // boundary and change the number there; the fraction is chased by leaning the speed.
                const double implied = toFrames (beginsNow, *heard);
                const double own = j.enc.frame + j.enc.phase / 80;
                const double err = implied - own;
                j.lastError = err;
                const double frames = std::floor (err + 0.5), fraction = err - frames;
                // a new rate means the number on the wire now is in the wrong count: better a frame of silence
                // than a frame of a time nobody is at, so the wire goes quiet until the boundary takes the rate
                if (rerate) { j.pendingRate = heard; j.pendingFrames = frames; j.enc.run = false; j.rerates++; j.event = JamEvent::rerate; j.eventFrames = frames; j.eventBits = fraction * 80; }
                else if (frames != 0) { j.pendingFrames = frames; j.moves++; j.event = JamEvent::move; j.eventFrames = frames; j.eventBits = fraction * 80; }
                // until the boundary takes the new rate the encoder still counts in the old one, so its speed is scaled
                const double speedNow = rerate ? j.sourceSpeed * heard->fps / j.rate->fps : j.sourceSpeed;
                j.enc.speed = speedNow * (std::fabs (fraction) * 80 >= j.deadbandBits ? 1 + std::fmax (-j.leanMax, std::fmin (j.leanMax, fraction)) : 1);
            }
            j.wheeling = false;
            j.sinceHeard = 0;
        }
        else if (j.locked && j.ear.since == 0 && j.ear.fresh >= 80 && syncAtEnd (j.ear.bits) && j.ear.hasPrev)
        {
            // a frame was read whole but not checked: its 0s are even (hasPrev stands) and it does not follow
            // the frame before. If it also disagrees with the count here by a frame or more, the source has
            // cut to another time. Doubt: fall silent now rather than write two frames of a time nobody is at,
            // and lock again, in silence, on the next checked frame. A desk's freewheel covers the gap.
            const Rate* heard = rateHeard (j.ear.out, j.rate, j.countSeen, j.countAtLeast, true);
            const double err = toFrames (nextFrame (j.ear.out.tc, heard->count, heard->drop), *heard) - (j.enc.frame + j.enc.phase / 80);
            if (std::fabs (err) >= 1) { j.locked = false; j.wheeling = false; j.enc.run = false; j.pendingFrames = 0; j.pendingRate = nullptr; j.doubts++; j.lastError = err; j.event = JamEvent::doubt; }
        }
        else if (j.locked)
        {
            const double framesSince = j.sinceHeard * j.rate->fps * j.sourceSpeed / j.sampleRate;
            if (! j.wheeling && framesSince > 1.5) { j.wheeling = true; j.wheels++; j.event = JamEvent::freewheel; j.enc.speed = j.sourceSpeed; }
            if (framesSince > j.freewheelFrames + 1.5) { j.locked = false; j.wheeling = false; j.enc.run = false; j.event = JamEvent::silent; }
        }
        const double before = j.enc.frame;
        const double out = encodeSample (j.enc);
        if (j.enc.frame != before && (j.pendingFrames != 0 || j.pendingRate))
        {
            if (j.pendingRate) { j.rate = j.pendingRate; j.enc.rate = j.pendingRate; j.pendingRate = nullptr; j.enc.run = j.locked; j.enc.speed = j.sourceSpeed; }
            nudgeEncoder (j.enc, j.pendingFrames, 0);
            j.pendingFrames = 0;
        }
        return out;
    }
}
