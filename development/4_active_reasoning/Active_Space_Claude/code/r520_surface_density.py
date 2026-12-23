#!/usr/bin/env python3
"""r520 -- does the visible surface density account for the scatter of the baryonic Tully-Fisher relation? (the author's question of
December 22, 2026.)

On the leaf V^2 = C G M/l, so V^4/(G M) = C^2 G M/l^2: one acceleration constant for all galaxies says that the mass per unit
area of the LEAF is common, and a galaxy's offset from the relation is its own M/l^2 and nothing else.  Testing the offset
against M/l^2 would be circular.  The surface density that can be tested is the visible one, which SPARC catalogues without
using any speed.  For the 123 calibrating galaxies (V_f > 0, quality 1 or 2, inclination at least 30 degrees) this script

  1. regresses log V_f^4/(G M_b) on the visible surface density and on the other catalogued properties;
  2. sets the scatter against the catalogue's errors and estimates what is left over by maximum likelihood;
  3. repeats both for other stellar mass-to-light ratios, with the value of the constant and c H0/a_T;
  4. forecasts the withheld outer speeds of 132 galaxies with one constant, and with a constant that follows the surface density,
     each fitted without the target galaxy;
  5. with --fits, repeats the two-disk leaf forecasts with the prior centred on that line (about a minute).

Usage:  python r520_surface_density.py --data DIR [--cache DIR --fits]
NumPy and SciPy; the bootstrap is seeded (520).
"""
import argparse
import math
import os
import sys

import numpy as np
from scipy.optimize import brentq
from scipy.stats import spearmanr

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import r520_sparc_leaf_fits as M                                                     # noqa: E402

G, SI, LN10 = M.G, M.KPC_TO_MS2, math.log(10)
CH0 = 299792.458 * 0.070 * SI                                                        # c H0 at 70 km/s/Mpc, m/s^2
BULGE = 1.4                                                                          # bulge over disk mass-to-light ratio, 0.7/0.5


class Sample:
    def __init__(self, data):
        self.gals = M.load(data)
        self.T1 = M.read_table1(os.path.join(data, 'SPARC_Lelli2016c.mrt'))           # the mass models reuse the key SBd
        self.cal = [g for g in self.gals if g['calib']]
        self.fc = [g for g in self.gals if g['ntrain'] is not None]

    def mass(self, g, ups):
        return 1.33 * g['MHI'] * 1e9 + ups * (g['L36'] * 1e9 - g['Lb'] + BULGE * g['Lb'])

    def prop(self, g, key, ups):
        t = self.T1[g['name']]
        m = self.mass(g, ups)
        return {'M_b/(2 pi R_d^2)': lambda: math.log10(m / (2 * math.pi * g['Rd'] ** 2) / 1e6),
                'effective brightness': lambda: math.log10(t['SBeff']),
                'central brightness': lambda: math.log10(t['SBd']),
                'gas fraction': lambda: 1.33 * g['MHI'] * 1e9 / m,
                'baryonic mass': lambda: math.log10(m),
                'disk scale length': lambda: math.log10(g['Rd']),
                'effective radius': lambda: math.log10(g['Reff']),
                'Hubble type': lambda: float(g['T']),
                'distance': lambda: math.log10(g['D'])}[key]()

    def y(self, ups):
        return np.array([math.log10(g['Vf'] ** 4 / (G * self.mass(g, ups)) * SI) for g in self.cal])

    def x(self, key, ups):
        return np.array([self.prop(g, key, ups) for g in self.cal])

    def errors(self, ups):
        """Errors of log V_f^4/(G M_b): the flat speed, the inclination (added: the catalogued speed error is smaller than its
        share in four galaxies of ten), the distance, 0.11 dex in the stellar mass-to-light ratio and 10% in the gas mass."""
        out = []
        for g in self.cal:
            f = 1.33 * g['MHI'] * 1e9 / self.mass(g, ups)
            i, di = math.radians(g['Inc']), math.radians(g['eInc'])
            out.append((4 * g['eVf'] / g['Vf'] / LN10, 4 * di / math.tan(i) / LN10, 2 * g['eD'] / g['D'] / LN10,
                        math.hypot(0.11, g['eL36'] / g['L36'] / LN10) * (1 - f), 0.1 * f / LN10))
        return np.array(out)


def slopes(x, y, n=10000):
    b = np.random.default_rng(520).integers(0, len(x), size=(n, len(x)))
    xb, yb = x[b], y[b]
    dx = xb - xb.mean(1, keepdims=True)
    s = (dx * yb).sum(1) / (dx ** 2).sum(1)
    return np.polyfit(x, y, 1)[0], np.percentile(s, [2.5, 97.5])


def two(x1, x2, y, n=4000):
    X = np.column_stack([np.ones(len(y)), x1, x2])
    b = np.random.default_rng(520).integers(0, len(y), size=(n, len(y)))
    c = np.linalg.lstsq(X, y, rcond=None)[0]
    B = np.array([np.linalg.lstsq(X[i], y[i], rcond=None)[0] for i in b])
    return c[1:], np.percentile(B, [2.5, 97.5], axis=0)[:, 1:], (y - X @ c).std(ddof=3)


def left_over(y, s, x=None):
    """Maximum likelihood for the scatter beyond the errors s, about a constant or a line in x: value, 68% range, slope, -2 ln L."""
    X = np.ones((len(y), 1)) if x is None else np.column_stack([np.ones(len(y)), x - x.mean()])

    def solve(t):
        w = 1 / (s ** 2 + t * t)
        cov = np.linalg.inv((X * w[:, None]).T @ X)
        c = cov @ ((X * w[:, None]).T @ y)
        return float(np.sum(w * (y - X @ c) ** 2 - np.log(w))), c, np.sqrt(np.diag(cov))
    ts = np.geomspace(1e-3, 0.6, 1500)
    v = np.array([solve(t)[0] for t in ts])
    i = int(v.argmin())
    ok = ts[v < v[i] + 1]
    _, c, e = solve(ts[i])
    return ts[i], ok[0], ok[-1], (c[-1], e[-1]), v[i]


def forecasts(S, ups, key):
    """Outer residuals with a = a_T of the other calibrators (key None) or a line in the property, fitted without the target."""
    y = np.array([math.log10(c['Vf'] ** 4 / (G * S.mass(c, ups))) for c in S.cal])
    x = None if key is None else S.x(key, ups)
    names = np.array([c['name'] for c in S.cal])
    out = {k: {} for k in ('point law', 'shared centre, weight one', 'shared centre, weight zero', 'empirical function')}
    for g in S.fc:
        c = names != g['name']
        if key is None:
            a = 10 ** y[c].mean()
        else:
            s, b0 = np.polyfit(x[c], y[c], 1)
            a = 10 ** (b0 + s * S.prop(g, key, ups))
        R, j, m = g['R'], g['ntrain'], G * S.mass(g, ups)
        b = g['Vgas'] * np.abs(g['Vgas']) + ups * g['Vdisk'] * np.abs(g['Vdisk']) + BULGE * ups * g['Vbul'] * np.abs(g['Vbul'])
        gb = b / R
        pos = gb > 0
        for k, nu in (('point law', M.nu_leaf), ('empirical function', M.nu_rar)):
            v = np.sqrt(np.clip(b, 0, None))
            v[pos] = np.sqrt(R[pos] * nu(gb[pos] / a) * gb[pos])
            out[k][g['name']] = v[j:] - g['V'][j:]
        l1, l0 = 3 * math.sqrt(m / a), 4 / math.pi * math.sqrt(m / a)
        for k, l, w in (('shared centre, weight one', l1, 1), ('shared centre, weight zero', l0, 0)):
            out[k][g['name']] = np.sqrt(np.maximum(b + m / l * M.D_reg(R / l, w), 0))[j:] - g['V'][j:]
    return out


def leaf_prior(S, KN, key):
    """The two-disk leaf forecast with the prior on the outer speed centred on one constant or on the line (ratio 0.5)."""
    y = np.array([math.log10(c['Vf'] ** 4 / (G * c['Mb'])) for c in S.cal])
    x = None if key is None else S.x(key, 0.5)
    names = np.array([c['name'] for c in S.cal])
    out = {}
    for g in S.fc:
        c = names != g['name']
        if key is None:
            la, sd = y[c].mean(), y[c].std(ddof=1)
        else:
            s, b0 = np.polyfit(x[c], y[c], 1)
            la, sd = b0 + s * S.prop(g, key, 0.5), (y[c] - b0 - s * x[c]).std(ddof=2)
        lv, sv = 0.25 * (la + math.log10(G * g['Mb'])), sd / 4
        pen = lambda ell, C, f, lv=lv, sv=sv, m=g['Mb']: (0.5 * math.log10(max(C, 1e-12) * G * f * m / ell) - lv) / sv
        q = M.fit_leaf(KN, g, np.arange(g['ntrain']), 'tan', 2, False, penalty=pen)
        out[g['name']] = M.predict_leaf(KN, g, q, np.arange(g['ntrain'], g['N'])) - g['V'][g['ntrain']:]
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--data', default=os.path.join(HERE, 'data'))
    ap.add_argument('--cache', default=os.path.join(HERE, 'cache'))
    ap.add_argument('--fits', action='store_true')
    a = ap.parse_args(argv)
    S = Sample(a.data)
    p = print
    y = S.y(0.5)
    p('%d calibrating galaxies, stellar mass-to-light ratio 0.5 (bulges 0.7): a_T = %.4e m/s^2, scatter %.4f dex in V^4/(G M)' % (len(y), 10 ** y.mean(), y.std(ddof=1)))
    p('\n1. the offset against catalogued properties, one at a time (slope per dex, or per unit of the gas fraction and type; 95% bootstrap)')
    for k in ('M_b/(2 pi R_d^2)', 'effective brightness', 'central brightness', 'gas fraction', 'Hubble type', 'baryonic mass', 'disk scale length', 'effective radius', 'distance'):
        x = S.x(k, 0.5)
        s, ci = slopes(x, y)
        rho, pv = spearmanr(x, y)
        res = (y - np.polyval(np.polyfit(x, y, 1), x)).std(ddof=2)
        p('  %-22s spread %.3f  slope %+.3f [%+.3f, %+.3f]  rank correlation %+.2f (p = %.1e)  scatter left %.4f, variance explained %.1f%%'
          % (k, x.std(ddof=1), s, ci[0], ci[1], rho, pv, res, 100 * np.corrcoef(x, y)[0, 1] ** 2))
    for k in ('M_b/(2 pi R_d^2)', 'effective brightness'):
        c, ci, sd = two(S.x(k, 0.5), S.x('gas fraction', 0.5), y)
        p('  with the gas fraction beside it: %-22s %+.3f [%+.3f, %+.3f]; gas fraction %+.3f [%+.3f, %+.3f]; scatter left %.4f' % (k, c[0], ci[0, 0], ci[1, 0], c[1], ci[0, 1], ci[1, 1], sd))
    p('\n2. the errors of the catalogue, rms in dex: speed, inclination, distance, starlight, gas, all')
    e = S.errors(0.5)
    p('  ' + ', '.join('%.3f' % math.sqrt(np.mean(q ** 2)) for q in e.T) + ', %.3f' % math.sqrt(np.mean(np.sum(e ** 2, 1))))
    p('\n3. other stellar mass-to-light ratios')
    for ups in (0.4, 0.5, 0.6, 0.7, 0.8, 1.0, 1.2):
        y = S.y(ups)
        x = S.x('M_b/(2 pi R_d^2)', ups)
        f = S.x('gas fraction', ups)
        s, ci = slopes(x, y)
        sf, cf = slopes(f, y)
        err = np.sqrt(np.sum(S.errors(ups) ** 2, 1))
        q0, q1 = left_over(y, err), left_over(y, err, x)
        p('  %.1f: a_T %.3e, c H0/a_T %.2f, 9 c H0/a_T %.1f; scatter %.4f; slope on surface density %+.3f [%+.3f, %+.3f] (p = %.1e), on gas fraction %+.3f [%+.3f, %+.3f]; beyond the errors %.3f [%.3f, %.3f] dex, with surface density %.3f, slope %+.3f +- %.3f, -2 ln L down by %.1f'
          % (ups, 10 ** y.mean(), CH0 / 10 ** y.mean(), 9 * CH0 / 10 ** y.mean(), y.std(ddof=1), s, ci[0], ci[1], spearmanr(x, y)[1], sf, cf[0], cf[1], q0[0], q0[1], q0[2], q1[0], q1[3][0], q1[3][1], q0[4] - q1[4]))
    p('  c H0/a_T = 2 pi at a mass-to-light ratio of %.2f' % brentq(lambda u: CH0 / 10 ** S.y(u).mean() - 2 * math.pi, 0.4, 1.5))
    p('\n4. withheld outer speeds of %d galaxies, pooled error in km/s with nothing fitted per galaxy' % len(S.fc))
    for ups in (0.5, 0.6, 0.7, 0.8, 1.0):
        one = forecasts(S, ups, None)
        sig = forecasts(S, ups, 'M_b/(2 pi R_d^2)')
        gas = forecasts(S, ups, 'gas fraction')
        for k in one:
            g1, c1, n1 = M.bootstrap_gain(one[k], sig[k])
            p('  %.1f %-27s one constant %.2f; following the surface density %.2f (gain %.1f%% [%.1f, %.1f], better in %d); the gas fraction %.2f'
              % (ups, k, M.pooled(one[k]), M.pooled(sig[k]), 100 * g1, 100 * c1[0], 100 * c1[1], n1, M.pooled(gas[k])))
    if a.fits:
        p('\n5. two free disks on the leaf with the prior on the outer speed')
        KN = M.Kernel(dict(np.load(os.path.join(a.cache, 'r520_kernel.npz'))))
        base = leaf_prior(S, KN, None)
        p('  one constant %.2f' % M.pooled(base))
        for k in ('M_b/(2 pi R_d^2)', 'effective brightness', 'gas fraction'):
            q = leaf_prior(S, KN, k)
            g1, c1, n1 = M.bootstrap_gain(base, q)
            p('  following %-22s %.2f (gain %.1f%% [%.1f, %.1f], better in %d)' % (k, M.pooled(q), 100 * g1, 100 * c1[0], 100 * c1[1], n1))


if __name__ == '__main__':
    main()
