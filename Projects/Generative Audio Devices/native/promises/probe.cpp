// probe.cpp — one held note through a generated patch, written as a float WAV,
// for the feel-word promise test (promise_test.js, 2026-11-25).
//   ./probe out.wav <note> <on_s> <off_s> <len_s>
#include "host_common.h"
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cstdint>
#include <cmath>
int main(int argc, char** argv) {
  const int SR = 48000; const float dt = 1.f / SR;
  int note = atoi(argv[2]); float on = atof(argv[3]), off = atof(argv[4]), len = atof(argv[5]);
  int N = int(len * SR); std::vector<float> L(N), R(N); Engine eng; bool o1 = false, o2 = false;
  for (int i = 0; i < N; i++) {
    float t = i * dt;
    if (!o1 && t >= on) { eng.on(note); o1 = true; }
    if (!o2 && t >= off) { eng.off(note); o2 = true; }
    eng.tick(dt, L[i], R[i]);
    if (!std::isfinite(L[i])) L[i] = 0; if (!std::isfinite(R[i])) R[i] = 0;
  }
  FILE* f = std::fopen(argv[1], "wb");
  auto w32 = [&](uint32_t x) { std::fwrite(&x, 4, 1, f); }; auto w16 = [&](uint16_t x) { std::fwrite(&x, 2, 1, f); };
  std::fwrite("RIFF", 1, 4, f); w32(36 + N * 8); std::fwrite("WAVEfmt ", 1, 8, f); w32(16); w16(3); w16(2); w32(SR); w32(SR * 8); w16(8); w16(32);
  std::fwrite("data", 1, 4, f); w32(N * 8);
  for (int i = 0; i < N; i++) { std::fwrite(&L[i], 4, 1, f); std::fwrite(&R[i], 4, 1, f); }
  std::fclose(f);
}
