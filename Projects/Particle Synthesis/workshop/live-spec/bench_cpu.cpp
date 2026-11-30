// Particle Synthesis — a cost probe: the two-hands-of-ice grain law on one CPU core.
// Mirrors the WGSL `sim` pass (motion, ice strikes, four dispersive chirp voices per grain)
// and the `collide` pass (all pairs, once every SEG samples). Not checked sample-for-sample
// against the GPU page: it answers "would this fit in a plugin", not "is it the same sound".
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <chrono>
#include <cstdint>

static const float SR = 48000.f, G = 9.81f, E = 0.45f, DRAG = 1e-4f, M0 = 0.010f, TC0 = 0.00045f, V0 = 5.0f;
static const float RHO_ICE = 917.f, F_ATTEN = 80000.f, PK_Z = 1.5f, NOZZLE_Y = 0.2f, X_CROSS = 8.f, HALF_GAP = 1.5f;
static const float E_GRAIN = 0.70f, V_REST = 0.1f, NOZZLE_T = 0.03f, PI = 3.14159265f, TAU = 6.28318531f;
static const int SEG = 32;

struct Voice { float age = -1, rl, rr, amp, tc; };
struct Grain {
  float p[3] = {0, 0, 0}, v[3] = {0, 0, 0}, m = M0, rad = 0.013f, ft = 0; bool fly = false; int vh = 0;
  Voice vo[4];
};

static uint32_t rs = 22;
static float rnd() { rs = rs * 1664525u + 1013904223u; return (rs >> 8) * (1.f / 16777216.f); }

static float contact(float m, float v) { return TC0 * powf(m / M0, 0.4f) * powf(fmaxf(v, 0.2f) / V0, -0.2f); }
static float halfsine(float fr, float tc) { float x = 2 * fr * tc, d = 1 - x * x; if (fabsf(d) < 1e-6f) d = 1e-6f; return (2 * tc / PI) * cosf(PI * fr * tc) / d; }
static float chirp(float t, float r, float amp, float tc, float C) {
  float w = r * r / (4 * C * t * t), fr = w / TAU;
  if (fr >= SR * 0.5f || fr <= 20.f) return 0.f;
  float band = 1.f / (1.f + powf(70.f / fr, 6.f)) / (1.f + powf(fr / 16000.f, 8.f));
  float S = amp * halfsine(fr, tc) * band * expf(-fr * r / F_ATTEN) / sqrtf(r);
  float psi2 = r / (4 * sqrtf(C) * powf(w, 1.5f));
  float ph = fmodf((r * r / (4 * C)) / t, TAU);
  return (1.f / PI) * S * sqrtf(TAU / psi2) * cosf(-ph + PI * 0.25f);
}


// The same chirp with the powers written out: integer powers as products, w^1.5 as w*sqrt(w),
// and the two square roots folded into one. Same value to float rounding.
static float chirpFast(float t, float r, float amp, float tc, float C) {
  float it = 1.f / t, w = r * r / (4 * C) * it * it, fr = w * (1.f / TAU);
  if (fr >= SR * 0.5f || fr <= 20.f) return 0.f;
  float a = 70.f / fr, a2 = a * a, b = fr * (1.f / 16000.f), b2 = b * b, b4 = b2 * b2;
  float band = 1.f / ((1.f + a2 * a2 * a2) * (1.f + b4 * b4));
  float x = 2 * fr * tc, d = 1 - x * x; if (fabsf(d) < 1e-6f) d = 1e-6f;
  float hs = (2 * tc / PI) * cosf(PI * fr * tc) / d;
  float S = amp * hs * band * expf(-fr * r / F_ATTEN);
  float g = sqrtf(TAU * 4.f * sqrtf(C) * w * sqrtf(w) / (r * r));   // sqrt(TAU/psi2) / sqrt(r)
  float ph = (r * r / (4 * C)) * it; ph -= TAU * floorf(ph * (1.f / TAU));
  return (1.f / PI) * S * g * cosf(PI * 0.25f - ph);
}

// The chirp split in two: an exact phase, r^2/(4Ct), and an envelope that is smooth in frequency.
// The envelope is three one-dimensional tables, each read by linear interpolation:
//   H(fr)      = band(fr) * fr^0.75                     (the pickup's band and the dispersion's spreading)
//   P(fr*tc)   = cos(pi x)/(1-(2x)^2)                   (the contact's spectrum, as a function of x = fr*tc)
//   A(fr*r)    = exp(-fr*r/F_ATTEN)                     (loss in the ice)
// so one voice-sample costs a divide, three table reads and one cosine.
static const int TN = 4096;
static float Htab[TN], Ptab[TN], Atab[TN];
static const float LF0 = logf(20.f), LF1 = logf(24000.f), PX1 = 30.f, AX1 = 200000.f;
static float GCONST;
static void buildTables(float C) {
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
static inline float rd(const float *T, float u) {   // u in table steps
  if (u <= 0) return T[0]; if (u >= TN - 1) return T[TN - 1];
  int k = (int)u; float f = u - k; return T[k] + f * (T[k + 1] - T[k]);
}
static inline float chirpTab(float t, float r, float amp, float tc, float C) {
  float it = 1.f / t, q = r * r / (4 * C), fr = q * it * it * (1.f / TAU);
  if (fr >= SR * 0.5f || fr <= 20.f) return 0.f;
  float env = rd(Htab, (logf(fr) - LF0) * ((TN - 1) / (LF1 - LF0)))
            * rd(Ptab, fr * tc * ((TN - 1) / PX1)) * rd(Atab, fr * r * ((TN - 1) / AX1));
  float ph = q * it; ph -= TAU * floorf(ph * (1.f / TAU));
  return GCONST * amp * tc / r * env * cosf(PI * 0.25f - ph);
}

// Library cosf and logf are calls the compiler cannot overlap; these inline forms are close enough for audio.
static inline float fastCos(float x) {          // x in [-pi, pi]; a degree-7 polynomial in x^2, fitted, error 3e-10
  float y = x * x;
  return 0.9999999997f + y * (-0.4999999979f + y * (0.0416666629f + y * (-0.0013888861f + y * (2.4800508e-05f
       + y * (-2.7534389e-07f + y * (2.0602126e-09f + y * -9.7221275e-12f))))));
}
static inline float fastLog(float x) {          // natural log: the float's exponent plus a fitted degree-6 log2 of its mantissa, error 5e-6
  union { float f; uint32_t i; } u = { x };
  float e = (float)(int)((u.i >> 23) & 255) - 127.f;
  u.i = (u.i & 0x007FFFFF) | 0x3F800000;
  float m = u.f;
  float l2 = -3.0283250f + m * (6.0658589f + m * (-5.2641555f + m * (3.2188698f + m * (-1.2342799f + m * (0.26686277f + m * -0.024825984f)))));
  return (e + l2) * 0.69314718f;
}
static inline float chirpTabFast(float t, float r, float amp, float tc, float C) {
  float it = 1.f / t, q = r * r / (4 * C), fr = q * it * it * (1.f / TAU);
  if (fr >= SR * 0.5f || fr <= 20.f) return 0.f;
  float env = rd(Htab, (fastLog(fr) - LF0) * ((TN - 1) / (LF1 - LF0)))
            * rd(Ptab, fr * tc * ((TN - 1) / PX1)) * rd(Atab, fr * r * ((TN - 1) / AX1));
  float ph = q * it; ph -= TAU * floorf(ph * (1.f / TAU) + 0.5f);   // into [-pi, pi]
  float a = PI * 0.25f - ph; if (a > PI) a -= TAU;
  return GCONST * amp * tc / r * env * fastCos(a);
}

static int FAST = 0;
static void launch(Grain &g) {   // heavy rain: every slot back in the air the moment it settles
  float side = rnd() < 0.5f ? -1.f : 1.f, spd = 4.2f * powf(8.f / 4.2f, rnd()), el = 60.f * PI / 180.f + 0.05f * (rnd() - 0.5f);
  g.m = M0 * expf(logf(0.4f) + logf(10.f) * rnd()); g.rad = cbrtf(3 * g.m / (4 * PI * RHO_ICE));
  g.p[0] = X_CROSS + side * HALF_GAP; g.p[1] = NOZZLE_Y; g.p[2] = 0;
  g.v[0] = -side * spd * cosf(el); g.v[1] = spd * sinf(el); g.v[2] = 0.05f * (rnd() - 0.5f);
  g.fly = true; g.ft = 0;
}

static inline int meetPair(Grain &a, Grain &b) {
  if (!b.fly || b.ft <= NOZZLE_T) return 0;
  float d[3] = {b.p[0]-a.p[0], b.p[1]-a.p[1], b.p[2]-a.p[2]}, d2 = d[0]*d[0]+d[1]*d[1]+d[2]*d[2], rsum = a.rad + b.rad;
  if (d2 >= rsum * rsum || d2 < 1e-12f) return 0;
  float dd = sqrtf(d2), n[3] = {d[0]/dd, d[1]/dd, d[2]/dd};
  float vrel = (a.v[0]-b.v[0])*n[0] + (a.v[1]-b.v[1])*n[1] + (a.v[2]-b.v[2])*n[2];
  if (vrel <= V_REST) return 0;
  float J = (1 + E_GRAIN) * (a.m * b.m / (a.m + b.m)) * vrel;
  for (int k = 0; k < 3; k++) { a.v[k] -= J / a.m * n[k]; b.v[k] += J / b.m * n[k]; }
  return 1;
}
static const float CELL = 0.05f;   // wider than the largest pair of radii (2 x 2.2 cm)
static const int HB = 8192;
static inline uint32_t cellHash(int x, int y, int z) { return ((uint32_t)x * 73856093u ^ (uint32_t)y * 19349663u ^ (uint32_t)z * 83492791u) & (HB - 1); }
static std::vector<int> head(HB), nxt, cell;

int main(int argc, char **argv) {
  int N = argc > 1 ? atoi(argv[1]) : 1024; int meet = argc > 2 ? atoi(argv[2]) : 0; float secs = argc > 3 ? atof(argv[3]) : 2.f; FAST = argc > 4 ? atoi(argv[4]) : 0;
  float C = 0.316f, pk = 0.f, dt = 1.f / SR, tEnd = 1.f / (2.f * sqrtf(C * TAU * 20.f)); buildTables(C);
  std::vector<Grain> gs(N); nxt.assign(N, -1); cell.assign(N * 3, 0); for (auto &g : gs) { launch(g); g.ft = rnd(); }
  int total = (int)(secs * SR); std::vector<float> out(total * 2, 0.f);
  long strikes = 0, meets = 0, voicesRun = 0;
  auto t0 = std::chrono::steady_clock::now();
  for (int s0 = 0; s0 < total; s0 += SEG) {
    // samples outside, grains inside: each grain's motion is a serial chain (a square root and a
    // divide feed the next sample), so stepping one grain through 32 samples waits on itself;
    // stepping every grain one sample at a time lets the core overlap those chains.
    for (int s = 0; s < SEG && s0 + s < total; s++) {
      float accL = 0, accR = 0;
      for (auto &g : gs) {
        if (!g.fly) launch(g);
        g.ft += dt; float sp = sqrtf(g.v[0]*g.v[0] + g.v[1]*g.v[1] + g.v[2]*g.v[2]), kd = DRAG / g.m * sp;
        g.v[0] -= kd * g.v[0] * dt; g.v[1] += (-G - kd * g.v[1]) * dt; g.v[2] -= kd * g.v[2] * dt;
        for (int k = 0; k < 3; k++) g.p[k] += g.v[k] * dt;
        if (g.p[1] <= g.rad && g.v[1] < 0) {
          float vn = -g.v[1]; Voice &vo = g.vo[g.vh++ % 4]; vo.age = 0;
          vo.rl = fmaxf(hypotf(g.p[0] - pk, g.p[2] + PK_Z), 0.5f); vo.rr = fmaxf(hypotf(g.p[0] - pk, g.p[2] - PK_Z), 0.5f);
          vo.amp = g.m * vn * (1 + E) / M0; vo.tc = contact(g.m, vn); strikes++;
          g.p[1] = g.rad; g.v[0] *= 0.8f; g.v[1] = vn * E; g.v[2] *= 0.8f;
          if (g.v[1] < 0.12f) { g.fly = false; g.v[0] = g.v[1] = g.v[2] = 0; }
        }
        float L = 0, R = 0;
        for (auto &vo : g.vo) {
          if (vo.age < 0) continue;
          float t = (vo.age + 0.5f) / SR;
          if (t > fmaxf(vo.rl, vo.rr) * tEnd) { vo.age = -1; continue; }
          if (FAST == 3) { L += 0.f; } else if (FAST == 5) { L += chirpTabFast(t, vo.rl, vo.amp, vo.tc, C); R += chirpTabFast(t, vo.rr, vo.amp, vo.tc, C); } else if (FAST == 2) { L += chirpTab(t, vo.rl, vo.amp, vo.tc, C); R += chirpTab(t, vo.rr, vo.amp, vo.tc, C); } else if (FAST) { L += chirpFast(t, vo.rl, vo.amp, vo.tc, C); R += chirpFast(t, vo.rr, vo.amp, vo.tc, C); } else { L += chirp(t, vo.rl, vo.amp, vo.tc, C); R += chirp(t, vo.rr, vo.amp, vo.tc, C); } vo.age += 1; voicesRun++;
        }
        accL += L; accR += R;
      }
      out[(s0 + s) * 2] = accL; out[(s0 + s) * 2 + 1] = accR;
    }
    if (meet == 1) {   // all pairs, impulse only (the clack's sound is cheap beside the search)
      for (int i = 0; i < N; i++) {
        Grain &a = gs[i]; if (!a.fly || a.ft <= NOZZLE_T) continue;
        for (int j = i + 1; j < N; j++) meets += meetPair(a, gs[j]);
      }
    } else if (meet == 2) {   // a hashed grid of 5 cm cells: each grain checks only the 27 cells around it
      std::fill(head.begin(), head.end(), -1);
      for (int i = 0; i < N; i++) {
        Grain &a = gs[i]; if (!a.fly || a.ft <= NOZZLE_T) continue;
        int cx = (int)floorf(a.p[0] / CELL), cy = (int)floorf(a.p[1] / CELL), cz = (int)floorf(a.p[2] / CELL);
        uint32_t h = cellHash(cx, cy, cz); nxt[i] = head[h]; head[h] = i; cell[i * 3] = cx; cell[i * 3 + 1] = cy; cell[i * 3 + 2] = cz;
      }
      for (int i = 0; i < N; i++) {
        Grain &a = gs[i]; if (!a.fly || a.ft <= NOZZLE_T) continue;
        for (int dx = -1; dx <= 1; dx++) for (int dy = -1; dy <= 1; dy++) for (int dz = -1; dz <= 1; dz++) {
          int qx = cell[i * 3] + dx, qy = cell[i * 3 + 1] + dy, qz = cell[i * 3 + 2] + dz;
          for (int j = head[cellHash(qx, qy, qz)]; j >= 0; j = nxt[j]) {
            if (j <= i || cell[j * 3] != qx || cell[j * 3 + 1] != qy || cell[j * 3 + 2] != qz) continue;
            meets += meetPair(a, gs[j]);
          }
        }
      }
    }
  }
  double ms = std::chrono::duration<double, std::milli>(std::chrono::steady_clock::now() - t0).count();
  double peak = 0, e = 0; for (float x : out) { peak = fmax(peak, fabs(x)); e += (double)x * x; }
  if (argc > 5) { FILE *f = fopen(argv[5], "wb"); fwrite(out.data(), 4, out.size(), f); fclose(f); }
  printf("{\"n\":%d,\"meet\":%d,\"seconds\":%.1f,\"cpu_ms\":%.1f,\"share_of_one_core\":%.3f,\"strikes\":%ld,\"meetings\":%ld,\"chirp_voice_samples_per_s\":%.0f,\"peak\":%.3g,\"fast\":%d,\"rms\":%.5g}\n",
         N, meet, secs, ms, ms / (secs * 1000.0), strikes, meets, voicesRun / secs, peak, (int)FAST, sqrt(e / out.size()));
}
