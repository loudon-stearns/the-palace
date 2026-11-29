// writer.hpp — the LTC writer's law: follow a host's playhead by moving, never jumping.
//
// An encoder (../ltc.hpp) counts frames by itself at the sound card's clock. The host tells the
// writer once a block where its playhead is (seconds) and whether it is playing. The writer never
// sets its encoder to that place: it compares the frame the playhead implies with its own count and
// moves by the difference, in whole frames and bits, through nudgeEncoder. Steered from outside by
// moving by, never jumping to — the lesson from GoButton's device, in a new host.
//
// What a move costs: the bits of the current frame are rebuilt mid-frame, so one frame on the wire is
// damaged at every move, and every reader downstream loses trust for a few frames. That is why the
// writer moves only when the error is at least a frame, and why in steady play, where the host's
// seconds and the encoder's samples are the same clock, it moves once at play start and never again.
// An error under a frame is not moved at all: it is trimmed, the encoder's speed leaning toward the
// playhead by up to trimMax (0.1 %) until it has caught up, so no frame is damaged. A reader follows
// varispeed; it does not follow a torn frame. Stopped, the writer is silent: every reader stops, and
// the desks run on alone by their own setting.
#pragma once
#include "../ltc.hpp"
#include <cmath>

namespace ltc
{
    struct Playhead { double seconds = 0; bool playing = false; };

    struct Writer
    {
        Encoder enc;
        double offsetFrames = 0;    // the frame the show's 0 s carries (01:00:00:00, say), as a count
        double deadbandBits = 1;    // trim only when off by this much or more; move only when off by a frame
        double trimMax = 0.001;     // the most the speed leans, either way
        double trimSeconds = 1;     // how long a trim takes to close the error it sees
        double lastError = 0;       // frames, after the last block's move if any
        double movedFrames = 0, movedBits = 0;   // the last move, for a log
        long   moves = 0;
        bool   moved = false;       // this block
    };

    inline Writer newWriter (const Rate& rate, double sampleRate, const Tc& offset, double deadbandBits = 1)
    {
        Writer w { newEncoder (rate, sampleRate, 0, 0) };
        w.offsetFrames = toFrames (offset, rate);
        w.deadbandBits = deadbandBits;
        w.enc.run = false;
        return w;
    }

    // Once a block, before its samples: the host's playhead at the block's first sample.
    inline void followPlayhead (Writer& w, const Playhead& p)
    {
        w.moved = false;
        w.enc.run = p.playing;
        if (! p.playing) return;
        const double implied = w.offsetFrames + p.seconds * w.enc.rate->fps;
        const double own = w.enc.frame + w.enc.phase / 80;
        const double err = implied - own;
        w.lastError = err;
        if (std::fabs (err) * 80 < w.deadbandBits) { w.enc.speed = 1; return; }
        if (std::fabs (err) < 1 && w.trimMax > 0)   // trimMax 0: no chase, every error is a move
        {
            const double lean = err / (w.enc.rate->fps * w.trimSeconds);
            w.enc.speed = 1 + std::fmax (-w.trimMax, std::fmin (w.trimMax, lean));
            return;
        }
        w.enc.speed = 1;
        const double frames = std::floor (err);
        const double bits = (err - frames) * 80;        // nudgeEncoder carries the overflow into frames
        nudgeEncoder (w.enc, frames, bits);
        w.movedFrames = frames; w.movedBits = bits; w.moves++; w.moved = true;
        w.lastError = implied - (w.enc.frame + w.enc.phase / 80);
    }

    inline double writeSample (Writer& w) { return encodeSample (w.enc); }
}
