# The host's tempo, handed to the algorithm — a hook the shared machinery needs

*A draft, 2026-11-19, from Semantic Delay's steward. It changes VST Template's
machinery, which is not this bundle's to edit, so it waits for Loudon (or VST
Template's steward) to take it in.*

Semantic Delay's Sync knob locks each echo to a whole number of beats or bars.
It needs only the song's tempo and time signature, not the playhead position:
an echo is its phrase moved by an exact number of beats. `Algorithm.h` already
carries the receiving end:

```cpp
void transport (double bpm, int numerator, int denominator);   // bpm 0 = the host gave none
```

Until the machinery calls it, the Tempo knob stands in, and in Live the Sync
knob follows that knob, not Live's tempo.

## The change, in the same shape as the MIDI hook

`machinery/src/PluginProcessor.h`, beside `HasNotes`:

```cpp
    // An algorithm that follows the song gives itself transport (bpm, numerator,
    // denominator); the wrapper then hands it the host's tempo once per block,
    // before the block's first sample. A bpm of 0 means the host gave none.
    template <typename A>
    concept HasTransport = requires (A a) { a.transport (120.0, 4, 4); };
```

`machinery/src/PluginProcessor.cpp`, in `processBlock`, after the reset block:

```cpp
    if constexpr (tpl::HasTransport<algo::Algorithm>)
    {
        double bpm = 0.0;
        int num = 4, den = 4;
        if (auto* head = getPlayHead())
            if (auto pos = head->getPosition())
            {
                if (auto b = pos->getBpm()) bpm = *b;
                if (auto ts = pos->getTimeSignature()) { num = ts->numerator; den = ts->denominator; }
            }
        alg.transport (bpm, num, den);
    }
```

An algorithm without `transport` never compiles the call, so no other plugin
changes. `getPlayHead()` is valid only inside `processBlock`, which is why the
call lives there and not in the algorithm. Nothing in it allocates or locks.

## How to check it once it lands

Build Semantic Delay, put it on a send in Live at 100 bpm, Sync on 1 bar,
Delay 14 s, the helper running: an echo should come back six bars after its
phrase began. `tests/run_echo_test.py --sync 4 --tempo 100 --delay 14` already
checks the same arithmetic against the real model, with the tempo handed over
through `transport()` as the machinery would.
