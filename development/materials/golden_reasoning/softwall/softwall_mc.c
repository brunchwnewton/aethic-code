/* softwall_mc.c (R1391, Fable 5.2; revised in R1394, Dec 18 2026: the seed is printed, and since every horizon is read off the
   same paths the program now also prints the paired difference of t^(1/4) F_t between t = 100 and t = 800 with its standard error,
   computed path by path): Monte Carlo consistency check for the soft-wall survival asymptotic.
   Model (sigma = 1): rate mu_t = mu_0 + W_t, credit D_t = D_0 + int_0^t mu_s ds, killing at rate exp(-D_t).
   Estimates F_t = E[exp(-Lambda_t)], Lambda_t = int_0^t exp(-D_s) ds, at t = 25, 50, ..., 800, and prints t^(1/4) F_t
   with its Monte Carlo standard error. The pair (mu, D) is advanced exactly over each step (joint Gaussian increment);
   Lambda is advanced by the trapezoid rule, and a path is dropped once Lambda > 40 (weight below 5e-18).
   Build: gcc -O3 -march=native -o softwall_mc softwall_mc.c -lm
   Run:   ./softwall_mc mu0 D0 npaths seed [h]          (h defaults to 0.02)
   The check is of the conclusion only (a plateau in t^(1/4) F_t); it does not test any step of the proof. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t s[4];
static inline uint64_t rotl(uint64_t x, int k) { return (x << k) | (x >> (64 - k)); }
static inline uint64_t next(void) {
    uint64_t r = rotl(s[1] * 5, 7) * 9, t = s[1] << 17;
    s[2] ^= s[0]; s[3] ^= s[1]; s[1] ^= s[2]; s[0] ^= s[3]; s[2] ^= t; s[3] = rotl(s[3], 45);
    return r;
}
static inline double unif(void) { return ((next() >> 11) + 0.5) * (1.0 / 9007199254740992.0); }
static void seed(uint64_t z) { for (int i = 0; i < 4; i++) { z += 0x9e3779b97f4a7c15ULL; uint64_t x = z;
    x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL; x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL; s[i] = x ^ (x >> 31); } }
int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "usage: softwall_mc mu0 D0 npaths seed [h]\n"); return 1; }
    double mu0 = atof(argv[1]), D0 = atof(argv[2]); long n = atol(argv[3]); seed((uint64_t)atol(argv[4]));
    double h = argc > 5 ? atof(argv[5]) : 0.02;
    const int NT = 6; const double T[6] = {25, 50, 100, 200, 400, 800};
    double sum[6] = {0}, sq[6] = {0}, dsum = 0, dsq = 0, wk[6];
    const double f2 = pow(100.0, 0.25), f5 = pow(800.0, 0.25);
    double sh = sqrt(h), h32 = h * sh, c2 = 1.0 / sqrt(12.0);
    long steps[6]; for (int k = 0; k < NT; k++) steps[k] = (long)floor(T[k] / h + 0.5);
    for (long p = 0; p < n; p++) {
        double mu = mu0, D = D0, L = 0.0, e0 = exp(-D); int k = 0; long i = 0; int dead = 0;
        while (k < NT) {
            if (!dead) {
                double u1 = unif(), u2 = unif(), r = sqrt(-2.0 * log(u1));
                double z1 = r * cos(6.283185307179586 * u2), z2 = r * sin(6.283185307179586 * u2);
                D += mu * h + h32 * (0.5 * z1 + c2 * z2); mu += sh * z1;
                double e1 = exp(-D); L += 0.5 * h * (e0 + e1); e0 = e1;
                if (L > 40.0) dead = 1;
            }
            i++;
            if (i == steps[k]) { double w = dead ? 0.0 : exp(-L); sum[k] += w; sq[k] += w * w; wk[k] = w; k++; }
            if (dead) { while (k < NT) { wk[k] = 0.0; k++; } }
        }
        { double dd = f5 * wk[5] - f2 * wk[2]; dsum += dd; dsq += dd * dd; }
    }
    printf("start (mu0, D0) = (%g, %g), paths %ld, step %g, seed %s\n", mu0, D0, n, h, argv[4]);
    for (int k = 0; k < NT; k++) {
        double m = sum[k] / n, v = sq[k] / n - m * m, se = sqrt(v / n), f = pow(T[k], 0.25);
        printf("t = %4.0f   F_t = %.5f (se %.5f)   t^(1/4) F_t = %.4f (se %.4f)\n", T[k], m, se, f * m, f * se);
    }
    { double dm = dsum / n, dv = dsq / n - dm * dm;
      printf("paired, same paths: 800^(1/4) F_800 - 100^(1/4) F_100 = %+.4f (se %.4f)\n", dm, sqrt(dv / n)); }
    return 0;
}
