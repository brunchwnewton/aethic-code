#!/usr/bin/env python3
"""r520 -- round R1511 (December 29, 2026): what is carried from the leaf of a galaxy to its picture (Papers III and IV), the hyperbolic
space in which every star is a center (Paper III), the function of a galaxy in flat four-space (Papers II and III), the far pole read by the observer's clock (Paper IV), a stop without a record (Paper I)
and both ends held (the paper on records).

  A  a ring and its picture have one curvature; the leaf stretched by s = 1/cos x is hyperbolic, and free bodies there have the speed of the law
  B  light: a ray that is free on the leaf against twice the pull in the picture, and the constant that the four lens speeds then give
  C  the speed in the picture as s^m V: the power that the 132 galaxies and our own galaxy ask for
  D  the sum of the stars on the hyperbolic space, star for star
  E  the same law as a force between two bodies in flat space (not in the papers)
  F  the far pole beside matter: the supernovae and the 13 distances of DESI, nine forms (only with --pantheon)
  G  the amplitude: the round and its trace, the sum over the normals, blurred dates, the motions that keep an event
  H  both ends held: the two halves of the variation
  I  the leaf in flat four-space: the function of a galaxy as gravity between straight lines through one point, and its 2 as the spin
  J  the sum of D for a field of another spin (only with --spin, two minutes more)

Usage:  python r520_round1511.py --cache DIR [--data ../short-replay] [--pantheon DIR] [--spin]
        (DIR keeps the tables of r520_sparc_leaf_fits.py and r520_leaf_law.py; about two minutes)
"""
import argparse
import math
import os
import sys

import numpy as np
import sympy as sp
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad, solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize_scalar
from scipy.special import i0, i1, k0, k1
from scipy.stats import chi2

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import r520_galaxies as GA                                                            # noqa: E402
import r520_leaf_law as LL                                                            # noqa: E402

M, HN, G = LL.M, LL.HN, LL.G
N_OK = [0, 0]


def ok(name, val, note=''):
    N_OK[0] += bool(val)
    N_OK[1] += 1
    print('  %-4s %s%s' % ('ok' if val else 'FAIL', name, '   ' + note if note else ''))


# ------------------------------------------------------------------------------------------------------------- A

def picture():
    print('A. A ring and its picture, and the leaf stretched')
    x, l, GM = sp.symbols('x l GM', positive=True)
    R, s = l * sp.tan(x), 1 / sp.cos(x)
    zero = lambda e: sp.simplify(sp.trigsimp(sp.simplify(e))) == 0
    B = l * sp.sin(x)                                                                 # areal radius on the leaf, proper radius l x
    ok('a ring has the curvature 1/R on the leaf and in the picture', zero(sp.diff(B, x) / l / B - 1 / R))
    Phi = -GM / l * sp.cos(2 * x) / sp.sin(x)
    pull = sp.diff(Phi, x) / l
    V2 = B * pull / (sp.diff(B, x) / l)
    t = sp.tan(x)
    ok('the speed of a free body on the leaf is V with V^2/R the pull there', zero(V2 - R * pull) and zero(V2 - GM / l * (1 + 3 * t ** 2) / (t * sp.sqrt(1 + t ** 2)).subs(sp.sqrt(1 + t ** 2), s)))
    ok('by the flat ruler of the picture the same body has s V', zero(R / B - s))
    # the ruler s^2 h: proper radius l*sig with dsig = dx/cos x, areal radius R = l sinh sig
    sig = sp.symbols('sigma', positive=True)
    ok('s^2 h is hyperbolic: R = l sinh(sigma) with d sigma = dx/cos x', zero(sp.diff(sp.asinh(sp.tan(x)), x) ** 2 - s ** 2))
    Psi = GM / l * (3 * sig - sp.coth(sig))
    f = sp.diff(Psi, sig) / l
    RH = l * sp.sinh(sig)
    same = lambda e: sp.simplify(e.rewrite(sp.exp)) == 0
    ok("a mass pulls there with GM/R^2 + 3 GM/l^2, Newton's pull and a constant one", same(f - GM / RH ** 2 - 3 * GM / l ** 2))
    VH2 = sp.tanh(sig) * l * f
    ok('and a free body circles with exactly the speed of the law', same(VH2 - GM / l * (1 + 3 * sp.sinh(sig) ** 2) / (sp.sinh(sig) * sp.cosh(sig))))
    lap = lambda g: (sp.diff(g, sig, 2) + 2 * sp.coth(sig) * sp.diff(g, sig)) / l ** 2
    ok('the potential obeys Delta Delta Psi = 0 away from the mass, and Delta Psi = 6 GM coth(sigma)/l^3',
       same(lap(lap(Psi))) and same(lap(Psi) - 6 * GM * sp.coth(sig) / l ** 3), 'so Delta Delta Psi = 4 pi G (Delta - 6/l^2) rho')


# ------------------------------------------------------------------------------------------------------------- B

dF3 = lambda c: (2 * np.sin(2 * c) * np.sin(c) + np.cos(2 * c) * np.cos(c)) / np.sin(c) ** 2          # -F3'


def bend_leaf(p):
    """turn between the two ends in the picture, in GM/(l c^2), of a ray that is free on the leaf and passes at p l"""
    a = math.atan(p)
    f = lambda y: (lambda c: dF3(c) * math.cos(y) / math.sin(c))(math.acos(math.cos(y) * math.cos(a)))
    return 4 * p * quad(f, 0, math.pi / 2, limit=200, points=[min(3 * a, 1.5)])[0]


def bend_pull(p):
    """the same for twice the pull along a straight line of the picture"""
    g = lambda t: (1 + 3 * t * t) / (t * t * math.sqrt(1 + t * t))
    f = lambda z: g(math.hypot(p, z)) * p / math.hypot(p, z)
    return 4 * (quad(f, 0, 10 * p, limit=200)[0] + quad(lambda u: f(1 / u) / u ** 2, 1e-12, 1 / (10 * p), limit=200)[0])


def bend_ray(p, eps=1e-6):
    """the first of the two again, by following the ray over the sphere"""
    a = math.atan(p)
    m, ez, e0 = np.array([math.cos(a), math.sin(a), 0.0]), np.array([0, 0, 1.0]), np.array([1.0, 0, 0])

    def rhs(_, y):
        q, v = y[:3], y[3:]
        c = math.acos(max(-1.0, min(1.0, q[0])))
        k = -2 * eps * dF3(c) * (math.cos(c) * q - e0) / math.sin(c)
        k = k - np.dot(k, v) * v / np.dot(v, v)
        return np.concatenate([v, k - q * np.dot(v, v)])
    end = lambda _, y: y[0]
    end.terminal = True
    s = [solve_ivp(rhs, (0, 3), np.concatenate([m, w * ez]), events=end, rtol=1e-12, atol=1e-14).y_events[0][0] for w in (-1, 1)]
    return (s[0][1] / s[0][2] - s[1][1] / s[1][2]) / eps


def light():
    print('B. Light')
    P = (0.5, 1.0, 10.0, 30.0)
    L, F, R = ([f(p) for p in P] for f in (bend_leaf, bend_pull, bend_ray))
    ok('a ray followed over the sphere turns as the formula says', max(abs(a / b - 1) for a, b in zip(L, R)) < 1e-4)
    ok('far out it turns by 3 pi GM/l c^2, half of what twice the pull gives in the picture', abs(L[-1] - 3 * math.pi) < 2e-3 and abs(F[-1] - 6 * math.pi) < 2e-3,
       'over the pull at R/l = 0.5, 1, 10: %.2f, %.2f, %.2f' % tuple(a / b for a, b in zip(L[:3], F)))
    pg = np.geomspace(1e-2, 3e4, 700)

    def inferred(alpha):                                                              # the speed as the lensing analysis infers it: Delta Sigma, then g = 4 G int Delta Sigma(R/sin a) da
        c = CubicSpline(np.log(pg), [alpha(p) for p in pg])
        D = lambda p: (c(np.log(p)) - c(np.log(p), 1)) / p / (8 * math.pi)
        a = (np.arange(400) + 0.5) / 400 * math.pi / 2
        return lambda r: 2 * math.pi * r * np.mean(D(np.minimum(r / np.sin(a), 2.9e4)))
    out = []
    for name, al in (('free on the leaf', bend_leaf), ('twice the pull', bend_pull)):
        I = inferred(al)
        v = lambda lm, k: math.sqrt(np.mean([G * 10 ** lm / LL.radius(10 ** lm, k) * I(r / LL.radius(10 ** lm, k)) for r in LL.LR]))
        out.append(LL.lens_fit(v, np.arange(3, 60, 0.25)))
        print('       light %-17s: the four lens speeds give k = %.1f (%.1f to %.1f), chi^2 %.1f' % ((name,) + tuple(out[-1])))
    ok('twice the pull returns the constant of Paper III, and a ray free on the leaf a quarter of it', abs(out[1][0] - 35) < 1 and abs(out[0][0] - 9) < 0.6,
       'with it the far speeds are higher by the factor %.2f' % ((35 / out[0][0]) ** 0.25))


# ------------------------------------------------------------------------------------------------------------- C

def power(S, E):
    print('C. The speed in the picture as s^m V: m = 1 free on the leaf, 0 the pull kept, -1 the potential kept')
    ms, R, V = np.arange(-1.0, 1.31, 0.05), E['R'], E['V']
    st = lambda q, u, k: np.sqrt(1 + (q['R'] / LL.radius(sum(LL.catalog(q, u).values()), k)) ** 2)
    got = []
    for u in (0.5, 0.6, 0.7):
        k = LL.from_light(u)[0][0]
        base = {q['name']: (S.law(q, u, k), st(q, u, k)) for q in S.fc}
        H = np.array([S.misses(lambda q: base[q['name']][0] * base[q['name']][1] ** m) for m in ms])
        b = ms[np.argmin(np.array([h[S.boots].sum(1) for h in H]), 0)]
        at = lambda x: S.rms(H[int(np.argmin(abs(ms - x)))])
        got.append((ms[int(np.argmin(H.sum(1)))], np.percentile(b, 2.5), np.percentile(b, 97.5)))
        print('       132 galaxies, stellar ratio %.1f, k from light %.1f: m = %.2f (%.2f to %.2f); errors at m = -1, 0, 1: %.1f, %.1f, %.1f km/s' % ((u, k) + got[-1] + (at(-1), at(0), at(1))))
    ok('the 132 galaxies ask for m = 0 within their errors', all(a <= 0 <= b for _, a, b in got))
    mm, tab = np.arange(-1.5, 1.51, 0.01), []
    for star in (34.0, 38.0, 42.0):
        for k in (30.0, 35.0, 40.0):
            v, l, _, _ = LL.own(S, star, k, R)
            s = np.sqrt(1 + (R / l) ** 2)
            e = [math.sqrt(np.mean((v * s ** m - V) ** 2)) for m in mm]
            tab.append((star, k, mm[int(np.argmin(e))], e[int(np.argmin(abs(mm)))], e[int(np.argmin(abs(mm - 1)))]))
    print('       our own galaxy, 38 speeds from 5 to 25 kpc: m = %.2f with 38 Msun/pc^2 of stars near the Sun and k = 35, %.2f to %.2f over 34 to 42 and k = 30 to 40; errors at m = 0: %.0f to %.0f, at m = 1: %.0f to %.0f km/s'
          % (tab[4][2], min(t[2] for t in tab), max(t[2] for t in tab), min(t[3] for t in tab), max(t[3] for t in tab), min(t[4] for t in tab), max(t[4] for t in tab)))
    r = np.array([8.0, 15.0, 20.0, 25.0])
    v, l, _, _ = LL.own(S, 38.0, 35.0, r)
    s = np.sqrt(1 + (r / l) ** 2)
    print('       at 8, 15, 20, 25 kpc: V %s; s V %s; measured %s' % tuple(', '.join('%.0f' % a for a in q) for q in (v, v * s, np.interp(r, R, V))))
    ok('in our own galaxy the measured curve falls as V does, and s V would rise', v[0] > v[-1] and (v * s)[-1] > 1.2 * (v * s)[0] and all(t[4] > 1.4 * t[3] for t in tab))
    # how much of the turning is seen across the line of sight, beyond the Sun within 30 degrees of the line to the center
    a = np.radians(np.linspace(-30, 30, 121))
    q = [np.mean((8.1 * np.sin(a)) ** 2 / (x * x + 8.1 ** 2 - 2 * x * 8.1 * np.cos(a))) for x in np.linspace(10, 25, 31)]
    print('       share of the square of the rotation speed that is seen along the line of sight, mean over the wedge from 10 to 25 kpc: %.2f' % np.mean(q))


# ------------------------------------------------------------------------------------------------------------- D

YN, YE = LL.YN, LL.YE
XG, WG = leggauss(6)
SN = np.arcsinh(np.exp(YN))


def hats(y):
    q = (y - YN[0]) / (YN[1] - YN[0])
    i = np.floor(q).astype(int)
    f, H = q - i, np.zeros((len(YN), len(y)))
    on = np.where((i >= 0) & (i < len(YN) - 1))[0]
    H[i[on], on] = 1 - f[on]
    H[i[on] + 1, on] = f[on]
    H[0, i < 0] = 1.0
    return H


def ring(s1, s2):
    """3 sigma - coth(sigma) summed round a ring, sigma the hyperbolic distance"""
    a = np.sinh(0.5 * (s1 - s2))[:, None] ** 2 + math.sinh(s1) * np.sinh(s2)[:, None] * np.sin(0.5 * M.PHI)[None, :] ** 2
    a = np.maximum(a, 1e-300)
    return 2 * (6 * np.arcsinh(np.sqrt(a)) - (1 + 2 * a) / (2 * np.sqrt(a * (1 + a)))) @ M.PHW


def spots(s1):
    g = 2.0 ** -np.arange(0, 40) * max(min(s1, 1.0), 1e-6)
    p = np.unique(np.concatenate([[0.0], SN, s1 - g, s1 + g, [s1]]))
    p = p[(p >= 0) & (p <= SN[-1])]
    p = p[np.concatenate([[True], np.diff(p) > 1e-13 * (1 + p[1:])])]
    a, b = p[:-1], p[1:]
    return ((0.5 * (a + b))[:, None] + (0.5 * (b - a))[:, None] * XG[None, :]).ravel(), ((0.5 * (b - a))[:, None] * WG[None, :]).ravel()


class Hyperbolic:
    """V^2 = 2 pi G l (table @ surface density of the picture) for a disk whose stars pull from their places on the hyperbolic space"""

    def __init__(self):
        U = np.zeros((len(YE), len(YN)))
        for i, y in enumerate(YE):
            s1 = math.asinh(math.exp(y))
            h, q = 1e-3 * min(s1, 0.05), []
            for j in (-2, -1, 1, 2):
                x, g = spots(s1 + j * h)
                q.append(hats(np.log(np.sinh(np.maximum(x, 1e-300)))) @ (g * np.sinh(x) * np.cosh(x) * ring(s1 + j * h, x) / (2 * np.pi)))
            U[i] = math.tanh(s1) * (q[0] - 8 * q[1] + 8 * q[2] - q[3]) / (12 * h)
        self.sp = CubicSpline(YE, U, axis=0)
        x, g = spots(0.7)
        self.area = hats(np.log(np.sinh(x))) @ (g * np.sinh(x) * np.cosh(x))

    def speed(self, comps, l, R):
        tot = np.zeros(len(YN))
        for parts, m in comps:
            d = LL.image(parts, l * np.exp(YN))
            z = 2 * np.pi * l * l * (self.area @ d)
            if z > 0:
                tot += d * m / z
        return np.sqrt(np.clip(2 * np.pi * G * l * (self.sp(np.clip(np.log(np.asarray(R) / l), YE[0], YE[-1])) @ tot), 0, None))

    def law(self, S, q, u=0.5, k=35.0):
        c = LL.catalog(q, u)
        return self.speed([(S.parts[q['name']][n], m) for n, m in c.items() if n in S.parts[q['name']]], LL.radius(sum(c.values()), k), q['R'])

    def own(self, star, k, R, gas=13.0):
        d = HN.visible(star, gas)
        mb = sum(m for m, _, _ in d) + HN.BULGE
        l = LL.radius(mb, k)
        return self.speed([([('iexp', h, m)], m) for m, h, _ in d] + [([('iexp', 0.05, HN.BULGE)], HN.BULGE)], l, R), l


def brute(m, h, l, R):
    """an exponential disk by a plain sum over the picture about the point"""
    def Psi(R):
        r = np.concatenate([[0], np.geomspace(1e-5, 60 * h + 4 * R, 1500)])
        rm, dr, a = 0.5 * (r[1:] + r[:-1]), np.diff(r), (np.arange(720) + 0.5) / 720 * 2 * np.pi
        X, Y = R + rm[:, None] * np.cos(a), rm[:, None] * np.sin(a)
        Q = np.hypot(X, Y)
        c = 0.5 * (rm[:, None] ** 2 / l ** 2 - (math.sqrt(1 + R * R / l / l) - np.sqrt(1 + Q * Q / l / l)) ** 2)      # cosh(sigma) - 1
        c = np.maximum(c, 1e-300)
        return G / l * m / (2 * np.pi * h * h) * np.sum(np.exp(-Q / h) * (6 * np.arcsinh(np.sqrt(c / 2)) - (1 + c) / np.sqrt(c * (2 + c))) * rm[:, None] * dr[:, None]) * 2 * np.pi / 720
    e = 1e-3 * R
    return math.sqrt(R * (Psi(R + e) - Psi(R - e)) / (2 * e))


def upward(star, k, z=1.1):
    """pull toward the plane at the height z above the Sun over 2 pi G, Msun/pc^2, on the hyperbolic space, stars at their places in the picture"""
    d = HN.visible(star, 13.0)
    mb = sum(m for m, _, _ in d) + HN.BULGE
    l = LL.radius(mb, k)
    s0, u = math.asinh(HN.R0 / l), z / l
    rho = np.exp(np.linspace(math.log(u / 300), math.log(8.0), 1500))                 # hyperbolic distance in the plane from the foot point
    psi = (np.arange(720) + 0.5) / 720 * np.pi
    ch = np.cosh(rho)[:, None] * math.cosh(s0) - np.sinh(rho)[:, None] * math.sinh(s0) * np.cos(psi)[None, :]
    t = np.sqrt(np.maximum(ch ** 2 - 1, 0))
    dens = sum(m / (2 * math.pi * h * h) * np.exp(-np.minimum(l * t / h, 700)) for m, h, _ in d) * ch                 # mass per hyperbolic area: that of the picture times s
    cs = math.cosh(u) * np.cosh(rho)
    ss = np.sqrt(cs ** 2 - 1)
    f = (3 + 1 / ss ** 2) * math.sinh(u) * np.cosh(rho) / ss * np.sinh(rho) * rho
    k = np.trapezoid(2 * dens.mean(1) * np.pi * f, np.log(rho))
    sb = math.acosh(math.cosh(u) * math.cosh(s0))
    k += HN.BULGE / l ** 2 * (3 + 1 / math.sinh(sb) ** 2) * math.sinh(u) * math.cosh(s0) / math.sinh(sb)
    return k / (2 * math.pi) / 1e6


def stars(S, E):
    print('D. The sum of the stars on the hyperbolic space, star for star')
    H = Hyperbolic()
    t = np.array([0.3, 1.0, 3.0, 10.0])
    p = H.speed([([('iexp', 0.02, 1.0)], 1.0)], 20.0, 20.0 * t) ** 2 * 20.0 / G
    ok('a small body has the speed of the law', np.max(abs(p / ((1 + 3 * t ** 2) / (t * np.sqrt(1 + t ** 2))) - 1)) < 1e-3)
    b = [(brute(5e10, h, l, r), H.speed([([('iexp', h, 5e10)], 5e10)], l, [r])[0]) for h, l, r in ((3.0, 20.0, 8.0), (3.0, 8.0, 25.0), (5.0, 8.0, 12.0))]
    ok('a disk has the speed of a plain double sum', max(abs(x / y - 1) for x, y in b) < 2e-3, ', '.join('%.1f and %.1f' % x for x in b) + ' km/s')
    ks = np.arange(14, 71, 2.0)
    cnt = S.misses(lambda q: S.law(q, dens=LL.power(0)))
    keep = []
    for u in (0.5, 0.6, 0.7):
        (kl, k1_, k2_, _), (al, *_) = LL.from_light(u)
        A, L, B = S.misses(lambda q: H.law(S, q, u, kl)), S.misses(lambda q: S.law(q, u, kl)), S.misses(lambda q: S.empirical(q, u, al))
        Az, Lz, Bz = S.anchored(lambda q: H.law(S, q, u, kl)), S.anchored(lambda q: S.law(q, u, kl)), S.anchored(lambda q: S.empirical(q, u, al))
        K = np.array([S.misses(lambda q: H.law(S, q, u, k)) for k in ks])
        i, b = int(np.argmin(K.sum(1))), ks[np.argmin(np.array([x[S.boots].sum(1) for x in K]), 0)]
        keep.append((S.rms(A), S.rms(L), S.ratio(A, L), S.rms(Az)))
        print('       stellar ratio %.1f, k from light %.1f (%.1f to %.1f): %.1f km/s, the leaf with its density read %.1f, the empirical relation %.1f; over the leaf %.2f (%.2f to %.2f), over the relation %.2f (%.2f to %.2f)'
              % ((u, kl, k1_, k2_, S.rms(A), S.rms(L), S.rms(B)) + S.ratio(A, L) + S.ratio(A, B)))
        print('           one speed given: %.1f, %.1f and %.1f; its own best constant %.0f (%.0f to %.0f) with %.1f km/s' % (S.rms(Az), S.rms(Lz), S.rms(Bz), ks[i], np.percentile(b, 2.5), np.percentile(b, 97.5), S.rms(K[i])))
    A = S.misses(lambda q: H.law(S, q))
    n = S.out.astype(float)
    print('       every galaxy once, ratio 0.5: %.1f, %.1f and %.1f' % tuple(math.sqrt(np.mean(x / n)) for x in (A, S.misses(lambda q: S.law(q)), S.misses(lambda q: S.empirical(q, 0.5, LL.from_light(0.5)[1][0])))))
    ok('counted star for star the hyperbolic space does what the leaf does only with the density read', S.rms(cnt) > 35 and all(a[2][1] < 1 < a[2][2] for a in keep),
       'the same count on the leaf misses by %.1f km/s, ratio %.2f (%.2f to %.2f)' % ((S.rms(cnt),) + S.ratio(A, cnt)))
    for star in (38.0, 42.0):
        v, l = H.own(star, 35.0, E['R'])
        print('       our own galaxy, stars %.0f Msun/pc^2, l = %.1f kpc: %s km/s at 8, 15, 25 kpc, error %.1f; toward the plane at 1.1 kpc %.0f Msun/pc^2 (measured 68 +- 4)'
              % (star, l, ', '.join('%.0f' % x for x in H.own(star, 35.0, [8.0, 15.0, 25.0])[0]), math.sqrt(np.mean((v - E['V']) ** 2)), upward(star, 35.0)))
    ok('the pull toward the plane agrees with Newton for a large leaf', abs(upward(38.0, 35.0 * 1e6) / HN.flat_space(HN.visible(38.0))[1] - 1) < 0.02, '%.1f and %.1f' % (upward(38.0, 35.0e6), HN.flat_space(HN.visible(38.0))[1]))


# ------------------------------------------------------------------------------------------------------------- E

def pairs(S):
    print('E. The same law as a force between two bodies in flat space, (G m m\'/r^2)(1 + 3 r^2/l^2)/sqrt(1 + r^2/l^2) (not in the papers)')
    t = sp.symbols('t', positive=True)
    ok('its potential is (G m m\'/l)(3 arsinh(r/l) - sqrt(1 + l^2/r^2))', sp.simplify(sp.diff(3 * sp.asinh(t) - sp.sqrt(1 + 1 / t ** 2), t) - (1 + 3 * t ** 2) / (t ** 2 * sp.sqrt(1 + t ** 2))) == 0)
    w = lambda t: np.where(t < 1e-3, 2.5 - 9 / 8 * t * t, ((1 + 3 * t * t) / np.sqrt(1 + t * t) - 1) / np.maximum(t, 1e-300) ** 2)
    rg, c = np.geomspace(1e-3, 2e3, 360), np.cos((np.arange(48) + 0.5) / 48 * math.pi)
    lr = np.gradient(np.log(rg)) * rg ** 2

    def rest(sig, R, l):
        x, a = np.asarray(R)[:, None, None], rg[None, :, None]
        d = x - a * c[None, None, :]
        r = np.sqrt(np.maximum(x * x + a * a - 2 * x * a * c[None, None, :], 1e-12))
        return G * np.asarray(R) * (((w(r / l) * d / r).mean(2)) @ (lr * sig / np.sum(lr * sig))) / l ** 2
    SG = {q['name']: {n: LL.image(p, rg) for n, p in S.parts[q['name']].items()} for q in S.fc}

    def law(q, u, k):
        m = LL.catalog(q, u)
        l = LL.radius(sum(m.values()), k)
        v = q['Vgas'] * abs(q['Vgas']) + u * q['Vdisk'] * abs(q['Vdisk']) + 1.4 * u * q['Vbul'] * abs(q['Vbul'])
        return np.sqrt(np.clip(v + sum(m[n] * rest(SG[q['name']][n], q['R'], l) for n in m if n in SG[q['name']]), 0, None))
    e = []
    for u in (0.5, 0.6, 0.7):
        k = LL.from_light(u)[0][0]
        e.append((S.rms(S.misses(lambda q: law(q, u, k))), S.rms(S.anchored(lambda q: law(q, u, k)))))
    print('       star for star, k from light, stellar ratios 0.5, 0.6, 0.7: %s km/s; one speed given: %s' % (', '.join('%.1f' % x[0] for x in e), ', '.join('%.1f' % x[1] for x in e)))


# ------------------------------------------------------------------------------------------------------------- F

def farpole(folder):
    print('F. The far pole beside matter (Paper IV, Subsection "Matter in a static sky")')
    if not folder:
        print('       left out: no --pantheon')
        return
    import r520_hubble_law as HL
    import r520_static_sky as ST
    sn = HL.Supernovae(folder)
    at = lambda c: sn.chi2(np.interp(sn.z, c[0], c[2]))
    x0 = ST.best(lambda o: at(ST.flat(o)), 0.2, 0.5)[3]
    good = lambda c, z=2.35: c[0].max() >= z and np.all(np.diff(c[0]) > 0)

    def sky(Om, n=0, j=0, zmax=2.8):
        """density of the pole (4/r) q^n, its push (4/r) q^j, q = sqrt(1 - 2r)/N; q = 1 without matter"""
        def rhs(_, y):
            r, rp, N, D = y
            q = math.sqrt(max(1 - 2 * r, 1e-6)) / N
            return [rp, (1 - rp * rp) / (2 * r) - 2 * q ** n - 1.5 * Om * r, D, (1.5 * Om - 2 / r * q ** j) * N - 2 * D * rp / r]
        e = 1e-3
        far, end = lambda _, y: y[2] - 1 / (1 + zmax), lambda _, y: y[0] - 1e-3
        far.terminal, end.terminal, end.direction = True, True, -1
        s = solve_ivp(rhs, (e, 4), [e - e * e / 2 - Om * e ** 3 / 6, 1 - e - Om * e * e / 2, 1 - e + Om * e * e / 4, -1 + Om * e / 2], events=(far, end), rtol=1e-8, atol=1e-10, max_step=0.006, method='LSODA')
        r, rp, N, D = s.y
        return 1 / N - 1, r, r / N, -D / N, s.t, N
    c0, c1 = ST.sky(1.28), sky(1.28)
    ok('with n = j = 0 it is the sky of the paper', abs(at(c0) - at(c1)) < 0.02 and abs(ST.ruler(c0) - ST.ruler(c1)) < 0.05)
    fl = ST.best(lambda o: at(ST.flat(o)) - x0 + ST.ruler(ST.flat(o)), 0.2, 0.5)
    print('       flat model with both: Omega_m %.3f, supernovae %+.1f, 13 distances %.1f, together %.1f' % (fl[0], at(ST.flat(fl[0])) - x0, ST.ruler(ST.flat(fl[0])), fl[3]))
    res = {}
    for n, j in ((0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (2, 2), (2, 1), (0, 2), (0, 1)):
        f = lambda o: (lambda c: at(c) - x0 + ST.ruler(c) if good(c) else 2e4)(sky(o, n, j))
        g = np.linspace(0.6, 1.8, 13)
        i = int(np.argmin([f(o) for o in g]))
        o = minimize_scalar(f, bounds=(g[max(i - 1, 0)], g[min(i + 1, 12)]), method='bounded').x
        c = sky(o, n, j)
        res[n, j] = (at(c) - x0, ST.ruler(c), f(o))
        print('       density times q^%d, push times q^%d: Omega %.2f, supernovae %+.1f, 13 distances %.1f, together %.1f' % (n, j, o, *res[n, j]))
    a = ST.best(lambda o: ST.ruler(sky(o, 2)) if good(sky(o, 2)) else 1e4, 0.6, 1.9)
    b = ST.best(lambda o: ST.ruler(sky(o, 2), use=range(6)), 0.5, 1.7)
    s = ST.best(lambda o: at(sky(o, 2)) - x0 if good(sky(o, 2)) else 1e4, 0.3, 1.9)
    print('       the density as the clock of the observer reads it, rho_p N^2: 13 distances alone Omega %.2f +%.2f -%.2f, chi^2 %.1f (by chance %.3f); up to z = 1.5 %.2f +%.2f -%.2f, %.1f (%.2f); supernovae alone %.2f +%.2f -%.2f, %+.1f'
          % (*a, chi2.sf(a[3], 11), *b, chi2.sf(b[3], 9), *s))
    ok('it halves the misfit of the 13 distances and brings the supernovae level with the flat model', res[2, 0][1] < 0.55 * res[0, 0][1] and res[2, 0][0] < 3)


# ------------------------------------------------------------------------------------------------------------- G

J = np.diag([1.0, 1.0, -1.0])


def amplitude():
    print('G. The amplitude, and the motions that keep an event')
    rng = np.random.default_rng(1511)
    z = lambda: (lambda v: v / np.linalg.norm(v))(rng.normal(size=2) + 1j * rng.normal(size=2))
    ev = [(z(), b) for b in (0.3, 0.9, 1.7)]
    Z = [np.append(v, np.exp(-1j * b)) for v, b in ev]
    ip = lambda a, b: a.conj() @ J @ b
    A = lambda i, j: (1 - np.exp(-1j * (ev[i][1] - ev[j][1])) * (ev[i][0].conj() @ ev[j][0])) ** -2.0       # the step from j to i
    X = [np.outer(v, v.conj()) @ J for v in Z]
    tr = np.trace(X[0] @ X[1] @ X[2])
    ok('tr(X1X2X3)^-2 is the product of the steps 2 to 1, 3 to 2 and 1 to 3', abs(A(0, 1) * A(1, 2) * A(2, 0) / tr ** -2 - 1) < 1e-10 and abs(A(1, 0) * A(2, 1) * A(0, 2) / np.conj(tr) ** -2 - 1) < 1e-10)
    # homogeneous in the pairing: p = 2 or 0
    q, p, y = sp.symbols('q p y')
    c = sp.series((1 - q) ** (-p), q, 0, 4).removeO()
    ok('a power (1 - zeta)^-p has c_1 = p, so the rule c_1^2 = 2 c_1 leaves p = 2 and p = 0, and p = 2 obeys it at every degree',
       sp.simplify(sp.expand(c).coeff(q, 1) - p) == 0 and all(sp.simplify(sp.expand(c.subs(p, 2)).coeff(q, d) - d - 1) == 0 for d in range(4)))
    # the sum over the normals: power 2 needs no spacing
    M2, M3 = (np.eye(2) + 0.25 * (rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))) for _ in range(2))
    g = rng.normal(size=(2, 2)) * 0.3 + np.eye(2) + 0.2j * rng.normal(size=(2, 2))
    xg, wg = leggauss(60)
    c_, f_ = 0.5 * (1 + xg), (np.arange(64) + 0.5) / 64 * 2 * np.pi

    def total(Mx, pw, fr):
        n = np.stack([np.sqrt(c_)[:, None] * np.ones(64), np.sqrt(1 - c_)[:, None] * np.exp(1j * f_)[None, :]])
        n = np.einsum('ab,bij->aij', fr, n)                                          # another spacing of the normals
        return np.sum(0.5 * wg[:, None] * np.einsum('aij,ab,bij->ij', n.conj(), Mx, n) ** -pw) / 64
    r = [total(m, pw, g) / total(m, pw, np.eye(2)) for pw in (2.0, 1.0) for m in (M2, M3)]
    ok('another spacing of the normals changes the sum for the power two by one factor, |det g|^-2, and for the power one not', abs(r[0] - r[1]) < 1e-8 and abs(r[0] - abs(np.linalg.det(g)) ** -2) < 1e-8 and abs(r[2] - r[3]) > 1e-3)
    # blurred dates: overlap of (d+1)-weighted levels with a reference
    d = np.arange(4000)
    f = lambda e: np.sqrt((d + 1) * 1.0) * e
    best = lambda v: max((lambda w: abs(v @ w) ** 2 / (v @ v) / (w @ w))(f(t ** d)) for t in np.linspace(0.05, 0.999, 600))
    ok("a date blurred by Cauchy's curve is a reference, one blurred by Gauss's holds at best 0.96 of one", best(f(np.exp(-0.1 * d))) > 0.9999 and abs(best(f(np.exp(-0.5 * (0.1 * d) ** 2))) - 0.96) < 0.01,
       '%.3f' % best(f(np.exp(-0.5 * (0.1 * d) ** 2))))
    # U(2,1): generators, the event Z0 = (1,0,1), its isotropy, and invariant symmetric tensors at it
    E = []
    for a in range(3):
        for b in range(3):
            for w in (1, 1j):
                K = np.zeros((3, 3), complex)
                K[a, b] += w
                Y = K - J @ K.conj().T @ J
                E.append(Y)
    v = np.array([np.concatenate([e.real.ravel(), e.imag.ravel()]) for e in E])
    _, s, vh = np.linalg.svd(v)
    gen = [(x[:9] + 1j * x[9:]).reshape(3, 3) for x in vh[s > 1e-9]]
    Z0 = np.array([1.0, 0, 1.0], complex)
    # chart: null vectors up to a positive factor, |z| = 1 = |last|: coordinates (Im z1, Re z2, Im z2, arg of last)
    Bz = [np.array([1j, 0, 0]), np.array([0, 1, 0]), np.array([0, 1j, 0]), np.array([0, 0, 1j])]
    proj = lambda w: (lambda sc, u: np.array([u[0].imag, u[1].real, u[1].imag, u[2].imag]))(w[2].real, w - w[2].real * Z0)
    mv = np.array([np.append(proj(K @ Z0), 0) for K in gen])
    val = np.array([proj(K @ Z0) for K in gen])
    _, s, vh = np.linalg.svd(val.T)
    iso = [sum(c * K for c, K in zip(x, gen)) for x in vh[np.sum(s > 1e-9):]]
    ok('U(2,1) has nine motions, they take every event to every other, and five keep a given one', len(gen) == 9 and np.sum(s > 1e-9) == 4 and len(iso) == 5)

    def lin(K):
        """the linear part of the motion exp(eK) at Z0 in the chart, by differences, and the change of scale of the metric"""
        h = 1e-4

        def move(x):
            zz = np.array([np.sqrt(max(1 - x[0] ** 2 - x[1] ** 2 - x[2] ** 2, 0)) + 1j * x[0], x[1] + 1j * x[2], np.exp(1j * x[3])])
            w = zz + h * (K @ zz)
            w = w / abs(w[2])
            return np.array([w[0].imag, w[1].real, w[1].imag, np.angle(w[2])])
        e = 1e-3
        return np.array([(move(e * b) - move(-e * b)) / (2 * e) for b in np.eye(4)]).T
    gm = np.diag([1.0, 1, 1, -1])                                                    # metric of the static closed universe at the event
    rows = {2: [], -2: []}
    for K in iso:
        D = (lin(K) - np.eye(4)) / 1e-4
        L = D.T @ gm + gm @ D
        w = np.trace(np.linalg.inv(gm) @ L) / 8                                       # L = 2 w g
        for wt in rows:
            for a in range(4):
                for b in range(a, 4):
                    row = np.zeros(16)
                    for c in range(4):
                        row[4 * c + b] += D[c, a]
                        row[4 * a + c] += D[c, b]
                    row[4 * a + b] -= wt * w
                    rows[wt].append(row)
    sym = [np.eye(16)[4 * a + b] - np.eye(16)[4 * b + a] for a in range(4) for b in range(a + 1, 4)]
    dim = {wt: 16 - np.linalg.matrix_rank(np.array(rows[wt] + sym), tol=1e-2) for wt in rows}
    ok('they leave the metric, up to its scale, and no symmetric tensor of the weight of a stress tensor', dim[2] == 1 and dim[-2] == 0, 'invariants %d and %d' % (dim[2], dim[-2]))


# ------------------------------------------------------------------------------------------------------------- H

def ends():
    print('H. Both ends held')
    rng = np.random.default_rng(7)
    n = 6
    herm = lambda: (lambda a: (a + a.conj().T) / 2)(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))
    H0, D = herm(), herm()
    ex = lambda A: (lambda w, v: (v * np.exp(-1j * w)) @ v.conj().T)(*np.linalg.eigh(A))
    S = rng.normal(size=n) + 1j * rng.normal(size=n)
    S /= np.linalg.norm(S)
    e = 1e-5
    U = ex(H0)
    dU = (ex(H0 + e * D) - ex(H0 - e * D)) / (2 * e)
    ends_ = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))[0].T
    a, da = ends_.conj() @ U @ S, ends_.conj() @ dU @ S
    w, p = da / a, abs(a) ** 2
    dp = (abs(ends_.conj() @ ex(H0 + e * D) @ S) ** 2 - abs(ends_.conj() @ ex(H0 - e * D) @ S) ** 2) / (2 * e)
    ok('the real half of the variation of ln a is half the change of ln p', np.allclose(w.real, dp / p / 2, atol=1e-6))
    src = np.vdot(S, U.conj().T @ dU @ S)
    ok('summed over all ends with their chances the real halves cancel, and the other half is the expectation value', abs(np.sum(p * w.real)) < 1e-9 and abs(np.sum(p * w.imag) - src.imag) < 1e-9 and abs(src.real) < 1e-9)
    Tm = np.array([0.0, 0.0, 1.0], complex)
    ref = lambda t: np.append(np.asarray(t, complex), 1.0) / math.sqrt(1 - np.sum(abs(np.asarray(t)) ** 2))
    ip = lambda a, b: a.conj() @ J @ b
    A, B = ref([0.5, 0.0]), ref([0.1, -0.3j])
    K = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
    X = K - J @ K.conj().T @ J
    amp = lambda h: (-ip(B, A + h * (X @ A))) ** -2.0
    ok('in active space it is -2 <T,XS>/<T,S>', abs((amp(e) - amp(-e)) / (2 * e) / amp(0) + 2 * ip(B, X @ A) / ip(B, A)) < 1e-6)
    ok('and has no real half if both ends are one reference', abs((ip(A, X @ A) / ip(A, A)).real) < 1e-12)
    lev = lambda x: 2 * x / (1 - x)                                                   # mean level sum d(d+1)x^d / sum (d+1)x^d
    ok('the half with the phase can lie outside every measured value: from |t| = 1/2 to the opposite reference the mean level is -0.4', abs(lev(-0.25) + 0.4) < 1e-12)


# ------------------------------------------------------------------------------------------------------------- I

def flat4():
    print('I. The leaf in flat four-space')
    x0, x1, x2, x3, c, GM, l, r, y = sp.symbols('x0 x1 x2 x3 chi GM l r y', positive=True)
    X, rho = [x0, x1, x2, x3], sp.sqrt(x1 ** 2 + x2 ** 2 + x3 ** 2)
    zero = lambda e: sp.simplify(sp.expand_trig(sp.simplify(e))) == 0
    box = lambda f: sum(sp.diff(f, v, 2) for v in X)
    f = {0: 1 / rho, 1: x0 / rho, 2: (x0 ** 2 - rho ** 2) / rho}                       # Re (x0 + i rho)^n / rho: the field of the line x0, read n times along the radius
    on = lambda e: e.subs({x1: sp.sin(c), x2: 0, x3: 0, x0: sp.cos(c)}).subs(sp.Abs(sp.sin(c)), sp.sin(c))
    ok('read along the radius the field of a straight line is harmonic, and on the sphere cos(n chi)/sin(chi), for the spins 0, 1 and 2',
       all(sp.simplify(box(e)) == 0 and zero(on(e) - sp.cos(n * c) / sp.sin(c)) for n, e in f.items()))
    u = sp.Matrix([1, 0, 0, 0])
    h = 2 * GM / rho * (sp.eye(4) - 2 * u * u.T)
    hb = h - sp.eye(4) * h.trace() / 2
    ok('the field of a mass on the line, (2GM/rho)(delta - 2 u u), obeys the linear equations of gravity in empty flat space',
       all(sp.simplify(box(h[a, b])) == 0 for a in range(4) for b in range(4)) and all(sp.simplify(sum(sp.diff(hb[a, b], X[a]) for a in range(4))) == 0 for b in range(4)))
    F3, R = sp.cos(2 * c) / sp.sin(c), l * sp.sin(c)                                  # and on the sphere of radius l about the origin:
    hrr, hcc, htt = 2 * GM / R * (1 - 2 * sp.cos(c) ** 2), 2 * GM / R * (1 - 2 * sp.sin(c) ** 2), 2 * GM / R
    ok('half of it along the radius is the potential -(GM/l) F3', zero(hrr / 2 + GM * F3 / l))
    a, b = (2 * c - sp.pi) * sp.sin(c), -2 * sp.sin(c) - (2 * c - sp.pi) * sp.cos(c)   # the moves along the sphere and outward, times GM
    ok('with the two moves the lengths on the sphere change by -2 Phi in every direction, and the moves agree at opposite points',
       zero(hcc + 2 * GM / l * (sp.diff(a, c) + b) - 2 * GM * F3 / l) and zero(htt + 2 * GM / l * (a * sp.cot(c) + b) - 2 * GM * F3 / l)
       and zero(a.subs(c, sp.pi - c) + a) and zero(b.subs(c, sp.pi - c) - b))
    lap = lambda g: sp.diff(sp.sin(c) ** 2 * sp.diff(g, c), c) / sp.sin(c) ** 2
    q = 2 * GM / (r * sp.sin(c))
    tr, rc = q * (1 - 2 * sp.sin(c) ** 2) + 2 * q, 2 * q * sp.sin(c) * sp.cos(c)
    dK = sp.diff(tr, r) / 2 - q * (1 - 2 * sp.cos(c) ** 2) * 3 / r / 2 - sp.diff(sp.sin(c) ** 2 * rc, c) / sp.sin(c) ** 2 / r - GM * (lap(b) + 3 * b) / r ** 2
    ok('and the mean curvature of the moved sphere does not change', zero(dK * r ** 2 / GM))
    ok('cos(n chi)/sin(chi) obeys (Delta + n^2 - 1) f = 0 on the unit sphere, so the 3 of the held volume is 2^2 - 1', all(zero(lap(sp.cos(n * c) / sp.sin(c)) + (n * n - 1) * sp.cos(n * c) / sp.sin(c)) for n in (0, 1, 2)))
    H = lambda g: sp.diff(sp.sinh(y) ** 2 * sp.diff(g, y), y) / sp.sinh(y) ** 2
    ok('with a rapidity in place of the angle it is cosh(2y)/sinh(y), which obeys Delta - 3 on the hyperbolic space of the velocities',
       sp.simplify((sp.cos(2 * sp.I * y) / sp.sin(sp.I * y) + sp.I * sp.cosh(2 * y) / sp.sinh(y)).rewrite(sp.exp)) == 0 and sp.simplify((H(sp.cosh(2 * y) / sp.sinh(y)) - 3 * sp.cosh(2 * y) / sp.sinh(y)).rewrite(sp.exp)) == 0)
    rng, e = np.random.default_rng(4), []
    for _ in range(5):                                                                # two lines at random: the exchange summed along the first, at the distance 7 on the second
        v, w = (lambda z: z / np.linalg.norm(z))(rng.normal(size=4)), (lambda z: z / np.linalg.norm(z))(rng.normal(size=4))
        k, P = v @ w, 7.0 * w
        s = quad(lambda s: (2 * k * k - 1) / math.pi / np.sum((P - s * v) ** 2), -np.inf, np.inf)[0]
        e.append(abs(s * 7.0 / (math.cos(2 * math.acos(abs(k))) / math.sin(math.acos(abs(k)))) - 1))
    ok('two straight lines at random have F3 of their angle over the distance', max(e) < 1e-6)


# ------------------------------------------------------------------------------------------------------------- J

def spins(S):
    """the ring speed of a star on its own leaf for a field of the spin n (the even kernel), carried to the hyperbolic space and summed star for star"""
    print('J. The sum on the hyperbolic space for a field of another spin, stellar ratio 0.5')

    def d(n, x):
        if n == 1:
            return -2 / np.pi / np.tan(x) - (1 - 2 * x / np.pi) / np.sin(x) ** 2
        return (-n * np.sin(n * (x - np.pi / 2)) * np.sin(x) - np.cos(n * (x - np.pi / 2)) * np.cos(x)) / (math.cos(n * np.pi / 2) * np.sin(x) ** 2)

    def rest(n):                                                                      # potential of a star plus coth(sigma)
        s = np.concatenate([[0], np.geomspace(1e-4, 40, 6000)])
        q = np.clip(s, 1e-3, 30)
        g = -np.cosh(q) * d(n, np.arctan(np.sinh(q))) - 1 / np.sinh(q) ** 2
        g[s > 12] = 4 / np.pi if n == 1 else (1 - n * n) / math.cos(n * np.pi / 2)
        return CubicSpline(s, np.concatenate([[0], np.cumsum(0.5 * (g[1:] + g[:-1]) * np.diff(s))]))
    keep, W, r = [], [], np.random.default_rng(7).normal(size=len(S.boots))
    base = globals()['ring']
    for n, ks in ((1.0, np.arange(4, 31, 0.5)), (1.5, np.arange(6, 45, 1.0)), (1.75, np.arange(8, 60, 1.0)), (2.0, np.arange(12, 71, 1.0)), (2.25, np.arange(16, 130, 2.0)), (2.5, np.arange(30, 330, 5.0))):
        cs = rest(n)

        def ring_n(s1, s2):
            a = np.maximum(np.sinh(0.5 * (s1 - s2))[:, None] ** 2 + math.sinh(s1) * np.sinh(s2)[:, None] * np.sin(0.5 * M.PHI)[None, :] ** 2, 1e-300)
            return 2 * (cs(np.minimum(2 * np.arcsinh(np.sqrt(a)), 40)) - (1 + 2 * a) / (2 * np.sqrt(a * (1 + a)))) @ M.PHW
        globals()['ring'] = ring_n
        H = Hyperbolic()
        globals()['ring'] = base
        K = np.array([S.misses(lambda q: H.law(S, q, 0.5, k)) for k in ks])
        i, b = int(np.argmin(K.sum(1))), ks[np.argmin(np.array([x[S.boots].sum(1) for x in K]), 0)]
        g = LL.lens_fit(lambda lm, k: LL.lens_speed(LL.kernel(n - 1.0), 10 ** lm, k), ks)
        e = S.rms(S.misses(lambda q: H.law(S, q, 0.5, g[0])))
        W.append(n)
        keep.append(np.log(b) - math.log(g[0]) - math.log(g[2] / g[1]) / 4 * r)
        print('       spin %.2f: orbits alone k = %.1f (%.1f to %.1f) with %.1f km/s; light k = %.1f (%.1f to %.1f); with the constant from light %.1f km/s' % (n, ks[i], np.percentile(b, 2.5), np.percentile(b, 97.5), S.rms(K[i]), g[0], g[1], g[2], e))
    print('       orbits over light, median and 95 percent of the logarithm: ' + ', '.join('%.2f: %.2f (%.2f to %.2f)' % ((n, np.median(q)) + tuple(np.percentile(q, [2.5, 97.5]))) for n, q in zip(W, keep)))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--data', default=os.path.join(HERE, '..', 'short-replay'))
    ap.add_argument('--cache', required=True)
    ap.add_argument('--pantheon')
    ap.add_argument('--spin', action='store_true')
    a = ap.parse_args(argv)
    picture()
    light()
    S, _ = GA.sample(a.data, a.cache)
    f = os.path.join(a.data, 'eilers2019_table1.csv')
    E = M.eilers(a.data if os.path.exists(f) else a.cache)
    power(S, E)
    stars(S, E)
    pairs(S)
    farpole(a.pantheon)
    amplitude()
    ends()
    flat4()
    if a.spin:
        spins(S)
    print('\n%d of %d checks passed' % tuple(N_OK))
    assert N_OK[0] == N_OK[1]


if __name__ == '__main__':
    main()
