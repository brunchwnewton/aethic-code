#!/usr/bin/env python3
"""check_weight_law.py (a check of Paper III, Subsection sec:a0, December 22, 2026) -- the exponent of the radius measured through the law of galaxies itself.

The law of Paper III, V^2 = b + rays with F3, has l = 3 sqrt(G M_b/(c H0)): weight one, G M_b = A l^2.
(1) What the law, unchanged, gives for the catalog's own statistic: the flat speed as the mean of the last m speeds, and the
    slopes of log M_b against it.
(2) The same law with l = l0 (M_b/M0)^p: p and l0 from the speeds, bootstrap over galaxies; weight one is p = 1/2, and
    G M = A l^(k+1) gives k = 1/p - 1. The kernel stays F3 throughout.

Run:  python3 r520_weight.py     (about half a minute)
"""
import math
import sys

import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import r520_sparc_leaf_fits as M                                                     # noqa: E402
import r520_events_and_rays as ER                                                    # noqa: E402
import r520_one_function as OF                                                       # noqa: E402

CACHE = sys.argv[1] if len(sys.argv) > 1 else __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'cache')   # the folder given to r520_one_function.py as --cache
DATA = __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'data')
B, SEED = 4000, 520
U = np.linspace(math.log(0.08), math.log(12.5), 127)                                 # ln of l over the radius of the law
PS = np.round(np.arange(0.350, 0.8001, 0.005), 3)
FS = np.geomspace(0.6, 1 / 0.6, 41)
LN10 = math.log(10.0)


def three(x, y, idx=None):
    X, Y = (x, y) if idx is None else (x[idx], y[idx])
    dx, dy = X - X.mean(-1, keepdims=True), Y - Y.mean(-1, keepdims=True)
    sxx, syy, sxy = (dx * dx).mean(-1), (dy * dy).mean(-1), (dx * dy).mean(-1)
    return sxy / sxx, syy / sxy, (syy - sxx + np.sqrt((syy - sxx) ** 2 + 4 * sxy ** 2)) / (2 * sxy)


def scan(S, lm, rng, tag, unit):
    """S[g, j]: the score of galaxy g at ln(l/l_law) = U[j]. Least total score over (p, f), with l = f l_law(M0) (M/M0)^p."""
    n, piv = len(lm), lm.mean()
    grid = np.empty((n, len(PS), len(FS)))
    for i in range(n):
        u = np.log(FS)[None, :] + (PS[:, None] - 0.5) * (lm[i] - piv) * LN10
        assert U[0] < u.min() and u.max() < U[-1]
        grid[i] = np.interp(u, U, S[i])
    flat = grid.reshape(n, -1)
    tot = flat.sum(0)
    ip, jf = divmod(int(np.argmin(tot)), len(FS))
    cnt = np.stack([np.bincount(r, minlength=n) for r in rng.integers(0, n, (B, n))]).astype(float)
    bj = np.argmin(cnt @ flat, 1)
    bp = PS[bj // len(FS)]
    lo, hi = np.percentile(bp, [2.5, 97.5])
    ih = int(np.argmin(np.abs(PS - 0.5)))
    half = tot.reshape(len(PS), len(FS))[ih]
    kf = int(np.argmin(half))
    c5 = np.percentile(9 * FS[np.argmin(cnt @ grid[:, ih], 1)] ** 2, [2.5, 97.5])
    print('  %s:' % tag)
    print('      p = %.3f (95%% %.3f to %.3f), k = 1/p - 1 = %.3f (%.3f to %.3f); p > 1/2 in %.1f%% of resamples; constant at 10^%.2f Msun %.2f'
          % (PS[ip], lo, hi, 1 / PS[ip] - 1, 1 / hi - 1, 1 / lo - 1, 100 * np.mean(bp > 0.5), piv, 9 * FS[jf] ** 2))
    print('      score %s at the best (p, l0); %s at p = 1/2 with its best l0 (constant %.2f, 95%% %.2f to %.2f); %s with the law unchanged'
          % (unit(tot[ip * len(FS) + jf]), unit(half[kf]), 9 * FS[kf] ** 2, c5[0], c5[1], unit(float(np.sum([np.interp(0.0, U, s) for s in S])))))
    return PS[ip], FS[jf], piv


def main():
    rng = np.random.default_rng(SEED)
    gals = M.load(DATA)
    KI = M.KernelImg(dict(np.load(CACHE + '/r520_kernel_img.npz')))
    fc = [q for q in gals if q['ntrain'] is not None]
    cal = [q for q in gals if q['calib']]
    nout = sum(q['N'] - q['ntrain'] for q in fc)
    mm, miss = [], []
    for q in cal:
        d, m = min((abs(q['V'][-m:].mean() - q['Vf']), m) for m in range(2, q['N'] + 1))
        mm.append(m); miss.append(d)
    idx = rng.integers(0, len(cal), (B, len(cal)))
    idf = rng.integers(0, len(fc), (B, len(fc)))
    for ups in ER.RATIOS:
        PP = ER.prepare(gals, KI, ups)
        mass = {q['name']: sum(PP[q['name']][2].values()) for q in gals}
        lm = np.log10([mass[q['name']] for q in cal])
        lf = np.log10([mass[q['name']] for q in fc])
        print('stellar ratio %.1f' % ups)
        if ups == 0.5:
            print('  the law as the paper has it: pooled errors outer %.2f, inner %.2f, all %.2f km/s   [paper: 20.92, 25.31, 23.38]' % ER.errors(lambda q: OF.law(q, PP), gals, fc))
            print('  (1) the catalog flat speed is the mean of the last m speeds, m = %d to %d (median %d); largest difference %.3f km/s over %d galaxies'
                  % (min(mm), max(mm), int(np.median(mm)), max(miss), len(cal)))
        lv = np.log10([q['Vf'] for q in cal])
        lw = np.log10([OF.law(q, PP)[-m:].mean() for q, m in zip(cal, mm)])
        for name, v in (('catalog', lv), ('the law, weight one, nothing fitted', lw)):
            e, bs = three(v, lm), three(v, lm, idx)
            print('    %-36s n = %.3f (M on V), %.3f (V on M; 95%% %.3f to %.3f), %.3f (orthogonal)' % ((name,) + e[:2] + tuple(np.percentile(bs[1], [2.5, 97.5])) + e[2:]))
        d = lv - lw
        e, bs = three(lm, d)[0], three(lm, d, idx)[0]
        print('    log10(catalog/law) of the flat speeds: mean %+.4f, SD %.4f dex; slope on log M_b %+.4f (95%% %+.4f to %+.4f)'
              % (d.mean(), d.std(ddof=1), e, *np.percentile(bs, [2.5, 97.5])))
        if ups == 0.5:
            o = np.argsort(lm)
            print('    by quarter of the masses, median log M_b and mean log10(catalog/law) with its error: '
                  + '; '.join('%.2f: %+.3f +- %.3f' % (np.median(lm[c]), d[c].mean(), d[c].std(ddof=1) / math.sqrt(len(c))) for c in np.array_split(o, 4)))
            l9 = np.array([ER.radius(mass[q['name']], 70.0, 9.0) for q in cal])
            tl = np.array([q['R'][-m:].mean() for q, m in zip(cal, mm)]) / l9
            e, bs = three(lm, np.log10(tl))[0], three(lm, np.log10(tl), idx)[0]
            print('    where the flat speed is read: R/l median %.2f, from %.2f to %.2f; slope of log(R/l) on log M_b %+.3f (95%% %+.3f to %+.3f)'
                  % (np.median(tl), tl.min(), tl.max(), e, *np.percentile(bs, [2.5, 97.5])))
            far = 0.25 * (np.log10(M.G * 10 ** lm) + math.log10(ER.C * 70.0 / 1000.0 / 4))
            print('    the law at these radii over its own far speed (G M c H0/4)^(1/4): mean %+.4f dex, slope on log M_b %+.4f' % ((lw - far).mean(), three(lm, lw - far)[0]))
        off = np.array([np.mean(np.log10(OF.law(q, PP)[q['ntrain']:] / q['V'][q['ntrain']:])) for q in fc])
        e, bs = three(lf, off)[0], three(lf, off, idf)[0]
        print('    withheld outer speeds of %d galaxies: mean log10(law/observed) %+.3f; slope on log M_b %+.3f (95%% %+.3f to %+.3f)'
              % (len(fc), off.mean(), e, *np.percentile(bs, [2.5, 97.5])))

        # ------------------------------------------------------------ (2) l = l0 (M/M0)^p in the same law
        def curves(q):
            R, S, Mc, b = PP[q['name']]
            l0 = ER.radius(mass[q['name']], 70.0, 9.0)
            return np.array([np.sqrt(np.clip(b + OF.rays(q['R'], R, S, Mc, l0 * math.exp(u)), 1.0, None)) for u in U])       # speeds floored at 1 km/s

        CV = {q['name']: curves(q) for q in gals if q['calib'] or q['ntrain'] is not None}
        if ups == 0.5:
            print('  (2) the law with l = l0 (M_b/M0)^p, kernel F3, H0 not used: p from %.3f to %.3f by %.3f, %d values of l0, %d resamples of galaxies'
                  % (PS[0], PS[-1], PS[1] - PS[0], len(FS), B))
        S1 = np.array([np.sum((CV[q['name']][:, q['ntrain']:] - q['V'][q['ntrain']:]) ** 2, 1) for q in fc])
        p1, f1, piv = scan(S1, lf, rng, 'withheld outer speeds of %d galaxies, squared km/s, each speed once' % len(fc), lambda t: '%.2f km/s' % math.sqrt(t / nout))
        if ups == 0.5:
            sq = 0.0
            for q in fc:
                R, S, Mc, b = PP[q['name']]
                l = f1 * ER.radius(10 ** piv, 70.0, 9.0) * (mass[q['name']] / 10 ** piv) ** p1
                v = np.sqrt(np.clip(b + OF.rays(q['R'], R, S, Mc, l), 0.0, None))
                sq += float(np.sum((v - q['V'])[q['ntrain']:] ** 2))
            print('      computed directly at that p and l0, without the interpolation: %.2f km/s' % math.sqrt(sq / nout))
        S3 = np.array([np.mean((np.log10(CV[q['name']][:, q['ntrain']:]) - np.log10(q['V'][q['ntrain']:])) ** 2, 1) for q in fc])
        scan(S3, lf, rng, 'withheld outer speeds of %d galaxies, squared dex, each galaxy once' % len(fc), lambda t: '%.4f dex' % math.sqrt(t / len(fc)))
        S2 = np.array([(np.log10(CV[q['name']][:, -m:].mean(1)) - math.log10(q['Vf'])) ** 2 for q, m in zip(cal, mm)])
        scan(S2, lm, rng, 'flat speeds of %d galaxies, squared dex' % len(cal), lambda t: '%.4f dex' % math.sqrt(t / len(cal)))


if __name__ == '__main__':
    main()
