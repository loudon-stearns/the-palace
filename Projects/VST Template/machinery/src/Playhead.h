// Playhead.h — template machinery: where the host's transport is, handed to an
// algorithm that asks for it. Don't edit per plugin. Knows nothing about JUCE,
// so Algorithm.h may include it.
//
// An algorithm that follows the host's transport gives itself
//     void transport (const tpl::Playhead& p);
// and the wrapper calls it once a block, before the block's first sample (and
// before any MIDI on that sample). seconds is the host's time at that sample;
// playing is the transport, not whether the track has sound; bpm and the time
// signature are the song's at that moment (bpm 0: the host gave no tempo).
// Read the fields you need and ignore the rest. When the host gives no time
// the call is skipped and the algorithm keeps its last.
// An algorithm without transport() never compiles the call.
// plugins/TransportClick is the worked example.
#pragma once

namespace tpl
{
    struct Playhead
    {
        double seconds = 0.0;
        bool   playing = false;
        double bpm = 0.0;                     // 0 = the host gave none
        int    numerator = 4, denominator = 4;
    };

    template <typename A>
    concept HasTransport = requires (A a, const Playhead& p) { a.transport (p); };

    template <typename A>
    void deliverTransport (A& alg, const Playhead& p)
    {
        if constexpr (HasTransport<A>) alg.transport (p);
    }
}
