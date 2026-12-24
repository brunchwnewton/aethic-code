#!/usr/bin/env python3
"""r520 -- which part of the law of galaxies feels the closed leaf (Paper III, "What follows and what goes in"; December 24, 2026).

In the law the matter of a galaxy acts once as events, by Newton's law in the flat image, and once as rays, through cos 2x/sin x on the
leaf. Close to a mass the function of the leaf is Newton's. Far out it pulls harder: at the radius R it multiplies Newton's squared speed
by (1 + 3 t^2)/sqrt(1 + t^2), t = R/l. This script puts that factor on the events as well, radius by radius, and compares the forecasts of
the withheld outer speeds of 132 galaxies, with one constant k in c H0 = k G M_b/l^2 for all of them.

Usage:  python r520_points_on_leaf.py --cache DIR        (DIR as for r520_one_function.py; about a minute)
"""
import argparse
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r520_one_function as OF  # noqa: E402

ER, M = OF.ER, OF.M


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--cache', required=True)
    ap.add_argument('--data', default=os.path.join(OF.HERE, 'data'))
    a = ap.parse_args()
    gals = M.load(a.data)
    fc = [q for q in gals if q['ntrain'] is not None]
    PP = ER.prepare(gals, M.KernelImg(dict(np.load(os.path.join(a.cache, 'r520_kernel_img.npz')))), 0.5)

    def forecast(kind, k):
        def f(q):
            R, S, Mc, b = PP[q['name']]
            l = ER.radius(sum(Mc.values()), OF.H70, k)
            t = q['R'] / l
            full = b * (1 + 3 * t * t) / np.sqrt(1 + t * t)
            r = OF.rays(q['R'], R, S, Mc, l) if kind != 'events on the leaf, no rays' else 0.0
            return np.sqrt(np.clip({'the law: events by Newton, rays on the leaf': b + r, 'events and rays both on the leaf': full + r,
                                    'events on the leaf, no rays': full, 'rays on the leaf, no events': r}[kind], 0.0, None))
        return ER.errors(f, gals, fc)[0]

    print('outer error in km/s, %d galaxies, stellar ratio 0.5, H0 = 70 km/s/Mpc; Newton alone %.2f'
          % (len(fc), ER.errors(lambda q: np.sqrt(np.clip(PP[q['name']][3], 0, None)), gals, fc)[0]))
    ks = np.concatenate([np.arange(3, 20, 1.0), np.arange(20, 121, 5.0)])
    for kind in ('the law: events by Newton, rays on the leaf', 'events and rays both on the leaf', 'events on the leaf, no rays', 'rays on the leaf, no events'):
        e = [forecast(kind, k) for k in ks]
        i = int(np.argmin(e))
        print('  %-44s k = 9: %6.2f   best single k = %g: %.2f' % (kind, forecast(kind, 9.0), ks[i], e[i]))


if __name__ == '__main__':
    main()
