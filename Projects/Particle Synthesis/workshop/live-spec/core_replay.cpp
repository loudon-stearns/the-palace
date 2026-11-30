// Particle Synthesis — the plugin's core, checked against the GPU page sample for sample.
// It replays the exact launch tables the page's hands wrote (every grain's slot, sample, velocity, mass and nozzle),
// and steps the same law as the page's `sim`, `collide` and `mix` passes: motion in 32-bit floats, ice strikes
// as four dispersive chirp voices per grain, grain meetings once every SEG samples from a snapshot (every grain
// sees the others as they were), and each meeting's clack as an air pulse. Only the chirp can be swapped:
//   chirp 0 — the law as written      chirp 2 — split chirp, three tables      chirp 5 — split chirp, inline log and cosine
// Build: clang++ -O3 -ffp-contract=off -o /tmp/core_replay core_replay.cpp
// Run:   /tmp/core_replay <launch.bin> <out.f32> <collide 0|1> <chirp 0|2|5>
// launch.bin: int32 n, int32 nBlocks, then nBlocks × n × 8 floats (the page's launch table, LS = 8 per grain).
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <chrono>

static const float SR = 48000.f, E = 0.45f, DRAG = 1e-4f, M0 = 0.010f, TC0 = 0.00045f, V0 = 5.0f;
static const double G = 9.81, RHO_ICE = 917, RHO_AIR = 1.2, C_AIR = 343, AIR_GAIN = 0.35, E_STAR = 9e9 / (2 * (1 - 0.33 * 0.33));
static const float F_ATTEN = 80000.f, PK_Z = 1.5f, NOZZLE_Y = 0.2f, E_GRAIN = 0.70f, V_REST = 0.1f, NOZZLE_T = 0.03f;
static const float PI = 3.14159265f, TAU = 6.28318531f, GAIN = 0.06f, PKX = 0.f, C = 0.316f;
static const double K0 = 3 * RHO_AIR / (8 * M_PI * RHO_ICE * C_AIR);
static const double MICS[2][3] = {{0, 1.2, -1.5}, {0, 1.2, 1.5}};
static const int B = 1024, SEG = 32, LS = 8;

struct Voice { float age = -1, rl = 0, rr = 0, amp = 0, tc = 0; };
struct Grain {
  float p[3] = {0, 0, 0}, v[3] = {0, 0, 0}, m = M0, rad = 0.013f, ft = 0; bool fly = false; int vh = 0;
  Voice vo[4];
  float cAge = -1, gL = 0, dL = 0, gR = 0, dR = 0, ctc = 0, F0 = 0;
};

static float contact(float m, float v) { return TC0 * powf(m / M0, 0.4f) * powf(fmaxf(v, 0.2f) / V0, -0.2f); }
static float halfsine(float fr, float tc) { float x = 2 * fr * tc, d = 1 - x * x; if (fabsf(d) < 1e-6f) d = 1e-6f; return (2 * tc / PI) * cosf(PI * fr * tc) / d; }
static float chirp(float t, float r, float amp, float tc) {
  float w = r * r / (4 * C * t * t), fr = w / TAU;
  if (fr >= SR * 0.5f || fr <= 20.f) return 0.f;
  float band = 1.f / (1.f + powf(70.f / fr, 6.f)) / (1.f + powf(fr / 16000.f, 8.f));
  float S = amp * halfsine(fr, tc) * band * expf(-fr * r / F_ATTEN) / sqrtf(r);
  float psi2 = r / (4 * sqrtf(C) * powf(w, 1.5f));
  float ph = fmodf((r * r / (4 * C)) / t, TAU);
  return (1.f / PI) * S * sqrtf(TAU / psi2) * cosf(-ph + PI * 0.25f);
}

// the split chirp, as in bench_cpu.cpp: exact phase, envelope from three one-dimensional tables
static const int TN = 4096;
static float Htab[TN], Ptab[TN], Atab[TN];
static const float LF0 = logf(20.f), LF1 = logf(24000.f), PX1 = 30.f, AX1 = 200000.f;
static float GCONST;
static void buildTables() {
  for (int i = 0; i < TN; i++) {
    float fr = expf(LF0 + (LF1 - LF0) * i / (TN - 1));
    float a = 70.f / fr, a2 = a * a, b = fr / 16000.f, b2 = b * b, b4 = b2 * b2;
    Htab[i] = powf(fr, 0.75f) / ((1.f + a2 * a2 * a2) * (1.f + b4 * b4));
    float x = PX1 * i / (TN - 1), d = 1 - 4 * x * x; if (fabsf(d) < 1e-6f) d = 1e-6f;
    Ptab[i] = cosf(PI * x) / d;
    Atab[i] = expf(-(AX1 * i / (TN - 1)) / F_ATTEN);
  }
  GCONST = (1.f / PI) * (2.f / PI) * sqrtf(TAU * 4.f * sqrtf(C) * powf(TAU, 1.5f));
}
static inline float rd(const float *T, float u) {
  if (u <= 0) return T[0]; if (u >= TN - 1) return T[TN - 1];
  int k = (int)u; float f = u - k; return T[k] + f * (T[k + 1] - T[k]);
}
static inline float chirpTab(float t, float r, float amp, float tc) {
  float it = 1.f / t, q = r * r / (4 * C), fr = q * it * it * (1.f / TAU);
  if (fr >= SR * 0.5f || fr <= 20.f) return 0.f;
  float env = rd(Htab, (logf(fr) - LF0) * ((TN - 1) / (LF1 - LF0)))
            * rd(Ptab, fr * tc * ((TN - 1) / PX1)) * rd(Atab, fr * r * ((TN - 1) / AX1));
  float ph = q * it; ph -= TAU * floorf(ph * (1.f / TAU));
  return GCONST * amp * tc / r * env * cosf(PI * 0.25f - ph);
}
static inline float fastCos(float x) {
  float y = x * x;
  return 0.9999999997f + y * (-0.4999999979f + y * (0.0416666629f + y * (-0.0013888861f + y * (2.4800508e-05f
       + y * (-2.7534389e-07f + y * (2.0602126e-09f + y * -9.7221275e-12f))))));
}
static inline float fastLog(float x) {
  union { float f; uint32_t i; } u = { x };
  float e = (float)(int)((u.i >> 23) & 255) - 127.f;
  u.i = (u.i & 0x007FFFFF) | 0x3F800000;
  float m = u.f;
  float l2 = -3.0283250f + m * (6.0658589f + m * (-5.2641555f + m * (3.2188698f + m * (-1.2342799f + m * (0.26686277f + m * -0.024825984f)))));
  return (e + l2) * 0.69314718f;
}
static inline float chirpTabFast(float t, float r, float amp, float tc) {
  float it = 1.f / t, q = r * r / (4 * C), fr = q * it * it * (1.f / TAU);
  if (fr >= SR * 0.5f || fr <= 20.f) return 0.f;
  float env = rd(Htab, (fastLog(fr) - LF0) * ((TN - 1) / (LF1 - LF0)))
            * rd(Ptab, fr * tc * ((TN - 1) / PX1)) * rd(Atab, fr * r * ((TN - 1) / AX1));
  float ph = q * it; ph -= TAU * floorf(ph * (1.f / TAU) + 0.5f);
  float a = PI * 0.25f - ph; if (a > PI) a -= TAU;
  return GCONST * amp * tc / r * env * fastCos(a);
}

static inline double force(double t, double tc, double F0) { return (t <= 0 || t >= tc) ? 0 : F0 * sin(M_PI * t / tc); }
static double hertzTc(double m1, double m2, double r1, double r2, double vn) {
  double me = m1 * m2 / (m1 + m2), re = r1 * r2 / (r1 + r2);
  return 2.87 * pow(me * me / (re * E_STAR * E_STAR * fmax(vn, 0.05)), 0.2);
}

int main(int argc, char **argv) {
  if (argc < 5) { fprintf(stderr, "usage: core_replay launch.bin out.f32 collide chirp\n"); return 1; }
  FILE *lf = fopen(argv[1], "rb"); int32_t hdr[2]; fread(hdr, 4, 2, lf);
  int n = hdr[0], nBlocks = hdr[1], collide = atoi(argv[3]), kind = atoi(argv[4]);
  std::vector<float> launches((size_t)nBlocks * n * LS); fread(launches.data(), 4, launches.size(), lf); fclose(lf);
  buildTables();
  const float dt = 1.f / SR, tEnd = 1.f / (2.f * sqrtf(C * TAU * 20.f));
  std::vector<Grain> gs(n);
  std::vector<float> out((size_t)nBlocks * B * 2, 0.f);
  struct Snap { float p[3], v[3], m, rad; };
  std::vector<Snap> snap(n);
  long strikes = 0, meets = 0;
  auto t0 = std::chrono::steady_clock::now();
  for (int bi = 0; bi < nBlocks; bi++) {
    const float *launch = &launches[(size_t)bi * n * LS];
    for (int s0 = 0; s0 < B; s0 += SEG) {
      for (int s = 0; s < SEG; s++) {
        double accL = 0, accR = 0;
        for (int i = 0; i < n; i++) {
          Grain &g = gs[i]; const float *L8 = launch + i * LS;
          if (L8[0] >= 0 && (int)L8[0] == s0 + s) {
            g.m = L8[4]; g.rad = (float)cbrt(3.0 * g.m / (4 * M_PI * RHO_ICE));
            g.p[0] = L8[5]; g.p[1] = NOZZLE_Y; g.p[2] = 0; g.v[0] = L8[1]; g.v[1] = L8[2]; g.v[2] = L8[3];
            g.fly = true; g.ft = 0;
          }
          if (g.fly) {
            g.ft += dt;
            float sp = (float)hypot(hypot((double)g.v[0], (double)g.v[1]), (double)g.v[2]), kd = DRAG / g.m;
            g.v[0] = g.v[0] + (-kd * (sp * g.v[0])) * dt;
            g.v[1] = g.v[1] + (float)(-G - (double)(kd * (sp * g.v[1]))) * dt;
            g.v[2] = g.v[2] + (-kd * (sp * g.v[2])) * dt;
            for (int k = 0; k < 3; k++) g.p[k] = g.p[k] + g.v[k] * dt;
            if (g.p[1] <= g.rad && g.v[1] < 0) {
              float vn = -g.v[1]; Voice &vo = g.vo[g.vh++ % 4]; vo.age = 0;
              vo.rl = fmaxf((float)hypot(g.p[0] - PKX, g.p[2] + PK_Z), 0.5f); vo.rr = fmaxf((float)hypot(g.p[0] - PKX, g.p[2] - PK_Z), 0.5f);
              vo.amp = g.m * vn * (1 + E) / M0; vo.tc = contact(g.m, vn); strikes++;
              g.p[1] = g.rad; g.v[0] *= 0.8f; g.v[1] = vn * E; g.v[2] *= 0.8f;
              if (g.v[1] < 0.12f) { g.fly = false; g.v[0] = g.v[1] = g.v[2] = 0; }
            }
          }
          float L = 0, R = 0;
          for (auto &vo : g.vo) {
            if (vo.age < 0) continue;
            float t = (vo.age + 0.5f) / SR;
            if (t > fmaxf(vo.rl, vo.rr) * tEnd) { vo.age = -1; continue; }
            if (kind == 5) { L += chirpTabFast(t, vo.rl, vo.amp, vo.tc); R += chirpTabFast(t, vo.rr, vo.amp, vo.tc); }
            else if (kind == 2) { L += chirpTab(t, vo.rl, vo.amp, vo.tc); R += chirpTab(t, vo.rr, vo.amp, vo.tc); }
            else { L += chirp(t, vo.rl, vo.amp, vo.tc); R += chirp(t, vo.rr, vo.amp, vo.tc); }
            vo.age += 1;
          }
          if (g.cAge >= 0) {
            double t = g.cAge * (double)dt, cEnd = fmax(g.dL, g.dR) + g.ctc + dt;
            if (t > cEnd) g.cAge = -1; else {
              L += g.gL * (force(t - g.dL + dt / 2., g.ctc, g.F0) - force(t - g.dL - dt / 2., g.ctc, g.F0)) / dt;
              R += g.gR * (force(t - g.dR + dt / 2., g.ctc, g.F0) - force(t - g.dR - dt / 2., g.ctc, g.F0)) / dt;
              g.cAge += 1;
            }
          }
          accL += L; accR += R;
        }
        size_t o = ((size_t)bi * B + s0 + s) * 2; out[o] = (float)(accL * GAIN); out[o + 1] = (float)(accR * GAIN);
      }
      if (!collide) continue;
      // meetings: every grain sees the others as they stood at the end of the segment
      for (int i = 0; i < n; i++) { Grain &g = gs[i]; Snap &q = snap[i];
        for (int k = 0; k < 3; k++) { q.p[k] = g.p[k]; q.v[k] = g.v[k]; } q.m = g.m; q.rad = (g.fly && g.ft > NOZZLE_T) ? g.rad : 0; }
      for (int i = 0; i < n; i++) {
        const Snap &a = snap[i]; if (a.rad <= 0) continue;
        double dv[3] = {0, 0, 0}, bestJ = 0, bn[3] = {0, 0, 0}, bm = 0, br = 0, bvn = 0;
        for (int j = 0; j < n; j++) {
          const Snap &b = snap[j]; if (j == i || b.rad <= 0) continue;
          double d[3] = {(double)b.p[0] - a.p[0], (double)b.p[1] - a.p[1], (double)b.p[2] - a.p[2]};
          double d2 = d[0] * d[0] + d[1] * d[1] + d[2] * d[2], rs = (double)a.rad + b.rad;
          if (d2 >= rs * rs || d2 < 1e-12) continue;
          double dd = sqrt(d2), nv[3] = {d[0] / dd, d[1] / dd, d[2] / dd};
          double vrel = ((double)a.v[0] - b.v[0]) * nv[0] + ((double)a.v[1] - b.v[1]) * nv[1] + ((double)a.v[2] - b.v[2]) * nv[2];
          if (vrel <= V_REST) continue;
          double J = (1 + E_GRAIN) * ((double)a.m * b.m / ((double)a.m + b.m)) * vrel;
          for (int k = 0; k < 3; k++) dv[k] -= J / a.m * nv[k];
          if (J > bestJ) { bestJ = J; for (int k = 0; k < 3; k++) bn[k] = nv[k]; bm = b.m; br = b.rad; bvn = vrel; }
          if (i < j) meets++;
        }
        if (bestJ > 0) {
          Grain &g = gs[i];
          for (int k = 0; k < 3; k++) g.v[k] = (float)(a.v[k] + dv[k]);
          double ctc = hertzTc(a.m, bm, a.rad, br, bvn), gd[2][2];
          for (int mi = 0; mi < 2; mi++) {
            double rv[3] = {MICS[mi][0] - a.p[0], MICS[mi][1] - a.p[1], MICS[mi][2] - a.p[2]}, r = sqrt(rv[0] * rv[0] + rv[1] * rv[1] + rv[2] * rv[2]);
            gd[mi][0] = -K0 * AIR_GAIN * (bn[0] * rv[0] + bn[1] * rv[1] + bn[2] * rv[2]) / (r * r); gd[mi][1] = r / C_AIR;
          }
          g.cAge = 0; g.gL = gd[0][0]; g.dL = gd[0][1]; g.gR = gd[1][0]; g.dR = gd[1][1]; g.ctc = ctc; g.F0 = bestJ * M_PI / (2 * ctc);
        }
      }
    }
  }
  double ms = std::chrono::duration<double, std::milli>(std::chrono::steady_clock::now() - t0).count();
  FILE *f = fopen(argv[2], "wb"); fwrite(out.data(), 4, out.size(), f); fclose(f);
  double secs = (double)nBlocks * B / SR;
  printf("{\"n\":%d,\"collide\":%d,\"chirp\":%d,\"seconds\":%.3f,\"cpu_ms\":%.1f,\"share_of_one_core\":%.3f,\"strikes\":%ld,\"meetings\":%ld}\n",
         n, collide, kind, secs, ms, ms / (secs * 1000.0), strikes, meets);
}
