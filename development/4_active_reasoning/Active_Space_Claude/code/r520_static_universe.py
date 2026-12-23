#!/usr/bin/env python3
"""r520 -- where the kernel comes from, what the one-galaxy reading asks of the renderings, and the Solar System on the leaf.

1. The static response of the Einstein static universe (radius ell, perfect fluid of sound speed c_s, Lambda) to a static
   source, derived symbolically (SymPy): the traceless spatial equations force U + Phi = const on the events, hydrostatic
   equilibrium gives dp = -(rho0 + p0) Phi, and the tt equation becomes (Delta + (3 + 1/c_s^2)/ell^2) Phi = 4 pi G s.
   Its even Green's function with a unit pole is F_w = cos(w (chi - pi/2)) / (cos(w pi/2) sin chi), w^2 = 4 + 1/c_s^2;
   F_2 = cos 2chi / sin chi is the leaf's kernel F3 (the incompressible limit, c_s -> infinity).
2. The family against SPARC: the point law of each F_w read as an interpolation function, on the radial acceleration
   relation (weighted by the speed errors plus 0.10 dex) and as a forecast of the withheld outer speeds with a_T of the
   other calibrating galaxies, nothing fitted per galaxy.
3. What the renderings must do: the residual surface gravity C^2 G M_b/ell^2 of the two-disk leaves against mass and
   surface density, and the invariant G M_b/ell^2 without C.
4. The Solar System on the Milky Way's leaf (ell = 23.77 kpc): the extra acceleration, the change in Kepler's third law,
   the apsidal regression, the Sun-Earth constant force, and the universal-MOND reading of the same interpolation function,
   set against the relativistic perihelion advance of Mercury and the Cassini bound on an anomalous acceleration of Saturn.
Needs NumPy, SciPy and SymPy, the r520 data and the cache written by r520_sparc_leaf_fits.py.
Usage:  python r520_static_universe.py [--data DIR] [--cache DIR]
"""
import argparse
import math
import os
import pickle
import sys

import numpy as np
from scipy.optimize import minimize_scalar
from scipy.stats import spearmanr

HERE = os.path.dirname(os.path.abspath(__file__))


def derive_static_response(log):
    import sympy as sp
    t, chi, th, ph = sp.symbols('t chi theta phi', real=True)
    l, eps, p0, cs2, G = sp.symbols('ell epsilon p_0 c_s2 G', positive=True)
    rho0, Lam = sp.symbols('rho_0 Lambda', real=True)
    Phi, Uc = sp.Function('Phi')(chi), sp.Function('U')(chi)
    x = [t, chi, th, ph]
    e2u = sp.exp(2 * eps * Uc)
    g = sp.diag(-(1 + eps * Phi) ** 2, e2u * l ** 2, e2u * l ** 2 * sp.sin(chi) ** 2, e2u * l ** 2 * sp.sin(chi) ** 2 * sp.sin(th) ** 2)
    gi = sp.simplify(g.inv())
    Ga = [[[sp.simplify(sum(gi[a, d] * (sp.diff(g[d, b], x[c]) + sp.diff(g[d, c], x[b]) - sp.diff(g[b, c], x[d])) for d in range(4)) / 2)
            for c in range(4)] for b in range(4)] for a in range(4)]

    def ric(b):
        return sp.simplify(sum(sp.diff(Ga[a][b][b], x[a]) - sp.diff(Ga[a][b][a], x[b])
                               + sum(Ga[a][a][d] * Ga[d][b][b] - Ga[a][b][d] * Ga[d][b][a] for d in range(4)) for a in range(4)))
    Rd = [ric(b) for b in range(4)]
    Rs = sp.simplify(sum(gi[b, b] * Rd[b] for b in range(4)))
    s_, q = sp.Function('s')(chi), sp.Function('q')(chi)
    rho, p = rho0 + eps * (s_ + q / cs2), p0 + eps * q
    uL = [-(1 + eps * Phi), 0, 0, 0]
    E = [sp.expand(sp.series(Rd[b] - g[b, b] * Rs / 2 + Lam * g[b, b] - 8 * sp.pi * G * ((rho + p) * uL[b] ** 2 + p * g[b, b]), eps, 0, 2).removeO())
         for b in range(4)]
    bg = sp.solve([E[0].coeff(eps, 0), E[1].coeff(eps, 0)], [Lam, rho0], dict=True)[0]
    log('background: rho0 + p0 = %s, Lambda = %s' % (sp.simplify(bg[rho0] + p0), sp.simplify(bg[Lam])))
    E1 = [sp.simplify(E[b].coeff(eps, 1).subs(bg)) for b in range(4)]
    tl = sp.simplify(E1[1] / l ** 2 - E1[2] / (l ** 2 * sp.sin(chi) ** 2))
    log('traceless spatial equation x ell^2 tan(chi): %s = 0' % sp.simplify(-tl * l ** 2 * sp.tan(chi)))
    sub = {Uc: -Phi, q: -sp.simplify(bg[rho0] + p0) * Phi}
    E00 = sp.simplify(E1[0].subs(sub).doit())
    lap = sp.diff(sp.sin(chi) ** 2 * sp.diff(Phi, chi), chi) / (l ** 2 * sp.sin(chi) ** 2)
    resid = sp.simplify(E00 - 2 * (lap + (3 + 1 / cs2) * Phi / l ** 2 - 4 * sp.pi * G * s_))
    log('tt equation minus 2 [Delta Phi + (3 + 1/c_s^2) Phi/ell^2 - 4 pi G s]: %s' % resid)
    log('chi-chi equation with U = -Phi and dp = -(rho0 + p0) Phi: %s' % sp.simplify(E1[1].subs(sub).doit()))


def projective_weights(log):
    """The family F_w read as projective weights: the flat Laplacian of R^4 on functions homogeneous of degree k restricts to
    Delta_S3 + k(k+2) on the unit three-sphere, so F_w is the even kernel of weight k = w - 1 (SymPy)."""
    import sympy as sp
    chi, r, k, w = sp.symbols('chi r k omega', positive=True)
    f = sp.Function('f')(chi)
    lapS = lambda h: sp.diff(sp.sin(chi) ** 2 * sp.diff(h, chi), chi) / sp.sin(chi) ** 2
    F = r ** k * f
    lap4 = sp.diff(F, r, 2) + 3 / r * sp.diff(F, r) + lapS(F) / r ** 2
    log('flat Laplacian of R^4 on r^k f(chi) minus r^(k-2) [Delta_S3 f + k(k+2) f]: %s' % sp.simplify(lap4 - r ** (k - 2) * (lapS(f) + k * (k + 2) * f)))
    Fw = sp.cos(w * (chi - sp.pi / 2)) / (sp.cos(w * sp.pi / 2) * sp.sin(chi))
    log('(Delta_S3 + omega^2 - 1) F_omega away from the poles: %s; omega^2 - 1 - k(k+2) at k = omega - 1: %s; 1/c_s^2 = (k+1)^2 - 4 = %s'
        % (sp.simplify(lapS(Fw) + (w ** 2 - 1) * Fw), sp.expand(w ** 2 - 1 - (w - 1) * (w + 1)), sp.factor((k + 1) ** 2 - 4)))
    n = sp.symbols('n', integer=True, nonnegative=True)
    Yn = sp.sin((n + 1) * chi) / sp.sin(chi)
    log('zonal harmonic of degree n, sin((n+1)chi)/sin chi: Delta_S3 Y + n(n+2) Y = %s; parity Y(pi - chi)/Y(chi) for n = 0..4: %s'
        % (sp.simplify(lapS(Yn) + n * (n + 2) * Yn), [sp.simplify((Yn.subs(n, j).subs(chi, sp.pi - chi)) / Yn.subs(n, j)) for j in range(5)]))
    t = sp.symbols('t', positive=True)
    log('degree-one extension of F3 = cos 2chi/sin chi on the chart x0 = 1, minus (1/t - t): %s'
        % sp.simplify(sp.sqrt(1 + t ** 2) * sp.cos(2 * sp.atan(t)) / sp.sin(sp.atan(t)) - (1 / t - t)))
    y = sp.symbols('y1:4', real=True)
    ry = sp.sqrt(sum(v ** 2 for v in y))
    gch = 1 / ry - ry
    log('(delta_jk + y_j y_k) d_j d_k (1/|y| - |y|) in the chart: %s'
        % sp.simplify(sum(((1 if a == b else 0) + y[a] * y[b]) * sp.diff(gch, y[a], y[b]) for a in range(3) for b in range(3))))
    x0, rho = sp.symbols('x0 rho', positive=True)
    hh = x0 ** 2 / rho - rho
    lap = lambda h: sp.diff(h, x0, 2) + sp.diff(rho ** 2 * sp.diff(h, rho), rho) / rho ** 2
    log('flat Laplacian of R^4 off the line rho = 0: on x0^2/rho - rho (degree one, F3) %s; on 1/rho (degree -1, 1/sin chi) %s'
        % (sp.simplify(lap(hh)), sp.simplify(lap(1 / rho))))


def cuscuton_check(log):
    """A cuscuton, L = mu^2 sqrt(2X) - V0, in the static universe: pure pressure, the incompressible static response, and a
    frozen scale factor (SymPy)."""
    import sympy as sp
    t, chi, th, ph = sp.symbols('t chi theta phi', real=True)
    l, eps, mu, v, V0, Xs = sp.symbols('ell epsilon mu v V_0 X', positive=True)
    Phi = sp.Function('Phi')(chi)
    xs = [t, chi, th, ph]
    c = 1 - 2 * eps * Phi
    g = sp.diag(-(1 + 2 * eps * Phi), c * l ** 2, c * l ** 2 * sp.sin(chi) ** 2, c * l ** 2 * sp.sin(chi) ** 2 * sp.sin(th) ** 2)
    gi = g.inv()
    dphi = [v, 0, 0, 0]
    X = -sum(gi[a, b] * dphi[a] * dphi[b] for a in range(4) for b in range(4)) / 2
    Lg = mu ** 2 * sp.sqrt(2 * Xs) - V0
    LX = sp.diff(Lg, Xs).subs(Xs, X)
    L = Lg.subs(Xs, X)
    T = lambda a, b: LX * dphi[a] * dphi[b] + g[a, b] * L
    rho = sp.simplify(T(0, 0) / (-g[0, 0]))
    p = sp.simplify(T(1, 1) / g[1, 1])
    log('cuscuton phi = v t in the conformastatic metric: energy density %s; T_t,chi = %s; pressure to first order %s'
        % (rho, T(0, 1), sp.series(p, eps, 0, 2).removeO()))
    sg = sp.sqrt(-g.det())
    div = sp.diff(sp.simplify(sg * LX * gi[0, 0] * v), t)
    log('field equation, d_mu (sqrt(-g) L_X d^mu phi): %s (static metric)' % div)
    a, N, ph_ = (sp.Function(q)(t) for q in ('a', 'N', 'phi'))
    Lam = sp.symbols('Lambda', positive=True)
    Lmini = -3 * a * sp.diff(a, t) ** 2 / (8 * sp.pi * N) + 3 * N * a / (8 * sp.pi) - Lam * N * a ** 3 / (8 * sp.pi) + mu ** 2 * a ** 3 * sp.diff(ph_, t) - N * a ** 3 * V0
    from sympy.calculus.euler import euler_equations
    eqs = euler_equations(Lmini, [a, N, ph_], t)
    log('closed homogeneous universe with the cuscuton (phi increasing): the phi equation is %s' % sp.simplify(eqs[2].lhs))
    adot0 = {sp.diff(a, t, 2): 0, sp.diff(a, t): 0}
    eN = sp.simplify(eqs[1].lhs.subs(adot0).subs(N, 1))
    ea = sp.simplify(eqs[0].lhs.subs(adot0).subs(N, 1))
    sol = sp.solve([eN, ea], [Lam, sp.diff(ph_, t)], dict=True)[0]
    log('static: Lambda = %s, mu^2 dphi/dt = %s (= rho0 + p0)' % (sp.simplify(sol[Lam]), sp.simplify(mu ** 2 * sol[sp.diff(ph_, t)])))


def F_omega_U(chi, w):
    c0 = math.cos(w * math.pi / 2)
    F1 = (-w * np.sin(w * (chi - math.pi / 2)) * np.sin(chi) - np.cos(w * (chi - math.pi / 2)) * np.cos(chi)) / (c0 * np.sin(chi) ** 2)
    return -np.tan(chi) * F1


def C_omega(w):
    return (1 - w * w) / math.cos(w * math.pi / 2)


def nu_omega(x, w):
    tt = 1 / (C_omega(w) * np.sqrt(x))
    return tt * F_omega_U(np.arctan(tt), w)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--data', default=os.path.join(HERE, 'data'))
    ap.add_argument('--cache', default=os.path.join(HERE, 'cache'))
    a = ap.parse_args(argv)
    sys.path.insert(0, HERE)
    import r520_sparc_leaf_fits as M
    log = print
    log('1. the static response of the Einstein static universe (SymPy)')
    derive_static_response(log)
    log('\n1b. the family as projective weights (SymPy)')
    projective_weights(log)
    log('\n1c. a cuscuton holds the static universe and gives the incompressible member (SymPy)')
    cuscuton_check(log)
    chis = np.linspace(1e-4, math.pi / 2 - 1e-4, 20001)
    log('   w      c_s^2     plateau C   (1 + w^2)/2   U > 0 on the hemisphere')
    for w in (1.2, 1.5, 2.0, math.sqrt(5), 2.5, 2.8):
        ics = w * w - 4
        log('  %.4f  %8s  %9.4f   %.4f   %s' % (w, 'inf' if abs(ics) < 1e-12 else '%.4f' % (1 / ics), C_omega(w), (1 + w * w) / 2,
                                               bool(np.all(F_omega_U(chis, w) > 0))))
    log('   nu_2 against the leaf point law: max relative difference %.1e' % float(np.max(np.abs(nu_omega(np.geomspace(1e-4, 1e4, 60), 2.0)
                                                                                                / M.nu_leaf(np.geomspace(1e-4, 1e4, 60)) - 1))))
    gals = M.load(a.data)
    summ = M.stage_data(gals, lambda *z: None)
    log('\n2. the family against SPARC')
    gb, go, eg = [], [], []
    for g in gals:
        if g['Q'] == 3 or g['Inc'] < 30:
            continue
        ok = (g['V'] > 0) & (g['eV'] / g['V'] < 0.1) & (g['Vcat2'] > 0)
        gb += list(g['Vcat2'][ok] / g['R'][ok] * M.KPC_TO_MS2); go += list(g['V'][ok] ** 2 / g['R'][ok] * M.KPC_TO_MS2)
        eg += list(2 * g['eV'][ok] / (g['V'][ok] * math.log(10)))
    gb, go, eg = map(np.array, (gb, go, eg))
    sig = np.sqrt(eg ** 2 + 0.10 ** 2)
    base = None
    log('   w      c_s^2     weighted chi2 (%d radii)   best a / 1.2e-10   outer RMS with a_T, nothing fitted (km/s)   weight k = w - 1' % len(gb))
    for w in (0.0, 0.5, 0.9, 1.2, 1.5, 1.8, 2.0, 2.1, math.sqrt(5), 2.5, 2.8):
        f = lambda la: float(np.sum(((np.log10(go) - np.log10(nu_omega(gb / 10 ** la, w) * gb)) / sig) ** 2))
        r = minimize_scalar(f, bounds=(-11.5, -9), method='bounded')
        _, ou, _ = M.algebraic_forecast(gals, lambda z, w=w: nu_omega(z, w))
        if abs(w - 2.0) < 1e-12:
            base = r.fun
        log('  %.4f  %8s  %10.1f   %8.3f   %8.2f   %+.2f' % (w, 'inf' if abs(w * w - 4) < 1e-12 else '%.4f' % (1 / (w * w - 4)), r.fun, 10 ** r.x / 1.2e-10, M.pooled(ou), w - 1))
    log('   (weighted chi2 relative to w = 2 are the differences of the third column from %.1f)' % base)
    scan = []
    for w in np.arange(0.0, 2.901, 0.05):
        if abs(w - 1.0) < 0.02:
            continue
        f = lambda la: float(np.sum(((np.log10(go) - np.log10(nu_omega(gb / 10 ** la, w) * gb)) / sig) ** 2))
        scan.append((minimize_scalar(f, bounds=(-11.5, -9), method='bounded').fun, w))
    best = min(scan)
    log('   scan of w from 0 to 2.9 in steps of 0.05: smallest weighted chi2 %.1f at w = %.2f (weight k = %+.2f, c_s^2 = %.3f)'
        % (best[0], best[1], best[1] - 1, 1 / (best[1] ** 2 - 4)))
    RES0 = pickle.load(open(os.path.join(a.cache, 'r520_sample_results.pkl'), 'rb'))
    _, ou0, _ = M.algebraic_forecast(gals, lambda z: nu_omega(z, 0.999))
    _, ou_emp, _ = M.algebraic_forecast(gals, M.nu_rar, M.A0_UNIT / M.KPC_TO_MS2)
    line = '   weight zero (w = 0.999, C = %.4f against 4/pi = %.4f): outer RMS %.2f km/s' % (C_omega(0.999), 4 / math.pi, M.pooled(ou0))
    for lab, base in (('iso', RES0['outer']['iso']), ('nfw', RES0['outer']['nfw']), ('the empirical relation', ou_emp)):
        gg, ci, nb = M.bootstrap_gain(base, ou0)
        line += '; against %s %+.1f%% [%+.1f, %+.1f], better in %d' % (lab, 100 * gg, 100 * ci[0], 100 * ci[1], nb)
    log(line)
    for lab, nu in (('weight -0.05 (w = 0.95)', lambda z: nu_omega(z, 0.95)), ('weight one, F3', lambda z: nu_omega(z, 2.0)),
                    ('empirical relation', M.nu_rar)):
        f = lambda la: float(np.mean((np.log10(go) - np.log10(nu(gb / 10 ** la) * gb)) ** 2))
        r = minimize_scalar(f, bounds=(-11.5, -9), method='bounded')
        log('   unweighted scatter about the law, at its best scale: %-26s %.3f dex (scale %.3f x 1.2e-10)' % (lab, math.sqrt(r.fun), 10 ** r.x / 1.2e-10))
    log('\n3. what the renderings must do (123 calibrating galaxies, two-disk leaves fitted to all radii)')
    RES = pickle.load(open(os.path.join(a.cache, 'r520_sample_results.pkl'), 'rb'))
    K = M.stage_kernel(a.cache, lambda *z: None)
    KN = M.Kernel(K)
    rows = []
    for g in gals:
        if not g['calib']:
            continue
        p = RES['params']['leaf2'][g['name']]
        C = p['w'][0] * KN.C('tan', p['kappa'][0]) + p['w'][1] * KN.C('tan', p['kappa'][1])
        rows.append((math.log10(M.G * g['Mb'] / p['ell'] ** 2), math.log10(C * C), math.log10(g['Mb'] / g['Rd'] ** 2), math.log10(g['Mb'])))
    lA, lC2, lS, lM = np.array(rows).T
    res = lA + lC2 - math.log10(summ['aT'])
    log('   SD: log G M_b/ell^2 %.3f dex, log C^2 G M_b/ell^2 %.3f dex, log M_b/R_d^2 %.3f dex' % (lA.std(ddof=1), (lA + lC2).std(ddof=1), lS.std(ddof=1)))
    rng = np.random.default_rng(520)
    for lab, xx in (('log M_b', lM), ('log M_b/R_d^2', lS)):
        sl = np.polyfit(xx, res, 1)[0]
        bs = [np.polyfit(xx[i], res[i], 1)[0] for i in (rng.integers(0, len(res), len(res)) for _ in range(2000))]
        rs = spearmanr(xx, res)
        log('   residual surface gravity on %-14s slope %+.3f (95%% %+.3f to %+.3f), Spearman %+.3f (p %.3f)' % (lab, sl, *np.percentile(bs, [2.5, 97.5]), rs.correlation, rs.pvalue))
    log('\n4. the Solar System on the Milky Way leaf')
    GM_sun, GM_earth, AU, G_SI = 1.32712440018e20, 3.986004418e14, 1.495978707e11, 6.6743e-11
    ell = 23.77 * 3.0856775814913673e19
    log('   2 G M_sun/ell^2 = %.3e m/s^2; 2 G M_earth/ell^2 = %.3e m/s^2' % (2 * GM_sun / ell ** 2, 2 * GM_earth / ell ** 2))
    log('   the Sun\'s own acceleration scale 9 G M_sun/ell^2 = %.3e m/s^2 (its modified regime begins at R = ell/3 = %.2f kpc)'
        % (9 * GM_sun / ell ** 2, 23.77 / 3))
    for name, r in (('Mercury', 0.387098), ('Earth', 1.0), ('Saturn', 9.5826), ('Neptune', 30.07)):
        rA = r * AU
        log('   %-8s (r/ell)^2 = %.2e; fractional change of Omega^2 r^3/(G M): %.2e; apsidal regression 3 pi (r/ell)^2 = %.2e rad per orbit'
            % (name, rA ** 2 / ell ** 2, 2 * rA ** 2 / ell ** 2, 3 * math.pi * rA ** 2 / ell ** 2))
    c_SI, a_merc, e_merc = 299792458.0, 0.387098 * AU, 0.205630
    log('   Mercury, relativistic perihelion advance 6 pi G M_sun/(c^2 a (1 - e^2)) = %.3e rad per orbit, for comparison'
        % (6 * math.pi * GM_sun / (c_SI ** 2 * a_merc * (1 - e_merc ** 2))))
    log('   Sun-Earth: Newtonian force %.3e N; constant extra force 2 G M_sun M_earth/ell^2 = %.3e N' % (GM_sun * GM_earth / G_SI / AU ** 2, 2 * GM_sun * GM_earth / G_SI / ell ** 2))
    log('   the same along the geodesic separation, which carries the further factor cos chi: Newton in the areal radius plus (3/2) G M_sun M_earth/ell^2 = %.3e N to leading order'
        % (1.5 * GM_sun * GM_earth / G_SI / ell ** 2))
    BOUND = 1e-14   # Cassini ranging: anomalous radial acceleration of Saturn below 1e-14 m/s^2 (Folkner, as reviewed by Turyshev & Toth 2010)
    log('   against the Cassini bound on Saturn (%.0e m/s^2): the leaf\'s 2 G M_sun/ell^2 is 10^%.2f below it' % (BOUND, math.log10(BOUND / (2 * GM_sun / ell ** 2))))
    log('   the same interpolation function as a universal law: (5/18) a_T = %.3e m/s^2, %.0f times the Cassini bound'
        % (5 / 18 * summ['aT'] * M.KPC_TO_MS2, 5 / 18 * summ['aT'] * M.KPC_TO_MS2 / BOUND))
    log('   medium of the static universe: (rho0 + p0)/c^2 = c^2/(4 pi G ell^2) = %.3e kg/m^3' % (299792458.0 ** 2 / (4 * math.pi * G_SI * ell ** 2)))
    pmw, _ = M.milky_way(KN, a.data)
    from scipy.integrate import quad
    kap = pmw['kappa'][0]
    frac = quad(lambda x: math.exp(-kap * math.sin(x)) * math.sin(x), 0, math.atan(8.122 / pmw['ell']))[0] / quad(lambda x: math.exp(-kap * math.sin(x)) * math.sin(x), 0, math.pi / 2)[0]
    Menc = frac * pmw['f'] * 6e10
    ell_loc = 3 * math.sqrt(M.G * Menc / summ['aT'])
    log('   the local reading at the Sun: baryons inside 8.12 kpc %.2e Msun (%.2f of the Milky Way disk), leaf of that mass by the arena law '
        'ell = 3 sqrt(G M/a_T) = %.1f kpc (the Milky Way fit: %.2f kpc)' % (Menc, frac, ell_loc, pmw['ell']))
    a0 = 1.2e-10
    log('   wide binaries: MOND radius sqrt(G M/a0) with a0 = 1.2e-10 m/s^2: %.0f AU for 1 Msun, %.0f AU for 2 Msun'
        % (math.sqrt(GM_sun / a0) / AU, math.sqrt(2 * GM_sun / a0) / AU))
    for r_kau in (2, 10, 30):
        r = r_kau * 1e3 * AU
        log('   on the leaf a pair separated by %2d kAU has v^2 r/(G M) raised by 2 (r/ell)^2 = %.1e' % (r_kau, 2 * r ** 2 / ell ** 2))
    log('\n5. the rulers at high redshift')
    from scipy.integrate import quad
    lim_flat = quad(lambda z: 1 / math.sqrt(0.334 * (1 + z) ** 3 + 0.666), 0, math.inf, limit=200)[0]
    log('   flat comparison, Omega_m = 0.334: the comoving ruler int_0^inf dz/sqrt(0.334 (1+z)^3 + 0.666) = %.5f (c/H0); its tail falls as (1+z)^(-1/2)' % lim_flat)
    log('   the ruler r_b with b = 1/2: delta + b (1 - cos delta) -> pi/2 + 1/2 = %.5f as delta = arctan(sinh rho) -> pi/2; its tail falls as 1/(1+z)' % (math.pi / 2 + 0.5))
    for z in (2.0, 10.0, 100.0):
        rho = math.log(1 + z); d = math.atan(math.sinh(rho))
        log('   z = %5.1f: flat %.5f, r_b(b = 1/2) %.5f' % (z, quad(lambda u: 1 / math.sqrt(0.334 * (1 + u) ** 3 + 0.666), 0, z)[0], d + 0.5 * (1 - math.cos(d))))


if __name__ == '__main__':
    main()
