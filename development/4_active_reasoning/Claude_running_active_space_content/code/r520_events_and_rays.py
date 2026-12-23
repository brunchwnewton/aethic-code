#!/usr/bin/env python3
"""r520 -- a galaxy read once as events and once as rays, with the Hubble parameter imposed and nothing fitted (December 22, 2026).

The law (Paper III, Subsection "Events and rays"):
    V^2(R) = b(R) + (2G/(pi l)) [ M_r(R) (1 + R^2/l^2) - M_b R^2/l^2 ],        l^2 = 4 G M_b/(c H0).
b is the Newtonian squared speed of the catalogued stars and gas (the matter as events). The second term is the same matter spread
evenly along the phase circle of the leaf (the matter as rays) with the kernel F0, that is Newton's law for a line of mass
M_b/(pi l) per unit length with the uniform compensation of a closed space. M_r(R) is the baryonic mass inside R when the surface
density of each component carries the weight (1 + R^2/l^2)^-2 of the area of the rays and is brought back to its catalogued mass.
The coefficient 4 is the reading that light sees the sphere of rays, whose radius is l/2.

  1  the formula against direct integration over a disk;
  2  the 1,079 withheld outer speeds of 132 SPARC galaxies with H0 = 70 km/s/Mpc, against the empirical relation, for three stellar
     mass-to-light ratios, with the bootstrap over galaxies, and the H0 that the galaxies themselves return;
  3  the neighbouring choices that were tried: other coefficients, other weights, no visible matter, a point in place of the disk;
  4  the Milky Way with the matter measured near the Sun (Bovy and Rix 2013), against Eilers et al. (2019);
  5  the speeds that weak lensing infers between 50 and 300 kpc (Mistele et al. 2024, ApJL 969, L3, their table of flat speeds).

Usage:  python r520_events_and_rays.py --cache DIR [--data DIR] [--figure FILE]
        (DIR with r520_kernel_img.npz, which r520_sparc_leaf_fits.py builds; NumPy, SciPy and SymPy, and Matplotlib with
        r520_figures.py for the figure; about half a minute)
"""
import argparse
import math
import os
import sys

import numpy as np
from scipy.special import j1

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import r520_hidden_normal as HN                                                      # noqa: E402
import r520_sparc_leaf_fits as M                                                     # noqa: E402

G, C, SI = M.G, 299792.458, M.KPC_TO_MS2                                             # kpc (km/s)^2/Msun, km/s, (km/s)^2/kpc in m/s^2
RATIOS = (0.5, 0.6, 0.7)


def radius(m, h0, k=4.0):
    return math.sqrt(k * G * m / (C * h0 / 1000.0))


def running(R, f):
    return np.concatenate([[0.0], np.cumsum(0.5 * (f[1:] + f[:-1]) * np.diff(R))])


def rays(at, R, S, Mc, l, j=-1):
    """The squared speed of the matter as rays at the radii at; S the ring densities (surface density times R) of the components on the
    image grid R, Mc their masses, weight c^(3-j) with c = (1 + R^2/l^2)^(-1/2)."""
    w = (1 + (R / l) ** 2) ** (-(3 - j) / 2)
    inside = np.zeros_like(R)
    for k, s in S.items():
        q = running(R, s * w)
        inside += q * Mc[k] / q[-1]
    t2 = (np.asarray(at) / l) ** 2
    return 2 * G / (math.pi * l) * (np.interp(at, R, inside) * (1 + t2) - sum(Mc.values()) * t2)


def prepare(gals, KI, ups):
    """Rings, masses and the Newtonian squared speed of every galaxy at the stellar ratio ups (bulges 1.4 times that)."""
    fam, out = dict(M.IMG_FAMILIES), {}
    for g in gals:
        basis = M.baryon_basis(g)
        D = M.decompose_baryons(KI, g, basis)
        cat = dict(gas=1.33 * g['MHI'] * 1e9, disk=ups * (g['L36'] * 1e9 - g['Lb']), bulge=1.4 * ups * g['Lb'])
        R = np.concatenate([[0.0], np.geomspace(1e-3 * g['Rd'], 60 * max(h for _, h in basis), 1500)])
        S, Mc = {}, {}
        for k, d in D.items():
            if cat[k] <= 0:
                continue
            s = np.zeros_like(R)
            for (f, h), w in zip(basis, d['w']):
                if w > 0:
                    s += w * (R / h) ** fam[f] * np.exp(-np.minimum(R / h, 700)) / (h * h * math.factorial(fam[f] + 1))
            S[k], Mc[k] = s * R, cat[k]
        b = g['Vgas'] * np.abs(g['Vgas']) + ups * g['Vdisk'] * np.abs(g['Vdisk']) + 1.4 * ups * g['Vbul'] * np.abs(g['Vbul'])
        out[g['name']] = (R, S, Mc, b)
    return out


def law(g, P, h0=70.0, k=4.0, j=-1, visible=True, point=False):
    R, S, Mc, b = P[g['name']]
    l = radius(sum(Mc.values()), h0, k)
    add = 2 * G * sum(Mc.values()) / (math.pi * l) if point else rays(g['R'], R, S, Mc, l, j)
    return np.sqrt(np.clip((b if visible else 0.0) + add, 0.0, None))


def empirical(g, P, a=1.2e-10):
    b = P[g['name']][3]
    return np.sqrt(np.clip(M.nu_rar(np.clip(b / g['R'] * SI / a, 1e-9, None)) * b, 0.0, None))


def errors(f, gals, fc):
    cut = lambda s: M.pooled({g['name']: (f(g) - g['V'])[s(g)] for g in fc})
    return cut(lambda g: slice(g['ntrain'], None)), cut(lambda g: slice(0, g['ntrain'])), M.pooled({g['name']: f(g) - g['V'] for g in gals})


def check(p):
    nd, nf = 700, 361
    d, f = (np.arange(nd) + 0.5) / nd * np.pi / 2, (np.arange(nf) + 0.5) / nf * np.pi
    l, h, worst = 3.5, 2.5, 0.0
    w = np.exp(-np.minimum(l * np.tan(d) / h, 700)) * np.cos(d) ** 4 * np.tan(d) / np.cos(d) ** 2
    w /= w.sum()
    R = np.concatenate([[0.0], np.geomspace(1e-4, 60 * h, 6000)])

    def phi(x):                                                                     # (2/pi) ln sin of the angle between two rays
        c = np.cos(2 * x) * np.cos(2 * d)[:, None] + np.sin(2 * x) * np.sin(2 * d)[:, None] * np.cos(f)[None, :]
        return float((w[:, None] * 0.5 * np.log(np.clip((1 - c) / 2, 1e-14, 1))).sum() / nf) * 2 / np.pi
    for x in (0.4, 0.8, 1.1, 1.3, 1.4):
        a = math.tan(x) * (phi(x + 2e-3) - phi(x - 2e-3)) / 4e-3
        b = float(rays([l * math.tan(x)], R, dict(disk=np.exp(-R / h) * R), dict(disk=1.0), l)[0]) * l / G
        worst = max(worst, abs(a - b))
    p('1. the formula against direct integration over an exponential disk: largest difference %.0e of GM/l' % worst)


def sample(p, gals, fc, PP):
    n = np.array([g['N'] - g['ntrain'] for g in fc])
    boots = np.random.default_rng(1438).integers(0, len(fc), (4000, len(fc)))
    grid = np.arange(30, 181, 2.5)
    sq = lambda f: np.array([np.sum((f(g) - g['V'])[g['ntrain']:] ** 2) for g in fc])
    p('\n2. withheld outer speeds of %d galaxies (%d speeds), H0 = 70 km/s/Mpc, nothing fitted' % (len(fc), n.sum()))
    curves = {}
    for u in RATIOS:
        P = PP[u]
        a, e = errors(lambda g: law(g, P), gals, fc), errors(lambda g: empirical(g, P), gals, fc)
        s, t = sq(lambda g: law(g, P)), sq(lambda g: empirical(g, P))
        q = np.sqrt(s[boots].sum(1) / t[boots].sum(1))
        H = np.array([sq(lambda g: law(g, P, h0=h)) for h in grid])
        best = grid[np.argmin(np.array([x[boots].sum(1) for x in H]), 0)]
        curves[u] = np.sqrt(H.sum(1) / n.sum())
        off = np.array([np.mean(np.log10(law(g, P)[g['ntrain']:] / g['V'][g['ntrain']:])) for g in fc])
        lm = np.array([math.log10(sum(P[g['name']][2].values())) for g in fc])
        sd = lm - np.array([math.log10(2 * math.pi * g['Rd'] ** 2) for g in fc])
        p('  stellar ratio %.1f: outer %.2f, inner %.2f, all radii of 175 galaxies %.2f km/s; empirical relation %.2f, %.2f, %.2f' % ((u,) + a + e))
        p('      ratio of the outer errors %.3f, 95%% %.3f to %.3f; better in %d of %d galaxies; H0 returned %.0f, 95%% %.0f to %.0f km/s/Mpc'
          % ((math.sqrt(s.sum() / t.sum()),) + tuple(np.percentile(q, [2.5, 97.5])) + (int(np.sum(s < t)), len(fc), grid[int(np.argmin(H.sum(1)))]) + tuple(np.percentile(best, [2.5, 97.5]))))
        p('      mean log10(law/observed) %+.3f, scatter %.3f dex; slope with log mass %+.3f, with log surface density %+.3f' % (off.mean(), off.std(), np.polyfit(lm, off, 1)[0], np.polyfit(sd, off, 1)[0]))
    fine = np.arange(0.50, 0.701, 0.02)
    KI_ = PP['KI']
    ret = []
    for u in fine:
        P = prepare(gals, KI_, u)
        H = np.array([sq(lambda g: law(g, P, h0=h)).sum() for h in grid])
        i = int(np.clip(np.argmin(H), 1, len(grid) - 2))
        c = np.polyfit(grid[i - 1:i + 2], H[i - 1:i + 2], 2)
        ret.append(-c[1] / (2 * c[0]))
    p('  the galaxies return H0 = 70 at the stellar ratio %.2f' % np.interp(-70, -np.array(ret), fine))
    return grid, curves


def neighbours(p, gals, fc, PP):
    p('\n3. neighbouring choices at H0 = 70, outer error in km/s for the stellar ratios %s' % ', '.join('%.1f' % u for u in RATIOS))
    row = lambda lab, **kw: p('  %-62s %s' % (lab, '  '.join('%6.2f' % errors(lambda g: law(g, PP[u], **kw), gals, fc)[0] for u in RATIOS)))
    row('the law: coefficient 4, weight of the rays (j = -1)')
    for k in (1.0, 2.0, 8.0):
        row('coefficient %g' % k, k=k)
    for j in (3, 0, -2):
        row('coefficient 4, weight j = %d' % j, j=j)
    row('coefficient 4, the rays of a point of the same mass', point=True)
    row('coefficient 4, the rays alone, without the visible matter', visible=False)
    row('coefficient 1, the rays alone, without the visible matter', visible=False, k=1.0)
    for lab, a in (('1.2e-10', 1.2e-10), ('c H0/(2 pi) = 1.08e-10', C * 0.07 * SI / (2 * math.pi))):
        p('  %-62s %s' % ('empirical function with a0 = ' + lab, '  '.join('%6.2f' % errors(lambda g: empirical(g, PP[u], a), gals, fc)[0] for u in RATIOS)))
    r = errors(lambda g: law(g, PP[0.5], visible=False, k=1.0), gals, fc)
    p('  rays alone, coefficient 1, stellar ratio 0.5: inner radii %.2f km/s' % r[1])


def own_rays(d, R, h0=70.0):
    """The rays of the Milky Way's visible matter d at the radii R; also its mass and the radius of its leaf."""
    m = d[0][0] + d[1][0] + HN.BULGE
    l = radius(m, h0)
    X = np.concatenate([[0.0], np.geomspace(1e-4, 300, 6000)])
    S = {i: np.exp(-X / h) * X for i, (_, h, _) in enumerate(d)}
    S['bulge'] = np.exp(-X / 0.05) * X
    return rays(R, X, S, {0: d[0][0], 1: d[1][0], 'bulge': HN.BULGE}, l), m, l


def own(star, R):
    """The Milky Way: mass, leaf, Newtonian squared speed and rays for the matter measured near the Sun, stars 38 +- 4 Msun/pc^2."""
    d, K = HN.visible(star), HN.K
    vn = np.array([sum(2 * np.pi * G * r * np.trapezoid(q / (2 * np.pi) * (1 + (K * h) ** 2) ** -1.5 * j1(K * r) * K, K) for q, h, _ in d) + G * HN.BULGE / r for r in R])
    vr, m, l = own_rays(d, R)
    return m, l, vn, vr, d


def milky_way(p, data):
    E = M.eilers(data)
    at = (5.3, 8.122, 15.2, 21.2)
    p('\n4. the Milky Way, nothing fitted: speeds at %s kpc; observed %s' % (', '.join('%g' % x for x in at), np.round(np.interp(at, E['R'], E['V'])).astype(int)))
    for star in (38.0, 34.0, 42.0):
        m, l, vn, vr, d = own(star, E['R'])
        v = np.sqrt(vn + vr)
        rl = HN.curve(d, l, HN.F0, HN.dF0, E['R'])
        p('  stars %.0f Msun/pc^2 near the Sun: M_b = %.2e Msun, l = %.2f kpc; visible %s, rays %s, together %s, rms %.1f km/s at %d radii from 5 to 25 kpc; pull at 1.1 kpc %.1f (measured 68 +- 4)'
          % (star, m, l, np.round(np.interp(at, E['R'], np.sqrt(vn))).astype(int), np.round(np.interp(at, E['R'], np.sqrt(vr))).astype(int), np.round(np.interp(at, E['R'], v)).astype(int),
             math.sqrt(np.mean((v - E['V']) ** 2)), len(v), HN.flat_space(d)[1]))
        p('      the round leaf of the same radius with F0: %s, rms %.1f km/s, pull %.1f' % (np.round(np.interp(at, E['R'], rl)).astype(int), math.sqrt(np.mean((rl - E['V']) ** 2)), HN.round_leaf(d, l, HN.F0, HN.dF0, 1500, 451)[1]))
        hs = np.arange(20, 181, 1.0)
        r = [np.mean((np.sqrt(vn + own_rays(d, E['R'], h)[0]) - E['V']) ** 2) for h in hs]
        p('      H0 returned by the law %.0f km/s/Mpc, rms %.1f km/s' % (hs[int(np.argmin(r))], math.sqrt(min(r))))
    a = C * 0.07 * SI
    p('  far out V^4 = G M_b c H0/pi^2: a0 = %.2e m/s^2 at 70 km/s/Mpc, %.2f of 1.2e-10, so speeds fall to %.2f of the empirical relation' % (a / math.pi ** 2, a / math.pi ** 2 / 1.2e-10, (a / math.pi ** 2 / 1.2e-10) ** 0.25))
    p('  the leaf of 7.8e10 Msun has l = %.1f kpc' % radius(7.8e10, 70.0))


LENSING = ((10.10, 137.3, 11.5), (10.66, 182.1, 10.8), (10.96, 204.7, 8.2), (11.29, 260.2, 6.2))        # log10 M_b, km/s, statistical error


def lensing(p):
    p('\n5. weak lensing, all galaxies, averaged from 50 to 300 kpc (statistical errors; a mass error of 0.1 dex moves a speed by 6%)')
    r = 1 / ((1 / 50.0 - 1 / 300.0) / math.log(6.0))                                 # the radius of the mean of 1/R, uniform in log R
    chi = [0.0, 0.0]
    for lm, v, e in LENSING:
        gm = G * 10 ** lm
        a = math.sqrt(gm / r + math.sqrt(gm * C * 0.07) / math.pi)
        x = gm / r ** 2 * SI / 1.2e-10
        b = math.sqrt(gm / r * float(M.nu_rar(np.array([x]))[0]))
        chi[0] += ((v - a) / e) ** 2
        chi[1] += ((v - b) / e) ** 2
        p('  M_b = %.2e Msun: lensing %.0f +- %.0f; the law %.0f (%+.0f%%); the empirical relation at 1.2e-10 %.0f (%+.0f%%)' % (10 ** lm, v, e, a, 100 * (a / v - 1), b, 100 * (b / v - 1)))
    p('  chi^2 of the four bins, statistical errors alone: the law %.1f, the empirical relation %.1f' % tuple(chi))
    best = min((sum(((v - math.sqrt(G * 10 ** lm / r + math.sqrt(G * 10 ** lm * C * h / 1000) / math.pi)) / e) ** 2 for lm, v, e in LENSING), h) for h in np.arange(40, 400, 1.0))
    p('  the four bins return H0 = %.0f km/s/Mpc (chi^2 %.1f)' % (best[1], best[0]))


def figure(path, data, grid, curves, emp):
    """Left: the Milky Way with nothing fitted. Right: the pooled outer error of the 132 galaxies against the H0 that sets the scale."""
    import matplotlib.pyplot as plt
    import r520_figures as F
    F.house_style()
    E = M.eilers(data)
    x = np.linspace(4.0, 25.0, 85)
    lo, hi = (np.sqrt(sum(own(q, x)[2:4])) for q in (34.0, 42.0))
    _, _, vn, vr, _ = own(38.0, x)
    fig, (a, b) = plt.subplots(1, 2, figsize=(6.0, 2.75))
    a.fill_between(x, lo, hi, color=F.TEAL, alpha=0.18, lw=0)
    a.plot(x, np.sqrt(vn + vr), color=F.TEAL, lw=1.9)
    a.plot(x, np.sqrt(vn), color=F.BRICK, lw=1.2, ls=(0, (4, 2)))
    a.plot(x, np.sqrt(vr), color=F.PURPLE, lw=1.4, ls=(0, (1, 1.2)))
    a.errorbar(E['R'], E['V'], yerr=[E['sm'], E['sp']], fmt='o', ms=2.4, color=F.POINT, lw=0.7, zorder=5)
    a.set_xlabel('radius (kpc)')
    a.set_ylabel('circular speed (km/s)')
    a.set_xlim(3.4, 26)
    a.set_ylim(80, 292)
    a.set_title('Our galaxy, nothing fitted')
    for q, r, t, c in ((9.4, 262, 'the law', F.TEAL), (14.6, 233, 'measured', F.POINT), (15.4, 163, 'as rays', F.PURPLE), (4.2, 103, 'as events: the\nvisible matter', F.BRICK)):
        a.text(q, r, t, color=c, fontsize=8, va='center')
    look = {0.5: '#5fa9ae', 0.6: F.TEAL, 0.7: '#0a3f43'}
    b.axvspan(67, 74, color=F.SHADE, lw=0, zorder=0)
    b.axhline(emp, color=F.OCHRE, lw=1.1, ls=(0, (4, 2)))
    for u, c in look.items():
        k = int(np.argmin(curves[u]))
        b.plot(grid, curves[u], color=c, lw=1.7, label='ratio %.1f' % u)
        b.plot(grid[k], curves[u][k], 'o', ms=4.6, color=c, mec='white', mew=0.8, zorder=5)
    for x0, y0, t, c, h in ((70.5, 37.4, 'measured', F.INK, 'center'), (138, emp - 1.0, 'empirical relation, ratio 0.5', '#8a5a12', 'right')):
        b.text(x0, y0, t, color=c, fontsize=8, va='center', ha=h)
    b.legend(loc='upper left', bbox_to_anchor=(0.425, 0.915), handlelength=1.5, borderaxespad=0, labelspacing=0.25)
    b.set_xlim(28, 141)
    b.set_ylim(18.4, 38.6)
    b.set_xlabel(r'$H_0$ that sets the scale (km/s/Mpc)')
    b.set_ylabel('error on outer speeds (km/s)')
    b.set_title('132 galaxies, one number')
    fig.tight_layout(w_pad=1.6)
    fig.savefig(path)
    return fig


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--cache', required=True)
    ap.add_argument('--data', default=os.path.join(HERE, 'data'))
    ap.add_argument('--figure')
    a = ap.parse_args(argv)
    gals = M.load(a.data)
    fc = [g for g in gals if g['ntrain'] is not None]
    KI = M.KernelImg(dict(np.load(os.path.join(a.cache, 'r520_kernel_img.npz'))))
    PP = {u: prepare(gals, KI, u) for u in RATIOS}
    PP['KI'] = KI
    check(print)
    grid, curves = sample(print, gals, fc, PP)
    neighbours(print, gals, fc, PP)
    milky_way(print, a.data)
    lensing(print)
    if a.figure:
        figure(a.figure, a.data, grid, curves, errors(lambda g: empirical(g, PP[0.5]), gals, fc)[0])


if __name__ == '__main__':
    main()
