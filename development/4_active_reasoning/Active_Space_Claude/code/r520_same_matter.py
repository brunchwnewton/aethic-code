#!/usr/bin/env python3
"""r520 -- one matter for both laws (R1513, after a remark of the reviewing instance of Claude).

The law of Paper III takes the matter of a galaxy as a smooth fit to the curves that SPARC gives for its gas, disk and bulge, each brought to its
cataloged mass (decompose_baryons), because it needs a density on the leaf. The empirical relation of accelerations needs only the Newtonian pull and
was scored with SPARC's curves as they are, with every bump of the observed gas. Here both get the same matter:

  1  the relation with SPARC's curves and with the pull of the smooth matter of the leaf: the errors on the 1,079 outer speeds of 132 galaxies, by
     speeds and by galaxies, with the constants from light and from the curves, and with one speed of each galaxy given; paired intervals
  2  Newton's law with the visible matter, both ways
  3  every ring of the picture at its own mass: how far out the gas is taken to lie

Writes same_matter_scores.csv (one row for each choice and galaxy, mean square errors in (km/s)^2).

Usage:  python r520_same_matter.py --data ../short-replay --cache DIR [--out DIR]      (the tables of r520_leaf_law.py in DIR; then some seconds)
"""
import argparse
import csv
import math
import os
import sys

import numpy as np

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import r520_galaxies as GG                                                           # noqa: E402

LL, M = GG.LL, GG.M


def main(argv=None, p=print):
    a = argparse.ArgumentParser()
    a.add_argument('--data', required=True)
    a.add_argument('--cache', required=True)
    a.add_argument('--out', default='.')
    a = a.parse_args(argv)
    S, _ = GG.sample(a.data, a.cache)
    KI = M.KernelImg(M.stage_kernel_img(a.cache, lambda *q: None))
    D = {q['name']: M.decompose_baryons(KI, q, M.baryon_basis(q)) for q in S.fc}

    def smooth(q, u):                                                                # Newton's V^2 of the matter that the leaf is given
        c = LL.catalog(q, u)
        return sum(D[q['name']][n]['newt'] * m / D[q['name']][n]['M'] for n, m in c.items() if n in D[q['name']])

    def raw(q, u):                                                                   # Newton's V^2 of SPARC's curves
        return q['Vgas'] * np.abs(q['Vgas']) + u * q['Vdisk'] * np.abs(q['Vdisk']) + 1.4 * u * q['Vbul'] * np.abs(q['Vbul'])

    def relation(b, q, x):
        return np.sqrt(np.clip(M.nu_rar(np.clip(b / q['R'] * LL.SI / x, 1e-9, None)) * b, 0.0, None))
    n = S.out.astype(float)
    one = np.ones_like(n)
    idx = np.random.default_rng(GG.SEED).integers(0, len(S.fc), (GG.DRAWS, len(S.fc)))
    ms = lambda f: np.array([np.mean((f(q) - q['V'])[q['ntrain']:] ** 2) for q in S.fc])

    def zoomed(f):
        def g(q):
            v, i = f(q), q['ntrain']
            return v * q['V'][i - 1] / max(v[i - 1], 1e-3)
        return g
    p('1. the leaf and the empirical relation on the %d outer speeds of %d galaxies' % (S.n, len(S.fc)))
    rows, ac = [], np.arange(0.4, 2.6, 0.01) * 1e-10
    ks = np.arange(16, 91, 1.0)
    for u in (0.5, 0.6, 0.7):
        (k, *_), (x, *_) = LL.from_light(u)
        B = {q['name']: (raw(q, u), smooth(q, u)) for q in S.fc}
        leaf = lambda q, k=k: S.law(q, u, k)
        rel = lambda j, x=x: (lambda q: relation(B[q['name']][j], q, x))
        rms = lambda e: math.sqrt((e * n).sum() / n.sum())
        kc = ks[int(np.argmin([rms(ms(lambda q: S.law(q, u, y))) for y in ks]))]
        best = [ac[int(np.argmin([rms(ms(rel(j, y))) for y in ac]))] for j in (0, 1)]
        p('  stellar ratio %.1f; from light k = %.1f and %.2fe-10 m/s^2; from the curves k = %.0f, and for the relation %.2fe-10 with the curves of SPARC, %.2fe-10 with the matter of the leaf' % (u, k, 1e10 * x, kc, 1e10 * best[0], 1e10 * best[1]))
        for z, zoom in ((False, lambda f: f), (True, zoomed)):
            L, C = ms(zoom(leaf)), ms(zoom(lambda q: S.law(q, u, kc)))
            for name, E, A in (('constant from light, the curves of SPARC', ms(zoom(rel(0))), L), ('constant from light, the matter of the leaf', ms(zoom(rel(1))), L),
                               ('constants from the curves, the curves of SPARC', ms(zoom(rel(0, best[0]))), C), ('constants from the curves, the matter of the leaf', ms(zoom(rel(1, best[1]))), C)):
                s, g = GG.paired(A, E, n, idx), GG.paired(A, E, one, idx)
                p('    %-10s %-50s by speeds %5.2f %5.2f, ratio %.2f (%.2f to %.2f); by galaxies %5.2f %5.2f, ratio %.2f (%.2f to %.2f); the leaf closer in %d of %d'
                  % (('one speed,' if z else 'no speed,'), name, *s, *g, int((A < E).sum()), len(A)))
                rows.append((u, 'light' if 'light' in name else 'the curves', 'one speed given' if z else 'nothing fitted', 'curves of SPARC' if 'SPARC' in name else 'matter of the leaf', A, E))
                if u == 0.5 and not z and name == 'constants from the curves, the matter of the leaf':
                    d = (n * (L - E))
                    o = np.argsort(-d)[:3]
                    p('      the leaf with its constant from light against this relation: %.2f and %.2f km/s; %.0f percent of the difference of the squares come from %s' % (rms(L), rms(E), 100 * d[o].sum() / d.sum(), ', '.join('%s (%.1f and %.1f km/s)' % (S.fc[i]['name'], L[i] ** 0.5, E[i] ** 0.5) for i in o)))
        r = [np.sqrt(ms(lambda q: np.sqrt(np.clip(B[q['name']][j], 0, None)))) for j in (0, 1)]
        p("  2. Newton's law with the visible matter: %.1f km/s by speeds with the curves of SPARC, %.1f with the matter of the leaf" % tuple(rms(t ** 2) for t in r))
    p('3. every ring of the picture at its own mass, and how far out the gas is taken to lie (ratio 0.5, k = 35)')
    sp = S.spline(1.0)
    r = np.tan(LL.XN)

    def rings(q, cut, n_=0):                                                         # ring weight cos^n (0: its own mass, 4: per volume), the gas ending at cut times the last measured radius
        c = LL.catalog(q, 0.5)
        l = LL.radius(sum(c.values()), 35.0)
        tot = np.zeros_like(LL.XN)
        for nme, m in c.items():
            if nme not in S.parts[q['name']]:
                continue
            s = LL.image(S.parts[q['name']][nme], l * r) * LL.power(n_)(LL.XN)
            if nme == 'gas' and cut is not None:
                s = np.where(l * r <= cut * q['R'][-1], s, 0.0)
            w = 2 * np.pi * l * l * (LL.AREA @ s)
            if w > 0:
                tot += s * m / w
        y = np.clip(np.log(q['R'] / l), LL.YE[0], LL.YE[-1])
        return np.sqrt(np.clip(2 * np.pi * LL.G * l * (sp(y) @ tot), 0, None))
    share = [sum(w for f, h, w in S.parts[q['name']].get('gas', []) if h > q['R'][-1]) / max(sum(w for f, h, w in S.parts[q['name']].get('gas', [])), 1e-9) for q in S.fc]
    p('   gas in parts that are longer than the measured curve: %.0f percent in the mean over the galaxies' % (100 * np.mean(share)))
    for cut in (None, 3.0, 2.0, 1.5, 1.0):
        p('   gas %-32s: every ring at its own mass %.1f km/s, the density read per volume %.1f' % ('as the fit has it' if cut is None else 'ending at %.1f times the last radius' % cut, rms(ms(lambda q: rings(q, cut))), rms(ms(lambda q: rings(q, cut, 4)))))
    with open(os.path.join(a.out, 'same_matter_scores.csv'), 'w', newline='') as h:
        w = csv.writer(h)
        w.writerow(['stellar_ratio', 'constants_from', 'given', 'matter_of_the_empirical_relation', 'galaxy', 'outer_speeds', 'leaf_mean_square', 'empirical_mean_square'])
        for u, k, z, m, A, E in rows:
            for q, o, x, y in zip(S.fc, S.out, A, E):
                w.writerow([u, k, z, m, q['name'], int(o), '%.4f' % x, '%.4f' % y])


if __name__ == '__main__':
    main()
