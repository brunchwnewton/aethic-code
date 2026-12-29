#!/usr/bin/env python3
"""gold_risk_sim.py -- simulation of the comparison design of "Does Capacity Predict Failure?" (gold_risk.tex).

Every number this script produces comes from simulated systems.  No historical data are used.

Usage:  python3 gold_risk_sim.py <truth 1|2|3> <N systems> <r correlation> <replications> <seed> <output file>
        python3 gold_risk_sim.py collect <output files...>      prints the tables of the paper

A system has, for the years t = 1..T:
  capacity            x_t   = g t                       (g log-normal across systems)
  protective scalar   tau_t = exp(y0 + eta t)           (eta normal across systems, correlated r with log g)
  open prerequisite   o_t   = 1 if t <= c, else 0       (c uniform on 0..15)
and fails in year t with probability 1 - exp(-h_t), where the true hazard is one of
  truth 1   h = B sech^2(x) + G sinh^2(x / 3)                         capacity alone
  truth 2   h = B sech^2(x) + G sinh^2(x / tau)                       capacity and protective scalar
  truth 3   h = B sech^2(x (1 - o)) + G sinh^2(x / tau)               and prerequisite timing
with B = 0.08 and G = 0.02 per year.  The analyst sees x, o and a noisy reading of tau (log error 0.2).

Fitted families, by maximum likelihood on a training half:
  F1   B sech^2(s x) + G sinh^2(x / theta)
  F2   B sech^2(s x) + G sinh^2(x / (theta taur^kappa))                taur the noisy reading
  F3   B sech^2(s x (1 - omega o)) + G sinh^2(x / (theta taur^kappa)),  0 <= omega <= 1
  F3b  F2 + delta o                                                     (another form for the timing term)
Held-out score: log-likelihood of each test system.  One family is preferred to a smaller one only if the
paired difference of held-out scores is positive in a one-sided paired t-test.  The rule: from F1, F2 and F3
are each tested at 0.025; if F2 passes, F3 is tested against F2 at 0.05; if F2 fails and F3 passes, F3 is taken.
The purely stepwise rule (each family against the next smaller at 0.05) is recorded beside it.

Note of R1394 (Dec 18 2026), docstring only, no code changed, so the stored cells remain this script's output.  The rule as a table,
with A = F2 over F1 at 0.025, B = F3 over F1 at 0.025, C = F3 over F2 at 0.05:  A pass, C pass -> F3;  A pass, C fail -> F2;
A fail, B pass -> F3;  A fail, B fail -> F1  (B is not consulted when A passes, C not when A fails).  A comparison "passes" when the
one-sided paired t-test on the per-system differences of held-out scores has p strictly below the threshold; if every difference is zero
the larger family is not preferred.  matched_pairs() below is the idealized check of the first draft (true growth rates and true slopes,
from year 1); the check of the paper, with a landmark and with level and slope estimated from the noisy readings, is in gold_risk_pairs.py.
"""
import sys, json, math
import numpy as np
from scipy.optimize import minimize
from scipy import stats

T = 25
B0, G0 = 0.08, 0.02

def simulate(N, truth, r, rng):
    zg = rng.normal(size=N)
    ze = r * zg + math.sqrt(1 - r * r) * rng.normal(size=N)
    g = np.exp(math.log(0.10) + 0.4 * zg)
    eta = 0.03 + 0.04 * ze
    y0 = rng.normal(0.5, 0.3, size=N)
    c = rng.integers(0, 16, size=N)
    t = np.arange(1, T + 1)[None, :]
    x = g[:, None] * t
    tau = np.exp(y0[:, None] + eta[:, None] * t)
    o = (t <= c[:, None]).astype(float)
    if truth == 1:
        h = B0 / np.cosh(x) ** 2 + G0 * np.sinh(np.minimum(x / 3.0, 20)) ** 2
    elif truth == 2:
        h = B0 / np.cosh(x) ** 2 + G0 * np.sinh(np.minimum(x / tau, 20)) ** 2
    else:
        h = B0 / np.cosh(x * (1 - o)) ** 2 + G0 * np.sinh(np.minimum(x / tau, 20)) ** 2
    u = rng.random(size=(N, T))
    fail = u < 1 - np.exp(-h)
    first = np.where(fail.any(axis=1), fail.argmax(axis=1), T)          # index of failing year, or T if none
    atrisk = np.arange(T)[None, :] <= np.minimum(first, T - 1)[:, None]
    d = np.zeros((N, T)); rows = np.arange(N)[first < T]; d[rows, first[first < T]] = 1.0
    taur = tau * np.exp(rng.normal(0, 0.2, size=(N, T)))                 # the analyst's reading
    return dict(x=x, ltaur=np.log(taur), o=o, atrisk=atrisk, d=d, g=g, eta=eta, first=first)

def hazard(p, fam, x, ltaur, o):
    B, s, G, th = np.exp(p[0]), np.exp(p[1]), np.exp(p[2]), np.exp(p[3])
    kappa = p[4] if fam != 'F1' else 0.0
    omega = p[5] if fam == 'F3' else 0.0
    arg = np.minimum(x / th * np.exp(-kappa * ltaur), 20.0)
    h = B / np.cosh(np.minimum(s * x * (1 - omega * o), 50.0)) ** 2 + G * np.sinh(arg) ** 2
    if fam == 'F3b': h = h + np.exp(p[5]) * o
    return np.maximum(h, 1e-12)

def loglik_rows(p, fam, D, idx):
    x, lt, o, ar, d = D['x'][idx], D['ltaur'][idx], D['o'][idx], D['atrisk'][idx], D['d'][idx]
    h = hazard(p, fam, x, lt, o)
    ll = np.where(d > 0, np.log1p(-np.exp(-h)), -h) * ar
    return ll.sum(axis=1)

BOUNDS = {'F1': [(-8, 2), (-3, 3), (-10, 2), (-2, 4)],
          'F2': [(-8, 2), (-3, 3), (-10, 2), (-2, 4), (-1, 3)],
          'F3': [(-8, 2), (-3, 3), (-10, 2), (-2, 4), (-1, 3), (0, 1)],
          'F3b': [(-8, 2), (-3, 3), (-10, 2), (-2, 4), (-1, 3), (-12, 1)]}
STARTS = {'F1': [[math.log(0.08), 0, math.log(0.02), math.log(3.0)], [math.log(0.05), -0.5, math.log(0.05), math.log(1.5)]],
          'F2': [[math.log(0.08), 0, math.log(0.02), 0.0, 1.0], [math.log(0.08), 0, math.log(0.02), math.log(3.0), 0.0]],
          'F3': [[math.log(0.08), 0, math.log(0.02), 0.0, 1.0, 0.5], [math.log(0.08), 0, math.log(0.02), math.log(3.0), 0.0, 0.1],
                 [math.log(0.08), 0, math.log(0.02), 0.0, 1.0, 0.95]],
          'F3b': [[math.log(0.08), 0, math.log(0.02), 0.0, 1.0, math.log(0.01)], [math.log(0.08), 0, math.log(0.02), math.log(3.0), 0.0, math.log(0.03)]]}

def fit(fam, D, idx):
    best = None
    f = lambda p: -loglik_rows(p, fam, D, idx).sum()
    for st in STARTS[fam]:
        res = minimize(f, np.array(st, dtype=float), method='L-BFGS-B', bounds=BOUNDS[fam])
        if best is None or res.fun < best.fun: best = res
    return best.x

def matched_pairs(D, idx):
    """pairs of held-out systems with nearly equal capacity growth and different protective slopes:
    the share of pairs, among those with an ordered outcome, in which the lower-slope member fails first"""
    g, eta, first = D['g'][idx], D['eta'][idx], D['first'][idx]
    order = np.argsort(g); wins = n = 0
    for a, b in zip(order[0::2], order[1::2]):
        if abs(math.log(g[a] / g[b])) > 0.05 or abs(eta[a] - eta[b]) < 0.02: continue
        lo, hi = (a, b) if eta[a] < eta[b] else (b, a)
        if first[lo] == first[hi]: continue
        n += 1; wins += first[lo] < first[hi]
    return wins, n

def one_rep(N, truth, r, rng):
    D = simulate(N, truth, r, rng)
    perm = rng.permutation(N); tr, te = perm[: N // 2], perm[N // 2:]
    out = {}
    scores = {}
    for fam in ('F1', 'F2', 'F3', 'F3b'):
        p = fit(fam, D, tr)
        scores[fam] = loglik_rows(p, fam, D, te)
        out['par_' + fam] = [float(v) for v in p]
        out['score_' + fam] = float(scores[fam].mean())
    def pval(big, small):
        """one-sided p-value of the paired t-test that the larger family scores higher, and the mean and median gain"""
        dlt = scores[big] - scores[small]
        if dlt.std(ddof=1) == 0: return 1.0, 0.0, 0.0
        tstat = dlt.mean() / (dlt.std(ddof=1) / math.sqrt(len(dlt)))
        return float(stats.t.sf(tstat, len(dlt) - 1)), float(dlt.mean()), float(np.median(dlt))
    p21, d21, m21 = pval('F2', 'F1'); p32, d32, m32 = pval('F3', 'F2'); p31, d31, m31 = pval('F3', 'F1'); p3b2, d3b2, m3b2 = pval('F3b', 'F2')
    out.update(p21=p21, p32=p32, p31=p31, p3b2=p3b2, d21=d21, d32=d32, d31=d31, m21=m21, m32=m32, m31=m31)
    # the stepwise rule: each family against the next smaller one at 0.05
    out['chosen_step'] = 'F1' if p21 >= 0.05 else ('F2' if p32 >= 0.05 else 'F3')
    # the rule of the paper: from F1, F2 and F3 are each tested at 0.025; from F2, F3 is tested at 0.05
    if p21 < 0.025: out['chosen'] = 'F3' if p32 < 0.05 else 'F2'
    elif p31 < 0.025: out['chosen'] = 'F3'
    else: out['chosen'] = 'F1'
    out['b3b2'] = bool(p3b2 < 0.05)
    w, n = matched_pairs(D, te); out['mp_w'], out['mp_n'] = int(w), int(n)
    out['fail_share'] = float((D['first'] < T).mean())
    return out

def main():
    if sys.argv[1] == 'collect':
        collect(sys.argv[2:]); return
    truth, N, r, reps, seed, path = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
    rng = np.random.default_rng(seed)
    res = [one_rep(N, truth, r, rng) for _ in range(reps)]
    json.dump(dict(truth=truth, N=N, r=r, reps=reps, seed=seed, res=res), open(path, 'w'))

def collect(paths):
    print('use gold_risk_tables.py')

if __name__ == '__main__':
    main()
