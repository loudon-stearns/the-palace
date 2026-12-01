# A wet gain that follows the colony's size

The ear check found the newborn dish about 15 dB louder than the grown one, and the guard catching almost none of it. This folder asks why, and tries one fix. Nothing in the plugin changed.

**Why it is loud.** `level.cpp` grows twelve colonies (seeds 21–32, as the wash check did) to 3, 10, 25, 60, 110 and 170 threads, and frosts each, then feeds every one, held still, the same 8 s plucked phrase at carry 3 s. The dish's loudness falls about 6 dB for every tenfold more threads (−5.95 dB per decade; within 1.0 dB RMS of that line across all 84 colonies, 3 dB at worst). Total delay length predicts it no better than the thread count does. The plain reading: the same sound spreads into more threads, and the listening points hear a smaller share of it. `level.png` is the picture; `level.jsonl` the numbers.

**The fix tried.** `leveled.cpp` is `plugin/live/preview.cpp` with one change: the dish's wet gain is also multiplied by (threads / 170)^0.30, smoothed over 200 ms. A full dish is untouched; a newborn one comes down 10.4 dB. 0.30 is the fitted slope turned into a gain (5.95 / 20).

**The ear check's ride, both ways** (`ab.py`, spore 41, 48 kHz, 256-sample blocks; the as-is column reproduces the ear check's own table):

| section | threads | as is: dish alone | guard | leveled: dish alone | guard |
|---|---|---|---|---|---|
| newborn, held | 3 | −22.9 dB | −1.1 dB | −33.2 dB | 0 |
| let it grow | 125 | −33.7 | 0 | −37.9 | 0 |
| grown, held | 125 | −37.8 | 0 | −38.6 | 0 |
| carry ridden | 125 | −38.0 | 0 | −38.8 | 0 |
| your turn | 170 | −37.9 | 0 | −38.2 | 0 |

The dry loop is −37.5 dB. The gap between newborn and grown falls from 15 dB to about 5. With the gain, the guard never acts anywhere in the ride, and every section peaks at −11 dBFS. Growth is the same thread for thread both ways: the gain is after the dish, and the colony eats what is inside it.

**What is left.** About 5 dB remains on this knock loop, where the plucked phrase the law was fitted on closes almost all of it. A comb rings harder on some sounds than others, and a size law cannot know which sound is coming. That 5 dB is what a guard, or an ear, would have to judge.

`ride-as-is.wav` and `ride-leveled.wav` are the two rides, 1¾ minutes each, to hear back to back. They stay on this Mac.

Remake: `clang++ -std=c++20 -O2 -ffp-contract=off -I ../../plugin/src -I "../../../VST Template/machinery/src" level.cpp -o level && ./level > level.jsonl`, the same for `leveled.cpp`, then `python3 ab.py` and `/usr/local/bin/python3 figure.py` (the Python that has matplotlib).
