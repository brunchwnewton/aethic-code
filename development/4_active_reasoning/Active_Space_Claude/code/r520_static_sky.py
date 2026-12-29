#!/usr/bin/env python3
"""r520 -- matter in a static sky (Paper IV, Subsection "Matter in a static sky").

The metric of Paper IV, eq. (metric2025), holds one galaxy and its second pole.  This script adds matter at rest with one uniform
density and computes what the paper quotes.  Lengths are in units of L = c/H0, Om = 8 pi G rho / (3 H0^2).

  the two equations of a static leaf:   R3 = 16 pi G rho          and   D^2 N = 4 pi G (rho + S) N
  the second pole in them:              8 pi G rho_p = 4/(L r)    and   rho_p + S_p = -rho_p
  with matter:                          r'^2 = 1 - 2 r - Om r^2   and   N'' + 2 N' r'/r = (3 Om/2 - 2/r) N

  A  the identities (SymPy): the pole's terms, the closed form of the space, the expansion with q0 = -Om/2, the trace of the stress
  B  the closed sky: greatest size, the redshift there, where the redshift becomes infinite, two integrators against each other
  C  the supernovae of Pantheon+: the static sky with matter, the same with the pole carried along in two other ways,
     and what curvature alone can do when every galaxy sees the same law
  D  the distances of the DESI survey (data release 2, Table IV of arXiv:2503.14738) with a free ruler, alone and together
     with the supernovae; the same up to z = 1.5, where the markers are galaxies and quasars, and what that says of the pair at 2.33,
     which is read from the absorption of hydrogen; each depth left out in turn; a ruler for every depth; the other two ways to carry
     the pole along; the density that closes space and the density that pulls, fitted separately; growth with depth
  E  the two lenses with sources at two distances
  F  the density that the flat rotation curves of the galaxies add up to, if each pull holds until another is stronger
  G  what the static sky and the flat model give for the size of a distant ruler, and the rate H(z)/H0

Usage:  python r520_static_sky.py --pantheon DIR [--figure FILE]
  --pantheon  a folder with PantheonSH0ES.dat and PantheonSH0ES_STATSYS.cov (see r520_hubble_law.py)
  --figure    also draw fig_static_sky.png of Paper IV
NumPy, SciPy and SymPy, and Matplotlib for the figure.  The one random step, a check of the formula of part F, has a fixed seed.
"""
import argparse
import math
import os
import sys

import numpy as np
import sympy as sp
from scipy.integrate import cumulative_trapezoid, solve_ivp
from scipy.optimize import brentq, minimize, minimize_scalar
from scipy.special import gamma
from scipy.stats import chi2

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import r520_hubble_law as H                                                          # noqa: E402

H0 = 70.0                                                                            # km/s/Mpc
G = 4.30091e-6                                                                       # kpc (km/s)^2 / Msun

# DESI data release 2, Table IV: z, D_M/r_d, error, D_H/r_d, error, correlation; and D_V/r_d at z = 0.295
DESI = ((0.510, 13.588, 0.167, 21.863, 0.425, -0.459), (0.706, 17.351, 0.177, 19.455, 0.330, -0.404), (0.934, 21.576, 0.152, 17.641, 0.193, -0.416),
        (1.321, 27.601, 0.318, 14.176, 0.221, -0.434), (1.484, 30.512, 0.760, 12.817, 0.516, -0.500), (2.330, 38.988, 0.531, 8.632, 0.101, -0.431))
DESI_V = (0.295, 7.942, 0.075)

# galaxies near us. Velocity dispersions: alpha, beta, phi* (h^3 Mpc^-3), sigma* (km/s), Chae 2010, Table 1 (E0 is Choi, Park and Vogeley 2007);
# stellar masses: log M*, phi (Mpc^-3) and alpha of two Schechter functions, Baldry et al. 2012
EARLY, LATE = (2.32, 2.67, 0.008, 161.0), (0.69, 2.10, 0.066, 91.5)
MASSES = (10.66, ((3.96e-3, -0.35), (0.79e-3, -1.47)))

# ------------------------------------------------------------------------------------------------------------- A


def identities():
    l, O, r = sp.symbols('l Omega r', positive=True)
    out = []
    zero = lambda q: sp.simplify(q) == 0
    say = lambda name, val: out.append((name, bool(val)))
    # the empty metric: r = l - l^2/2, N = 1 - l
    r0, N0 = l - l ** 2 / 2, 1 - l
    dens = lambda R: (1 - sp.diff(R, l) ** 2 - 2 * R * sp.diff(R, l, 2)) / R ** 2                       # 8 pi G rho from the constraint
    lap = lambda N, R: sp.diff(N, l, 2) + 2 * sp.diff(N, l) * sp.diff(R, l) / R
    say('the empty metric has f = 1 - 2 r = N^2', zero(N0 ** 2 - (1 - 2 * r0)))
    say('its pole is the density 8 pi G rho_p = 4/r', zero(dens(r0) - 4 / r0))
    say('and pushes with rho_p + S_p = -rho_p', zero(lap(N0, r0) / N0 + 2 / r0))
    # with matter
    q = sp.sqrt(O)
    R = (sp.cos(q * l) - 1) / O + sp.sin(q * l) / q
    say("r = (cos ql - 1)/Om + sin(ql)/q, q = sqrt(Om), has r'^2 = 1 - 2 r - Om r^2", zero(sp.diff(R, l) ** 2 - (1 - 2 * R - O * R ** 2)))
    say('and the density 4/r + 3 Om', zero(dens(R) - 4 / R - 3 * O))
    say('its limit without matter is the empty space', zero(sp.limit(R, O, 0) - r0))
    top = (sp.sqrt(1 + O) - 1) / O
    say('the greatest areal radius is (sqrt(1+Om) - 1)/Om', zero(1 - 2 * top - O * top ** 2))
    n2, n3 = sp.symbols('n2 n3')
    N = 1 - l + n2 * l ** 2 + n3 * l ** 3
    eq = sp.series(sp.expand((lap(N, R) - (sp.Rational(3, 2) * O - 2 / R) * N) * l), l, 0, 3).removeO()
    sol = sp.solve([sp.expand(eq).coeff(l, 1), sp.expand(eq).coeff(l, 2)], [n2, n3], dict=True)[0]
    say('N = 1 - l + (Om/4) l^2 + ...', zero(sol[n2] - O / 4))
    z = sp.symbols('z', positive=True)
    a1, a2 = sp.symbols('a1 a2')
    ll = a1 * z + a2 * z ** 2
    one = sp.series(1 / N.subs(sol) - 1, l, 0, 3).removeO().subs(l, ll)
    s = sp.solve([sp.expand(one).coeff(z, 1) - 1, sp.expand(one).coeff(z, 2)], [a1, a2], dict=True)[0]
    DL = sp.expand(sp.series(((1 + z) ** 2 * R.subs(l, ll.subs(s))), z, 0, 3).removeO())
    say('D_L = z + (1 - q0) z^2/2 with q0 = -Om/2', zero(DL.coeff(z, 1) - 1) and zero(DL.coeff(z, 2) - (1 + O / 2) / 2))
    # the stress that is left has no trace beyond the pole's: G_ll + 2 G_thth = -2 (4/r) by the lapse equation
    Nf, Rf = sp.Function('N')(l), sp.Function('R')(l)
    Gll = (sp.diff(Rf, l) ** 2 - 1) / Rf ** 2 + 2 * sp.diff(Nf, l) * sp.diff(Rf, l) / (Nf * Rf)
    Gtt = sp.diff(Nf, l, 2) / Nf + sp.diff(Rf, l, 2) / Rf + sp.diff(Nf, l) * sp.diff(Rf, l) / (Nf * Rf)
    N2 = (sp.Rational(3, 2) * O - 2 / Rf) * Nf - 2 * sp.diff(Nf, l) * sp.diff(Rf, l) / Rf
    trace = (Gll + 2 * Gtt).subs(sp.diff(Nf, l, 2), N2).subs(sp.diff(Rf, l, 2), -1 - O * Rf).subs(sp.diff(Rf, l) ** 2, 1 - 2 * Rf - O * Rf ** 2)
    say('Einstein: the stresses add up to the pole alone, S = -2 rho_p', zero(sp.expand(sp.simplify(trace)) + 8 / Rf))
    Nr = sp.Function('N')(l)
    u = Rf * Nr
    lhs = sp.diff(u, l, 2).subs(sp.diff(Nr, l, 2), (sp.Rational(3, 2) * O - 2 / Rf) * Nr - 2 * sp.diff(Nr, l) * sp.diff(Rf, l) / Rf).subs(sp.diff(Rf, l, 2), -1 - O * Rf)
    say("u = r N obeys u'' = (Om/2 - 3/r) u", zero(sp.expand(lhs) - sp.expand((O / 2 - 3 / Rf) * u)))
    return out

# ------------------------------------------------------------------------------------------------------------- the static sky


def sky(close, pull=None, p=0.0, zmax=2.8, step=0.004):
    """z, r, D_L/(1+z), H/H0, proper distance, clock rate. close: the density that closes space; pull: the one that pulls (the same matter: equal);
    p: both grow with depth as (1+z)^p"""
    pull = close if pull is None else pull

    def rhs(_, y):
        r, rp, N, M = y
        g = N ** (-p)
        return [rp, (1 - rp * rp) / (2 * r) - 2 - 1.5 * close * g * r, M, (1.5 * pull * g - 2 / r) * N - 2 * M * rp / r]
    e = 1e-3
    far = lambda _, y: y[2] - 1 / (1 + zmax)
    end = lambda _, y: y[0] - 1e-3
    far.terminal, end.terminal, end.direction = True, True, -1
    s = solve_ivp(rhs, (e, 4), [e - e * e / 2 - close * e ** 3 / 6, 1 - e - close * e * e / 2, 1 - e + pull * e * e / 4, -1 + pull * e / 2],
                  events=(far, end), rtol=1e-9, atol=1e-11, max_step=step, method='LSODA')
    r, rp, N, M = s.y
    return 1 / N - 1, r, r / N, -M / N, s.t, N


def sky_stress(Om, zmax=2.8):
    """The pole carried along by its stress: p_r = -rho_p, p_t = -rho_p/2 and rho_p from conservation."""
    def rhs(_, y):
        r, rp, N, u = y
        g = -(u * r + rp * rp - 1) / (2 * r * rp)
        return [rp, g * rp - 1.5 * Om * r, N * g, 3 * Om * r * g]
    e = 1e-3
    far = lambda _, y: y[2] - 1 / (1 + zmax)
    end = lambda _, y: y[1] - 2e-3
    far.terminal, end.terminal = True, True
    s = solve_ivp(rhs, (e, 4), [e - e * e / 2, 1 - e, 1 - e + Om * e * e / 4, 4.0], events=(far, end), rtol=1e-9, atol=1e-11, max_step=0.004, method='LSODA')
    r, rp, N, u = s.y
    return 1 / N - 1, r, r / N, (u * r + rp ** 2 - 1) / (2 * r * rp), s.t, N


def sky_units(Om, n=6001):
    """The pole as a change of units e^{-x} of a static sky whose matter is uniform: S'' = (1 - Om) S, Nhat = sinh(mu x)/(mu S), mu^2 = 1 + Om/2."""
    x = np.linspace(1e-6, 6, n)
    k2, m = 1 - Om, math.sqrt(1 + Om / 2)
    k = math.sqrt(abs(k2))
    S, dS = (np.sinh(k * x) / k, np.cosh(k * x)) if k2 > 1e-9 else (np.sin(k * x) / k, np.cos(k * x)) if k2 < -1e-9 else (x, np.ones_like(x))
    U, dU = np.sinh(m * x) / m, np.cosh(m * x)
    z = np.exp(x) * S / U - 1
    E = np.exp(x) * (1 + dS / S - dU / U)
    k = np.where((S <= 0) | (E <= 0))[0]
    k = k[0] if len(k) else n
    return z[:k], (np.exp(-x) * S)[:k], (S * S / U)[:k], E[:k], x[:k], 1 / (1 + z[:k])


def closed(Om):
    """The space in closed form and the clock from u'' = (Om/2 - 3/r) u by a second integrator."""
    q = math.sqrt(Om)
    r = lambda l: (math.cos(q * l) - 1) / Om + math.sin(q * l) / q
    e = 1e-4
    s = solve_ivp(lambda l, y: [y[1], (Om / 2 - 3 / r(l)) * y[0]], (e, 2 * math.atan(q) / q - 1e-3), [e - 1.5 * e * e, 1 - 3 * e], rtol=1e-11, atol=1e-13,
                  method='DOP853', dense_output=True, events=[lambda l, y: y[0]])
    half = math.atan(q) / q
    zero = s.t_events[0][0]
    return dict(top=(math.sqrt(1 + Om) - 1) / Om, l_top=half, z_top=r(half) / s.sol(half)[0] - 1, l_inf=zero, r_inf=r(zero), clock=lambda l: s.sol(l)[0] / r(l))

# ------------------------------------------------------------------------------------------------------------- the data


ZZ = np.linspace(0, 2.7, 13501)


def flat(Om):
    E = np.sqrt(Om * (1 + ZZ) ** 3 + 1 - Om)
    return ZZ, None, cumulative_trapezoid(1 / E, ZZ, initial=0), E


def ruler(curve, detail=False, s=1.0, use=range(7)):
    """chi^2 of the 13 distances of DESI, or of those at the depths in use, with one free ruler, whose proper size at z is r_d (1+z)^(-s). s = 1 is how the distances are
    published: a length carried along by an expansion, or for a static sky one length of the optical geometry h/N^2. s = 0 is one proper
    length at every depth."""
    z, dm, E = curve[0], curve[2], curve[3]
    f = lambda q: (np.interp(q, z, dm) * (1 + q) ** (s - 1), np.interp(q, z, E) * (1 + q) ** (1 - s))
    D, e = f(DESI_V[0])
    mod, dat, C, k = [(DESI_V[0] * D * D / e) ** (1 / 3)], [DESI_V[1]], np.zeros((13, 13)), 1
    C[0, 0] = DESI_V[2] ** 2
    for q, a, sa, b, sb, rho in DESI:
        D, e = f(q)
        mod += [D, 1 / e]
        dat += [a, b]
        C[k, k], C[k + 1, k + 1], C[k, k + 1], C[k + 1, k] = sa ** 2, sb ** 2, rho * sa * sb, rho * sa * sb
        k += 2
    mod, dat = np.array(mod), np.array(dat)
    on = [j for i in use for j in ((0,) if i == 0 else (2 * i - 1, 2 * i))]           # depth 0 has one distance, the others two
    W = np.zeros((13, 13))
    W[np.ix_(on, on)] = np.linalg.inv(C[np.ix_(on, on)])
    s = float((mod @ W @ dat) / (mod @ W @ mod))
    d = dat - s * mod
    return (float(d @ W @ d), s, d / np.sqrt(np.diag(C)), 100 * d / (s * mod)) if detail else float(d @ W @ d)


def shape(curve):
    """chi^2 of the six pairs of distances when every depth may have a ruler of its own, so that only their ratio counts"""
    return sum(ruler(curve, use=(i,)) for i in range(1, 7))


def best(fun, lo, hi, n=61):
    x = np.linspace(lo, hi, n)
    v = np.array([fun(a) for a in x])
    i = int(np.argmin(v))
    o = minimize_scalar(fun, bounds=(x[max(i - 1, 0)], x[min(i + 1, n - 1)]), method='bounded', options=dict(xatol=1e-5))
    h = lambda a: fun(a) - o.fun - 1
    return o.x, brentq(h, o.x, hi, xtol=1e-4) - o.x, o.x - brentq(h, lo, o.x, xtol=1e-4), o.fun


def number_moment(k):
    """integral of n(V) V^k dV per Mpc^3 with V = sqrt 2 sigma, from the velocity functions; h = 0.7"""
    s = 0
    for a, b, phi, sig in (EARLY, LATE):
        s += phi * (H0 / 100) ** 3 * (math.sqrt(2) * sig) ** k * gamma((a + k) / b) / gamma(a / b)
    return s


def mass_moment(k, a_T, gas=0.0):
    """the same from the stellar masses with V^4 = a_T G M"""
    M, parts = 10 ** MASSES[0], MASSES[1]
    V4 = a_T / 3.24078e-14 * G * M * (1 + gas)                                       # a_T in m/s^2 -> (km/s)^2/kpc
    return sum(phi * V4 ** (k / 4) * gamma(al + 1 + k / 4) for phi, al in parts)


def reach(mom):
    """Om of the flat-space reading when each galaxy pulls with V^2/R and the strongest pull holds, galaxies placed at random"""
    return 8 * math.pi / (3 * H0 ** 2) * gamma(4 / 3) * mom(4) * (4 * math.pi / 3 * mom(6)) ** (-1 / 3)

# ------------------------------------------------------------------------------------------------------------- figure


def figure(path, sn, Om_s, Om_f, p=print):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    import r520_figures as F
    F.house_style()
    fl, st = flat(Om_f), sky(Om_s)
    ref = lambda z: np.interp(z, fl[0], fl[2])
    x, y, e, n = H.bins(sn, ref(sn.z), np.array([0.01, 0.018, 0.026, 0.037, 0.06, 0.11, 0.17, 0.23, 0.30, 0.38, 0.48, 0.62, 0.80, 1.1, 2.3]))
    m0 = sn.offset(ref(sn.z))[1]
    curve = lambda z, c: np.interp(z, c[0], c[2])
    ee = np.linspace(1e-4, 2.7, 4000)
    empty = (ee, None, np.sinh(np.log1p(ee)), 1 + ee)
    fig, (a, b) = plt.subplots(1, 2, figsize=(6.5, 3.0), gridspec_kw=dict(width_ratios=(1, 1.12)))
    z = np.geomspace(0.01, 2.3, 400)
    a.axhline(0, color=F.NAVY, lw=1.1, ls=(0, (4, 1.6)), label='flat model')
    for c, col, ls, lab in ((empty, F.MUTED, (0, (1, 1.2)), 'static, empty'), (st, F.BRICK, '-', 'static, critical density')):
        a.plot(z, 5 * np.log10(curve(z, c) / ref(z)) + sn.offset(curve(sn.z, c))[1] - m0, color=col, ls=ls, lw=1.7, label=lab)
    a.errorbar(x, y, e, fmt='o', ms=3.4, color=F.POINT, lw=0.9, zorder=5, label='Pantheon+, in bins')
    a.set_xscale('log')
    a.set_xlim(0.0095, 2.5)
    a.set_ylim(-0.19, 0.30)
    a.set_xticks([0.01, 0.03, 0.1, 0.3, 1, 2])
    a.set_xticklabels(['0.01', '0.03', '0.1', '0.3', '1', '2'])
    a.minorticks_off()
    a.set_xlabel('redshift $z$')
    a.set_ylabel('magnitudes against the flat model')
    a.set_title('Supernovae')
    a.legend(loc='upper left', fontsize=7.4, handlelength=2.3, borderaxespad=0.3)
    sf, ss = ruler(fl, True)[1], ruler(st, True, use=range(6))[1]                     # the ruler of the static sky from the depths up to 1.5
    zz = np.linspace(0.2, 2.45, 300)
    E = lambda q, c: np.interp(q, c[0], c[3])
    b.axhline(0, color=F.NAVY, lw=1.1, ls=(0, (4, 1.6)))
    b.plot(zz, 100 * (ss * curve(zz, st) / (sf * ref(zz)) - 1), color=F.BRICK, lw=1.7, label='static, across')
    b.plot(zz, 100 * (ss / E(zz, st) / (sf / E(zz, fl)) - 1), color=F.TEAL, lw=1.7, label='static, along')
    q = np.array(DESI)
    b.errorbar(q[:, 0] - 0.012, 100 * (q[:, 1] / (sf * ref(q[:, 0])) - 1), 100 * q[:, 2] / (sf * ref(q[:, 0])), fmt='o', ms=4, color=F.BRICK, lw=1.0, label='DESI, across')
    b.errorbar(q[:, 0] + 0.012, 100 * (q[:, 3] * E(q[:, 0], fl) / sf - 1), 100 * q[:, 4] * E(q[:, 0], fl) / sf, fmt='s', ms=4, color=F.TEAL, mfc='white', mew=1.2, lw=1.0, label='DESI, along')
    b.set_xlim(0.2, 2.5)
    b.set_ylim(-7.4, 14.4)
    b.set_yticks([-4, 0, 4, 8, 12])
    b.annotate('read from the\nabsorption\nof hydrogen', xy=(2.32, -1.2), xytext=(2.12, -4.9), ha='center', va='center', fontsize=7.4, color=F.INK, linespacing=1.05, arrowprops=dict(arrowstyle='-', color=F.MUTED, lw=0.7, shrinkB=1))
    b.set_xlabel('redshift $z$')
    b.set_ylabel('distance against the flat model (%)')
    b.set_title('Clustering of galaxies')
    b.legend(loc='upper right', fontsize=7.4, ncol=2, handlelength=1.8, columnspacing=1.0, borderaxespad=0.3)
    fig.tight_layout(w_pad=1.6)
    fig.savefig(path)
    p('\nfigure: bins (mean z, offset from the flat model in mag, error, number): ' + '; '.join('%.3f %+.3f %.3f %d' % t for t in zip(x, y, e, n)))
    return fig

# ------------------------------------------------------------------------------------------------------------- main


def main(argv=None, p=print):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--pantheon', required=True)
    ap.add_argument('--figure')
    a = ap.parse_args(argv)

    p('A. identities')
    good = identities()
    for name, ok in good:
        p('  %-4s %s' % ('ok' if ok else 'FAIL', name))
    assert all(v for _, v in good)

    p('\nB. the closed sky (lengths in c/H0)')
    for Om in (1.0, 1.126, 1.275):
        c = closed(Om)
        s = sky(Om, zmax=40)
        dev = max(abs(c['clock'](l) / N - 1) for l, N in zip(s[4][5::7], s[5][5::7]))
        p('  density %.3f: greatest areal radius %.4f at the proper distance %.3f and z = %.2f; infinite redshift at the proper distance %.4f, r = %.3f; two integrators agree to %.0e'
          % (Om, c['top'], c['l_top'], c['z_top'], c['l_inf'], c['r_inf'], dev))

    sn = H.Supernovae(a.pantheon)
    on = lambda c: np.interp(sn.z, c[0], c[2])
    good = lambda c, z=2.35: c[0].max() >= z and np.all(np.diff(c[0]) > 0)
    chi = lambda c: sn.chi2(on(c)) if good(c, sn.z.max()) else 1e6
    lo = best(lambda o: chi(flat(o)), 0.2, 0.5)
    X0 = lo[3]
    p('\nC. supernovae: %d, z %.4f to %.4f, full covariance' % (len(sn.z), sn.z.min(), sn.z.max()))
    p('  flat model                                             Omega_m %.3f +%.3f -%.3f  chi2 %.2f' % (lo[0], lo[1], lo[2], X0))
    p('  the empty static metric                                                        %+.1f' % (sn.chi2(np.sinh(np.log1p(sn.z))) - X0))
    curv = lambda K: sn.chi2(np.sinh(math.sqrt(K) * np.log1p(sn.z)) / math.sqrt(K) if K > 1e-9 else np.sin(math.sqrt(-K) * np.log1p(sn.z)) / math.sqrt(-K) if K < -1e-9 else np.log1p(sn.z))
    k = best(curv, -1.0, 5.0)
    p('  static and alike from every galaxy, curvature free     -K L^2 %.2f +%.2f -%.2f      %+.1f' % (k[0], k[1], k[2], k[3] - X0))
    one = {}
    for name, f, hi in (('static with matter', sky, 2.0), ('  the same, the stress of the pole kept', sky_stress, 1.45), ('  the same, the pole as a change of units', sky_units, 1.0)):
        b = one[name] = best(lambda o: chi(f(o)), 0.0, hi)
        p('  %-52s   density %.3f +%.3f -%.3f  %+.1f' % (name, b[0], b[1], b[2], b[3] - X0))
    p('  static with matter at the critical density, nothing free                       %+.1f' % (chi(sky(1.0)) - X0))
    p('  two pictures of the same matter: q0 = -Om/2 at rest, +Om/2 expanding; the flat model above has q0 = %+.2f' % (1.5 * lo[0] - 1))

    p('\nD. the 13 distances of DESI, one free ruler')
    rul = lambda c: ruler(c) if good(c) else 1e6
    tot = lambda c: chi(c) - X0 + rul(c)
    ee = np.linspace(1e-6, 2.7, 6001)
    emp = (ee, None, np.sinh(np.log1p(ee)), 1 + ee)
    p('  the empty static metric: chi2 %.0f' % ruler(emp))
    f1, f2 = best(lambda o: rul(flat(o)), 0.2, 0.45), best(lambda o: tot(flat(o)), 0.2, 0.45)
    p('  flat model: alone Omega_m %.3f +%.3f -%.3f, chi2 %.1f; with the supernovae %.3f +%.3f -%.3f, %+.1f and %.1f, together %.1f' % (*f1, *f2[:3], chi(flat(f2[0])) - X0, rul(flat(f2[0])), f2[3]))
    s1, s2 = best(lambda o: rul(sky(o)), 0.5, 1.9), best(lambda o: tot(sky(o)), 0.5, 1.9)
    p('  static with matter: alone %.3f +%.3f -%.3f, chi2 %.1f; with the supernovae %.3f +%.3f -%.3f, %+.1f and %.1f, together %.1f' % (*s1, *s2[:3], chi(sky(s2[0])) - X0, rul(sky(s2[0])), s2[3]))
    near = range(6)                                                                  # the six depths up to z = 1.484, eleven distances
    part = lambda c, use: ruler(c, use=use) if good(c) else 1e6
    tail = lambda x, n: float(chi2.sf(x, n))
    p('  a misfit as large by chance, two numbers fitted to the 13: static %.1e, flat %.2f' % (tail(s1[3], 11), tail(f1[3], 11)))
    fn, sn_ = best(lambda o: part(flat(o), near), 0.15, 0.5), best(lambda o: part(sky(o), near), 0.6, 1.7)
    fj, sj = best(lambda o: chi(flat(o)) - X0 + part(flat(o), near), 0.2, 0.45), best(lambda o: chi(sky(o)) - X0 + part(sky(o), near), 0.6, 1.7)
    p('  up to z = 1.5, 11 distances: flat %.3f +%.3f -%.3f, chi2 %.1f (by chance %.2f); static %.3f +%.3f -%.3f, chi2 %.1f (by chance %.2f)' % (*fn, tail(fn[3], 9), *sn_, tail(sn_[3], 9)))
    p('    with the supernovae: flat %.3f +%.3f -%.3f, %+.1f and %.1f, together %.1f; static %.3f +%.3f -%.3f, %+.1f and %.1f, together %.1f'
      % (*fj[:3], chi(flat(fj[0])) - X0, part(flat(fj[0]), near), fj[3], *sj[:3], chi(sky(sj[0])) - X0, part(sky(sj[0]), near), sj[3]))
    c1 = sky(1.0)
    x, k1, _, _ = ruler(c1, True, use=near)
    q = DESI[-1]
    D, e = float(np.interp(q[0], c1[0], c1[2])), float(np.interp(q[0], c1[0], c1[3]))
    p('    at exactly the critical density, nothing free but the ruler: chi2 %.1f; the supernovae %+.1f; c/(H0 r_d) = %.2f; q0 = -1/2, and %+.2f in the flat model fitted to the supernovae' % (x, chi(c1) - X0, k1, 1.5 * lo[0] - 1))
    p('    it puts the pair at z = 2.33 at %.2f across and %.3f along; measured %.2f and %.3f, %+.1f%% and %+.1f%%, %+.1f and %+.1f errors' % (k1 * D, k1 / e, q[1], q[3], 100 * (q[1] / k1 / D - 1), 100 * (q[3] * e / k1 - 1), (q[1] - k1 * D) / q[2], (q[3] - k1 / e) / q[4]))
    for name, f, x0, x1 in (('static', sky, 0.6, 1.8), ('flat', flat, 0.15, 0.5)):
        v = [best(lambda o: part(f(o), [i for i in range(7) if i != j]), x0, x1, 31) for j in range(7)]
        p('    %-6s with one depth left out (0.295, 0.51, 0.71, 0.93, 1.32, 1.48, 2.33): chi2 %s at the densities %s' % (name, ' '.join('%.1f' % t[3] for t in v), ' '.join('%.2f' % t[0] for t in v)))
    for name, f, x0, x1 in (('static', sky, 0.6, 1.8), ('flat', flat, 0.15, 0.5)):
        v = best(lambda o: shape(f(o)) if good(f(o)) else 1e6, x0, x1)
        p('    %-6s with a ruler for every depth, the ratio of the two directions alone: density %.3f +%.3f -%.3f, chi2 %.1f for 5 degrees of freedom' % (name, *v))
    for name, f, x0, x1 in (('the stress of the pole kept', sky_stress, 0.4, 1.4), ('the pole as a change of units', sky_units, 0.2, 1.2)):
        v, w = best(lambda o: part(f(o), near), x0, x1, 41), best(lambda o: part(f(o), range(7)), x0, x1, 41)
        p('    %-29s up to z = 1.5: density %.2f, chi2 %.1f; all 13: %.2f, %.0f' % (name, v[0], v[3], w[0], w[3]))
    fx = minimize_scalar(lambda o: ruler(sky(o), s=0.0) if good(sky(o)) else 1e9, bounds=(0.1, 1.9), method='bounded', options=dict(xatol=1e-4))
    fix = (fx.x, 0, 0, fx.fun)
    pw = lambda w: minimize_scalar(lambda o: ruler(sky(o), s=w) if good(sky(o)) else 1e9, bounds=(0.6, 1.9), method='bounded', options=dict(xatol=1e-4))
    ws = np.linspace(0.90, 1.06, 81)
    pv = np.array([pw(w).fun for w in ws])
    k = int(np.argmin(pv))
    ins = ws[pv <= pv[k] + 1]
    free = (ws[k], ins.max() - ws[k], ws[k] - ins.min(), pv[k])
    p('  the ruler above has the proper size r_d/(1+z) at z, as the distances are published: one length of the optical geometry of the static sky')
    p('    one proper length at every depth instead: chi2 %.0f at the best density, %.2f, and %.0f at %.3f' % (fix[3], fix[0], ruler(sky(s2[0]), s=0.0), s2[0]))
    p('    proper size (1+z)^(-s) with s free: s = %.2f +%.2f -%.2f, density %.2f, chi2 %.1f' % (free[0], free[1], free[2], pw(free[0]).x, free[3]))
    for name, c in (('flat model', flat(f2[0])), ('static with matter', sky(s2[0]))):
        _, s, pull, pc = ruler(c, True)
        p('    %-18s data against the curve in %%: V(0.295) %+.1f; ' % (name, pc[0]) + '; '.join('z %.3f across %+.1f along %+.1f' % (q[0], pc[1 + 2 * i], pc[2 + 2 * i]) for i, q in enumerate(DESI)))
        p('    %-18s in errors: ' % '' + ' '.join('%+.1f' % v for v in pull) + '; c/(H0 r_d) = %.2f' % s)
    m = minimize(lambda v: tot(sky(v[0], v[1])), [1.0, 1.2], method='Nelder-Mead', options=dict(xatol=1e-5, fatol=1e-4))
    h = 0.01
    g = lambda i, j: tot(sky(m.x[0] + i * h, m.x[1] + j * h))
    HH = np.array([[g(1, 0) + g(-1, 0) - 2 * m.fun, (g(1, 1) - g(1, -1) - g(-1, 1) + g(-1, -1)) / 4], [0, g(0, 1) + g(0, -1) - 2 * m.fun]]) / h ** 2
    HH[1, 0] = HH[0, 1]
    C = np.linalg.inv(HH / 2)
    p('  the density that closes space %.3f +- %.3f and the density that pulls %.3f +- %.3f, fitted separately: together %.1f' % (m.x[0], math.sqrt(C[0, 0]), m.x[1], math.sqrt(C[1, 1]), m.fun))
    tn = lambda c: chi(c) - X0 + part(c, near)
    m = minimize(lambda v: tn(sky(v[0], v[1])), [1.0, 1.0], method='Nelder-Mead', options=dict(xatol=1e-5, fatol=1e-4))
    g = lambda i, j: tn(sky(m.x[0] + i * h, m.x[1] + j * h))
    HH = np.array([[g(1, 0) + g(-1, 0) - 2 * m.fun, (g(1, 1) - g(1, -1) - g(-1, 1) + g(-1, -1)) / 4], [0, g(0, 1) + g(0, -1) - 2 * m.fun]]) / h ** 2
    HH[1, 0] = HH[0, 1]
    C = np.linalg.inv(HH / 2)
    p('    the same up to z = 1.5: %.2f +- %.2f and %.2f +- %.2f, together %.1f' % (m.x[0], math.sqrt(C[0, 0]), m.x[1], math.sqrt(C[1, 1]), m.fun))
    q = minimize(lambda v: tot(sky(v[0], None, v[1])), [1.2, 0.1], method='Nelder-Mead', options=dict(xatol=1e-4, fatol=1e-3))
    grow = best(lambda w: minimize_scalar(lambda o: tot(sky(o, None, w)), bounds=(0.6, 1.7), method='bounded', options=dict(xatol=1e-4)).fun, -0.5, 0.8, 14)
    p('  one density that grows as (1+z)^w: w = %.2f +%.2f -%.2f, density %.2f, together %.1f' % (grow[0], grow[1], grow[2], q.x[0], q.fun))

    p('\nE. the two lenses (measured ratio; static ray through the metric; offset in statistical errors)')
    for name, c in (('empty', None), ('with matter, %.2f' % one['static with matter'][0], sky(one['static with matter'][0], zmax=2.9)), ('with matter, %.2f' % s2[0], sky(s2[0], zmax=2.9)), ('at the critical density', sky(1.0, zmax=2.9))):
        v = []
        for lens, zl, z1, z2, bm, up, dn, src in H.LENSES:
            if c is None:
                x = H.ratio_static(zl, z1, z2)
            else:
                I = cumulative_trapezoid(c[5] / c[1] ** 2, c[4], initial=0)
                f = lambda t: np.interp(t, c[0], I)
                x = (f(z1) - f(zl)) / (f(z2) - f(zl))
            v.append('%s %.4f (%+.1f; measured %.3f)' % (lens, x, (x - bm) / (up if x > bm else dn), bm))
        p('  %-23s %s' % (name, '; '.join(v)))

    p('\nF. what the flat rotation curves of the galaxies add up to')
    p('  from the velocity functions (Chae 2010, V = sqrt 2 sigma): sum n V^4 = %.3e, sum n V^6 = %.3e: density %.2f' % (number_moment(4), number_moment(6), reach(number_moment)))
    for aT, lab in ((1.75e-10, 'the constant from light'), (1.48e-10, 'the constant from the curves')):
        p('  from the stellar masses (Baldry et al. 2012), V^4 = a G M with %s: %.2f, with a quarter more mass in gas %.2f' % (lab, reach(lambda k: mass_moment(k, aT)), reach(lambda k: mass_moment(k, aT, 0.25))))
    rng = np.random.default_rng(520)                                                 # a check of the closed formula: galaxies drawn from the same functions, random places
    box, t, inv = 40.0, [], []
    for _ in range(16):
        V = np.concatenate([math.sqrt(2) * sig * rng.gamma(al / be, size=rng.poisson(phi * (H0 / 100) ** 3 * (2 * box) ** 3)) ** (1 / be) for al, be, phi, sig in (EARLY, LATE)])
        V = V[V > 40]                                                                # the slowest hold next to nothing
        X = rng.uniform(-box, box, (len(V), 3))
        for x in rng.uniform(-box / 2, box / 2, (1500, 3)):
            i = int(np.argmax(V ** 2 / np.sqrt(((X - x) ** 2).sum(1))))
            t.append(4 * math.pi / 3 * number_moment(6) * (math.sqrt(((X[i] - x) ** 2).sum()) / V[i] ** 2) ** 3)     # should be distributed as exp(-t) ...
            inv.append(V[i] ** -2.0)                                                 # ... and the speed of the holder as n V^6
    p('  check of the formula, 16 random skies, 24,000 places: mean of t %.3f (1), of t^2 %.2f (2), of 1/V^2 against its expectation %.3f (1)'
      % (np.mean(t), np.mean(np.square(t)), np.mean(inv) / (number_moment(4) / number_moment(6))))
    f1_ = 4 * math.pi / 3 * number_moment(3) / H0 ** 3
    p('  radius out to which a galaxy with 200 km/s holds, if all space is filled at random: %.1f Mpc; share of space inside V/H0: %.2f' % (200 ** 2 * (4 * math.pi / 3 * number_moment(6)) ** (-1 / 3), f1_))
    p('  ordinary matter: Omega_b h^2 = 0.02237 is %.3f of the critical density at 70 km/s/Mpc; the critical density is %.0f times that' % (0.02237 / 0.49, 1 / (0.02237 / 0.49)))

    p('\nG. a distant ruler at the critical density: areal radius r = D_A in c/H0, and the rate H/H0')
    far = sky(1.0, zmax=12)
    Z = np.linspace(0, 12, 60001)
    E = np.sqrt(f2[0] * (1 + Z) ** 3 + 1 - f2[0])
    D = cumulative_trapezoid(1 / E, Z, initial=0) / (1 + Z)
    for z in (0.5, 1.0, 1.5, 2.0, 3.0, 5.0, 7.0, 10.0):
        r, d = np.interp(z, far[0], far[1]), np.interp(z, Z, D)
        p('  z %4.1f: static %.4f, flat %.4f, ratio %.2f; H/H0 static %.2f, flat %.2f, empty %.2f' % (z, r, d, r / d, np.interp(z, far[0], far[3]), np.interp(z, Z, E), 1 + z))
    c13 = (np.interp(1.3, far[0], far[3]) / np.interp(1.3, Z, E)) * 2.3 ** 3 * 0.5
    p('  half of the stars seen here had formed by z = 1.3 (Madau and Dickinson 2014): read in the static sky, %.1f times as much stellar mass per volume there as here' % c13)
    if a.figure:
        figure(a.figure, sn, 1.0, f2[0], p)
    p('\nall checks passed')


if __name__ == '__main__':
    main()
