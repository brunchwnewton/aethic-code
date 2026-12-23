#!/usr/bin/env python3
"""check_weight_family.py (a check of Paper III, Subsection sec:a0, December 22, 2026) -- the weight measured with a law that is one function for every k.

For the kernel of weight k the phase average at the ray angle d is  -P_(k/2)(-cos 2d)/sin(k pi/2)  (k = 1: the paper's
-P_(1/2)(-cos 2d)).  The law of galaxies with this kernel in the rays and with the radius of the same weight,
    V^2 = b + rays_k,      G M_b = A l^(k+1),   l = l0 (M_b/M0)^(1/(k+1)),
is the family in which kernel and scaling stay one function on R^4.  k = 1 is the law of Paper III.  One constant l0 for each k.
k and l0 from the withheld outer speeds and from the flat speeds, bootstrap over galaxies.

Run:  python3 r520_weight_family.py     (about three minutes)
"""
import math
import sys

import numpy as np
from scipy import integrate
from scipy.special import lpmv

sys.dont_write_bytecode = True
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import r520_sparc_leaf_fits as M                                                     # noqa: E402
import r520_events_and_rays as ER                                                    # noqa: E402
import r520_one_function as OF                                                       # noqa: E402

CACHE = sys.argv[1] if len(sys.argv) > 1 else __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'cache')   # the folder given to r520_one_function.py as --cache
DATA = __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'data')
B, SEED = 4000, 520
KS = np.round(np.arange(0.50, 1.6001, 0.05), 2)
CS = np.geomspace(0.5, 2.0, 25)
PI = math.pi
P_HALF = OF.P


def far(k):
    """Plateau of the rays of weight k for a compact galaxy, in G M/l: k(k+2)/(2 sin(k pi/2)); 3/2 at k = 1, 2/pi at k = 0."""
    return k * (k + 2) / (2 * math.sin(k * PI / 2))


def rays_k(at, R, S, Mc, l, k):
    """The rays of Paper III with the Legendre functions of degree k/2 in place of 1/2, normalized to the same pole."""
    nu = k / 2.0
    OF.P = lambda x: lpmv(0, nu, np.clip(x, -1 + 1e-12, 1.0))
    try:
        return OF.rays(at, R, S, Mc, l) / math.sin(nu * PI)
    finally:
        OF.P = P_HALF


def kernel(chi, k):
    w = k + 1.0
    return np.cos(w * (chi - PI / 2)) / (math.cos(w * PI / 2) * np.sin(chi))


def main():
    rng = np.random.default_rng(SEED)
    print('1. the phase average of the kernel of weight k against -P_(k/2)(-cos 2d)/sin(k pi/2)')
    worst = 0.0
    for k in (0.6, 1.0, 1.4):
        for d in (0.3, 0.9, 1.4):
            num = integrate.quad(lambda th: float(kernel(math.acos(math.cos(d) * math.cos(th)), k)), 0, PI / 2, epsabs=1e-12, epsrel=1e-12)[0] * 2 / PI
            ana = -float(lpmv(0, k / 2, -math.cos(2 * d))) / math.sin(k * PI / 2)
            worst = max(worst, abs(num - ana))
            print('   k = %.1f, d = %.1f: %.8f against %.8f' % (k, d, num, ana))
    print('   largest difference %.1e' % worst)

    gals = M.load(DATA)
    KI = M.KernelImg(dict(np.load(CACHE + '/r520_kernel_img.npz')))
    PP = ER.prepare(gals, KI, 0.5)
    fc = [q for q in gals if q['ntrain'] is not None]
    cal = [q for q in gals if q['calib']]
    use = [q for q in gals if q['calib'] or q['ntrain'] is not None]
    nout = sum(q['N'] - q['ntrain'] for q in fc)
    q0 = fc[40]
    R, S, Mc, b = PP[q0['name']]
    l9 = ER.radius(q0['Mb'], 70.0, 9.0)
    print('2. at k = 1 the family is the law: largest difference of the rays for %s %.1e (km/s)^2' % (q0['name'], np.max(np.abs(rays_k(q0['R'], R, S, Mc, l9, 1.0) - OF.rays(q0['R'], R, S, Mc, l9)))))
    X = np.concatenate([[0.0], np.geomspace(1e-5, 1.0, 4000)])
    comp = {0: X * np.exp(-X / 1e-3)}
    for k in (0.6, 1.0, 1.4):
        v = rays_k(np.array([0.02, 400.0]), X, comp, {0: 1.0}, 1.0, k) / M.G
        print('   a compact galaxy, k = %.1f: rays in G M/l at R/l = 0.02 and 400: %.4f, %.4f   (2/pi = %.4f, k(k+2)/(2 sin(k pi/2)) = %.4f)' % (k, v[0], v[1], 2 / PI, far(k)))

    mm = [min((abs(q['V'][-m:].mean() - q['Vf']), m) for m in range(2, q['N'] + 1))[1] for q in cal]
    lall = np.log10([q['Mb'] for q in use])
    piv = float(np.mean(np.log10([q['Mb'] for q in fc])))
    lref9 = ER.radius(10 ** piv, 70.0, 9.0)
    CV = {}
    for q in use:
        R, S, Mc, b = PP[q['name']]
        a = np.empty((len(KS), len(CS), q['N']))
        for i, k in enumerate(KS):
            base = lref9 * far(k) / 1.5 * (q['Mb'] / 10 ** piv) ** (1 / (k + 1))
            for j, c in enumerate(CS):
                a[i, j] = np.sqrt(np.clip(b + rays_k(q['R'], R, S, Mc, c * base, k), 1.0, None))
        CV[q['name']] = a
    print('3. V^2 = b + rays of weight k, l = l0 (M_b/M0)^(1/(k+1)), M0 = 10^%.2f Msun; k from %.2f to %.2f by %.2f, %d values of l0, %d resamples'
          % (piv, KS[0], KS[-1], KS[1] - KS[0], len(CS), B))

    def scan(Sc, tag, unit):
        n = len(Sc)
        flat = Sc.reshape(n, -1)
        tot = flat.sum(0).reshape(len(KS), len(CS))
        prof = tot.min(1)
        i = int(np.argmin(prof))
        cnt = np.stack([np.bincount(r, minlength=n) for r in rng.integers(0, n, (B, n))]).astype(float)
        bk = KS[np.argmin(cnt @ flat, 1) // len(CS)]
        lo, hi = np.percentile(bk, [2.5, 97.5])
        i1 = int(np.argmin(np.abs(KS - 1.0)))
        j1 = int(np.argmin(tot[i1]))
        print('  %s:' % tag)
        print('      k = %.2f (95%% %.2f to %.2f); k < 1 in %.1f%%, k = 1 in %.1f%%, k > 1 in %.1f%% of resamples; exponent 2 + 2/k = %.2f'
              % (KS[i], lo, hi, 100 * np.mean(bk < 0.999), 100 * np.mean(np.abs(bk - 1) < 1e-3), 100 * np.mean(bk > 1.001), 2 + 2 / KS[i]))
        print('      score %s at the best k; %s at k = 1 with its best l0 (constant %.2f; 9 in the law); edge of the l0 grid touched: %s'
              % (unit(prof[i]), unit(prof[i1]), 9 * CS[j1] ** 2, bool(np.any(np.argmin(tot, 1) % (len(CS) - 1) == 0))))
        print('      profile over k: ' + ', '.join('%.2f: %s' % (KS[a], unit(prof[a]).split()[0]) for a in range(0, len(KS), 2)))

    S1 = np.array([np.sum((CV[q['name']][:, :, q['ntrain']:] - q['V'][q['ntrain']:]) ** 2, -1) for q in fc])
    scan(S1, 'withheld outer speeds of %d galaxies, squared km/s, each speed once' % len(fc), lambda t: '%.2f km/s' % math.sqrt(t / nout))
    S3 = np.array([np.mean((np.log10(CV[q['name']][:, :, q['ntrain']:]) - np.log10(q['V'][q['ntrain']:])) ** 2, -1) for q in fc])
    scan(S3, 'withheld outer speeds of %d galaxies, squared dex, each galaxy once' % len(fc), lambda t: '%.4f dex' % math.sqrt(t / len(fc)))
    S2 = np.array([(np.log10(CV[q['name']][:, :, -m:].mean(-1)) - math.log10(q['Vf'])) ** 2 for q, m in zip(cal, mm)])
    scan(S2, 'flat speeds of %d galaxies, squared dex' % len(cal), lambda t: '%.4f dex' % math.sqrt(t / len(cal)))


if __name__ == '__main__':
    main()
