"""sketch.py — LTC Reader has no numpy sketch. Its reference is GoButton's ltc.js, and the
C++ it wraps (../../ltc.hpp) is already held to ltc.js sample for sample by ../../check.mjs.
The plugin's own check is ../check-plugin.mjs: the real processBlock takes the hostile
gauntlet and must read every frame the C++ careful reader reads, on the same sample.
This file exists because the machinery's constants step looks for it; it defines nothing."""
