// statecheck.cpp — the two hooks through the real template Processor, no host.
// Grows Grower, saves, acts, reloads into a fresh Processor, and refuses a bad state.
#include "PluginProcessor.h"
#include <cstdio>

static int fails = 0;
static void check (bool ok, const char* what) { std::printf ("  %-58s %s\n", what, ok ? "ok" : "FAIL"); if (! ok) ++fails; }

static void run (Processor& p, int blocks, bool sound)
{
    juce::AudioBuffer<float> b (2, 512); juce::MidiBuffer m; juce::Random r (7);
    for (int k = 0; k < blocks; ++k)
    {
        b.clear();
        if (sound) for (int c = 0; c < 2; ++c) for (int i = 0; i < 512; ++i) b.setSample (c, i, 0.1f * (r.nextFloat() * 2 - 1));
        p.processBlock (b, m);
    }
}

static juce::String algText (Processor& p)
{
    juce::MemoryBlock mb; p.getStateInformation (mb);
    auto xml = juce::AudioProcessor::getXmlFromBinary (mb.getData(), (int) mb.getSize());
    auto* a = xml ? xml->getChildByName ("ALGORITHM") : nullptr;
    return a ? a->getAllSubText() : "(none)";
}

int main()
{
    juce::ScopedJuceInitialiser_GUI init;
    std::printf ("Grower through the patched template Processor:\n");

    Processor p; p.prepareToPlay (48000, 512);
    run (p, 200, true);
    check (algText (p) == "grower 1 248 200", ("200 blocks of sound grow 48 -> 248: " + algText (p)).toRawUTF8());
    p.apvts.getParameter ("mix")->setValueNotifyingHost (0.2f);
    juce::MemoryBlock saved; p.getStateInformation (saved);

    check (p.requestAct ("prune"), "requestAct(\"prune\") is known");
    check (! p.requestAct ("frost"), "requestAct(\"frost\") is refused: Grower has no frost");
    run (p, 1, true);
    check (algText (p) == "grower 1 49 201", ("prune, then one block: back to 48, grown to 49: " + algText (p)).toRawUTF8());

    Processor q; q.setStateInformation (saved.getData(), (int) saved.getSize()); q.prepareToPlay (48000, 512);
    run (q, 1, false);
    check (algText (q) == "grower 1 248 200", ("a fresh Processor reopens to the saved growth: " + algText (q)).toRawUTF8());
    check (std::abs (q.apvts.getRawParameterValue ("mix")->load() - 0.2f) < 1e-6f, "and the knobs came back beside it (mix 0.2)");
    run (q, 1, true);
    check (algText (q) == "grower 1 249 201", ("and it goes on growing from there: " + algText (q)).toRawUTF8());

    juce::MemoryBlock bad;
    { auto xml = q.apvts.copyState().createXml(); xml->createNewChildElement ("ALGORITHM")->addTextElement ("grower 1 999999 0");
      juce::AudioProcessor::copyXmlToBinary (*xml, bad); }
    q.setStateInformation (bad.getData(), (int) bad.getSize()); run (q, 1, false);
    check (algText (q) == "grower 1 249 201", ("an insane state is refused; the growth stays: " + algText (q)).toRawUTF8());

    check (q.requestAct ("knock"), "requestAct(\"knock\") is known");
    { juce::AudioBuffer<float> b (2, 512); b.clear(); juce::MidiBuffer m; q.apvts.getParameter ("mix")->setValueNotifyingHost (1.0f);
      double e = 0; for (int k = 0; k < 4; ++k) { b.clear(); q.processBlock (b, m); for (int i = 0; i < 512; ++i) e += std::abs (b.getSample (0, i)); }
      check (e > 0.1, ("the knock reached the sound, into silence (sum |y| = " + juce::String (e, 3) + ")").toRawUTF8()); }

    std::printf ("%s\n", fails == 0 ? "STATE CHECK PASSED" : "STATE CHECK FAILED");
    return fails == 0 ? 0 : 1;
}
