/* hh.c — a crowd of Hodgkin-Huxley neurons, coupled the way Action Potential couples
   its Stage-4 crowd: every neuron's current gets K x (the share of the crowd on its
   sodium upstroke one sample ago).  The squid axon of Hodgkin & Huxley (1952), modern
   sign convention (rest about -65 mV), gating rates scaled by temperature with Q10 = 3.

   Each neuron's own rate is set the plugin's way, fbase x (1 + spread x jitter(i)), and
   turned into a steady current through the neuron's own f-I curve, measured at start.
   A locked crowd plays its fastest member, so the spread is anchored to the top one.

   usage: hh secs sr N temp_C f0 spread K [table]
   writes float32 frames to stdout: y (the crowd's mean voltage, -80..+50 mV as -1..1),
   then one 0/1 upstroke-onset flag per neuron.  With 'table' it prints the f-I curve. */
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define SUB 4
static double PHI;
static double fract(double x) { return x - floor(x); }
static double jitter(int i) { return fract(sin(i * 12.9898 + 78.233) * 43758.5453) * 2.0 - 1.0; }

typedef struct { double V, m, h, n; } HH;

static void rates(double V, double *am, double *bm, double *ah, double *bh, double *an, double *bn) {
    double u = V + 65.0;
    *am = (fabs(25.0 - u) < 1e-7) ? 1.0 : 0.1 * (25.0 - u) / (exp((25.0 - u) / 10.0) - 1.0);
    *bm = 4.0 * exp(-u / 18.0);
    *ah = 0.07 * exp(-u / 20.0);
    *bh = 1.0 / (exp((30.0 - u) / 10.0) + 1.0);
    *an = (fabs(10.0 - u) < 1e-7) ? 0.1 : 0.01 * (10.0 - u) / (exp((10.0 - u) / 10.0) - 1.0);
    *bn = 0.125 * exp(-u / 80.0);
    *am *= PHI; *bm *= PHI; *ah *= PHI; *bh *= PHI; *an *= PHI; *bn *= PHI;
}

static void rest(HH *c) {
    double am, bm, ah, bh, an, bn; c->V = -65.0; rates(c->V, &am, &bm, &ah, &bh, &an, &bn);
    c->m = am / (am + bm); c->h = ah / (ah + bh); c->n = an / (an + bn);
}

/* one step of dt ms: exponential (Rush-Larsen) gates, Euler voltage */
static void step(HH *c, double I, double dt) {
    double am, bm, ah, bh, an, bn; rates(c->V, &am, &bm, &ah, &bh, &an, &bn);
    double tm = 1.0 / (am + bm), th = 1.0 / (ah + bh), tn = 1.0 / (an + bn);
    c->m = am * tm + (c->m - am * tm) * exp(-dt / tm);
    c->h = ah * th + (c->h - ah * th) * exp(-dt / th);
    c->n = an * tn + (c->n - an * tn) * exp(-dt / tn);
    double m3 = c->m * c->m * c->m, n4 = c->n * c->n * c->n * c->n;
    double Iion = 120.0 * m3 * c->h * (c->V - 50.0) + 36.0 * n4 * (c->V + 77.0) + 0.3 * (c->V + 54.387);
    c->V += dt * (I - Iion);
}

/* firing rate (Hz) for a steady current, measured after a settle */
static double rate_for(double I, double sr) {
    HH c; rest(&c); double dt = 1000.0 / sr / SUB; int n = (int)(1.2 * sr), cnt = 0; long first = -1, last = -1;
    double prev = c.V;
    for (int s = 0; s < n; s++) {
        for (int k = 0; k < SUB; k++) step(&c, I, dt);
        if (prev < -20.0 && c.V >= -20.0 && s > 0.2 * sr) { if (first < 0) first = s; last = s; cnt++; }
        prev = c.V;
    }
    return cnt > 2 ? (cnt - 1) * sr / (double)(last - first) : 0.0;
}

#define NT 400
static double TI[NT], TF[NT];
static void table(double sr) { for (int k = 0; k < NT; k++) { TI[k] = 0.5 * k; TF[k] = rate_for(TI[k], sr); } }
/* current for a rate, on the rising branch above the onset; -1 when out of reach */
static double current_for(double f) {
    for (int k = 1; k < NT; k++)
        if (TF[k - 1] > 0 && TF[k] >= f && TF[k - 1] <= f)
            return TI[k - 1] + (TI[k] - TI[k - 1]) * (f - TF[k - 1]) / (TF[k] - TF[k - 1] + 1e-12);
    return -1.0;
}

int main(int argc, char **argv) {
    if (argc < 8) { fprintf(stderr, "usage: hh secs sr N temp f0 spread K [table]\n"); return 1; }
    double secs = atof(argv[1]), sr = atof(argv[2]), T = atof(argv[4]), f0 = atof(argv[5]);
    double spread = atof(argv[6]), K = atof(argv[7]); int N = atoi(argv[3]);
    PHI = pow(3.0, (T - 6.3) / 10.0);
    table(sr);
    if (argc > 8 && !strcmp(argv[8], "table")) {
        for (int k = 0; k < NT; k++) printf("%g %g\n", TI[k], TF[k]); return 0;
    }
    double top = -2; for (int i = 0; i < N; i++) if (jitter(i) > top) top = jitter(i);
    if (N == 1) top = 0;
    double fbase = f0 / (1.0 + spread * top);
    HH *c = calloc(N, sizeof(HH)); double *I = calloc(N, sizeof(double)); double *pv = calloc(N, sizeof(double));
    for (int i = 0; i < N; i++) {
        double f = fbase * (1.0 + spread * (N == 1 ? 0 : jitter(i)));
        I[i] = current_for(f);
        if (I[i] < 0) { fprintf(stderr, "rate %.1f Hz out of the neuron's reach at %.1f C\n", f, T); return 2; }
        rest(&c[i]);
        /* start each neuron somewhere in its cycle: run it a golden-ratio share of a period */
        int pre = (int)(fract(0.5 + i * 0.8191725133961645) * sr / f) + (int)(0.05 * sr);
        double dt = 1000.0 / sr / SUB;
        for (int s = 0; s < pre; s++) for (int k = 0; k < SUB; k++) step(&c[i], I[i], dt);
        pv[i] = c[i].V;
    }
    long n = (long)(secs * sr); double dt = 1000.0 / sr / SUB, mf = 0.0;
    float *row = malloc((N + 1) * sizeof(float));
    for (long s = 0; s < n; s++) {
        double sum = 0; int up = 0;
        for (int i = 0; i < N; i++) {
            double Ii = I[i] + K * mf;
            for (int k = 0; k < SUB; k++) step(&c[i], Ii, dt);
            double V = c[i].V;
            if (V > -40.0 && V > pv[i]) up++;
            row[1 + i] = (pv[i] < -20.0 && V >= -20.0) ? 1.0f : 0.0f;
            pv[i] = V;
            sum += (V + 15.0) / 65.0;
        }
        mf = (double)up / N;
        row[0] = (float)(sum / N);
        fwrite(row, sizeof(float), N + 1, stdout);
    }
    return 0;
}
