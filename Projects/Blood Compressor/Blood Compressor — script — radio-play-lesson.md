---
title: "Blood Compressor — script — radio-play-lesson"
born: 2026-05-27
links:
  - target: "[[Blood Compressor]]"
    type: connects-to
    label: lesson-first-deliverable
  - target: "[[Compressor Design]]"
    type: deepens
    label: incarnates-the-abstract-pedagogy
  - target: "[[Loudon Live]]"
    type: enables
    label: 30-min-radio-play-format
  - target: "[[Progressive Staging]]"
    type: connects-to
forward_vector: "I am the radio-play lesson script for Blood Compressor — the 30-minute three-voice deliverable — waiting to be produced into the first Loudon Live session for this device."
---

# Blood Compressor — Radio-Play Lesson Script

A 30-minute Loudon Live lesson taught as a radio play. Three voices, six scenes, one running biological frame: *the body is already a compressor and has been since you were a fetus*. The script teaches the four canonical compressor parameters (threshold, ratio, attack, release) by mapping them onto the cardiovascular system, and ends with the student understanding why compression exists in the first place.

The script is paired with [sfx-cue-sheet.md](sfx-cue-sheet.md) (sound-effect cues, Stable Audio Open prompts) and [visuals-spec.md](visuals-spec.md) (the weird-visuals dispatch brief, p5.js + ComfyUI + Manim CE).

## Voice Casting

| Voice | Character | Tone | Kokoro voice (proposed) |
|---|---|---|---|
| **NARRATOR** | The lesson's teacher. Loudon's role in a Loudon Live session — but heard, not seen. Sets stakes, names mechanisms, calls beats. | Warm, curious, fast on intake. Speaks plainly. Loves the moment when a thing clicks. | `af_bella` (Study-tier default; the working voice) |
| **BODY** | The cardiovascular system, given a voice. Speaks about itself in first person. Slightly older, slightly tired, deeply patient — it has been running for forty years without a day off. | First-person, slightly weary, matter-of-fact about its own brilliance. Never dramatic. Never asks for credit. | `am_adam` (deeper-register voice, contrast with NARRATOR) |
| **ENGINEER** | The audio engineer character. The "compressor designer" voice. Skeptical, technical, occasionally interrupts. Stands in for the student's "yeah but what about the DSP" reflex. | Direct, slightly impatient, technical vocabulary. Earns warmth by the end. | `am_michael` (third distinct timbre) |

The three voices alternate per scene; the script names the speaker each cue. Tier: **Study** for the prototype render, **Piece** for the Loudon Live publish (which would also pull in Loudon's own voice in place of NARRATOR — see the Kokoro entry's "your recording for narration when the piece is published as you" rule).

## Total Runtime Target

| Scene | Title | Target | Cumulative |
|---|---|---|---|
| Cold open | "The 40-year session" | 1:30 | 1:30 |
| Scene 1 | "What a compressor is, told twice" | 4:30 | 6:00 |
| Scene 2 | "Threshold — when the body notices" | 4:30 | 10:30 |
| Scene 3 | "Ratio — how hard the wall pushes back" | 4:30 | 15:00 |
| Scene 4 | "Attack — a body that cannot see the future" | 5:00 | 20:00 |
| Scene 5 | "Release — the body is honest about its return" | 4:30 | 24:30 |
| Scene 6 | "The whole instrument, one demo" | 4:30 | 29:00 |
| Outro | "Why this device exists" | 1:00 | 30:00 |

Total: **30:00**. Word budget at ~140 wpm Kokoro Study: ~4,200 spoken words. Scene counts below honor that; sound and visual cues do not count against word budget.

---

## Cold Open — "The 40-year session" (0:00–1:30)

**SFX01 — heartbeat-establish** *(slow steady heartbeat, 60 bpm, close-mic'd, room reverb, fade in over 6s, hold under voice, fade to 50% under NARRATOR's first line)*

**VIS01 — beating-heart-loop** *(60 bpm beating-heart silhouette, single color #C8254C against #0B0B10, looping, no detail visible yet — see visuals-spec.md)*

**NARRATOR.** *(quiet, warm, just under the heartbeat)*
You are listening to a forty-year session.
It has been running since before you were born.
It does not stop for sleep, it does not stop for thought, and it has never once skipped a beat to ask whether you understood it.

The session is your heart, and the producer running it is your cardiovascular system, and the effect on the master bus is a compressor.

In the next thirty minutes I'm going to teach you what compression is by pointing at the thing you already are. By the time we're done, you will know what *threshold*, *ratio*, *attack*, and *release* mean — and you will know it the way you know how to swallow, which is to say, in your body before in your head.

**SFX02 — heartbeat-and-blood** *(heartbeat continues, layered now with a low, watery rush — blood moving — pitched down, sub-perceptual fundamental ~40Hz; rises gently over 4s)*

**NARRATOR.**
Let's begin.

**SFX03 — scene-transition-flutter** *(short ascending flutter, ~1.5s, like a small bird taking off, treated wet — signals scene change)*

**VIS01 → VIS02 fade** *(beating heart fades to title card: "BLOOD COMPRESSOR — a 30-minute Loudon Live lesson" — see visuals-spec.md)*

---

## Scene 1 — "What a compressor is, told twice" (1:30–6:00)

**VIS02 — title card** *(holds 4s, then dissolves to VIS03: a clean black background with a single horizontal line — the threshold line — drawn slowly across the screen)*

**ENGINEER.** *(matter-of-fact, briskly)*
Alright. A compressor.

A compressor is a circuit, or a piece of software, or a piece of DSP code, that reduces the dynamic range of a signal. When the signal gets loud, it turns it down. When the signal is quiet, it leaves it alone. The result is that loud parts and quiet parts of a piece of audio get closer together in level. That's it. That's the whole device.

There are four parameters. **Threshold** is the level above which the compressor starts working. **Ratio** is how much it pushes back, expressed as a number like 4:1, meaning for every 4 decibels you go over threshold, only 1 decibel comes out. **Attack** is how fast the compressor moves to the new gain. **Release** is how fast it returns. Four knobs. That's the whole instrument.

If you've ever used one, you know it's not actually that simple. The knobs interact. The same setting on two different compressors sounds wildly different. Engineers fight about them in studios and on forums and in their own heads at 2 a.m.

**SFX04 — studio-monitor-bus** *(brief bus-level audio: 2 seconds of a kick-drum loop being compressed, "before" then "after" — the after has the kick noticeably more even, less peaked, fuller. 3 seconds total)*

**ENGINEER.** *(continuing)*
That's the engineer's version. Tools and parameters.

**SFX03 — scene-transition-flutter** *(short flutter, 1s, shorter than the first)*

**VIS03 → VIS04 transition** *(threshold-line scene dissolves to a cross-section of a human neck, anatomically accurate but stylized, vein visible in profile, blood moving — see visuals-spec.md)*

**NARRATOR.** *(warmer, slower)*
Now the body's version.

A compressor is a pressure regulator. It exists wherever a system has to keep pressure from getting too high in a place where high pressure does damage. Your body's first compressor is the one that protects your brain.

When you stand up suddenly, blood rushes up. The pressure at the top of your aortic arch spikes. If it kept spiking, you would have a stroke before your second cup of coffee. So your body — meaning the smooth muscle wrapped around every artery, and the sensors embedded in the walls of those arteries, and the brainstem reflexes wired into both — keeps the pressure inside a window.

That window has a top. The top is the threshold.

Above the threshold, your vessels squeeze inward — they *compress* — and the pressure inside falls. The harder they squeeze, the more they compress, and the ratio of how-much-squeeze-per-unit-overshoot is the compressor's ratio.

**BODY.** *(speaking up for the first time, calm, first person)*
That's me. I've been doing this since you were eight weeks old in your mother. I do it forty-something times a minute. I have never once been thanked.

**NARRATOR.** *(small laugh)*
We're thanking you now.

**BODY.**
Appreciated.

**SFX05 — gentle-heart-thump** *(single soft thump, isolated, no reverb)*

**NARRATOR.**
Two compressors. Same math. One in a studio rack, one in your neck. The audio compressor was invented in 1937. The body's compressor was invented some hundreds of millions of years before that. We are about to learn the audio version by listening to the older one explain itself.

**SFX03 — scene-transition-flutter**

---

## Scene 2 — "Threshold — when the body notices" (6:00–10:30)

**VIS04 → VIS05 transition** *(neck cross-section zooms in on a single artery wall; baroreceptors — small sensor nodes — appear as glowing dots on the inside of the wall; pressure inside is visualized as a wavy line moving along the vessel — see visuals-spec.md)*

**ENGINEER.**
Threshold. The level above which the compressor engages. Below it: nothing happens, the signal passes through, gain equals one. Above it: the compressor starts pushing back. In a digital compressor it's a number, usually expressed in decibels relative to full scale. Minus eighteen, minus twelve, minus six. Pick one and the device wakes up at that level.

**NARRATOR.**
Now the body.

**BODY.**
Inside every major artery I have *baroreceptors*. They're stretch sensors. They sit in the wall and feel how far the wall is being pushed outward by the pressure of the blood inside.

When pressure is normal — about one hundred and twenty over eighty, but really the systolic peak, the one-twenty, is what matters here — they're calm. They fire steadily, evenly, sending a baseline signal up to the brainstem.

When pressure crosses one hundred and forty, one hundred and fifty, they start firing fast. The brainstem receives the alarm and signals the smooth muscle in the artery walls to *constrict*. The vessels narrow. The pressure inside falls.

The level at which the baroreceptors switch from "everything is fine" to "everything is not fine" — that is the threshold.

**NARRATOR.**
And the threshold isn't a wall. It's a *zone*. There's a band where the baroreceptors are partially activated — firing more than baseline but not at full alarm. The compressor engages gradually inside that band.

**ENGINEER.** *(interrupting, slightly excited)*
Wait. That's the soft knee.

**NARRATOR.**
That's exactly the soft knee.

**SFX06 — small-realization-chime** *(brief, single bell-tone, ~3 partials, the "click" sound of an insight landing)*

**ENGINEER.**
In an audio compressor the soft knee is a band around the threshold where the compression engages gradually rather than all at once. Below the knee: no compression. Above the knee: full compression. Inside the knee: a quadratic blend.

**NARRATOR.**
Same shape. The body's threshold has a knee built in because if the response were a hard switch — fully passive at one-nineteen, fully constricting at one-twenty-one — every footstep would cinch your arteries shut. The biological design is a smooth curve. Quadratic, or close to it. The same shape an audio engineer reaches for when they want their compressor to "sound natural."

**BODY.** *(dry)*
I am the natural.

**NARRATOR.**
*(laughing softly)* You are the natural.

**SFX07 — vessel-narrowing-thump** *(low whoosh, descending in pitch over 1.5s, the sound of the vessel wall moving inward — soft, fleshy, not metallic)*

**VIS05 — interactive moment** *(the visual cuts to an interactive p5.js sketch shown live: a horizontal pressure trace moves along the vessel, the threshold band is a horizontal red zone, and as the trace enters and exceeds the zone, the vessel wall visibly bulges then constricts. The viewer can drag the threshold up or down to see the effect at a different level. See visuals-spec.md for the dispatch brief.)*

**NARRATOR.**
Threshold is *when the body notices*. Set it too high and the body never compresses — the pressure peaks pass through unattended. Set it too low and the body is compressing constantly, exhausting the smooth muscle, narrowing vessels that don't need narrowing. Pick the right zone and you have a compressor that sleeps until it's needed.

This is also the rule in audio. Threshold too high: the compressor never engages, the peaks pass through. Threshold too low: the compressor never rests, the signal is squashed constantly. Pick the right zone.

**SFX03 — scene-transition-flutter**

---

## Scene 3 — "Ratio — how hard the wall pushes back" (10:30–15:00)

**VIS05 → VIS06 transition** *(the interactive sketch fades; new visual is the vessel wall itself, now in extreme close-up, showing the smooth muscle layer wrapped around the vessel — concentric rings of muscle fiber. The fibers contract visibly when activated. See visuals-spec.md)*

**ENGINEER.**
Ratio. Expressed as a number with a colon. Two to one. Four to one. Ten to one. Infinity to one — the limiter. The ratio is how much the compressor pushes back against signal that's over threshold.

A four-to-one ratio means: every four decibels of input above threshold becomes one decibel of output above threshold. If the input goes from threshold-plus-four to threshold-plus-eight, the output only moves from threshold-plus-one to threshold-plus-two. The compressor is "absorbing" three out of every four decibels of overshoot.

**NARRATOR.**
Now the body.

**BODY.**
Inside the wall of every artery is a layer of smooth muscle. When the brainstem says *constrict*, the muscle contracts. The artery narrows. The pressure falls.

How much it falls per unit of constriction — that depends on the *elasticity* of the wall. A young, healthy artery is flexible. A small contraction produces a large pressure drop because the wall gives easily. An older, stiffer artery — what doctors call *arterial stiffness* — requires the same muscle to work harder to produce the same drop.

The ratio of *how much pressure drops per unit of constriction* — that is the compressor's ratio. And it's not fixed. Your arteries change ratio across your life, across a season, across a difficult week.

**ENGINEER.**
That's wild. The biology is *time-variant*.

**BODY.**
You are time-variant. I am time-variant. The studio piece you're mastering tonight is the same as the one you mastered last year only in the bit pattern.

**SFX08 — slow-vessel-clench** *(a slow, satisfying constriction sound — like a wet rubber band being slowly tightened, ~3s, very low-mid frequency emphasis)*

**NARRATOR.**
The audio version of *arterial stiffness* is what some hardware compressors call their "tone" or "color" — the subtle ways the same nominal ratio sounds different on an 1176 versus a LA-2A versus a digital plugin. The wall is doing the same job, but the wall is made of different stuff, and the stuff matters.

**VIS06 — animated overlay** *(a graph appears overlaid on the muscle close-up: input vs output curves at ratio 1:1, 2:1, 4:1, 10:1, ∞:1. Each curve is in a different color from a defined palette. As NARRATOR speaks the words, the curves animate in one at a time. See visuals-spec.md — this is a Manim CE moment.)*

**NARRATOR.**
At ratio one-to-one, no compression — the wall doesn't constrict. At two-to-one, gentle — the wall narrows a little. At four-to-one, firm — the wall narrows decisively. At ten-to-one, hard — the wall is approaching its full closure. At infinity-to-one, the limiter: the wall is fully cinched, the pressure cannot rise further, no matter how loud the input gets.

This is why ratio is sometimes spoken of as the *character* of the compressor. A 2:1 compressor on a vocal sounds different from a 4:1 compressor on the same vocal — same input, same threshold, but the wall is pushing back differently.

**BODY.**
And in me, the wall pushes back differently in your hand than in your aorta than behind your eye. Different vessels, different ratios. A whole orchestra of compressors, none of them set the same way.

**NARRATOR.** *(slowly)*
A whole orchestra of compressors, none of them set the same way.

**SFX03 — scene-transition-flutter**

---

## Scene 4 — "Attack — a body that cannot see the future" (15:00–20:00)

*Rewritten 2026-12-03 around the punch, on Loudon's KEEP-PUNCH of 2026-11-30: the nerve delay is the character, no lookahead, and the lesson is built around it. The May draft promised that attack at the floor would clamp the whole hit; the plugin measured the opposite. A take of this scene, with its five drum demos rendered through the plugin's own engine, is in `lesson/scene-4-attack/` (`scene.json` holds the same lines; change both together). DEMO cues play the drum loop through Blood Compressor at threshold −36 dB, ratio 10, release 300 ms, each demo matched to the same average level.*

**VIS06 → VIS07 transition** *(the graph fades. New visual is a baroreceptor firing — a single sensor cell, action potential running along the neuron — followed by the signal traveling up the vagus nerve to the brainstem and back to the smooth muscle. Time is visible as a horizontal axis; the delay between sensing and acting is marked with a labeled span. See visuals-spec.md)*

**ENGINEER.**
Attack. The most fought-about knob on any compressor. It's how long the compressor takes to clamp down once the signal crosses threshold. A fast attack, a millisecond or less, catches the front of a drum hit. A slow attack, fifty, a hundred, lets the front through and catches what comes after. Everybody knows this. Fast kills the punch. Slow keeps it.

**NARRATOR.**
Now the body.

**BODY.**
When my stretch sensors feel the pressure rise, they have to tell someone. The message runs up a nerve to the brainstem, and back down to the muscle in my walls. Nerves are fast. They are not instant. There is a floor below which I cannot react. In this device, the floor is five milliseconds. Turn the attack knob all the way down, and I still need my five.

**ENGINEER.**
Fine. Five milliseconds is fast. Put it on the floor and you'll squash those drums flat.

**NARRATOR.**
Let's listen. First, the beat as it arrives.

**DEMO 1 — bypass** *(two bars of the drum loop, untouched; its peaks stand 15 dB over its average)*

**NARRATOR.**
Now the vessel at full strength. Ten to one, and the attack on the floor.

**DEMO 2 — floor** *(attack 5 ms: peaks 26 dB over the average)*

**ENGINEER.** *(thrown)*
That's spikier. That is not what a fast attack does.

**NARRATOR.**
Measure it, and your ear is right. Before the compressor, the peaks stood fifteen decibels above the average level. After it, twenty-six. The compressor made the drums more pointed, not less.

**BODY.**
Because by the time I felt the hit, its front had already gone by. I clamped down on everything behind it. The crack got through. The weight of the drum didn't.

**ENGINEER.**
So your fastest setting is a transient shaper.

**BODY.** *(dry)*
My fastest setting is a body in a hurry.

**SFX09 — neural-zip** *(a quick zipping sound, ascending in pitch, ~120 ms, an action potential traveling)*

**SFX10 — delayed-thump** *(after ~600 ms of nothing, a single low thump — the muscle answering. The gap is the listener's first felt experience of attack time.)*

**NARRATOR.**
Now give the body time. Eighty milliseconds.

**DEMO 3 — a80** *(attack 80 ms: peaks 21 dB over the average)*

**NARRATOR.**
And two hundred.

**DEMO 4 — a200** *(attack 200 ms: peaks 19 dB over the average)*

**NARRATOR.**
Listen to the kick get its weight back. The body notices, and then it acts. The front of each hit, and some of what follows, get through before the wall closes. At two hundred milliseconds the vessel only holds down the tail.

**ENGINEER.**
All right. But my compressors don't have this problem. The good ones have lookahead. They delay the audio a few milliseconds, so the detector hears the hit before you do. The gain is already down when the front arrives.

**NARRATOR.**
Here is the same body, on the floor, but allowed to see twenty milliseconds into the future.

**DEMO 5 — foresight** *(the floor's own squeeze, moved 20 ms earlier: peaks 14 dB over the average, the fronts caught. Not a plugin setting; the plugin has no lookahead and won't.)*

**ENGINEER.**
There it is. Every front caught.

**BODY.** *(quietly)*
I can't do that. Nothing alive can. I only know what has already happened to me.

**VIS07 — interactive moment** *(the vessel returns with one slider, attack, from 5 ms to 200 ms; it will not go below 5. The pressure trace and the vessel are both shown, and the span between the trace crossing threshold and the wall moving is labelled. At 5 ms the front of every pulse is visibly past before the wall closes; at 200 ms most of the pulse is.)*

**NARRATOR.**
And that is the character of this compressor. It keeps the punch because it cannot see the future. Lookahead is a promise no body can keep: it hears the blow before it lands. The Blood Compressor hears it as it lands, the way you do, and answers a little late.

Try it tonight. Put Blood Compressor on a drum loop. Ratio ten, threshold low. Start with the attack on the floor, and listen for the crack slipping past. Then bring it up slowly, and listen for the moment the drum's weight comes back. That is the moment the body has had time to notice, before it acts.

**BODY.**
You are choosing how much of each hit survives. With me, its first moment always does.

**SFX03 — scene-transition-flutter**

---

## Scene 5 — "Release — the body is honest about its return" (20:00–24:30)

*Rewritten 2026-12-03 around what the plugin measures, and rendered: `lesson/scene-5-release/` (`scene.json` holds the same lines; change both together). The May draft had the body say "I do not pump"; the plugin's release goes down to 5 ms, faster than any muscle, and at 40 ms it pumps 18 dB a beat. The scene now says so.*

**VIS07 → VIS08 transition** *(the attack sketch fades. The artery, having constricted, slowly opens back up. The opening is visibly not the mirror of the closing: a sharp clench, then a long sigh. See visuals-spec.md.)*

**ENGINEER.**
Release. How long the compressor takes to let go once the signal falls back under threshold. Attack is the knob people fight about. Release is the one they misunderstand. Short, and the meters bounce and the mix breathes. Long, and the compressor rides the whole phrase instead of letting go between syllables.

**NARRATOR.**
Now the body.

**BODY.**
When the pressure passes, I have to let go. The muscle in my walls has to relax, and that is slow work. Calcium has to be pumped back out of every cell. The fibres have to come apart. I can clench quickly. I cannot let go quickly.

**NARRATOR.**
Release is heard in what sits between the hits. So this time there is a quiet chord under the drums. First, the loop as it arrives.

**DEMO — `bypass`** *(the drums with a quiet held chord under them, as they arrive)*

**NARRATOR.**
Now ten to one, with the release at forty milliseconds.

**DEMO — `r40`** *(ratio 10, release 40 ms: the chord heaves on every hit)*

**ENGINEER.**
There. The chord heaves. Every hit pushes it down, and it swells straight back up before the next one. That's pumping.

**NARRATOR.**
Measured, the vessel swings eighteen decibels on every beat, and is back within two of wide open before the next hit lands.

**BODY.**
I could never do that. No muscle lets go in forty milliseconds. But this device lets you turn the knob past what any body can, and that is where you hear it. Down there, I pump.

**NARRATOR.**
Now the other way. A second and a half.

**DEMO — `r1500`** *(release 1.5 s: the chord stays pressed down)*

**ENGINEER.**
The chord's flat. It never comes up. And the drums sound pressed, like they're playing through a pillow.

**BODY.**
Because I am still holding the last hit when the next one arrives. Before every beat, the wall is still fifteen decibels closed. I never get out of the way.

**NARRATOR.**
And the middle. Three hundred milliseconds, where the plugin starts.

**DEMO — `r300`** *(release 300 ms, the plugin's default: the beat breathes)*

**NARRATOR.**
Halfway open when the next hit comes, about seven decibels still held. The chord moves, but you feel it as the beat breathing, not as a machine.

**SFX11 — long-exhale** *(a slow exhale, ~4 s, like wind leaving a vessel, heard through tissue rather than air)*

**VIS08 — release curves** *(the squeeze traces of `letting-go.png` draw as the NARRATOR speaks: the sigh and the hold side by side.)*

**NARRATOR.**
There is one more knob. Not how long the release takes, but its shape. The body does not let go the same way after a small shock as after a big one.

**BODY.**
Startle me, and my pressure can stay up for minutes after the noise is gone. The harder I was squeezed, the longer I hold on.

**ENGINEER.**
Program-dependent release. The good compressors have it.

**NARRATOR.**
Blood Compressor calls it the release curve. Turn it up, and a deep squeeze lets go fast, and only the last few decibels linger. A sigh.

**DEMO — `sigh`** *(release 600 ms, release curve +1: a sigh)*

**NARRATOR.**
Turn it down, and the deeper the squeeze, the longer the wall holds. A body after a fright. Same release time, six hundred milliseconds, both times.

**DEMO — `hold`** *(release 600 ms, release curve −1: a body after a fright)*

**ENGINEER.**
The second one barely lets go at all.

**NARRATOR.**
Sixteen decibels still held before each hit, against eight for the sigh. Same knob setting. The depth of the squeeze decided how long it lasted.

**BODY.**
That is what I mean by honest. I come back at the speed of what happened to me.

**NARRATOR.**
Try it tonight. Put a pad under your drums, and the Blood Compressor across both. Start with the release short, and listen for the pad heaving. Bring it up until the heaving turns into breathing, and stop before the pad stops moving at all. Then turn the release curve both ways, and listen to how a big hit and a small one come back differently.

**BODY.**
Set it right and you will stop hearing me. I have been doing that the whole time you have been listening.

**SFX12 — heartbeat-resurfacing** *(the heartbeat from the cold open gently returns, 30 % level, behind the voice)*

**SFX03 — scene-transition-flutter**

---

## Scene 6 — "The whole instrument, one demo" (24:30–29:00)

**VIS08 → VIS09 transition** *(the curves fade. New visual is the full interface mythology: a cross-section of an artery running across the screen, with all the parameters labeled — threshold, ratio, attack, release, knee — and a beating heart at the bottom synced to the audio. Particles flow through the vessel. The vessel constricts and releases in response to the audio. This is the "money shot." See visuals-spec.md — this is the p5.js interactive instrument.)*

**NARRATOR.**
We have walked through the four parameters one at a time. Now I want to put them all together and show you what the instrument feels like as a whole.

I am going to play a vocal — a single sustained phrase, no compression. Listen for the dynamic range. Listen for how the loud parts are loud and the quiet parts are quiet.

**SFX13 — uncompressed-vocal** *(a 4-second sustained vocal phrase, no processing, with naturally varying level — soft start, louder middle, soft end. Generated via Stable Audio or pre-recorded. See sfx-cue-sheet.md.)*

**NARRATOR.**
Now I'm going to engage the Blood Compressor. Threshold set so the loud middle of the phrase exceeds it. Ratio at 4:1 — firm but musical. Attack at 30 milliseconds — slow enough to preserve the syllable's leading edge, fast enough to catch the body of the sustain. Release at 300 milliseconds — slow enough to ride the phrase, fast enough to recover before the next breath.

**SFX14 — compressed-vocal** *(the same vocal phrase, now compressed with the parameters described — quieter loud middle, the quiet parts unchanged, the overall phrase sitting more evenly. See sfx-cue-sheet.md.)*

**NARRATOR.**
Hear the difference? The loud part is still loud, but less so. The phrase sits more evenly in the mix. The attention can shift from "how loud" to "what is being said."

This is what compression *does*. It is not making the loud parts quieter for its own sake. It is *moving the listener's attention away from level and toward content*. It is doing the job your body has been doing for your nervous system every minute of your life — keeping pressure within a window so that everything else can happen inside that window.

**BODY.**
This is the thing I have been trying to tell you for forty years.

**ENGINEER.** *(quietly)*
Yeah.

**NARRATOR.**
The same instrument, two views. The audio engineer reaches for a compressor when they want the listener to focus on what is being said rather than how loudly it is being said. Your body engages its compressor every time you stand up, every time you laugh, every time your heart rate spikes — so that the rest of you can focus on standing, on laughing, on being startled, without your brain being flooded by pressure variation it doesn't need to process.

The body invented this instrument before there were engineers to design it. The engineers, much later, built the audio version. The math is the same. The materials are different. The purpose is the same: *let everything else happen inside a managed window.*

**VIS09 — final beat** *(the visual lingers on the full instrument — vessel pulsing, heart beating, particles flowing, all the parameters labeled — for 3 seconds with no narration)*

**SFX15 — full-bed** *(heartbeat + low blood rush + a single sustained tone, ~Eb minor, pad-like, atmospheric — the bed under the outro)*

**SFX03 — scene-transition-flutter**

---

## Outro — "Why this device exists" (29:00–30:00)

**VIS09 → VIS10 transition** *(the full instrument shrinks and a new title card appears: "BLOOD COMPRESSOR — A Loudon Live lesson. Build it next." See visuals-spec.md.)*

**NARRATOR.**
You have just been taught the four parameters of a compressor by listening to the oldest compressor in the room — yours.

Threshold is *when the body notices*.
Ratio is *how hard the wall pushes back*.
Attack is *the delay between noticing and acting*.
Release is *the body's slow, honest return*.

In the next Loudon Live session, we build this device in Max for Live. The DSP is feedforward, the math is straightforward, and the interface — a beating heart, a constricting vessel, baroreceptors lighting up when the threshold is crossed — is the part that will take the most time, because it is the part that makes the math visible.

If you only take one thing away tonight: compression exists because *the body invented it first, and the body invented it because the brain wanted to do other work*. Every time you engage a compressor in your DAW, you are doing the thing your aorta has been doing since before you were born.

**BODY.** *(one last time)*
You are welcome.

**SFX16 — final-heartbeat** *(one final, isolated heartbeat, slightly louder than any preceding one, dry and close — then silence)*

**SFX17 — outro-bed** *(the pad from SFX15 swells slightly, sustains, then fades to silence over 4s)*

**VIS10 — final hold** *(title card holds for 4s, then fades to black)*

**END.**

---

## Production Notes (for Maker dispatch)

- **Total spoken word count**: ~4,180 (within the 4,200 target at Kokoro Study tier and standard 140 wpm).
- **Tier proposal**: render the prototype at **Study** tier (the Kokoro working voice, EBU R128 to −16 LUFS) for internal review; promote to **Piece** only after Loudon's audition pass. The Piece-tier render swaps NARRATOR for Loudon's own voice per the [[Loudon Live]] convention.
- **Audition gate**: per Substrate Skill, before committing to Piece tier render the *cold open + one scene* (Scene 2 is the most representative — it introduces all three voices and lands the first soft-knee insight). That's the minimum unit that exercises every parameter of the production: three voices, four SFX types, two visual modes. Audition that before any full-script render.
- **Sequence of dispatch** (if Loudon approves and proceeds to Maker brief):
  1. Kokoro renders all three voice tracks at Study tier (~12 minutes total speech across three voices).
  2. Stable Audio Open generates the SFX bed cues per `sfx-cue-sheet.md`.
  3. p5.js, ComfyUI, and Manim CE produce the visual assets per `visuals-spec.md` in parallel (no resource contention — different specialists).
  4. ffmpeg mixes the three voice tracks with the SFX bed; the visual track is rendered separately for the Loudon Live publish.
- **Non-negotiables flowing down from the home entry**:
  - The body must always be addressed in first person (BODY voice).
  - The four parameter mappings must land in the named order: threshold → ratio → attack → release. Knee is folded into the threshold scene; sympathetic-activation/HRV/vessel-age are deferred to the Max prototype lesson, not this radio play.
  - The closing line must connect compression to *brain bandwidth* — "the body invented it because the brain wanted to do other work." That is the pedagogical hook the home entry is reaching for.

## Open Questions (for the cycle's TRICKSTER ask)

1. **Three voices or two?** The script uses NARRATOR, BODY, and ENGINEER. The ENGINEER is the "studio voice" interlocutor who interrupts with technical questions. Cleaner pedagogy might collapse to just NARRATOR + BODY (the engineer's lines fold into NARRATOR). More dramatic ear-experience keeps three. Recommendation: keep three for the Study render, evaluate at audition.
2. **Loudon's voice or Kokoro for NARRATOR?** Loudon Live convention says Loudon's voice when the piece is published as him. But a Study-tier prototype lets us hear the script before Loudon records his pass. Recommendation: Study render is all-Kokoro; Piece render swaps NARRATOR to Loudon.
3. **Heart-pulse audio as feature or hidden?** The home entry's Open Question #1 asks whether the audible heartbeat thump should be a feature or hidden default-off. This radio play uses the heartbeat audibly in the cold open and the outro. Recommendation: in the radio play it is foreground; in the Max device, default-off.
4. **30 minutes or 60–75 minutes?** Loudon Live sets no fixed length. The mandate said 30. This radio play sits at 30. Recommendation: treat this 30-minute cut as Act I of a longer session, where Act II is the Max build-along. Each act is a complete pedagogical moment (per [[Progressive Staging]]).
