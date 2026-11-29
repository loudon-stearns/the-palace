// The C++ copy of the careful reader (ltc.hpp's readSample), as a gauntlet reader:
//   node ../hostile/gauntlet.mjs run ../build/cpp-careful-reader.mjs
import { readWith } from './cpp-reader.mjs';
export function read(samples, sampleRate) { return readWith('careful', samples, sampleRate); }
