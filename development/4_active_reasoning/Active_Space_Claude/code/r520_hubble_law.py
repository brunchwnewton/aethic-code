#!/usr/bin/env python3
"""r520 -- Hubble's law from the galaxy's own mass (the author's Entries 1002 and 1003).

The author's 2025 metric takes Schwarzschild's f(r) = 1 - r_s/r, multiplies it by the same function at l^2/r, and uses
the product f(r) f(l^2/r) in g_tt and, inverted, in g_rr.  This script proves the identities used in Paper III, Subsection
"Hubble's law from the galaxy's own mass", and computes every number quoted there:

  A  the identities (SymPy): the law of the 2025 metric to all orders, its light geometry, the metrics of two galaxies on
     one line, the chart form of the current law cos(2 chi)/sin(chi), and the rule that ties orbits to redshift;
  B  an independent check of the distance and the redshift by integrating null rays of the full 2025 metric;
  C  sizes: the radius that gives H0, the Sun's acceleration, the leaf of the Milky Way with both kernels;
  D  the supernovae of Pantheon+ (full covariance and diagonal errors, free intercept), with Segal's square law for comparison;
  E  the two lenses with sources at two distances, which test the law as it is seen from another galaxy;
  F  the scale H(z)/H0 that each law gives a galaxy at redshift z.

Usage:  python r520_hubble_law.py --cache DIR --pantheon DIR [--data DIR] [--figure FILE]
  --cache     the cache of r520_sparc_leaf_fits.py (r520_kernel.npz, r520_kernel_F0.npz) with eilers2019_table1.csv
  --pantheon  a folder with PantheonSH0ES.dat and PantheonSH0ES_STATSYS.cov, the files 'Pantheon+SH0ES.dat' and
              'Pantheon+SH0ES_STAT+SYS.cov' of https://github.com/PantheonPlusSH0ES/DataRelease (Brout et al. 2022)
  --data      the SPARC files: also fit the leaf of every calibrating galaxy to its observed stars and gas read point to point
              (needs r520_kernel_img.npz and the readout grids F0_j0 and F3_j0 in the cache; seconds)
  --figure    also draw fig_distance.png of Paper III: the supernovae and the two lenses against the laws
NumPy, SciPy and SymPy, and Matplotlib for the figure; no randomness.
"""
import argparse
import math
import os
import sys

import numpy as np
import sympy as sp
from scipy.integrate import cumulative_trapezoid, quad, solve_ivp
from scipy.linalg import cho_factor, cho_solve
from scipy.optimize import brentq, minimize_scalar

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import r520_sparc_leaf_fits as M                                                     # noqa: E402

G = M.G                                    # kpc (km/s)^2 / Msun
C_KMS = 299792.458
H0 = 0.070                                 # km/s/kpc, 70 km/s/Mpc
SI = M.KPC_TO_MS2                          # (km/s)^2/kpc -> m/s^2
A_T = 1.523e-10                            # m/s^2, the 123 calibrators at stellar mass-to-light ratio 0.5

# ------------------------------------------------------------------------------------------------------------- A


def identities():
    chi, l, r, rs, x, d = sp.symbols('chi ell r r_s x delta', positive=True)
    e, lam, Z = sp.symbols('epsilon lam Z', positive=True)
    X = sp.symbols('X0:4', real=True)
    u, D = sp.symbols('u D', real=True)
    out = []
    ok = lambda name, val: out.append((name, bool(val)))
    zero = lambda q: sp.simplify(q) == 0
    small = lambda q: abs(sp.N(q, 40)) < sp.Float('1e-30')
    first = lambda f: sp.series(f.subs(rs, e * rs), e, 0, 2).removeO().subs(e, 1)
    F3 = sp.cos(2 * chi) / sp.sin(chi)
    f25 = (1 - rs / r) * (1 - rs * r / l ** 2)
    quo = (1 - rs / r) / (1 - rs * r / l ** 2)
    ok('the 2025 function is unchanged by r -> l^2/r', zero(f25.subs(r, l ** 2 / r) - f25))
    ok('the 2025 product to first order: 1 - r_s/r - r_s r/l^2', zero(first(f25) - (1 - rs / r - rs * r / l ** 2)))
    ok('the quotient to first order:     1 - r_s/r + r_s r/l^2', zero(first(quo) - (1 - rs / r + rs * r / l ** 2)))
    ok('current law in the chart: cos(2chi)/(sin chi cos chi) = l/R - R/l', zero(F3 / sp.cos(chi) - (sp.cot(chi) - sp.tan(chi))))
    ok('current law at the equator is -1', F3.subs(chi, sp.pi / 2) == -1)
    rho = sp.sqrt(X[1] ** 2 + X[2] ** 2 + X[3] ** 2)
    f = (X[0] ** 2 - rho ** 2) / rho
    ok('its extension (X0^2 - rho^2)/rho is harmonic on R^4', zero(sum(sp.diff(f, v, 2) for v in X)))
    ok('and homogeneous of degree one', zero(f.subs({v: lam * v for v in X}, simultaneous=True) - lam * f))
    ok('and even under X -> -X while the clock X0 is odd', zero(f.subs({v: -v for v in X}, simultaneous=True) - f))
    # far zone, f = 1 -+ 2x with x = r/L, L = 2 l^2/r_s
    for s, name in ((-1, '2025 sign'), (1, 'current sign')):
        fx = 1 + s * 2 * x
        eta = s * sp.log(fx) / 2                                                     # f = exp(s 2 eta)
        ok('far zone, %s: d eta = dx/f' % name, zero(sp.diff(eta, x) - 1 / fx))
        ok('far zone, %s: x/sqrt(f) = sinh(eta), hyperbolic space of radius L' % name,
           all(small((x / sp.sqrt(fx) - sp.sinh(eta)).subs(x, v)) for v in (sp.Rational(1, 9), sp.Rational(2, 7), sp.Rational(3, 8))))
    W = lambda q: sp.simplify(r ** 2 * sp.diff(q, r, 2) - 2 * r * sp.diff(q, r) + 2 * q - 2)   # the Weyl scalar of -f dt^2 + dr^2/f + r^2 dO^2
    ok('the linear term alone is conformally flat, with either sign', W(1 - rs * r / l ** 2) == 0 and W(1 + rs * r / l ** 2) == 0 and W(1 - rs / r) != 0)
    xz = (1 - Z ** -2) / 2                                                            # areal radius/L at 1+z = Z
    ok('sources at rest: 1+z = exp(eta), D_L = L z(1+z/2)', zero(Z ** 2 * xz - ((Z - 1) + (Z - 1) ** 2 / 2)))
    ok('the empty universe has the same D_L: (c/H)(1+z) sinh ln(1+z)', zero((Z * sp.sinh(sp.log(Z))).rewrite(sp.exp) - Z ** 2 * xz))
    ok('with sinh rho = tan delta: 1+z = tan(45 deg + delta/2)', all(small(sp.exp(sp.asinh(sp.tan(v))) - sp.tan(sp.pi / 4 + v / 2))
                                                                     for v in (sp.Rational(1, 5), sp.Rational(3, 7), sp.Rational(6, 5))))
    ok('and D_L/(1+z) = L tan delta', zero((Z * xz - sp.sinh(sp.log(Z))).rewrite(sp.exp)))
    eA, eB = D / 2 + u, D / 2 - u                                                     # hyperbolic distances from A and from B
    S = sp.exp(-D)
    ok('two galaxies on one line: g_A = C S, g_B = S/C, C = exp(-2u)', zero(sp.exp(-2 * eA) / S - sp.exp(-2 * u)) and zero(sp.exp(-2 * eB) / S - sp.exp(2 * u)))
    v2 = r * sp.diff(f25, r) / (2 * f25)                                              # circular speed^2/c^2 of a static metric
    ok('2025 metric: circular orbits end at r = l', zero(v2.subs(r, l)))
    ok('2025 metric: v^2 = GM/r - GM r/l^2 to first order', zero(sp.series(v2.subs(rs, e * rs), e, 0, 2).removeO().subs(e, 1) - rs / 2 * (1 / r - r / l ** 2)))
    q = sp.Function('N')(r)
    ok('any static metric: d ln(1+z)/d ln r = -v^2/c^2', zero(r * sp.diff(-sp.log(q), r) + r * sp.diff(q ** 2, r) / (2 * q ** 2)))
    t_ = sp.symbols('t', positive=True)
    ok('Segal: the two times x0 = 2r tan(t/2r) have the stretch dx0/dt = 1 + tan^2(t/2r), the chronometric redshift', zero(sp.diff(2 * r * sp.tan(t_ / (2 * r)), t_) - 1 - sp.tan(t_ / (2 * r)) ** 2))
    ok('it is the stretch of the stereographic chart |X| = 2l tan(chi/2): d|X|/d(l chi) = 1 + |X|^2/4l^2', zero(sp.diff(2 * l * sp.tan(chi / 2), chi) / l - 1 - (2 * l * sp.tan(chi / 2)) ** 2 / (4 * l ** 2)))
    return out

# ------------------------------------------------------------------------------------------------------------- B


def ray_check(rs, l, ro, re, imp=1e-6):
    """A null ray of the full 2025 metric from the observer at ro outwards to re, close to the radial direction: the angular
    diameter distance (transverse separation at re over the angle at ro) and 1+z between bodies at rest."""
    f = lambda r: (1 - rs / r) * (1 - rs * r / l ** 2)
    phi = quad(lambda y: math.exp(-y) * imp / math.sqrt(1 - f(math.exp(y)) * imp ** 2 * math.exp(-2 * y)), math.log(ro), math.log(re),
               limit=500, epsabs=0, epsrel=1e-12)[0]
    ang = imp * math.sqrt(f(ro)) / ro                                                # sine of the angle to the radius at ro
    return re * phi / ang, math.sqrt(f(ro) / f(re))

# ------------------------------------------------------------------------------------------------------------- D


def gd(rho):
    return np.arctan(np.sinh(rho))


def r_ruler(z, b):
    """The clock-and-ruler law of Subsection sec:distances, D_L/(1+z) in units c/H."""
    d = gd(np.log1p(z))
    return d + b * (1 - np.cos(d))


def r_2025(z, _=None):
    """The 2025 metric: tan(delta) = sinh ln(1+z), the curve of an empty universe."""
    return np.sinh(np.log1p(z))


def r_quadratic(z, beta):
    """A centred static metric f = 1 - 2x + beta x^2 with g_tt g_rr = -1: beta = 0 is the 2025 metric, beta = 1 is r = z."""
    y = 1 - (1 + z) ** -2.0
    return (1 + z) * y / (1 + np.sqrt(np.clip(1 - beta * y, 0, None)))


def r_emitter(z, _=None):
    """The current law's chart form with each photon read in the metric of the galaxy that sent it: D_L = L z(1+z)(1+z/2)."""
    return z * (1 + z / 2)


def r_similar(z, b):
    """A flat law that every galaxy sees alike, with its own scale H0 (1+z)^(1-b); q0 = -b."""
    return np.expm1(b * np.log1p(z)) / b if abs(b) > 1e-9 else np.log1p(z)


_ZZ = np.linspace(0, 2.6, 26001)


def r_flat(z, Om):
    return np.interp(z, _ZZ, cumulative_trapezoid(1 / np.sqrt(Om * (1 + _ZZ) ** 3 + 1 - Om), _ZZ, initial=0))


class Supernovae:
    def __init__(self, folder):
        lines = open(os.path.join(folder, 'PantheonSH0ES.dat')).read().strip().split('\n')
        col = {h: i for i, h in enumerate(lines[0].split())}
        rows = [q.split() for q in lines[1:]]
        get = lambda k: np.array([float(q[col[k]]) for q in rows])
        z, zh, mb, cal, err = (get(k) for k in ('zHD', 'zHEL', 'm_b_corr', 'IS_CALIBRATOR', 'm_b_corr_err_DIAG'))
        cov = np.loadtxt(os.path.join(folder, 'PantheonSH0ES_STATSYS.cov'))
        n = int(cov[0])
        cov = cov[1:].reshape(n, n)
        keep = (z > 0.01) & (cal == 0)
        self.z, self.zh, self.mb, self.err = z[keep], zh[keep], mb[keep], err[keep]
        self.cf = cho_factor(cov[np.ix_(keep, keep)])
        self.one = np.ones(keep.sum())
        self.S11 = self.one @ cho_solve(self.cf, self.one)

    def offset(self, r):
        d = self.mb - 5 * np.log10((1 + self.zh) * r)
        return d, float(self.one @ cho_solve(self.cf, d)) / self.S11

    def chi2(self, r, full=True):
        d = self.mb - 5 * np.log10((1 + self.zh) * r)
        if full:
            q = cho_solve(self.cf, d)
            return float(d @ q - (self.one @ q) ** 2 / self.S11)
        w = self.err ** -2.0
        return float(np.sum(w * (d - np.sum(w * d) / w.sum()) ** 2))

    def fit(self, law, lo, hi, full=True):
        g = lambda q: self.chi2(law(self.z, q), full)
        o = minimize_scalar(g, bounds=(lo, hi), method='bounded', options=dict(xatol=1e-7))
        h = lambda q: g(q) - o.fun - 1
        return o.x, brentq(h, o.x, hi) - o.x, o.x - brentq(h, lo, o.x), o.fun

# ------------------------------------------------------------------------------------------------------------- E


LENSES = (('SDSS J0946+1006', 0.222, 0.609, 2.035, 0.712, 0.008, 0.008, 'Smith and Collett 2021'),
          ('AGEL1507', 0.594, 2.163, 2.591, 0.953, 0.008, 0.010, 'Sahu et al. 2025'))


def ratio_alike(law, zl, z1, z2):
    """beta = D(l,1) D(2)/(D(1) D(l,2)) when the lens galaxy sees the same law as we do, up to its scale."""
    d = lambda zs: (1 + zl) * law((1 + zs) / (1 + zl) - 1) / law(zs)
    return d(z1) / d(z2)


def ratio_add(law, zl, z1, z2):
    """The same when distances add as in flat space, so that the lens galaxy sees the continuation of our curve."""
    d = lambda zs: 1 - law(zl) / law(zs)
    return d(z1) / d(z2)


def ratio_static(zl, z1, z2, beta=0.0):
    """The same in the centred static metric itself, where r is an affine parameter along radial rays."""
    A = lambda z: float(r_quadratic(np.float64(z), beta)) / (1 + z)
    return (A(z1) - A(zl)) / (A(z2) - A(zl)) * A(z2) / A(z1)

def readings(p, data, cache):
    """GM_b/(c l^2) for the calibrating galaxies when the observed stars and gas are read point to point and l alone is fitted."""
    gals = [g for g in M.load(data) if g['calib']]
    KI = M.KernelImg(dict(np.load(os.path.join(cache, 'r520_kernel_img.npz'))))
    for name in ('F3_j0', 'F0_j0'):
        KR = M.KernelReadout(dict(np.load(os.path.join(cache, 'r520_kernel_readout_%s.npz' % name))))
        for restored in (True, False):
            h, edge = [], 0
            for g in gals:
                basis = M.baryon_basis(g)
                q = M.fit_readout_leaf(KR, M.READOUTS[name][1], g, M.decompose_baryons(KI, g, basis), basis, np.arange(g['N']), restored)
                lo, hi = M.ell_bounds(g)
                if q['ell'] < 1.02 * lo or q['ell'] > 0.98 * hi:
                    edge += 1
                else:
                    h.append(math.log10(G * g['Mb'] / (C_KMS * q['ell'] ** 2) * 1000))
            m, s1, s2 = 10 ** np.median(h), *(10 ** np.percentile(h, [16, 84]))
            p('  observed stars and gas read point to point, %s, masses %s: GM/(c l^2) has the median %.1f km/s/Mpc (68%% of galaxies %.1f to %.1f), k = %.1f; %d of %d at a bound of l'
              % (name[:2], 'restored' if restored else 'as read', m, s1, s2, 70 / m, edge, len(gals)))

# ------------------------------------------------------------------------------------------------------------- the figure


def bins(sn, law, edges):
    """Mean offset of the supernovae from a law in bins of redshift, by least squares with the full covariance."""
    d, m = sn.offset(law)
    A = np.array([(sn.z >= lo) & (sn.z < hi) for lo, hi in zip(edges[:-1], edges[1:])], float).T
    Q = np.linalg.inv(A.T @ cho_solve(sn.cf, A))
    return np.array([sn.z[A[:, i] > 0].mean() for i in range(A.shape[1])]), Q @ (A.T @ cho_solve(sn.cf, d - m)), np.sqrt(np.diag(Q)), A.sum(0).astype(int)


def fig_laws(path, sn, p=print):
    import r520_figures as F
    import matplotlib.pyplot as plt
    F.house_style()
    b, Om, bs = sn.fit(r_ruler, -1, 2), sn.fit(r_flat, 0.01, 0.9), sn.fit(r_similar, -0.9, 1.9)
    flat = lambda z: r_flat(z, Om[0])
    x, y, e, n = bins(sn, flat(sn.z), np.array([0.01, 0.018, 0.026, 0.037, 0.06, 0.11, 0.17, 0.23, 0.30, 0.38, 0.48, 0.62, 0.80, 1.1, 2.3]))
    m0 = sn.offset(flat(sn.z))[1]
    z = np.geomspace(0.01, 2.3, 400)
    laws = (('2025 metric', r_2025, None, F.BRICK, '-', sn.chi2(r_2025(sn.z)) - Om[3]), ('one curve for all', r_similar, bs[0], F.PURPLE, (0, (4, 1.6)), bs[3] - Om[3]),
            (r'clock and ruler $r_b$', r_ruler, b[0], F.TEAL, (0, (1, 1.2)), b[3] - Om[3]))
    fig, (a, q) = plt.subplots(1, 2, figsize=(6.0, 2.95), gridspec_kw=dict(width_ratios=(1.18, 1)))
    a.axhline(0, color=F.NAVY, lw=1.0)
    for name, law, par, col, ls, dc in laws:
        a.plot(z, 5 * np.log10(law(z, par) / flat(z)) + sn.offset(law(sn.z, par))[1] - m0, color=col, lw=1.7, ls=ls, label=r'%s, $\Delta\chi^2=%+.1f$' % (name, dc))
    a.errorbar(x, y, e, fmt='o', ms=3.2, color=F.POINT, lw=0.9, zorder=5, label='Pantheon+, in bins')
    a.set_xscale('log')
    a.set_xlim(0.0095, 2.5)
    a.set_ylim(-0.31, 0.44)
    a.set_xticks([0.01, 0.03, 0.1, 0.3, 1, 2])
    a.set_xticklabels(['0.01', '0.03', '0.1', '0.3', '1', '2'])
    a.minorticks_off()
    a.set_xlabel('redshift $z$')
    a.set_ylabel('magnitudes against the flat model')
    a.set_title('Seen from here: supernovae')
    a.legend(loc='lower left', fontsize=7, handlelength=2.4, borderaxespad=0.2)
    rb = lambda s: float(r_ruler(np.float64(s), b[0]))
    al = lambda s: float(r_similar(np.float64(s), bs[0]))
    e25 = lambda s: float(r_2025(np.float64(s)))
    fl = lambda s: quad(lambda t: 1 / math.sqrt(Om[0] * (1 + t) ** 3 + 1 - Om[0]), 0, s)[0]
    rows = (('flat model', ratio_add, fl, F.NAVY), ('2025 metric', ratio_alike, e25, F.BRICK), ('one curve for\nall galaxies', ratio_alike, al, F.PURPLE),
            ('$r_b$, distances\nthat add', ratio_add, rb, F.TEAL), ('$r_b$, seen alike\nfrom all galaxies', ratio_alike, rb, F.TEAL))
    q.axvspan(-2, 2, color=F.SHADE, lw=0, zorder=0)
    q.axvline(0, color=F.MUTED, lw=0.9)
    for i, (name, rule, law, col) in enumerate(rows):
        for (lens, zl, z1, z2, bm, up, dn, src), mk, off in zip(LENSES, ('o', 's'), (-0.13, 0.13)):
            v = 100 * (rule(law, zl, z1, z2) / bm - 1)
            q.errorbar([v], [i + off], xerr=[[100 * up / bm], [100 * dn / bm]], fmt=mk, ms=4.6, color=col, mfc=col if mk == 'o' else 'white', mew=1.2, lw=0.9)
    q.plot([], [], 'o', ms=4.6, color=F.INK, label='J0946+1006')
    q.plot([], [], 's', ms=4.6, color=F.INK, mfc='white', mew=1.2, label='AGEL1507')
    q.set_yticks(range(len(rows)))
    q.set_yticklabels([r[0] for r in rows], fontsize=8)
    q.set_ylim(len(rows) - 0.45, -1.15)
    q.set_xlim(-7.6, 5.4)
    q.grid(axis='y', visible=False)
    q.set_xlabel('distance ratio, off the measured one (%)')
    q.set_title('Seen from a lens galaxy')
    q.legend(loc='upper left', fontsize=7, ncol=2, handletextpad=0.2, columnspacing=1.0, borderaxespad=0.1)
    fig.tight_layout(w_pad=1.6)
    fig.savefig(path)
    p('\nfigure: bins (mean z, offset from the flat model in mag, error, number): ' + '; '.join('%.3f %+.3f %.3f %d' % t for t in zip(x, y, e, n)))
    return fig

# ------------------------------------------------------------------------------------------------------------- main


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--cache', default=os.path.join(HERE, 'cache'))
    ap.add_argument('--pantheon', default=os.path.join(HERE, 'pantheon'))
    ap.add_argument('--figure')
    ap.add_argument('--data')
    a = ap.parse_args(argv)
    p = print

    p('A. identities')
    ids = identities()
    for name, good in ids:
        p('  %s %s' % ('ok  ' if good else 'FAIL', name))
    p('  %d of %d hold' % (sum(g for _, g in ids), len(ids)))

    p('\nB. null rays of the full 2025 metric, M = 6e10 Msun, l = 3.507 kpc, observer at 8.2 kpc')
    rg = G * 6e10 / C_KMS ** 2
    l = math.sqrt(G * 6e10 / (C_KMS * H0))
    L = l * l / rg
    worst = 0.0
    for z in (0.01, 0.1, 0.5, 1.0, 2.0):
        re = L * (1 - (1 + z) ** -2.0) / 2
        DA, Z = ray_check(2 * rg, l, 8.2, re)
        worst = max(worst, abs(DA / re - 1), abs(Z / (1 + z) - 1))
        p('  z %.2f: areal radius %.4e kpc, D_A/r = %.8f, 1+z = %.8f, D_L/(c/H0) = %.6f against z(1+z/2) = %.6f'
          % (z, re, DA / re, Z, (1 + z) ** 2 * re * H0 / C_KMS, z * (1 + z / 2)))
    p('  largest departure %.1e' % worst)

    p('\nC. sizes (c H0 = %.3e m/s^2 at 70 km/s/Mpc)' % (C_KMS * H0 * SI))
    for m in (3.8e10, 6e10, 8.326e10):
        need = math.sqrt(G * m / (C_KMS * H0))
        at8 = G * m / (C_KMS * 64) * 1000
        p('  M %.2e: H0 = GM/(c l^2) needs l = %.2f kpc (%.2f if the slope of f itself is read); at l = 8 kpc it gives %.1f (%.1f) km/s/Mpc' % (m, need, need * math.sqrt(2), at8, 2 * at8))
    p('  at l = 8 kpc, 70 km/s/Mpc needs M = %.2e (%.2e) Msun' % (C_KMS * H0 * 64 / G, C_KMS * H0 * 32 / G))
    sun = 229.0 ** 2 / 8.122 * SI
    p('  centripetal acceleration of the Sun (229 km/s at 8.122 kpc, Eilers et al. 2019) %.3e m/s^2; c H0 is %.2f times it' % (sun, C_KMS * H0 * SI / sun))
    E = M.eilers(a.cache)
    for lab, name in (('F3', 'r520_kernel.npz'), ('F0', 'r520_kernel_F0.npz')):
        KN = M.Kernel(dict(np.load(os.path.join(a.cache, name))))
        for m, free in ((6e10, True), (3.8e10, False), (6.6e10, False)):
            g = dict(name='MW', R=E['R'], V=E['V'], eV=0.5 * (E['sm'] + E['sp']), Mb=m, Rd=2.6, N=len(E['R']))
            q = M.fit_leaf(KN, g, np.arange(g['N']), 'sin', 1, free)
            mt = q['f'] * m
            C = KN.C('sin', q['kappa'][0])
            v = M.predict_leaf(KN, g, q, np.arange(g['N']))
            acc = G * mt / q['ell'] ** 2
            p('  Milky Way leaf, %s, mass %s: M %.3e, l %.2f kpc, C %.3f, rms %.1f km/s; GM/(c l^2) = %.2f km/s/Mpc, k = c H0 l^2/(GM) = %.1f; C^2 GM/l^2 = %.3e m/s^2'
              % (lab, 'free ' if free else 'fixed', mt, q['ell'], C, math.sqrt(np.mean((v - g['V']) ** 2)), acc / C_KMS * 1000, C_KMS * H0 / acc, C * C * acc * SI))
    kap, y = 23.77 / 2.79, (np.arange(4000) + 0.5) / 4000 * math.pi / 2                    # -F3 of the fitted disk on its equatorial circle
    ph = (np.arange(2000) + 0.5) / 2000 * math.pi
    w = np.exp(-kap * np.sin(y)) * np.sin(y)
    st = np.sqrt(1 - (np.sin(y)[:, None] * np.cos(ph)[None, :]) ** 2)
    p('  the linear term of an extended disk: %.3f of the point value; depth of the disk\'s own potential GM/(c^2 h) = %.2e'
      % (float(np.sum(w * (2 * st - 1 / st).mean(1)) / w.sum()), G * 8.326e10 / C_KMS ** 2 / 2.79))
    p('  the 123 calibrators: GM/l^2 = a_T/9, so GM/(c l^2) = %.2f km/s/Mpc and k = %.2f; with F0, k = %.2f'
      % (A_T / 9 / SI / C_KMS * 1000, 9 * C_KMS * H0 * SI / A_T, (4 / math.pi) ** 2 * C_KMS * H0 * SI / A_T))

    if a.data:
        readings(p, a.data, a.cache)
    p('\nD. Pantheon+')
    sn = Supernovae(a.pantheon)
    p('  %d supernovae, z %.4f to %.4f' % (len(sn.z), sn.z.min(), sn.z.max()))
    for full in (True, False):
        flat = sn.fit(r_flat, 0.01, 0.9, full)
        p('  %s' % ('full covariance' if full else 'diagonal errors'))
        p('    flat model                      Omega_m %.3f +%.3f -%.3f  chi2 %.2f' % flat)
        for lab, law, lo, hi in (('clock and ruler r_b             b', r_ruler, -1, 2), ('static metric with a square term beta', r_quadratic, -1, 0.9999),
                                 ('a law every galaxy sees alike   b', r_similar, -0.9, 1.9)):
            q = sn.fit(law, lo, hi, full)
            p('    %s %.3f +%.3f -%.3f  chi2 %.2f (%+.1f)' % ((lab,) + q + (q[3] - flat[3],)))
        for lab, c in (('the 2025 metric, nothing free', sn.chi2(r_2025(sn.z), full)), ('r_b with b = 1/2', sn.chi2(r_ruler(sn.z, 0.5), full)), ('r = z', sn.chi2(sn.z, full)),
                       ('read in the emitter\'s metric', sn.chi2(r_emitter(sn.z), full))):
            p('    %-31s chi2 %.2f (%+.1f)' % (lab, c, c - flat[3]))

    flat_full = sn.fit(r_flat, 0.01, 0.9, True)[3]
    direct = lambda DL: sn.chi2(DL / (1 + sn.zh))                                             # a luminosity distance given directly
    p('  Segal\'s square law z = tan^2(rho/2): with his flux law F ~ (1+z)/z, D_L ~ sqrt(z/(1+z)): chi2 %.1f (%+.1f); with the areal distance 2r sqrt(z)/(1+z) and (1+z)^2: %+.1f'
      % (direct(np.sqrt(sn.z / (1 + sn.z))), direct(np.sqrt(sn.z / (1 + sn.z))) - flat_full, direct(np.sqrt(sn.z) * (1 + sn.z)) - flat_full))
    low = sn.z < 0.1
    A_ = np.vstack([np.ones(low.sum()), np.log10(sn.z[low])]).T
    w_ = sn.err[low] ** -2.0
    cv = np.linalg.inv(A_.T @ (A_ * w_[:, None]))
    p('  slope of magnitude on log10 z for the %d supernovae below z = 0.1 (diagonal errors): %.2f +- %.2f; a linear law gives 5, a square law 2.5'
      % (low.sum(), (cv @ (A_.T @ (w_ * sn.mb[low])))[1], math.sqrt(cv[1, 1])))

    p('\nE. the view from a lens galaxy')
    b, Om, bs = sn.fit(r_ruler, -1, 2)[0], sn.fit(r_flat, 0.01, 0.9)[0], sn.fit(r_similar, -0.9, 1.9)[0]
    fl = lambda z: quad(lambda y: 1 / math.sqrt(Om * (1 + y) ** 3 + 1 - Om), 0, z)[0]
    rb = lambda z: float(r_ruler(np.float64(z), b))
    e25 = lambda z: float(r_2025(np.float64(z)))
    al = lambda z: float(r_similar(np.float64(z), bs))
    for name, zl, z1, z2, bm, up, dn, src in LENSES:
        p('  %s (z %.3f; %.3f, %.3f): measured %.3f +%.3f -%.3f (%s)' % (name, zl, z1, z2, bm, up, dn, src))
        for lab, v in (('the 2025 metric (ray through the static metric)', ratio_static(zl, z1, z2)), ('the empty universe', ratio_alike(e25, zl, z1, z2)),
                       ('r_b, seen alike from every galaxy', ratio_alike(rb, zl, z1, z2)), ('r_b, distances that add', ratio_add(rb, zl, z1, z2)),
                       ('a law every galaxy sees alike, b %.3f' % bs, ratio_alike(al, zl, z1, z2)), ('flat model', ratio_add(fl, zl, z1, z2))):
            p('    %-48s %.4f  (%+.1f statistical errors)' % (lab, v, (v - bm) / (up if v > bm else dn)))

    p('\nF. the scale at another galaxy, H(z)/H0')
    Hb = lambda z: 0.5 * ((1 + z) ** 2 + 1) / (1 + b * ((1 + z) ** 2 - 1) / ((1 + z) ** 2 + 1))
    for z in (0.5, 1.0, 1.44, 2.0):
        h = 1e-5
        num = 2 * h / float(r_ruler(np.float64(z + h), b) - r_ruler(np.float64(z - h), b))
        p('  z %.2f: r_b with distances that add %.3f (numerically %.3f), the 2025 metric %.3f, a law every galaxy sees alike %.3f, flat model %.3f'
          % (z, Hb(z), num, 1 + z, (1 + z) ** (1 - bs), math.sqrt(Om * (1 + z) ** 3 + 1 - Om)))
    if a.figure:
        fig_laws(a.figure, sn, p)


if __name__ == '__main__':
    main()
