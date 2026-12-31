#!/usr/bin/env python3
"""r520 -- galaxy by galaxy (R1506): the outer speeds of Paper III, Section 3, and the constant that each galaxy shows, Paper IV, Subsection 1.1.

  1  the four lens speeds: the constant k on a fine grid, for the law between 50 and 300 kpc and for its plateau alone;
  2  the 1,079 outer speeds of 132 galaxies, for the law and for the empirical relation, with the constant from light, from all these curves and,
     for each galaxy, from the other 131; as they come and zoomed to the last speed of the inner two thirds; the errors with every speed counted
     once and with every galaxy counted once, with paired bootstrap intervals over the galaxies;
  3  the one constant of a picture in which free bodies run straight (SymPy): its curvature, the density of the action, the law and the orbits;
  4  Lambda = V^4/(3 G^2 M^2) for the 123 galaxies with a flat speed and for our own, from the speed and the visible mass alone; how it goes
     with the mass; the same through the whole curve; what matter and what a bare push of this size would be.

Writes galaxy_outer_speeds.csv (one row for each stellar ratio, galaxy and outer radius: observed and predicted speeds in km/s),
galaxy_scores.csv (one row for each stellar ratio and galaxy: number of outer speeds, constants used, mean square errors in (km/s)^2) and
galaxy_constants.csv (one row for each of the 123 galaxies; until R1518 its error left the inclination out) to --out, and with --figure draws fig_local_constant.png of Paper IV.

The data are the tables of the SPARC catalogue in ../short-replay (Lelli, McGaugh and Schombert 2016, see the README there).

Usage:  python r520_galaxies.py --data ../short-replay --cache DIR [--out DIR] [--figure FILE]
        (DIR keeps the two tables of the kernel; they are built there first, some minutes; then a minute)
"""
import argparse
import csv
import math
import os
import sys
from collections import defaultdict

import numpy as np
import sympy as sp

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import r520_leaf_law as LL                                                           # noqa: E402

M = LL.M
SEED, DRAWS = 1506, 20000
H0, OM_FLAT = 70.0, 0.304                                                            # km/s/Mpc; the flat model fitted in Paper IV
CKMS = LL.C


def sample(data, cache):
    """The sample of r520_leaf_law.py from the CSV tables of the short replay."""
    rows = lambda f: list(csv.DictReader(open(os.path.join(data, f), encoding='utf-8-sig', newline='')))
    cat = {r['name']: r for r in rows('catalog.csv')}
    rot = defaultdict(list)
    for r in rows('rotation.csv'):
        rot[r['name']].append(r)
    one = dict(L36='L', MHI='HI', Rd='h', Reff='Re', Vf='V', Inc='i', Q='Q')
    col = dict(R='R', V='V', eV='e', Vgas='gas', Vdisk='disk', Vbul='bul', SBd='sd', SBb='sb')
    M.read_table1 = lambda path: {n: {k: float(cat[n][x]) for k, x in one.items()} for n in rot}
    M.read_massmodels = lambda path, names: {n: {k: np.array([float(t[x]) for t in sorted(rot[n], key=lambda y: float(y['R']))]) for k, x in col.items()} for n in names}
    s = LL.Sample(data, cache)
    s.spline(1.0)
    return s, cat


def paired(a, b, w, idx):
    """Root mean square errors of two forecasts from their mean squares by galaxy, with weights w, and the interval of their ratio."""
    a, b = a * w, b * w
    r = np.sqrt(a[idx].sum(1) / b[idx].sum(1))
    return math.sqrt(a.sum() / w.sum()), math.sqrt(b.sum() / w.sum()), math.sqrt(a.sum() / b.sum()), *np.percentile(r, [2.5, 97.5])


def lens(p):
    p('1. the four lens speeds (log10 of the visible mass, km/s, error): %s' % '; '.join('%.2f, %.1f, %.1f' % t for t in LL.LENSING))
    F, ks = LL.kernel(1.0), np.arange(20.0, 60.01, 0.05)
    law = np.array([[LL.lens_speed(F, 10 ** lm, k) for lm, _, _ in LL.LENSING] for k in ks])
    flat = np.array([[(9 * LL.G * 10 ** lm * CKMS * H0 / 1000 / k) ** 0.25 for lm, _, _ in LL.LENSING] for k in ks])
    v, e = np.array([t[1] for t in LL.LENSING]), np.array([t[2] for t in LL.LENSING])
    out = {}
    for name, f in (('the law, 50 to 300 kpc', law), ('its plateau alone', flat)):
        c = (((f - v) / e) ** 2).sum(1)
        i, on = int(np.argmin(c)), ks[c <= c.min() + 4]
        j = int(np.argmin(abs(ks - 35)))
        out[name] = (ks[i], on[0], on[-1])
        p('  %-24s k = %.1f (%.1f to %.1f at two errors), chi^2 %.2f for three degrees of freedom; speeds at k = 35: %s' % (name, ks[i], on[0], on[-1], c[i], ', '.join('%.1f' % x for x in f[j])))
    a = CKMS * H0 / 1000 / LL.G / 1e6                                                # c H0/G in Msun/pc^2
    k = out['the law, 50 to 300 kpc']
    p('  M_b/l^2 = %.0f Msun/pc^2 at k = 35 (%.0f to %.0f)' % (a / 35, a / k[2], a / k[1]))


def forecasts(s, out, p):
    p('\n2. %d galaxies with at least nine speeds, %d outer speeds' % (len(s.fc), s.n))
    n = s.out.astype(float)
    idx = np.random.default_rng(SEED).integers(0, len(s.fc), (DRAWS, len(s.fc)))
    ks, acc = np.arange(16, 91, 1.0), np.arange(0.4, 2.6, 0.02) * 1e-10
    points, scores = [], []
    for u in (0.5, 0.6, 0.7):
        (k, *_), (a, *_) = LL.from_light(u)
        L = np.array([s.misses(lambda q: s.law(q, u, x)) for x in ks])
        E = np.array([s.misses(lambda q: s.empirical(q, u, x)) for x in acc])
        kc, ac = ks[L.sum(1).argmin()], acc[E.sum(1).argmin()]
        ko, ao = ks[(L.sum(1)[:, None] - L).argmin(0)], acc[(E.sum(1)[:, None] - E).argmin(0)]
        ms = defaultdict(list)
        for i, q in enumerate(s.fc):
            t, y = q['ntrain'], q['V']
            zoom = lambda v: v * y[t - 1] / max(v[t - 1], 1e-3)
            f = dict(leaf_light=s.law(q, u, k), emp_light=s.empirical(q, u, a), leaf_curves=s.law(q, u, kc), emp_curves=s.empirical(q, u, ac),
                     leaf_others=s.law(q, u, ko[i]), emp_others=s.empirical(q, u, ao[i]), carried=np.full(q['N'], y[t - 1]))
            for name in ('leaf_light', 'emp_light', 'leaf_curves', 'emp_curves'):
                f[name + '_zoom'] = zoom(f[name])
            for name, v in f.items():
                ms[name].append(float(np.mean((v[t:] - y[t:]) ** 2)))
            for m in range(t, q['N']):
                points.append(dict(stellar_ratio=u, galaxy=q['name'], R_kpc=q['R'][m], V_observed=y[m], **{x: round(float(v[m]), 3) for x, v in f.items()}))
            scores.append(dict(stellar_ratio=u, galaxy=q['name'], speeds=q['N'], outer_speeds=q['N'] - t, visible_mass=round(sum(LL.catalog(q, u).values())), k_light=k, a_light=a, k_curves=kc, a_curves=round(ac, 13),
                               k_others=ko[i], a_others=round(ao[i], 13), **{x: round(v[-1], 4) for x, v in ms.items()}))
        p('  stellar ratio %.1f: from light k = %.1f, a = %.2e m/s^2; from the curves k = %.0f, a = %.2e' % (u, k, a, kc, ac))
        for x, y in (('leaf_light', 'emp_light'), ('leaf_curves', 'emp_curves'), ('leaf_others', 'emp_others'), ('leaf_light_zoom', 'emp_light_zoom'), ('leaf_light_zoom', 'emp_curves_zoom'), ('leaf_light_zoom', 'carried')):
            A, B = np.array(ms[x]), np.array(ms[y])
            r, g = paired(A, B, n, idx), paired(A, B, np.ones_like(n), idx)
            p('    %-16s %-16s by speed %5.2f %5.2f, ratio %.2f (%.2f to %.2f); by galaxy %5.2f %5.2f, ratio %.2f (%.2f to %.2f); better in %d of %d' % ((x, y) + r + g + (int((A < B).sum()), len(A))))
    for name, rec in (('galaxy_outer_speeds.csv', points), ('galaxy_scores.csv', scores)):
        with open(os.path.join(out, name), 'w', newline='') as h:
            w = csv.DictWriter(h, fieldnames=list(rec[0]))
            w.writeheader()
            w.writerows(rec)


def straight(p):
    p('\n3. a picture in which free bodies run straight: h = dR^2/s^4 + R^2 dOmega^2/s^2, s^2 = 1 + K R^2, with K = Lambda/3')
    R, L, GM, c0 = sp.symbols('R Lambda GM c0', positive=True)
    s = sp.sqrt(1 + L * R ** 2 / 3)
    B, d = R / s, lambda f: s ** 2 * sp.diff(f, R)                                   # the areal radius and the derivative along the proper radius
    lap = lambda f: d(d(f)) + 2 * d(B) / B * d(f)
    ric = (-2 * d(d(B)) / B, (1 - d(B) ** 2) / B ** 2 - d(d(B)) / B)                 # the Ricci curvature along and across
    phi = -GM / R + L * GM * R / 3
    V2 = lambda f: R * s ** 2 * sp.diff(f / s, R)
    want = GM / R * (1 + L * R ** 2) / s
    far = sp.sqrt(3 * L) * GM
    line, volume = 2 * sp.integrate(1 / (1 + R ** 2), (R, 0, sp.oo)), 4 * sp.pi * sp.integrate(R ** 2 / (1 + R ** 2) ** 2, (R, 0, sp.oo))
    for name, z in (('its curvature is the same along and across, 2 Lambda/3, and 2 Lambda in all, so the density (R3 - 2 Lambda)/s^4 of the action vanishes at every place', (ric[0] - 2 * L / 3) ** 2 + (ric[1] - 2 * L / 3) ** 2),
                    ("the law without matter, s^2 phi'' + 2 phi'/R = 0, is solved by -GM/R + Lambda GM R/3 and by a constant", s ** 2 * sp.diff(phi, R, 2) + 2 * sp.diff(phi, R) / R),
                    ('and it is (Delta + Lambda) Phi = 0 for Phi = phi/s', lap(phi / s) + L * phi / s),
                    ('V^2 = (GM/R)(1 + Lambda R^2)/sqrt(1 + Lambda R^2/3)', V2(phi) - want),
                    ('a constant c0 in phi adds -c0 Lambda R^2/(3 s), which grows without end', V2(c0) + c0 * L * R ** 2 / 3 / s),
                    ('near the mass V^2 = (GM/R)(1 + 5 Lambda R^2/6 + ...)', sp.series(want * R / GM, R, 0, 4).removeO() - 1 - 5 * L * R ** 2 / 6),
                    ('far out V^4 = 3 Lambda (GM)^2', sp.limit(want, R, sp.oo) - far), ('and V has this value at R = 1/sqrt(Lambda) already', want.subs(R, 1 / sp.sqrt(L)) - far),
                    ('a straight line has the length pi sqrt(3/Lambda)', line - sp.pi), ('the picture has the volume pi^2 (3/Lambda)^(3/2)', volume - sp.pi ** 2),
                    ('at rest at one rate of clocks the density Lambda/8 pi G and the pressure -Lambda/24 pi G go with it: rho + 3 p = 0', L + 3 * (-L / 3)),
                    ("alone, as in de Sitter's space, the constant gives the rate of clocks 1/s, and it pushes", lap(1 / s) + L / s)):
        assert sp.simplify(z) == 0, name
        p('  ok   ' + name)
    x = np.linspace(1 / math.sqrt(3), 60, 200001)                                    # R in units of sqrt(3/Lambda)
    v = np.sqrt((1 + 3 * x ** 2) / (x * np.sqrt(1 + x ** 2)) / 3)
    p('  from R = 1/sqrt(Lambda) on, V stays between %.3f and %.3f of its far value' % (v.min(), v.max()))


def constants(s, cat, out, p, path=None):
    lam0 = 3 * (1 - OM_FLAT) * (H0 / 1000 / CKMS) ** 2                               # the constant of cosmology, per kpc^2
    kpc = 3.0856775814913673e19
    p('\n4. the constant of cosmology, 3 (1 - %.3f) H0^2/c^2 = %.2e per m^2 at H0 = 70' % (OM_FLAT, lam0 / kpc ** 2))
    p('  its length 1/sqrt(Lambda) is %.1f billion light years' % (kpc / math.sqrt(lam0) / 9.4607304725808e15 / 1e9))
    Mg = 6.0e10
    own = 217.0 ** 4 / (3 * (LL.G * Mg) ** 2)
    lam = 3 / LL.radius(Mg, 35.0) ** 2
    for name, z in (('from its speed of 217 km/s at 15 kpc', own), ('from the bending of light by other galaxies, k = 35', lam)):
        p('  our own galaxy, 6.0e10 Msun, %s: Lambda = %.2e per m^2, %.1e times that, 1/sqrt(Lambda) = %.1f kpc' % (name, z / kpc ** 2, z / lam0, 1 / math.sqrt(z)))
        rho = z * CKMS ** 2 / (8 * math.pi * LL.G) / 1e9
        p('    matter with this curvature: %.0f Msun/pc^3; as a bare push at 8.2 kpc: %.1e m/s^2, %.0f times the pull V^2/R at 230 km/s' % (rho, z / 3 * CKMS ** 2 * 8.2 * 1e6 / kpc, z / 3 * CKMS ** 2 * 8.2 / (230 ** 2 / 8.2)))
    p('  the product Lambda G M_b from the bending of light, 3 c H0/35: %.2e m/s^2' % (3 * CKMS * H0 / 1000 / 35 * 1e6 / kpc))
    rec = []
    for q in s.gals:
        if not q['calib']:
            continue
        t, c = cat[q['name']], LL.catalog(q, 0.5)
        m, v, e = sum(c.values()), q['Vf'], float(t['dV'])
        x = v ** 4 / (3 * (LL.G * m) ** 2)
        star = (m - c.get('gas', 0)) / m
        tilt = 4 * math.radians(float(t['di'])) / math.tan(math.radians(float(t['i'])))           # the catalog's error of the flat speed leaves the inclination out
        both = lambda n: math.sqrt((4 * e / v) ** 2 + tilt ** 2 + (2 * n * float(t['dD']) / float(t['D'])) ** 2 + (n * 0.1 * math.log(10) * star) ** 2) / math.log(10)
        err, once = both(2), both(1)                                                             # Lambda has the mass twice, its product with the mass once
        g = np.linspace(-1.2, 1.2, 193)
        w = 1 / np.maximum(q['eV'], 1.0) ** 2
        miss = [np.sum(w * (s.law(q, 0.5, l=math.sqrt(3 / x) * 10 ** y) - q['V']) ** 2) for y in g]
        rec.append(dict(galaxy=q['name'], visible_mass=round(m), flat_speed=v, error_flat_speed=e, Lambda_per_kpc2='%.4e' % x, over_cosmology='%.3e' % (x / lam0), error_dex=round(err, 3), error_of_product_with_mass_dex=round(once, 3),
                        whole_curve_over_cosmology='%.3e' % (x * 10 ** (-2 * g[int(np.argmin(miss))]) / lam0)))
    m, x, y, e = (np.array([float(r[k]) for r in rec]) for k in ('visible_mass', 'over_cosmology', 'whole_curve_over_cosmology', 'error_of_product_with_mass_dex'))
    p('  %d galaxies, visible masses %.1e to %.1e Msun, a factor of %.0f' % (len(rec), m.min(), m.max(), m.max() / m.min()))
    p('  Lambda = V^4/(3 G^2 M^2) over the constant of cosmology: %.1e to %.1e, median %.1e; 1/sqrt(Lambda) from %.2f to %.0f kpc' % (x.min(), x.max(), np.median(x), 1 / math.sqrt(x.max() * lam0), 1 / math.sqrt(x.min() * lam0)))
    idx = np.random.default_rng(SEED).integers(0, len(m), (4000, len(m)))
    b = [np.polyfit(np.log10(m[j]), np.log10(x[j]), 1)[0] for j in idx]
    z = np.log10(m * x)
    width = np.linspace(0, 0.4, 401)                                                 # the spread of the galaxies' own, by its likelihood
    like = []
    for u in width:
        w = 1 / (e ** 2 + u ** 2)
        like.append(0.5 * np.sum(np.log(e ** 2 + u ** 2) + (z - (w * z).sum() / w.sum()) ** 2 * w))
    k, ok = int(np.argmin(like)), width[np.array(like) < min(like) + 0.5]
    p('  it goes as the mass to the power %.2f (%.2f to %.2f); the product Lambda M_b scatters by %.2f dex' % (np.polyfit(np.log10(m), np.log10(x), 1)[0], *np.percentile(b, [2.5, 97.5]), np.std(z)))
    p('  the errors of the catalog in this product (speed, inclination, distance, 0.1 dex in the light of the stars, the mass counted once) are %.2f dex in the median, and the galaxies have a spread of their own of %.2f (%.2f to %.2f)' % (np.median(e), width[k], ok.min(), ok.max()))
    pm = np.median(x * m) * lam0 / 1e6
    p('  Lambda M_b: median %.0f Msun/pc^2 from the flat speeds, %.0f through the whole curves; %.0f from the bending of light, 3 c H0/(k G) with k = 35, ratio of the first and the last %.2f' % (pm, np.median(y * m) * lam0 / 1e6, 3 * CKMS * H0 / 1000 / 35 / LL.G / 1e6, pm / (3 * CKMS * H0 / 1000 / 35 / LL.G / 1e6)))
    with open(os.path.join(out, 'galaxy_constants.csv'), 'w', newline='') as h:
        w = csv.DictWriter(h, fieldnames=list(rec[0]))
        w.writeheader()
        w.writerows(rec)
    if path:
        import matplotlib
        matplotlib.use('Agg')
        import r520_figures as F
        import matplotlib.pyplot as plt
        F.house_style()
        fig, a = plt.subplots(figsize=(4.7, 3.1))
        g = np.geomspace(4e7, 6e11, 50)
        a.plot(g, 3 * CKMS * H0 / 1000 / (35 * LL.G * g) / lam0, color=F.TEAL, lw=1.7, zorder=2)
        a.plot(m, x, 'o', ms=2.9, color=F.POINT, mec='white', mew=0.3, zorder=3)
        a.plot([Mg], [own / lam0], '*', ms=10, color=F.BRICK, mec='white', mew=0.5, zorder=4)
        a.axhline(1, color=F.NAVY, lw=1.2, ls=(0, (4, 1.6)))
        a.set_xscale('log'); a.set_yscale('log')
        a.set_xlim(4e7, 6e11); a.set_ylim(1e-2, 3e15)
        a.set_yticks([1, 1e4, 1e8, 1e12]); a.minorticks_off()
        a.set_xlabel(r'visible mass of the galaxy ($M_\odot$)')
        a.set_ylabel(r'$\Lambda$ over the constant of cosmology')
        a.text(2.1e8, 2.5e14, 'from the bending of light', color=F.TEAL, fontsize=7.6, ha='left', va='center')
        a.text(8e7, 6e10, '123 galaxies,\nfrom $V^4/3G^2M^2$', color=F.POINT, fontsize=7.6, ha='left', va='center')
        a.annotate('our galaxy', xy=(Mg, own / lam0 / 1.6), xytext=(1.5e11, 2.2e8), color=F.BRICK, fontsize=7.6, ha='center', va='center', arrowprops=dict(arrowstyle='-', color=F.BRICK, lw=0.6, shrinkB=2))
        a.text(4.6e7, 6, 'the constant of cosmology', color=F.NAVY, fontsize=7.6, ha='left', va='bottom')
        fig.tight_layout()
        fig.savefig(path)
        plt.close(fig)


def main(argv=None, p=print):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--data', default=os.path.join(HERE, '..', 'short-replay'))
    ap.add_argument('--cache', required=True)
    ap.add_argument('--out', default='.')
    ap.add_argument('--figure')
    a = ap.parse_args(argv)
    lens(p)
    s, cat = sample(a.data, a.cache)
    forecasts(s, a.out, p)
    straight(p)
    constants(s, cat, a.out, p, a.figure)
    p('\nall checks passed')


if __name__ == '__main__':
    main()
