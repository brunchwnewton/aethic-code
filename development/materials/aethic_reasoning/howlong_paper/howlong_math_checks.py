#!/usr/bin/env python3
"""howlong_math_checks.py -- checks for "Consecutive Successes Under Restart" (howlong_math.tex).

Requires numpy and scipy.  Runs in a few seconds.  With a file name as argument it also writes the rows of
the table of Section 6.  Exact rational arithmetic where a formula is exact.

  1  expected trials for n consecutive successes: closed form against the linear recurrence
  2  heterogeneous stages: closed forms for trials and for time against the recurrence; the ordering example
  3  the scaling function at the crossover, and the two quoted crossover scores
  4  the finite-horizon bound P(T <= H) <= H / E[T], against the exact law from the transient generator
  5  bounded rollback: linear above the threshold r/(1+r), exponential below it, quadratic at it
  6  permanent checkpoints: the block formula against the Markov chain, in six layouts (the smallest
     interleaved one gives 4, not 6), and against simulation
  7  the limit of fine steps and the gamma realization at fractional depth
  8  dispersion of the log completion rate across a log-normal population
  9  the shift of the expected record when the population is enlarged K-fold, from independent samples
     at each of the two sizes and at several sizes: the difference of expected maxima for a Gaussian trait
     (reported relative to the expected maximum), the difference of expected log maxima for a log-normal
     trait (attenuating) and for a Pareto one (exactly (H_KN - H_N)/alpha, with limit ln K/alpha);
     standard errors; the realized increment of a nested sample is zero with probability 1/K
"""
import math, itertools, sys
from fractions import Fraction as F
import numpy as np
from scipy.linalg import expm
from scipy import stats
from scipy.special import digamma

rng = np.random.default_rng(20261218)
ok_all = True
def check(name, cond):
    global ok_all
    ok_all = ok_all and bool(cond)
    print(('PASS  ' if cond else 'FAIL  ') + name)

def solve_exact(A, b):
    """Gaussian elimination over the rationals"""
    n = len(A); M = [row[:] + [bb] for row, bb in zip(A, b)]
    for c in range(n):
        piv = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[piv] = M[piv], M[c]
        pv = M[c][c]; M[c] = [v / pv for v in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c]; M[r] = [vr - f * vc for vr, vc in zip(M[r], M[c])]
    return [M[r][n] for r in range(n)]

def chain_expected(ps, cost=None, reset=None):
    """expected total cost from stage 0 of the chain on stages 0..n-1: at stage j pay cost[j], move to j+1
    with probability ps[j], otherwise to reset(j) (default 0); stage n is absorbing"""
    n = len(ps); cost = cost or [F(1)] * n; reset = reset or (lambda j: 0)
    A = [[F(0)] * n for _ in range(n)]; b = [F(0)] * n
    for j in range(n):
        A[j][j] += 1; b[j] = cost[j]
        if j + 1 < n: A[j][j + 1] -= ps[j]
        A[j][reset(j)] -= (1 - ps[j])
    return solve_exact(A, b)[0]

print('1. Homogeneous stages')
g = True
for n in (1, 2, 3, 5, 8, 13):
    for p in (F(1, 20), F(1, 3), F(1, 2), F(9, 10), F(99, 100)):
        closed = (p ** (-n) - 1) / (1 - p)
        g &= closed == chain_expected([p] * n) == sum(p ** (-j) for j in range(1, n + 1))
check('E[M_n] = (p^-n - 1)/(1 - p) = sum_j p^-j, 30 cases in exact arithmetic', g)
check('the example p0 = 0.05, n = 8: about 2.7e10 trials at s = 1, 94.5 at s = 20 and 9.9 at s = 60',
      abs(float((F(1, 20) ** -8 - 1) / (1 - F(1, 20))) / 2.7e10 - 1) < 0.01 and
      abs(((1 - 0.95 ** 20) ** -8 - 1) / (0.95 ** 20) - 94.46) < 0.05 and
      abs(((1 - 0.95 ** 60) ** -8 - 1) / (0.95 ** 60) - 9.95) < 0.05)

print('2. Heterogeneous stages')
g = True
for trial in range(200):
    n = int(rng.integers(1, 8))
    ps = [F(int(rng.integers(1, 20)), 20) for _ in range(n)]
    lam = [F(int(rng.integers(1, 9)), int(rng.integers(1, 9))) for _ in range(n)]
    closed_trials = sum(math.prod(1 / ps[k] for k in range(j, n)) for j in range(n))
    closed_time = sum(1 / (lam[j] * math.prod(ps[k] for k in range(j, n))) for j in range(n))
    g &= closed_trials == chain_expected(ps)
    g &= closed_time == chain_expected(ps, cost=[1 / l for l in lam])
    first = math.prod(1 / p for p in ps)
    g &= first <= closed_trials <= n * first
check('E_0 = sum_j prod_{k>=j} 1/p_k and the time formula with stage rates, 200 random cases; the stated bounds hold', g)
g = True
for n in (2, 5, 11):
    hard_first = [F(1, n)] + [F(1)] * (n - 1); hard_last = [F(1)] * (n - 1) + [F(1, n)]
    g &= chain_expected(hard_first) == 2 * n - 1 and chain_expected(hard_last) == n * n
check('one stage of probability 1/n among certain ones: 2n - 1 when first, n^2 when last', g)

print('3. The crossover')
a = -math.log(1 - 0.1455)
check('p0 = 0.1455, n = 7700: single-step point 1/a = 6.4, crossover ln(n)/a = 56.9',
      abs(1 / a - 6.36) < 0.01 and abs(math.log(7700) / a - 56.9) < 0.06)
g = True
for n in (10**4, 10**6, 10**8):                     # added in R1394: below the crossover the growth need not be exponential
    e = math.log(n) / n                               # failure probability at s = (ln n - ln ln n)/a, where x = ln n
    g &= abs(math.expm1(-n * math.log1p(-e)) / e / (n * n / math.log(n)) - 1) < 3 / math.log(n)
check('along s = (ln n - ln ln n)/a, where x = ln n, E[M_n] ~ n^2 / ln n: a power of the depth, not an exponential', g)
n_ = 10**10; lr = -n_ * math.log1p(-n_**-0.5) - n_**0.5     # log of overhead / F(n^(1/2)), both exponentially large
check('at alpha = 1/2 the overhead is e^(1/2) times F(n^(1/2)) in the limit (log of the ratio %.6f at n = 1e10)' % lr, abs(lr - 0.5) < 1e-4)
def exact_ratio(p0, s, n):
    p1 = p0; ps = 1 - (1 - p0)**s
    return ((p1**-n - 1) / (1 - p1)) / ((ps**-n - 1) / (1 - ps))
check('amplification at depth 10 and score 5: exact ratio %.2e at p0 = 0.01 and %.2e at p0 = 0.1455, against 5^10 = %.2e' % (exact_ratio(0.01, 5, 10), exact_ratio(0.1455, 5, 10), 5**10),
      abs(exact_ratio(0.01, 5, 10) / 7.7e6 - 1) < 0.02 and abs(exact_ratio(0.1455, 5, 10) / 2.9e5 - 1) < 0.02)
r_ = [(1 - (1 - 0.5)**s_) / (0.5 * s_) for s_ in (1e-2, 1e-4, 1e-6)]
check('the link at small scores has slope a = -ln(1 - p0), not p0: at p0 = 1/2 the ratio p(s)/(p0 s) tends to 2 ln 2 = %.4f' % (2 * math.log(2)), abs(r_[2] - 2 * math.log(2)) < 1e-5)
xcal = 7700 * math.exp(-a * 47.7)
check('at the calibrated score s = 47.7: x = n e^(-as) = 4.26 and the overhead F(x) = 16.4 (F(4.26) = 16.39, unrounded 16.36)',
      abs(xcal - 4.26) < 0.005 and round(math.expm1(4.26) / 4.26, 1) == 16.4 and abs(math.expm1(xcal) / xcal - 16.36) < 0.01)
g = True; worst = 0.0
for c in (-2.0, -1.0, 0.0, 1.0, 3.0):
    x = math.exp(-c); Fx = math.expm1(x) / x
    for n in (10 ** 4, 10 ** 6, 10 ** 8):
        eps = x / n
        ratio = math.expm1(-n * math.log1p(-eps)) / (n * eps)
        worst = max(worst, abs(ratio / Fx - 1) * n)
        g &= abs(ratio / Fx - 1) < 60.0 / n
check('E[M_n]/n -> F(e^-c) = (e^x - 1)/x at s = (ln n + c)/a, relative error O(1/n) (n up to 1e8)', g)
al_ok = True
for alpha, want in ((1.5, 'one'), (0.7, 'inf')):
    vals = [math.expm1(-n * math.log1p(-n ** -alpha)) / n ** (1 - alpha) for n in (10 ** 3, 10 ** 5, 10 ** 7)]
    al_ok &= (abs(vals[-1] - 1) < 1e-3) if want == 'one' else (vals[0] < vals[1] < vals[2] and vals[2] > 1e40)
check('along s = alpha ln(n)/a the overhead tends to 1 for alpha > 1 and diverges for alpha < 1', al_ok)

print('4. The finite-horizon bound')
g = True
for n, p, lam in ((3, 0.5, 1.0), (5, 0.8, 2.0), (4, 0.3, 1.0), (8, 0.95, 1.0), (2, 0.1, 3.0)):
    Q = np.zeros((n, n))
    for j in range(n):
        Q[j, j] -= lam
        if j + 1 < n: Q[j, j + 1] += lam * p
        Q[j, 0] += lam * (1 - p)
    ET = (p ** -n - 1) / (1 - p) / lam
    for H in np.linspace(0.05, 3.0, 12) * ET:
        surv = (expm(Q * H) @ np.ones(n))[0]
        g &= (1 - surv) <= H / ET + 1e-12
        if n == 8: g &= True
check('P(T_n <= H) <= H / E[T_n] for 5 chains and 12 horizons each, from the matrix exponential', g)

print('5. Bounded rollback')
def rollback_expected(n, p, r):
    return chain_expected([p] * n, reset=lambda j: max(0, j - r))
g = True
for r in (1, 2):
    thr = F(r, r + 1)
    above = [rollback_expected(n, thr + F(1, 10), r) for n in (20, 40, 80)]
    below = [rollback_expected(n, thr - F(1, 10), r) for n in (20, 40, 80)]
    at = [rollback_expected(n, thr, r) for n in (20, 40, 80)]
    g &= abs(float(above[2] / above[1]) - 2) < 0.1                      # linear: doubling n doubles the mean
    g &= float(below[2] / below[1]) > 50 and abs(math.log(float(below[2] / below[1])) / math.log(float(below[1] / below[0])) - 2) < 0.2
    g &= abs(float(at[2] / at[1]) - 4) < 0.25                           # quadratic at the threshold
check('rollback of r = 1, 2 stages: linear above p = r/(1+r), exponential below, quadratic at it', g)

print('6. Permanent checkpoints')
def checkpoint_expected(kinds, ps, lam):
    """kinds[j] in 'D','P'.  A derivation failure returns to the first stage of its block; a primitive
    failure repeats the primitive.  Only derivation trials are timed."""
    n = len(kinds)
    def reset(j):
        if kinds[j] == 'P': return j
        k = j
        while k > 0 and kinds[k - 1] == 'D': k -= 1
        return k
    cost = [(1 / lam[j] if kinds[j] == 'D' else F(0)) for j in range(n)]
    return chain_expected(ps, cost=cost, reset=reset)
def block_formula(kinds, ps, lam):
    tot = F(0); j = 0; n = len(kinds)
    while j < n:
        if kinds[j] == 'P': j += 1; continue
        k = j
        while k < n and kinds[k] == 'D': k += 1
        for i in range(j, k):
            tot += 1 / (lam[i] * math.prod(ps[m] for m in range(i, k)))
        j = k
    return tot
half = F(1, 2)
check('derivation, primitive, derivation at probability 1/2 and unit rate: 4 (a product over all later derivations would give 6)',
      checkpoint_expected('DPD', [half] * 3, [F(1)] * 3) == 4 == block_formula('DPD', [half] * 3, [F(1)] * 3)
      and 1 / (half * half) + 1 / half == 6)
g = True
layouts = ['DDDD', 'PPDDD', 'DDPDD', 'DPDPDDPD', 'PDDPDDD', 'DDDDDP']
for kinds in layouts:
    for trial in range(40):
        n = len(kinds)
        ps = [F(int(rng.integers(1, 20)), 20) for _ in range(n)]
        lam = [F(int(rng.integers(1, 6)), int(rng.integers(1, 6))) for _ in range(n)]
        g &= checkpoint_expected(kinds, ps, lam) == block_formula(kinds, ps, lam)
check('no checkpoint, a primitive prefix, an interleaved checkpoint and several checkpoints: block formula = chain, 240 random cases', g)
def simulate_checkpoint(kinds, ps, reps):
    n = len(kinds); tot = 0
    for _ in range(reps):
        j = 0; start = 0; t = 0
        while j < n:
            if kinds[j] == 'P':
                if rng.random() < ps[j]: j += 1; start = j
                continue
            t += 1
            if rng.random() < ps[j]: j += 1
            else: j = start
        tot += t
    return tot / reps
sim = simulate_checkpoint('DDPDD', [0.5, 0.6, 0.3, 0.7, 0.4], 200000)
exact = float(block_formula('DDPDD', [F(1, 2), F(3, 5), F(3, 10), F(7, 10), F(2, 5)], [F(1)] * 5))
check('simulation of the layout DDPDD: %.3f against %.3f' % (sim, exact), abs(sim / exact - 1) < 0.01)
g = True
for n in (16, 100, 1000, 12345):
    best = min(k + math.ceil(n / k) for k in range(1, n + 1))
    g &= best >= 2 * math.sqrt(n) - 1e-9 and best <= 2 * math.sqrt(n) + 2
check('k principles then chains of length ceil(n/k): the critical path k + ceil(n/k) is at least 2 sqrt(n)', g)

print('7. Fine steps and fractional depth')
g = True
for r_, tau in ((0.5, 3.0), (2.0, 1.0), (0.1, 10.0)):
    limit = math.expm1(r_ * tau) / r_
    prev = None
    for lam in (10.0, 100.0, 1000.0, 10000.0):
        n = round(lam * tau); p = 1 - r_ / lam
        val = math.expm1(-n * math.log(p)) / (lam * (1 - p))
        err = abs(val / limit - 1)
        g &= (prev is None or err < prev); prev = err
    g &= prev < 2e-3
check('n = lambda tau, p = 1 - r/lambda, lambda -> infinity: E[T_n] -> (e^{r tau} - 1)/r', g)
lam, p, nu = 2.0, 0.8, 2.5
r_ = lam * (1 - p); reps = 200000; tot = 0.0
S = rng.gamma(nu, 1 / (lam * p), size=4 * reps); Rr = rng.exponential(1 / r_, size=4 * reps); i = 0
for _ in range(reps):
    t = 0.0
    while True:
        s_, f_ = S[i], Rr[i]; i += 1
        if s_ < f_: t += s_; break
        t += f_
        if i >= len(S): S = rng.gamma(nu, 1 / (lam * p), size=4 * reps); Rr = rng.exponential(1 / r_, size=4 * reps); i = 0
    tot += t
closed = (p ** -nu - 1) / (lam * (1 - p))
check('gamma realization at depth 2.5: simulated mean %.4f against (p^-nu - 1)/(lambda(1-p)) = %.4f' % (tot / reps, closed), abs(tot / reps / closed - 1) < 0.01)

print('8. Dispersion of the log rate')
g = True
for n, sigma, p0 in ((5, 0.3, 1e-4), (20, 0.2, 1e-5), (50, 0.1, 1e-5)):
    s = np.exp(rng.normal(0, sigma, size=200000))
    pt = -np.expm1(s * math.log1p(-p0))
    lnR = -(np.log(np.expm1(-n * np.log(pt))) - np.log1p(-pt))
    g &= abs(lnR.std() / (n * sigma) - 1) < 0.01
check('sd of ln R across a log-normal population equals n sigma in the low-score regime (three cases, within 1%)', g)
n, sigma, p0 = 400, 0.05, 0.3                         # added in R1394: a p0 that is not small, scores scaled into the low-score regime
rs8 = np.random.default_rng(1394)                      # its own generator, so that the table of section 9 is reproduced unchanged
a_ = -math.log(1 - p0); s = 1e-4 * np.exp(rs8.normal(0, sigma, size=200000))
pt = -np.expm1(-a_ * s); lnR = n * np.log(pt) + np.log1p(-pt) - np.log1p(-pt ** n)     # ln of (1-p) p^n / (1-p^n), in logs to avoid overflow
int_a = n * math.log(a_) + n * math.log(1e-4); int_p0 = n * math.log(p0) + n * math.log(1e-4)
check('intercept of ln R: mean %.2f against n ln a + n ln(scale) = %.2f; with p0 for a it would be %.2f, off by n ln(a/p0) = %.1f' % (lnR.mean(), int_a, int_p0, n * math.log(a_ / p0)),
      abs(lnR.mean() - int_a) < 0.05 and abs(lnR.mean() - int_p0) > 50 and abs(lnR.std() / (n * sigma) - 1) < 0.01)

print('9. The record and the size of the population')
def max_upper_tail(N, size):
    """upper-tail probability at the maximum of N independent draws: 1 - U^(1/N)"""
    return -np.expm1(np.log(rng.random(size)) / N)
K, sigma, alpha_p, reps = 10.0, 0.6, 2.5, 400000
Ns = [10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6, 10 ** 7, 10 ** 8]
zmax = lambda N: math.sqrt(2 * math.log(N)) - (math.log(math.log(N)) + math.log(4 * math.pi)) / (2 * math.sqrt(2 * math.log(N)))
rows = []; ses = []; par_exact = []
for N in Ns:
    zN = stats.norm.isf(max_upper_tail(N, reps)); zKN = stats.norm.isf(max_upper_tail(K * N, reps))
    d_ln = sigma * (zKN.mean() - zN.mean())                          # log-normal trait: overshoot in log space
    lnP_N = -np.log(max_upper_tail(N, reps)) / alpha_p; lnP_KN = -np.log(max_upper_tail(K * N, reps)) / alpha_p
    d_par = lnP_KN.mean() - lnP_N.mean()                             # Pareto trait: overshoot in log space
    mu_g, sd_g = 100.0, 15.0                                         # Gaussian trait, original scale
    add = sd_g * (zKN.mean() - zN.mean()); level = mu_g + sd_g * zN.mean()
    rows.append((N, d_ln, sigma * (zmax(K * N) - zmax(N)), sigma * math.log(K) / math.sqrt(2 * math.log(N)), d_par, add, add / level))
    se_ln = sigma * math.sqrt(zKN.var() / reps + zN.var() / reps); se_par = math.sqrt(lnP_KN.var() / reps + lnP_N.var() / reps)
    se_rel = (sd_g / level) * math.sqrt(zKN.var() / reps + (1 + add / level) ** 2 * zN.var() / reps)
    ses.append((se_ln, se_par, se_rel)); par_exact.append(float(digamma(K * N + 1) - digamma(N + 1)) / alpha_p)
print('      N      log-normal: simulated  from z_max  leading order |  Pareto: simulated (ln K / alpha = %.4f) | Gaussian: additive, relative' % (math.log(K) / alpha_p))
for row in rows: print('  %8.0e        %.4f        %.4f      %.4f      |      %.4f                          |   %.3f    %.4f' % row)
ln_sim = np.array([r[1] for r in rows]); ln_pred = np.array([r[2] for r in rows]); ln_lead = np.array([r[3] for r in rows])
par = np.array([r[4] for r in rows])
check('log-normal: the log overshoot falls with N and follows sigma (z_max(KN) - z_max(N)) within 3%',
      np.all(np.diff(ln_sim) < 0) and np.abs(ln_sim / ln_pred - 1).max() < 0.03)
check('log-normal: the leading order sigma ln K / sqrt(2 ln N) is within 15% over this range', np.abs(ln_sim / ln_lead - 1).max() < 0.15)
check('Pareto: the log overshoot is ln K / alpha at every N, within 1%', np.abs(par / (math.log(K) / alpha_p) - 1).max() < 0.01)
# added in R1394: the statistic is a difference of expected (log) maxima from independent samples at the two sizes; exact Pareto form
Hn = lambda N: sum(F(1, j) for j in range(1, N + 1))
check('exact Pareto: E ln X_(KN) - E ln X_(N) = (H_KN - H_N)/alpha, equal to %.6f at N = 1 and %.6f at N = 1000, with limit ln K/alpha = %.6f'
      % (float(Hn(10) - Hn(1)) / alpha_p, par_exact[0], math.log(K) / alpha_p),
      abs(float(Hn(10) - Hn(1)) / alpha_p - 0.771587) < 1e-6 and abs(par_exact[0] - 0.920854) < 1e-6)
check('Pareto: simulated values within 3 standard errors of the exact form at every N (standard errors about %.4f)' % max(x[1] for x in ses),
      all(abs(r[4] - pe) < 3 * se[1] for r, pe, se in zip(rows, par_exact, ses)))
a_match = 6.29                                         # added in R1394: the Pareto index ln K / 0.366 that matches the log-normal shift at N = 1e3
v3 = float(digamma(K * 1e3 + 1) - digamma(1e3 + 1)) / a_match; v8 = float(digamma(K * 1e8 + 1) - digamma(1e8 + 1)) / a_match
check('two calibrations agreeing at one size: log-normal %.3f at N = 1e3 and %.3f at 1e8; Pareto with alpha = ln K / 0.366 = %.2f gives %.3f and %.3f' % (rows[0][1], rows[-1][1], math.log(K) / 0.366, v3, v8),
      abs(math.log(K) / 0.366 - a_match) < 0.005 and abs(v3 - 0.366) < 5e-4 and abs(v8 - 0.366) < 5e-4 and abs(rows[0][1] - 0.366) < 1e-3 and abs(rows[-1][1] - 0.229) < 1e-3)
print('      standard errors: log-normal column at most %.4f, Pareto column at most %.4f, Gaussian relative column at most %.5f' % (max(x[0] for x in ses), max(x[1] for x in ses), max(x[2] for x in ses)))
m_ = np.random.default_rng(1395).random((200000, 20)); first = m_[:, :2].max(axis=1); alln = m_.max(axis=1)
check('nested samples (N = 2 inside KN = 20): the realized increment is zero in %.4f of cases, against 1/K = 0.1' % np.mean(first == alln), abs(np.mean(first == alln) - 0.1) < 0.003)
x_ = 1 / np.sqrt(2 * np.log(np.array(Ns, dtype=float)))
slope_ln = np.polyfit(x_, ln_sim, 1)[0]; slope_par = np.polyfit(x_, par, 1)[0]
check('regression of the log overshoot on 1/sqrt(2 ln N): slope %.2f for the log-normal (sigma ln K = %.2f), %.3f for the Pareto' % (slope_ln, sigma * math.log(K), slope_par),
      abs(slope_ln / (sigma * math.log(K)) - 1) < 0.25 and abs(slope_par) < 0.05)
rel = np.array([r[6] for r in rows])
if len(sys.argv) > 1:                                   # optional: write the rows of the paper's table
    with open(sys.argv[1], 'w') as fh:
        for N, d_ln, d_z, d_lead, d_par, add, relv in rows:
            fh.write('$10^{%d}$ & %.3f & %.3f & %.3f & %.3f & %.4f \\\\\n' % (round(math.log10(N)), d_ln, d_z, d_lead, d_par, relv))
check('Gaussian: the overshoot relative to the level falls as the level rises', np.all(np.diff(rel) < 0))

# added after the review of December 28, 2026: the small-score form of the step probability inside the power
p0_, s_, n_ = 0.01, 0.5, 500
q_ = -math.expm1(s_ * math.log1p(-p0_)); lnmean_ = -n_ * math.log(q_) + math.log1p(-q_ ** n_) - math.log1p(-q_)
over_ = math.exp(-n_ * math.log(s_ * p0_) - lnmean_)
check('low scores: at p0 = 0.01, s = 1/2, n = 500 the step error is %.2f percent and (s p0)^(-n) overstates the mean number of trials by a factor of %.2f' % (100 * (q_ / (s_ * p0_) - 1), over_),
      abs(over_ - 3.49) < 0.005)

print()
print('ALL CHECKS PASSED' if ok_all else 'SOME CHECK FAILED')
