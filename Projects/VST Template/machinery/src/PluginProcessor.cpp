// PluginProcessor.cpp — template machinery. Don't edit per plugin.
//
// The parameter table in Algorithm.h becomes host parameters here; each sample
// the smoothed values go to Algorithm::step(), MIDI notes reach the algorithm on
// the sample they land on, and an algorithm that asks for the host's playhead gets
// it once a block (Playhead.h). Nothing in processBlock allocates or locks.
#include "PluginProcessor.h"
#if JUCE_WEB_BROWSER
 #include "PluginEditor.h"
#endif

#include <cmath>
#include <cstdio>

namespace
{
    using tpl::Taper;

    juce::String formatValue (double v, const tpl::ParamSpec& s)
    {
        char buf[64];
        std::snprintf (buf, sizeof buf, s.taper == Taper::Log ? "%.4g" : "%.2f", v);
        return juce::String (buf);
    }

    juce::NormalisableRange<float> rangeFor (const tpl::ParamSpec& s)
    {
        if (s.taper == Taper::Log)
        {
            const double lo = std::log (s.min), hi = std::log (s.max);
            return { (float) s.min, (float) s.max,
                     [lo, hi] (float, float, float x) { return (float) std::exp (lo + (hi - lo) * x); },
                     [lo, hi] (float, float, float v) { return (float) ((std::log ((double) v) - lo) / (hi - lo)); },
                     [] (float a, float b, float v) { return juce::jlimit (a, b, v); } };
        }
        return { (float) s.min, (float) s.max };
    }
}

// Stereo out always; a mono algorithm is copied to both channels.
juce::AudioProcessor::BusesProperties Processor::buses()
{
    BusesProperties b;
    if constexpr (algo::kInputs > 0)
        b = b.withInput ("Input", juce::AudioChannelSet::stereo(), true);
    return b.withOutput ("Output", juce::AudioChannelSet::stereo(), true);
}

Processor::Processor()
    : juce::AudioProcessor (buses()),
      apvts (*this, nullptr, "PARAMS", createLayout())
{
    for (int i = 0; i < algo::kNumParams; ++i)
        raw[(size_t) i] = apvts.getRawParameterValue (algo::kParams[i].id);
}

juce::AudioProcessorValueTreeState::ParameterLayout Processor::createLayout()
{
    juce::AudioProcessorValueTreeState::ParameterLayout layout;

    for (const auto& s : algo::kParams)
    {
        const juce::ParameterID pid { s.id, 1 };

        switch (s.taper)
        {
            case Taper::Choice:
                layout.add (std::make_unique<juce::AudioParameterChoice> (
                    pid, s.name, juce::StringArray::fromTokens (s.choices, "|", ""), (int) s.def,
                    juce::AudioParameterChoiceAttributes().withAutomatable (s.automatable)));
                break;

            case Taper::Toggle:
                layout.add (std::make_unique<juce::AudioParameterBool> (
                    pid, s.name, s.def > 0.5,
                    juce::AudioParameterBoolAttributes().withAutomatable (s.automatable)));
                break;

            case Taper::Linear:
            case Taper::Log:
            {
                const auto spec = s;
                auto attrs = juce::AudioParameterFloatAttributes()
                                 .withLabel (s.unit)
                                 .withAutomatable (s.automatable)
                                 .withStringFromValueFunction ([spec] (float v, int) { return formatValue (v, spec); })
                                 .withValueFromStringFunction ([] (const juce::String& t) { return (float) t.getDoubleValue(); });
                layout.add (std::make_unique<juce::AudioParameterFloat> (pid, s.name, rangeFor (s), (float) s.def, attrs));
                break;
            }
        }
    }
    return layout;
}

bool Processor::isBusesLayoutSupported (const BusesLayout& layout) const
{
    const auto out = layout.getMainOutputChannelSet();
    if (out != juce::AudioChannelSet::mono() && out != juce::AudioChannelSet::stereo())
        return false;
    if constexpr (algo::kInputs > 0)
    {
        const auto in = layout.getMainInputChannelSet();
        if (in != juce::AudioChannelSet::mono() && in != juce::AudioChannelSet::stereo())
            return false;
    }
    return true;
}

void Processor::prepareToPlay (double sampleRate, int)
{
    alg.prepare (sampleRate);

    for (int i = 0; i < algo::kNumParams; ++i)
    {
        const auto& s = algo::kParams[i];
        auto& m = smooth[(size_t) i];
        m.inLog = (s.taper == Taper::Log);
        const bool smoothed = (s.taper == Taper::Linear || s.taper == Taper::Log) && s.smoothMs > 0.0;
        m.coef = smoothed ? std::exp (-1.0 / (s.smoothMs * 0.001 * sampleRate)) : 0.0;
    }
    feedEvery = juce::jmax (1, (int) std::lround (sampleRate / kFeedHz));
    feedRateHz = sampleRate / feedEvery;
    feedCount = 0; feedPeak = 0.0f;
    needsReset = true;
}

void Processor::snapSmoothers()
{
    for (int i = 0; i < algo::kNumParams; ++i)
    {
        const double target = raw[(size_t) i]->load (std::memory_order_relaxed);
        auto& m = smooth[(size_t) i];
        m.current = m.inLog ? std::log (target) : target;
        values[(size_t) i] = target;
    }
}

void Processor::handleMidi (const juce::MidiMessage& m)
{
    if (m.isNoteOn())
        tpl::deliverNote (alg, true, m.getNoteNumber(), m.getVelocity() / 127.0);
    else if (m.isNoteOff())
        tpl::deliverNote (alg, false, m.getNoteNumber(), 0.0);
    else if (m.isAllNotesOff() || m.isAllSoundOff())
        for (int note = 0; note < 128; ++note) tpl::deliverNote (alg, false, note, 0.0);
}

void Processor::processBlock (juce::AudioBuffer<float>& buffer, juce::MidiBuffer& midi)
{
    juce::ScopedNoDenormals noDenormals;

    if (needsReset.exchange (false))
    {
        snapSmoothers();
        alg.reset (values.data());
    }

    if constexpr (tpl::HasTransport<algo::Algorithm>)
        if (auto* head = getPlayHead())
            if (const auto pos = head->getPosition())
            {
                // Seconds if the host gives them, else samples; neither, and the algorithm keeps its last.
                const auto secs = pos->getTimeInSeconds();
                const auto samples = pos->getTimeInSamples();
                if (secs || samples)
                {
                    tpl::Playhead p;
                    p.seconds = secs ? *secs : (double) *samples / getSampleRate();
                    p.playing = pos->getIsPlaying();
                    if (const auto bpm = pos->getBpm()) p.bpm = *bpm;
                    if (const auto ts = pos->getTimeSignature()) { p.numerator = ts->numerator; p.denominator = ts->denominator; }
                    tpl::deliverTransport (alg, p);
                }
            }

    // Targets are read once per block; the smoothing runs per sample.
    std::array<double, algo::kNumParams> target {}, plain {};
    for (int i = 0; i < algo::kNumParams; ++i)
    {
        plain[(size_t) i] = raw[(size_t) i]->load (std::memory_order_relaxed);
        target[(size_t) i] = smooth[(size_t) i].inLog ? std::log (plain[(size_t) i]) : plain[(size_t) i];
    }

    const int numSamples  = buffer.getNumSamples();
    const int numChannels = buffer.getNumChannels();
    float in[algo::kInputs > 0 ? algo::kInputs : 1] {};
    float out[algo::kOutputs] {};
    auto event = midi.cbegin();
    const auto lastEvent = midi.cend();
    const bool feeding = feedOn.load (std::memory_order_relaxed);

    for (int n = 0; n < numSamples; ++n)
    {
        for (; event != lastEvent && (*event).samplePosition <= n; ++event)
            handleMidi ((*event).getMessage());

        for (int i = 0; i < algo::kNumParams; ++i)
        {
            auto& m = smooth[(size_t) i];
            if (m.coef == 0.0) { values[(size_t) i] = plain[(size_t) i]; continue; }   // unsmoothed: the exact value
            const double t = target[(size_t) i];
            m.current = t + m.coef * (m.current - t);
            values[(size_t) i] = m.inLog ? std::exp (m.current) : m.current;
        }

        for (int c = 0; c < algo::kInputs; ++c)
            in[c] = numChannels > 0 ? buffer.getSample (juce::jmin (c, numChannels - 1), n) : 0.0f;

        alg.step (values.data(), in, out);

        for (int ch = 0; ch < numChannels; ++ch)
            buffer.setSample (ch, n, out[juce::jmin (ch, algo::kOutputs - 1)]);

        if (probeSink != nullptr && probeSink->pos < probeSink->steps)
        {
            for (int j = 0; j < algo::kNumProbes; ++j)
                probeSink->data[(size_t) j * (size_t) probeSink->steps + (size_t) probeSink->pos] = alg.probes[j];
            ++probeSink->pos;
        }

        if (feeding)
        {
            feedPeak = juce::jmax (feedPeak, std::abs (out[0]));
            if (++feedCount >= feedEvery)
            {
                feedCount = 0;
                const auto w = feed.write (1);   // a full queue drops the frame: the editor is behind
                if (w.blockSize1 > 0)
                {
                    float* f = feedRing.data() + (size_t) w.startIndex1 * kFeedWidth;
                    for (int j = 0; j < algo::kNumProbes; ++j) f[j] = (float) alg.probes[j];
                    f[algo::kNumProbes] = feedPeak;
                }
                feedPeak = 0.0f;
            }
        }
    }
}

int Processor::readFeed (float* dest, int maxFrames)
{
    const auto r = feed.read (juce::jmin (maxFrames, feed.getNumReady()));
    auto copy = [&] (int start, int n, int at)
    {
        std::copy_n (feedRing.data() + (size_t) start * kFeedWidth, (size_t) n * kFeedWidth, dest + (size_t) at * kFeedWidth);
    };
    copy (r.startIndex1, r.blockSize1, 0);
    copy (r.startIndex2, r.blockSize2, r.blockSize1);
    return r.blockSize1 + r.blockSize2;
}

juce::AudioProcessorEditor* Processor::createEditor()
{
   #if JUCE_WEB_BROWSER
    return new Editor (*this);
   #else
    return new juce::GenericAudioProcessorEditor (*this);
   #endif
}

void Processor::getStateInformation (juce::MemoryBlock& dest)
{
    if (auto xml = apvts.copyState().createXml())
        copyXmlToBinary (*xml, dest);
}

void Processor::setStateInformation (const void* data, int size)
{
    if (auto xml = getXmlFromBinary (data, size))
        if (xml->hasTagName (apvts.state.getType()))
            apvts.replaceState (juce::ValueTree::fromXml (*xml));
}

juce::AudioProcessor* JUCE_CALLTYPE createPluginFilter()
{
    return new Processor();
}
