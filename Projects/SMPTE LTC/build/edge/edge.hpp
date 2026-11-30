// edge.hpp — the encoder's output stage: every edge at its exact time, softened to the standard.
//
// ltc.hpp's encodeSample writes a square wave that flips on the first sample AFTER a bit boundary,
// so each edge is late by anything up to a sample (20.8 µs at 48 kHz) and is as hard as a sample
// allows. A real LTC output does neither. SMPTE 12M asks for a rise of about 25 µs (10 % to 90 %),
// and a chasing machine times the edges, so where the edge falls inside the sample matters.
//
// Edged wraps an Encoder and does both:
//   - it works out where inside the last sample each flip really happened, from the phase before
//     the sample and the phase step (the same numbers encodeSample uses), and
//   - it renders every step as an error-function edge centred on that moment, with a 10–90 % rise
//     of `rise` seconds (sigma = rise / 2.5631), so the edge is smooth and band-limited by shape
//     rather than by a filter run after the fact.
// An erf edge begins before its centre, so the stage looks ahead: its output is `delay` samples
// behind the encoder (4 sigma, rounded up, plus one). Nothing allocates after construction, and
// the only transcendental is std::erf: it can run on the audio thread.
//
// The gate (silence outside from/to, below zero, or with run off) is a step too, placed on its
// sample: the clip's first and last frames are kept to the sample, as ltc.js promises, not moved.
#pragma once
#include "../ltc.hpp"
#include <cmath>

namespace ltc
{
#ifdef EDGE_BREAK
    inline constexpr double ERF_RISE = 2.2;      // broken on purpose: the one-pole's number, not the erf's
#else
    inline constexpr double ERF_RISE = 2.5631;   // 10–90 % rise of 0.5(1+erf(t/(sigma*sqrt2))), in sigmas
#endif
    inline constexpr double REACH = 4.0;         // an edge is finished `REACH` sigmas after its centre

    struct Edged
    {
        static constexpr int MAX_STEPS = 32;     // edges still rising; at most one a sample arrives
        Encoder enc;
        double rise = 25e-6, sigma = 0, sigmaSamples = 0;
        int delay = 0;
        double n = 0;                            // samples rendered so far
        double prev = 0;                         // the encoder's last raw sample
        double base = 0;                         // the sum of every step already settled
        double t[MAX_STEPS] {}, dv[MAX_STEPS] {};
        int head = 0, count = 0;                 // a ring of steps still in reach
    };

    inline Edged newEdged (const Rate& rate, double sampleRate, double riseSeconds, double startFrame = 0, double startPhase = 0)
    {
        Edged s;
        s.enc = newEncoder (rate, sampleRate, startFrame, startPhase);
        s.rise = riseSeconds;
        s.sigma = riseSeconds / ERF_RISE;
        s.sigmaSamples = s.sigma * sampleRate;
        s.delay = (int) std::ceil (REACH * s.sigmaSamples) + 1;
        return s;
    }

    // The erf edge: 0 well before, 1 well after, 1/2 at its centre.
    inline double edgeShape (double x, double sigmaSamples)
    {
        return 0.5 * (1.0 + std::erf (x / (sigmaSamples * 1.4142135623730951)));
    }

    // One sample of the encoder, then one shaped sample `delay` samples behind it.
    // If `edgeTime` is given it receives the exact time (in samples, before the delay) of a step
    // begun this sample, or -1 if none: the check uses it; the plugin need not.
    inline double edgedSample (Edged& s, double* edgeTime = nullptr)
    {
        Encoder& e = s.enc;
        const double step = (80 * e.rate->fps * e.speed) / e.sampleRate;
        const double before = e.phase + TINY;              // where the frame stood as this sample began
        const double raw = encodeSample (e);
        double when = -1;
        if (raw != s.prev)
        {
            double at = s.n;                               // a gate opening or closing: on its sample
            if (raw != 0 && s.prev != 0)
            {
                // a flip: the boundary crossed is the last half-bit at or below `before`, and it was
                // crossed (before - b) / step of a sample before this sample's instant
                const double b = std::floor (before * 2) / 2;
                at = s.n - (before - b) / step;
            }
            if (s.count < Edged::MAX_STEPS)
            {
                const int i = (s.head + s.count) % Edged::MAX_STEPS;
                s.t[i] = at; s.dv[i] = raw - s.prev; s.count++;
            }
            else s.base += raw - s.prev;                   // cannot happen at any rate the reader reads; keep the level right anyway
            when = at;
            s.prev = raw;
        }
        if (edgeTime) *edgeTime = when;

        const double now = s.n - s.delay;                  // the instant this output sample stands for
        double y = s.base;
        // settle any step whose edge is complete at `now`
        while (s.count > 0 && now - s.t[s.head] >= REACH * s.sigmaSamples + 1)
        {
            s.base += s.dv[s.head]; y += s.dv[s.head];
            s.head = (s.head + 1) % Edged::MAX_STEPS; s.count--;
        }
        for (int k = 0; k < s.count; k++)
        {
            const int i = (s.head + k) % Edged::MAX_STEPS;
            y += s.dv[i] * edgeShape (now - s.t[i], s.sigmaSamples);
        }
        s.n += 1;
        return y;
    }

    // The softest edge a sample rate can carry cleanly: sigma such that the erf edge's spectrum is
    // 40 dB down at Nyquist (exp(-2 pi^2 sigma^2 f^2) = 0.01). Shorter rises alias.
    inline double cleanRise (double sampleRate)
    {
        const double fN = sampleRate / 2;
        const double sigma = std::sqrt (std::log (100.0) / (2 * M_PI * M_PI)) / fN;
        return sigma * ERF_RISE;
    }
}
