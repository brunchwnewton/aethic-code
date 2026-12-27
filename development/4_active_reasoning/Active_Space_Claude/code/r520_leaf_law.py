#!/usr/bin/env python3
"""r520 -- the law of galaxies on the leaf (Paper III, Section 3; December 25, 2026).

Every star and every part of the gas pulls once, from its own place on the leaf, through F3 = cos 2x / sin x. The density of a place is
the one that the picture shows there, each component has its cataloged mass, and one constant k in c H0 = k G M_b/l^2 gives the size of
the leaf of every galaxy. The constant is taken from the bending of light and not from any rotation curve.

  1  the function near a star: its series, Newton's law and the first correction;
  2  the speeds that weak lensing infers between 50 and 300 kpc, and the constant that they return;
  3  the 1,079 withheld outer speeds of 132 SPARC galaxies with that constant, nothing fitted to a rotation curve;
  4  one zoom for each galaxy, read off from one speed, and the outer speeds that follow;
  5  the family around the law: other functions, other pictures, other readings of the density, another growth of the leaf;
  6  our own galaxy, the pull toward the plane near the Sun and the thickness of the disk that it gives;
  7  the constant of Tully and Fisher at the measured radii;
  8  phase circles in every direction;
  9  the Sun and the planets, and what a leaf counts;
 10  massive elliptical galaxies that act as lenses;
 11  the matter on the leaf that the orbits ask for, its distribution left free; matter that was planted, and the empirical relation asked
     the same;
 12  the count star for star, and the picture that the orbits then want;
 13  the law beside Milgrom's rule, with the same matter, function and constant: one leaf for the galaxy, and one for every radius;
     and the three figures of the paper that show data.

Usage:  python r520_leaf_law.py --cache DIR [--data DIR] [--figures DIR]
        (DIR holds the tables of r520_sparc_leaf_fits.py; the tables of the functions in 5 are built there first, about eight minutes, or one
        at a time with --build NAME; then about two minutes)
"""
import argparse
import math
import os
import sys
import time

import numpy as np
from scipy.integrate import quad
from scipy.interpolate import CubicSpline, PchipInterpolator
from scipy.optimize import brentq, minimize
from scipy.stats import spearmanr

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import r520_sparc_leaf_fits as M                                                     # noqa: E402
import r520_hidden_normal as HN                                                      # noqa: E402

G, C, H70 = M.G, 299792.458, 70.0                                                    # kpc (km/s)^2/Msun, km/s, km/s/Mpc
SI = M.KPC_TO_MS2
A0 = 1.2e-10                                                                         # the published constant of the empirical relation, m/s^2
LENSING = ((10.10, 137.3, 11.5), (10.66, 182.1, 10.8), (10.96, 204.7, 8.2), (11.29, 260.2, 6.2))        # log10 M_b, km/s, statistical error
LR = np.exp(np.linspace(math.log(50.0), math.log(300.0), 60))                        # kpc, the range of the lensing, uniform in log R
TYPES = ((24297, 0), (17183, 5439), (22083, 14220), (11570, 32440))                   # late and early types among the lenses of the four masses
K = 35.0                                                                             # the constant returned by the lensing, section 2
FAM = dict(M.IMG_FAMILIES)


def radius(m, k=K, h0=H70):
    """Radius of the leaf of the baryonic mass m, c H0 = k G m/l^2."""
    return math.sqrt(k * G * m / (C * h0 / 1000.0))


def kernel(w):
    """The even function of weight w with a unit pole; w = 1 is F3, w = 0 is F0, w = -1 is 1/sin."""
    if w == 0:
        return lambda x: (1 - 2 * x / np.pi) / np.tan(x)
    v = w + 1.0
    return lambda x: np.cos(v * (x - np.pi / 2)) / (math.cos(v * np.pi / 2) * np.sin(x))


# ------------------------------------------------------------------------------------------------ the pull of a disk on the leaf

YN = np.linspace(math.log(1e-3), math.log(2e3), 190)                                 # ln tan(chi) at the nodes of the density
YE = np.linspace(math.log(2e-3), math.log(6e2), 220)                                 # and where the pull is tabulated
XN = np.arctan(np.exp(YN))
XG, WG = np.polynomial.legendre.leggauss(6)


def angles(c0, cp):
    """The angle theta between points of the disk at the polar angles c0 and cp (column) and the azimuths M.PHI (row), and its sine,
    exact near both poles."""
    h = np.sin(0.5 * M.PHI)[None, :] ** 2
    cp = cp[:, None]
    a = np.sin(0.5 * (c0 - cp)) ** 2 + math.sin(c0) * np.sin(cp) * h                  # sin^2(theta/2)
    b = np.cos(0.5 * (c0 + cp)) ** 2 + math.sin(c0) * np.sin(cp) * (1.0 - h)          # cos^2(theta/2)
    a, b = np.maximum(a, 1e-300), np.maximum(b, 1e-300)
    return 2.0 * np.arctan2(np.sqrt(a), np.sqrt(b)), np.maximum(2.0 * np.sqrt(a * b), 1e-150)


def ring(w):
    """The function of weight w summed round a ring: the ring of F3 with its smooth part exchanged."""
    if w == 1.0:
        return M.ring_leaf
    if w == 0.0:
        return M.ring_leaf_F0

    def f(c0, cp):
        t, s = angles(c0, cp)
        out = M.ring_leaf(c0, cp) + 4.0 * (s @ M.PHW)                                # the ring of 1/sin
        if w != -1.0:
            v = w + 1.0
            out = out + 2.0 * ((2.0 * np.sin(0.5 * v * t) * np.sin(0.5 * v * (np.pi - t)) / (math.cos(0.5 * v * np.pi) * s)) @ M.PHW)
        return out
    return f


def hats(x):
    """Densities that are piecewise linear in ln tan(chi), at the angles x."""
    s = (np.log(np.tan(np.clip(x, 1e-300, None))) - YN[0]) / (YN[1] - YN[0])
    i = np.floor(s).astype(int)
    f = s - i
    H = np.zeros((len(YN), len(x)))
    ok = np.where((i >= 0) & (i < len(YN) - 1))[0]
    H[i[ok], ok] = 1 - f[ok]
    H[i[ok] + 1, ok] = f[ok]
    H[0, i < 0] = 1.0
    return H


def nodes(c0):
    hp = 0.5 * np.pi
    g = 0.05 * 2.0 ** -np.arange(0, 48)
    p = np.unique(np.clip(np.concatenate([M.breakpoints(c0), hp - g, g, XN]), 0, hp))
    p = p[np.concatenate([[True], np.diff(p) > 1e-13 * (1 + p[1:])])]
    a, b = p[:-1], p[1:]
    return ((0.5 * (a + b))[:, None] + (0.5 * (b - a))[:, None] * XG[None, :]).ravel(), ((0.5 * (b - a))[:, None] * WG[None, :]).ravel()


NAMES = {-1.0: 'w-1', 0.0: 'w0', 0.5: 'w050', 0.75: 'w075', 1.0: 'F3', 1.25: 'w125', 1.5: 'w150'}


def table(cache, w):
    """V^2 = 2 pi G l (table @ density) at the angles of YE for a disk with the density on the nodes YN, with the function of weight w."""
    path = os.path.join(cache, 'r520_hats_%s.npz' % NAMES[w])
    if os.path.exists(path):
        return np.load(path)['U']
    f, U = ring(w), np.zeros((len(YE), len(YN)))
    for i, y in enumerate(YE):
        c0 = math.atan(math.exp(y))
        h, q = 1e-3 * min(c0, 0.5 * np.pi - c0, 0.05), []
        for j in (-2, -1, 1, 2):
            x, g = nodes(c0 + j * h)
            q.append(hats(x) @ (g * np.sin(x) * f(c0 + j * h, x) / (2 * np.pi)))
        U[i] = -math.exp(y) * (q[0] - 8 * q[1] + 8 * q[2] - q[3]) / (12 * h)
    np.savez(path, U=U, YN=YN, YE=YE)
    return U


_x, _w = nodes(0.7)
AREA = hats(_x) @ (_w * np.sin(_x))                                                  # mass = 2 pi l^2 (AREA @ density)

volume = np.cos                                                                      # density per volume read point to point: ring weight c^4


def power(n):
    """Density on the leaf over that of the picture when a ring weighs c^n: 4 is the density per volume, 3 per area, 0 the mass of rings."""
    return lambda x: np.cos(x) ** (n - 3)


def cap(a):
    """The picture R = (l/a) tan(a chi)."""
    return lambda x: np.tan(np.minimum(a * x, 0.5 * np.pi - 1e-9)) / a


def eye(h):
    """The picture seen from a point off the center of the leaf: h = 0 gnomonic, h = 1 stereographic."""
    return lambda x: np.where(h + np.cos(x) > 1e-9, (1 + h) * np.sin(x) / np.maximum(h + np.cos(x), 1e-9), 1e9)


def image(parts, R):
    """Surface density of the picture at the radii R, from exponential disks and rings (family, scale, mass)."""
    s = np.zeros_like(R)
    for fam, h, w in parts:
        m = FAM[fam]
        s += w / (2 * np.pi * h ** (m + 2) * math.factorial(m + 1)) * R ** m * np.exp(-np.minimum(R / h, 700))
    return s


def pull(comps, l, R, spline, dens=volume, picture=None):
    """Squared speed at the picture radii R of the components (parts, mass) on the leaf of radius l: the density of the picture times dens,
    each component brought to its mass."""
    r = np.tan(XN) if picture is None else picture(XN)
    w, tot = dens(XN), np.zeros_like(XN)
    for parts, m in comps:
        s = image(parts, l * r) * w
        q = 2 * np.pi * l * l * (AREA @ s)
        if q > 0:
            tot += s * m / q
    y = np.log(R / l) if picture is None else np.interp(R / l, r, YN)
    return np.clip(2 * np.pi * G * l * (spline(np.clip(y, YE[0], YE[-1])) @ tot), 0.0, None)


# ------------------------------------------------------------------------------------------------ the sample

def catalog(q, u):
    """Cataloged masses of the gas, the stellar disk (ratio u) and the bulge (1.4 u)."""
    c = dict(gas=1.33 * q['MHI'] * 1e9, disk=u * (q['L36'] * 1e9 - q['Lb']), bulge=1.4 * u * q['Lb'])
    return {a: m for a, m in c.items() if m > 0}


class Sample:
    def __init__(self, data, cache):
        self.gals = M.load(data)
        self.fc = [q for q in self.gals if q['ntrain'] is not None]
        KI = M.KernelImg(M.stage_kernel_img(cache, lambda *a: None))
        self.parts = {}
        for q in self.gals:
            b = M.baryon_basis(q)
            self.parts[q['name']] = {n: [(b[i][0], b[i][1], w) for i, w in enumerate(c['w']) if w > 0] for n, c in M.decompose_baryons(KI, q, b).items()}
        self.out = np.array([q['N'] - q['ntrain'] for q in self.fc])
        self.n = int(self.out.sum())
        self.boots = np.random.default_rng(1462).integers(0, len(self.fc), (4000, len(self.fc)))
        self.sp = {}
        self.cache = cache

    def spline(self, w=1.0):
        if w not in self.sp:
            self.sp[w] = CubicSpline(YE, table(self.cache, w), axis=0)
        return self.sp[w]

    def law(self, q, u=0.5, k=K, w=1.0, R=None, l=None, **kw):
        c = catalog(q, u)
        l = radius(sum(c.values()), k) if l is None else l
        comps = [(self.parts[q['name']][n], m) for n, m in c.items() if n in self.parts[q['name']]]
        return np.sqrt(pull(comps, l, q['R'] if R is None else R, self.spline(w), **kw))

    def empirical(self, q, u, a=A0):
        b = q['Vgas'] * np.abs(q['Vgas']) + u * q['Vdisk'] * np.abs(q['Vdisk']) + 1.4 * u * q['Vbul'] * np.abs(q['Vbul'])
        return np.sqrt(np.clip(M.nu_rar(np.clip(b / q['R'] * SI / a, 1e-9, None)) * b, 0.0, None))

    def misses(self, f):
        return np.array([np.sum((f(q) - q['V'])[q['ntrain']:] ** 2) for q in self.fc])

    def anchored(self, f):
        """The same when the picture of each galaxy is zoomed so that the curve passes through the last speed of its inner two thirds."""
        out = []
        for q in self.fc:
            v, i = f(q), q['ntrain']
            out.append(np.sum((v[i:] * q['V'][i - 1] / max(v[i - 1], 1e-3) - q['V'][i:]) ** 2))
        return np.array(out)

    def rms(self, x):
        return math.sqrt(x.sum() / self.n)

    def ratio(self, x, y):
        b = np.sqrt(x[self.boots].sum(1) / y[self.boots].sum(1))
        return (math.sqrt(x.sum() / y.sum()),) + tuple(np.percentile(b, [2.5, 97.5]))

    def scan(self, ks, score=None, **kw):
        """Best constant with its 95 percent bootstrap interval and the least error."""
        score = self.misses if score is None else score
        H = np.array([score(lambda q: self.law(q, k=k, **kw)) for k in ks])
        i = int(np.argmin(H.sum(1)))
        b = ks[np.argmin(np.array([x[self.boots].sum(1) for x in H]), 0)]
        return ks[i], np.percentile(b, 2.5), np.percentile(b, 97.5), self.rms(H[i]), H, b


def lens_speed(F, m, k):
    """Root mean square speed between 50 and 300 kpc of a point mass m with the function F."""
    l = radius(m, k)
    x, h = np.arctan(LR / l), 1e-5
    return math.sqrt(np.mean(-G * m / l * np.tan(x) * (F(x + h) - F(x - h)) / (2 * h)))


def far_empirical(m, a=A0):
    b = G * m / LR
    return math.sqrt(np.mean(M.nu_rar(b / LR * SI / a) * b))


def lens_gas():
    """Share of gas in the baryonic mass of the four lens masses, with the cold gas of late types and the hot gas of early types as the
    lensing analysis puts them in (Mistele et al. 2024)."""
    x = lambda m: 0.75 - 38.2 * (m / 1.5e24) ** 0.22
    gas = (lambda m: (11550 * m ** -0.46 + 0.07) / x(m)), (lambda m: 10 ** -5.414 * m ** 0.47)
    out = []
    for (lm, _, _), n in zip(LENSING, TYPES):
        f = [1 - brentq(lambda m: m * (1 + g(m)) - 10 ** lm, 1e8, 1e12) / 10 ** lm for g in gas]
        out.append(sum(a * b for a, b in zip(n, f)) / sum(n))
    return out


def lenses(u=0.5):
    """The lensing speeds with the stars of the lenses at the stellar ratio u. The analysis weighed them with the population model of the
    survey, which has the ratio 0.5 at 3.6 micrometers."""
    return [(lm + math.log10(f + (1 - f) * u / 0.5), v, e) for (lm, v, e), f in zip(LENSING, lens_gas())]


def chi2(f, u=0.5):
    return sum(((v - f(lm)) / e) ** 2 for lm, v, e in lenses(u))


def lens_fit(f, ks, u=0.5):
    """Best constant, two-sigma interval and chi^2 of the four lensing speeds for the speeds f(log mass, k)."""
    data = lenses(u)
    c = np.array([sum(((v - f(lm, k)) / e) ** 2 for lm, v, e in data) for k in ks])
    i, good = int(np.argmin(c)), ks[c < c.min() + 4]
    return ks[i], good[0], good[-1], c[i]


def from_light(u=0.5):
    """The constant of the leaf and that of the empirical relation (m/s^2) from light, with both kinds of galaxies weighed at the ratio u."""
    return (lens_fit(lambda lm, k: lens_speed(kernel(1.0), 10 ** lm, k), np.arange(16, 71, 0.5), u),
            lens_fit(lambda lm, a: far_empirical(10 ** lm, a), np.arange(0.5, 3.0, 0.01) * 1e-10, u))


# ------------------------------------------------------------------------------------------------ the sections

def series(p):
    p('1. the function near a star')
    x = np.array([0.1, 0.2])
    F = np.cos(2 * x) / np.sin(x)
    p('  cos 2x/sin x = 1/x - (11/6) x + (127/360) x^3 - ...: remainder over x^5 at 0.1, 0.2: %.4f, %.4f (-221/15120 = %.4f)' % (*tuple((F - 1 / x + 11 / 6 * x - 127 / 360 * x ** 3) / x ** 5), -221 / 15120))
    t = np.array([0.05, 0.1])
    v = (1 + 3 * t * t) / (t * np.sqrt(1 + t * t))
    p('  v^2 R/(G M) = 1 + (5/2) t^2 - (9/8) t^4 + ..., t = R/l: remainder over t^6 at 0.05, 0.1: %.3f, %.3f (13/16 = %.3f)' % (*tuple((v * t - 1 - 2.5 * t ** 2 + 9 / 8 * t ** 4) / t ** 6), 13 / 16))


def lensing(p, S):
    p('\n2. weak lensing, 50 to 300 kpc: measured %s km/s for log M_b %s' % (', '.join('%.0f +- %.0f' % (v, e) for _, v, e in LENSING), ', '.join('%.2f' % m for m, _, _ in LENSING)))
    F3 = kernel(1.0)
    r = lens_fit(lambda lm, k: lens_speed(F3, 10 ** lm, k), np.arange(16, 71, 0.5))
    p('  lens galaxies as points: k = %.1f (two errors %.1f to %.1f), chi^2 %.1f for three degrees of freedom' % r)
    p('  with k = %.0f: %s km/s, chi^2 %.1f; the empirical relation %s, chi^2 %.1f' % (K, ', '.join('%.0f' % lens_speed(F3, 10 ** lm, K) for lm, _, _ in LENSING), chi2(lambda lm: lens_speed(F3, 10 ** lm, K)),
                                                                                     ', '.join('%.0f' % far_empirical(10 ** lm) for lm, _, _ in LENSING), chi2(lambda lm: far_empirical(10 ** lm))))
    memo = {}

    def disks(lm, k):
        if (lm, k) not in memo:
            near = [q for q in S.gals if abs(math.log10(sum(catalog(q, 0.5).values())) - lm) < 0.2]
            memo[(lm, k)] = float(np.median([math.sqrt(np.mean(S.law(q, k=k, R=LR) ** 2)) * (10 ** lm / sum(catalog(q, 0.5).values())) ** 0.25 for q in near]))
        return memo[(lm, k)]
    p('  as wide as the SPARC galaxies of their mass: k = %.1f (%.1f to %.1f), chi^2 %.1f' % lens_fit(disks, np.arange(26, 47, 1.0)))
    p('  gas in the baryonic mass of the four lens masses: ' + ', '.join('%.2f' % f for f in lens_gas()))
    for u in (0.5, 0.6, 0.7):
        a, b = from_light(u)
        p('  stars of the lenses at the ratio %.1f: k = %.1f (%.1f to %.1f), chi^2 %.1f; the empirical relation %.2fe-10 (%.2f to %.2f), chi^2 %.1f' % ((u,) + a + tuple(1e10 * z for z in b[:3]) + b[3:]))
    m = C * H70 / 1000.0 / (K * G) / 1e6
    p('  k = %.0f: every leaf has M_b/l^2 = %.0f Msun/pc^2 (%.0f to %.0f), 9 G M_b/l^2 = %.2e m/s^2 = c H0/%.2f' % (K, m, m * K / r[2], m * K / r[1], 9 / K * C * H70 / 1000 * SI, K / 9))


def curves(p, S):
    p('\n3. the outer speeds with k = %.0f from the light, nothing fitted to a rotation curve: %d speeds of %d galaxies, H0 = 70' % (K, S.n, len(S.fc)))
    p('  visible matter with Newton\'s law, stellar ratio 0.5: outer %.2f km/s' % S.rms(S.misses(lambda q: q['Vcat'])))
    inner = lambda f: math.sqrt(sum(np.sum((f(q) - q['V'])[:q['ntrain']] ** 2) for q in S.fc) / sum(q['ntrain'] for q in S.fc))
    ks, aa = np.arange(16, 91, 1.0), np.arange(0.4, 2.6, 0.02) * 1e-10
    p('  the leaf and the empirical relation, each with its constant from light and from the curves themselves; light read with the same stellar ratio')
    for u in (0.5, 0.6, 0.7):
        kl, al = from_light(u)
        f, e = (lambda q: S.law(q, u, kl[0])), (lambda q: S.empirical(q, u))
        x, y = S.misses(f), S.misses(lambda q: S.empirical(q, u, al[0]))
        s = S.scan(ks, u=u)
        tot = s[4].sum(1)
        loo = math.sqrt(sum(s[4][np.argmin(tot - s[4][:, g]), g] for g in range(len(S.fc))) / S.n)
        E = np.array([S.misses(lambda q: S.empirical(q, u, a)) for a in aa])
        i = int(np.argmin(E.sum(1)))
        ab = 1e10 * aa[np.argmin(np.array([z[S.boots].sum(1) for z in E]), 0)]
        miss = [np.concatenate([np.abs(g(q) - q['V'])[q['ntrain']:] / q['V'][q['ntrain']:] for q in S.fc]) for g in (f, e)]
        off = np.array([np.mean(np.log10(f(q)[q['ntrain']:] / q['V'][q['ntrain']:])) for q in S.fc])
        lm = np.array([math.log10(sum(catalog(q, u).values())) for q in S.fc])
        sd = lm - np.array([math.log10(2 * math.pi * q['Rd'] ** 2) for q in S.fc])
        p('  stellar ratio %.1f: leaf, k = %.1f from light: outer %.2f, inner %.2f; k = %.0f (%.0f to %.0f) from the curves: %.2f, each galaxy left out in turn %.2f' % ((u, kl[0], S.rms(x), inner(f)) + s[:4] + (loo,)))
        p('      empirical relation, %.2fe-10 from light: %.2f; %.2fe-10 (%.2f to %.2f) from the curves: %.2f; published 1.20e-10: outer %.2f, inner %.2f'
          % (1e10 * al[0], S.rms(y), 1e10 * aa[i], np.percentile(ab, 2.5), np.percentile(ab, 97.5), S.rms(E[i]), S.rms(S.misses(e)), inner(e)))
        p('      ratio of the outer errors, leaf over empirical: both from light %.2f (%.2f to %.2f), better in %d of %d; both from the curves %.2f (%.2f to %.2f)'
          % (S.ratio(x, y) + (int(np.sum(x < y)), len(S.fc)) + S.ratio(s[4][int(np.argmin(tot))], E[i])))
        p('      median miss of an outer speed %.1f%% (published empirical relation %.1f%%), within 20%%: %.0f%% (%.0f%%); slope of log10(law/observed) with log mass %+.3f, with log surface density %+.3f'
          % (100 * np.median(miss[0]), 100 * np.median(miss[1]), 100 * np.mean(miss[0] < 0.2), 100 * np.mean(miss[1] < 0.2), np.polyfit(lm, off, 1)[0], np.polyfit(sd, off, 1)[0]))
    us = np.arange(0.40, 1.0, 0.02)
    E = np.array([S.misses(lambda q: S.law(q, u, from_light(u)[0][0])) for u in us])
    b = us[np.argmin(np.array([z[S.boots].sum(1) for z in E]), 0)]
    i = int(np.argmin(E.sum(1)))
    p('  with the constant from light the outer error is least at the stellar ratio %.2f (%.2f to %.2f): %.2f km/s' % (us[i], np.percentile(b, 2.5), np.percentile(b, 97.5), S.rms(E[i])))
    d = S.misses(lambda q: S.law(q)) - S.misses(lambda q: S.empirical(q, 0.5))
    o = np.argsort(-d)[:3]
    p('  of the excess over the empirical relation at 0.5 the three galaxies %s carry %.0f%%; observed, law, empirical: %s'
      % (', '.join(S.fc[i]['name'] for i in o), 100 * d[o].sum() / d.sum(), '; '.join('%.0f, %.0f, %.0f' % tuple(np.mean(v[S.fc[i]['ntrain']:]) for v in (S.fc[i]['V'], S.law(S.fc[i]), S.empirical(S.fc[i], 0.5))) for i in o)))
    far = [S.law(q, R=np.array([1e9]))[0] / math.sqrt(3 * G * sum(catalog(q, 0.5).values()) / radius(sum(catalog(q, 0.5).values()))) for q in S.gals]
    p('  far out the speed over that of a point of the same mass, %d galaxies: %.3f to %.3f for eight in ten, %.3f to %.3f for all' % ((len(far),) + tuple(np.percentile(far, [10, 90, 0, 100]))))


def accelerations(p, S):
    """The relation of accelerations at every radius (quality 1 or 2, inclination at least 30 degrees, speed error under 10 percent):
    what is left of log10(observed/law) for the leaf, the empirical relation and Newton's law."""
    d = {a: [] for a in ('leaf', 'empirical', 'Newton')}
    n = 0
    for q in S.gals:
        if q['Q'] == 3 or q['Inc'] < 30:
            continue
        b = q['Vgas'] * np.abs(q['Vgas']) + 0.5 * q['Vdisk'] * np.abs(q['Vdisk']) + 0.7 * q['Vbul'] * np.abs(q['Vbul'])
        ok = (q['V'] > 0) & (q['eV'] / np.maximum(q['V'], 1e-9) < 0.1) & (b > 0) & (S.law(q) > 1)              # one innermost radius drops out by the last
        n += bool(ok.any())
        for a, v in (('leaf', S.law(q)), ('empirical', S.empirical(q, 0.5)), ('Newton', np.sqrt(np.clip(b, 1e-9, None)))):
            d[a] += list(2 * np.log10(q['V'][ok] / v[ok]))
    p('  at %d radii of %d galaxies, log10 of the observed acceleration over the predicted one, mean and rms in dex: %s'
      % (len(d['leaf']), n, ', '.join('%s %+.3f, %.3f' % (a, np.mean(x), math.sqrt(np.mean(np.square(x)))) for a, x in d.items())))


def zooms(p, S):
    p('\n4. one zoom for each galaxy: the picture is scaled so that the law passes through one speed, the last of the inner two thirds')
    flat = np.array([np.sum((q['V'][q['ntrain'] - 1] - q['V'][q['ntrain']:]) ** 2) for q in S.fc])
    p('  that speed carried outward unchanged: %.2f km/s; visible matter with Newton\'s law through it: %.2f' % (S.rms(flat), S.rms(S.anchored(lambda q: np.maximum(q['Vcat'], 1e-3)))))
    for u in (0.5, 0.6, 0.7):
        aa = np.arange(0.4, 2.6, 0.02) * 1e-10
        kl, al = from_light(u)
        ac = aa[int(np.argmin([S.rms(S.misses(lambda q: S.empirical(q, u, a))) for a in aa]))]
        x, y = S.anchored(lambda q: S.law(q, u, kl[0])), S.anchored(lambda q: S.empirical(q, u, ac))
        s = S.scan(np.arange(10, 71, 2.0), score=S.anchored, u=u)
        p('  stellar ratio %.1f: leaf, k = %.1f from light, %.2f; empirical relation, %.2fe-10 from the curves, %.2f (from light %.2f); ratio %.2f (%.2f to %.2f), better in %d of %d; over the flat continuation %.2f (%.2f to %.2f); constant returned %.0f (%.0f to %.0f)'
          % ((u, kl[0], S.rms(x), 1e10 * ac, S.rms(y), S.rms(S.anchored(lambda q: S.empirical(q, u, al[0])))) + S.ratio(x, y) + (int(np.sum(x < y)), len(S.fc)) + S.ratio(x, flat) + s[:3]))
    # the same single speed spent on another number of the galaxy

    def solved(kind):
        out = []
        for q in S.fc:
            i = q['ntrain']
            v0 = q['V'][i - 1]
            f = (lambda s: S.law(q, u=0.5 * math.exp(s))) if kind == 'ratio' else (lambda s: S.law(q, k=K * math.exp(2 * s)))
            g = lambda s: f(s)[i - 1] - v0
            lo, hi = -3.0, 3.0
            a, b = g(lo), g(hi)
            s = brentq(g, lo, hi, xtol=1e-4) if a * b < 0 else (lo if abs(a) < abs(b) else hi)
            out.append(np.sum((f(s)[i:] - q['V'][i:]) ** 2))
        return np.array(out)
    p('  the same speed spent on the stellar ratio of the galaxy: %.2f; on the size of its leaf: %.2f' % (S.rms(solved('ratio')), S.rms(solved('size'))))
    zi = np.array([2 * math.log(q['V'][q['ntrain'] - 1] / S.law(q)[q['ntrain'] - 1]) for q in S.fc])
    zo = np.array([2 * np.mean(np.log(q['V'][q['ntrain']:] / S.law(q)[q['ntrain']:])) for q in S.fc])
    p('  ln of the zoom from that speed and from the outer speeds: spread %.2f and %.2f, correlation %.2f' % (np.std(zi), np.std(zo), np.corrcoef(zi, zo)[0, 1]))
    mad = lambda x: 1.4826 * np.median(np.abs(x - np.median(x)))
    fD, eD = np.array([q['fD'] for q in S.fc]), np.array([q['eD'] / q['D'] for q in S.fc])
    for name, m in (('distances from the Hubble flow', fD == 1), ('from single stars and supernovae', np.isin(fD, (2, 3, 5)))):
        p('      %s: %d galaxies, quoted error of the distance %.0f%%, robust spread of ln zoom %.2f' % (name, m.sum(), 100 * np.median(eD[m]), mad(zo[m])))
    c = [catalog(q, 0.5) for q in S.fc]
    gas = np.array([q.get('gas', 0) / sum(q.values()) for q in c])
    p('      rank correlation of the zoom with the distance %+.2f (p %.2f), with the gas fraction %+.2f (p %.0e), with the type %+.2f' % (tuple(spearmanr([q['D'] for q in S.fc], zo)) + tuple(spearmanr(gas, zo)) + (spearmanr([q['T'] for q in S.fc], zo)[0],)))


def family(p, S):
    p('\n5. the family around the law, one value for all galaxies, stellar ratio 0.5: outer error at the best constant (and the constant)')
    p('  function        curves alone                lensing alone          every curve through one speed')
    grids = {-1.0: np.arange(2, 26, 0.5), 0.0: np.arange(4, 31, 0.5), 0.5: np.arange(6, 45, 1.0), 0.75: np.arange(10, 60, 1.0), 1.0: np.arange(16, 71, 1.0), 1.25: np.arange(20, 130, 2.0), 1.5: np.arange(40, 330, 5.0)}
    W, LS, LG = [], [], []
    for w, ks in grids.items():
        s = S.scan(ks, w=w)
        g = lens_fit(lambda lm, k: lens_speed(kernel(w), 10 ** lm, k), ks)
        a = S.scan(ks, score=S.anchored, w=w)
        p('  weight %+.2f     %5.2f (%.1f, %.1f to %.1f)      %.1f (%.1f to %.1f)       %5.2f (%.1f)' % ((w, s[3]) + s[:3] + g[:3] + (a[3], a[0])))
        if w >= 0:
            W.append(w)
            LS.append(np.log(s[5]))
            LG.append((math.log(g[0]), math.log(g[2] / g[1]) / 4))
    r = np.random.default_rng(7).normal(size=len(S.boots))
    gap = np.array([x - (c + e * r) for x, (c, e) in zip(LS, LG)])
    cross = np.array([np.interp(0.0, g if g[0] < g[-1] else -g, W) for g in gap.T])
    p('  the curves and the lensing return one constant at the weight %.2f (95%% %.2f to %.2f)' % ((np.median(cross),) + tuple(np.percentile(cross, [2.5, 97.5]))))
    ks = np.arange(16, 100, 2.0)
    p('  ring weight c^n:      ' + ', '.join('n = %d: %.2f (%.0f)' % ((n,) + S.scan(ks, dens=power(n))[3::-3]) for n in (0, 1, 2, 3, 4, 5, 6)))
    p('  picture (l/a) tan(a x): ' + ', '.join('a = %.1f: %.2f (%.0f)' % ((a,) + S.scan(ks, picture=cap(a))[3::-3]) for a in (0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.4)))
    p('  eye off the center:   ' + ', '.join('h = %+.1f: %.2f (%.0f)' % ((h,) + S.scan(ks, picture=eye(h))[3::-3]) for h in (-0.3, -0.2, -0.1, 0.0, 0.1, 0.2, 0.4)))
    ps, ls = np.arange(0.38, 0.64, 0.02), np.exp(np.linspace(math.log(4.2), math.log(8.4), 30))
    base = radius(1e10, 1.0)
    for u in (0.5, 0.6):
        lm = {q['name']: sum(catalog(q, u).values()) / 1e10 for q in S.fc}
        A = np.array([[S.misses(lambda q: S.law(q, u, l=a * base * lm[q['name']] ** e)) for a in ls] for e in ps])
        b = np.array([ps[np.argmin(A[:, :, j].sum(2).min(1))] for j in S.boots[:1500]])
        p('  growth of the leaf l ~ M_b^p, stellar ratio %.1f: p = %.2f (%.2f to %.2f), outer %.2f; p = 1/2: %.2f'
          % ((u, ps[int(np.argmin(A.sum(2).min(1)))]) + tuple(np.percentile(b, [2.5, 97.5])) + (S.rms(A[np.unravel_index(np.argmin(A.sum(2)), A.shape[:2])]), S.rms(min(A[int(np.argmin(abs(ps - 0.5)))], key=lambda x: x.sum())))))
    kn = np.radians([0, 20, 35, 50, 65, 80])
    allg = np.arange(len(S.fc))
    for u in (0.5, 0.6):
        one = lambda x, i: float(np.sum((S.law(S.fc[i], u, k=K * math.exp(x[-1]), dens=lambda c: np.cos(c) * np.exp(np.interp(c, kn, np.concatenate([[0.0], x[:-1]])))) - S.fc[i]['V'])[S.fc[i]['ntrain']:] ** 2))

        def fit(sel):
            f = lambda x: math.sqrt(sum(one(x, i) for i in sel) / S.out[sel].sum()) + 0.01 * float(np.sum(np.diff(np.concatenate([[0], x[:-1]])) ** 2))
            sx = np.vstack([np.zeros(6)] + [0.35 * np.eye(6)[i] * (1 if i % 2 else -1) for i in range(6)])
            return minimize(f, np.zeros(6), method='Nelder-Mead', options=dict(maxfev=600, xatol=5e-3, fatol=5e-4, initial_simplex=sx)).x
        x = fit(allg)
        e0 = S.scan(np.arange(20, 60, 1.0), u=u)
        rng, tot, tot0, n = np.random.default_rng(5), 0.0, 0.0, 0
        for _ in range(2):
            m = rng.permutation(len(allg))
            for a, b in ((m[:66], m[66:]), (m[66:], m[:66])):
                y = fit(a)
                tot += sum(one(y, i) for i in b)
                tot0 += e0[4][np.argmin(e0[4][:, a].sum(1)), :][b].sum()
                n += S.out[b].sum()
        p('  a free density on the leaf, five more numbers for all galaxies together, stellar ratio %.1f: outer %.2f (against %.2f); one half of the galaxies from the other half %.2f, without the five numbers %.2f; the density over that of the law at 20, 35, 50, 65, 80 degrees: %s'
          % (u, math.sqrt(sum(one(x, i) for i in allg) / S.n), e0[3], math.sqrt(tot / n), math.sqrt(tot0 / n), ', '.join('%.2f' % q for q in np.exp(x[:-1]))))


def own(S, star, k, R, keep=False, gas=13.0):
    """Our own galaxy with the stars and gas measured near the Sun: speeds at R, radius of the leaf, mass. keep: the disks keep the
    density measured near the Sun and not the mass of the picture."""
    d = HN.visible(star, gas)
    comps, l = None, 20.0
    for _ in range(40):
        comps = []
        for m, h, _s in d:
            f = 1.0
            if keep:                                                                  # surface density on the leaf at the Sun = the measured one
                s = image([('iexp', h, m)], l * np.tan(XN)) * volume(XN)
                f = (2 * np.pi * l * l * (AREA @ s)) / m / math.cos(math.atan(HN.R0 / l))
            comps.append(([('iexp', h, m)], m * f))
        comps.append(([('iexp', 0.05, HN.BULGE)], HN.BULGE))
        M_b = sum(m for _, m in comps)
        ln = radius(M_b, k)
        if abs(ln / l - 1) < 1e-7:
            break
        l = ln
    return np.sqrt(pull(comps, l, R, S.spline())), l, M_b, [(m, h, 0.0) for (((_, h, _m),), m) in comps[:-1]]


def thickness(S, star, keep, sigmas, gas=0.13, stars=0.40):
    """Stars that move up and down with one random speed (km/s) in the pull of the law near the Sun: the exponential height (kpc) between 0.3
    and 3 kpc, and the mean height. The layers that pull are exponentials of the heights gas and stars; what lies outside them is the pull of
    vertical() less the local density."""
    _, l, _, d = own(S, star, K, np.array([8.0]), keep=keep)
    c0, local = math.atan(HN.R0 / l), 0.0
    for m, h, _s in d:
        s = image([('iexp', h, 1.0)], l * np.tan(XN)) * volume(XN)
        local += m / (2 * np.pi * l * l * (AREA @ s)) / (2 * math.pi * h * h) * math.exp(-HN.R0 / h) * math.cos(c0) / 1e6
    top, far = HN.ZT, []
    zf = np.array([0.005, 0.02, 0.05, 0.1, 0.2, 0.3, 0.5, 0.8, 1.1, 1.5, 2.0, 3.0, 4.0, 6.0, 8.0])
    for z in zf:
        HN.ZT = z
        far.append(vertical(S, star, keep) - local)
    HN.ZT = top
    far = PchipInterpolator(np.concatenate([[0], zf]), np.concatenate([[0], far]))
    z = np.linspace(0, 8, 16001)
    share = 13.0 / (13.0 + star)
    kz = 2 * math.pi * 4.30091e-3 * (local * (share * (1 - np.exp(-z / gas)) + (1 - share) * (1 - np.exp(-z / stars))) + far(z))    # (km/s)^2/pc
    phi = np.concatenate([[0], np.cumsum(0.5 * (kz[1:] + kz[:-1]) * np.diff(z) * 1e3)])
    out, cut = [], (z >= 0.3) & (z <= 3.0)
    for sig in sigmas:
        nu = np.exp(-phi / sig ** 2)
        m = np.trapezoid(nu[cut] * z[cut], z[cut]) / np.trapezoid(nu[cut], z[cut])
        out.append((brentq(lambda h: h + (0.3 - 3.0 * math.exp(-2.7 / h)) / (1 - math.exp(-2.7 / h)) - m, 0.01, 50), np.trapezoid(nu * z, z) / np.trapezoid(nu, z)))
    return out


def galaxy(p, S, data):
    E = M.eilers(data)
    p('\n6. our own galaxy, %d speeds from 5 to 25 kpc, with the matter measured near the Sun' % len(E['R']))
    rms = lambda *a, **kw: math.sqrt(np.mean((own(S, *a, E['R'], **kw)[0] - E['V']) ** 2))
    ks = np.arange(12, 60, 1.0)
    for keep in (False, True):
        for star in (38.0, 34.0, 42.0):
            e = [rms(star, k, keep=keep) for k in ks]
            v, l, m, _ = own(S, star, K, np.array([HN.R0, 15.0, 50.0, 100.0]), keep=keep)
            p('  %s, stars %.0f Msun/pc^2: M_b %.2e, l = %.1f kpc, speed at the Sun %.0f, at 15 kpc %.0f, at 50 kpc %.0f, at 100 kpc %.0f; rms %.1f km/s; best k = %.0f, rms %.1f'
              % ('density near the Sun kept' if keep else 'mass of the picture kept', star, m, l, *v, rms(star, K, keep=keep), ks[int(np.argmin(e))], min(e)))
    p('  measured: 229 at the Sun, %.0f at 15 kpc' % np.interp(15.0, E['R'], E['V']))
    ss = np.arange(30, 70, 0.5)
    e = [rms(x, K) for x in ss]
    m = own(S, ss[int(np.argmin(e))], K, np.array([8.0]))[2]
    p('  with k = %.0f the curve asks for %.0f Msun/pc^2 of stars near the Sun, M_b = %.1e, rms %.1f' % (K, ss[int(np.argmin(e))], m, min(e)))
    for keep in (False, True):
        for star in (38.0, 34.0, 42.0):
            p('  pull toward the plane at 1.1 kpc, %s, stars %.0f: %.1f Msun/pc^2' % ('density near the Sun kept' if keep else 'mass of the picture kept', star, vertical(S, star, keep)))
    p('  visible matter alone in flat space %.1f (stars 38), measured 68 +- 4' % HN.flat_space(HN.visible(38.0))[1])
    p('  stars with one random speed up and down, exponential height between 0.3 and 3 kpc (mean height), kpc:')
    sig = (15, 20, 30, 40, 50)
    for keep in (True, False):
        for lay in ((0.13, 0.40), (0.08, 0.30), (0.20, 0.50)):
            p('    %s, layers of gas and stars %.2f and %.2f kpc: %s' % ('density near the Sun kept' if keep else 'mass of the picture kept', *lay, ', '.join(
                '%d km/s %.2f (%.2f)' % (q, *t) for q, t in zip(sig, thickness(S, 38.0, keep, sig, *lay)))))


def vertical(S, star, keep, nr=3000, npsi=901):
    """K_z/(2 pi G) at 1.1 kpc above the Sun, the disks on a great two-sphere of the leaf with the density of the law."""
    _, l, _, d = own(S, star, K, np.array([8.0]), keep=keep)
    norm = []
    for m, h, _s in d:
        s = image([('iexp', h, 1.0)], l * np.tan(XN)) * volume(XN)
        norm.append((m / (2 * np.pi * l * l * (AREA @ s)), h))
    c0, ze = math.atan(HN.R0 / l), HN.ZT / l
    u = np.linspace(math.log(ze / 300), math.log(math.pi - 1e-7), nr)
    rho, psi = np.exp(u), np.linspace(0, np.pi, npsi)
    cr, sr = np.cos(rho)[:, None], np.sin(rho)[:, None]
    co = np.clip(cr * math.cos(c0) + sr * np.cos(psi)[None, :] * math.sin(c0), 1e-6, 1)
    t = np.sqrt(np.maximum(1 / co ** 2 - 1, 0))
    dens = sum(a / (2 * math.pi * h * h) * np.exp(-np.minimum(l * t / h, 700)) for a, h in norm) * co * (co > 1e-6)
    ct = math.cos(ze) * cr
    st = np.sqrt(1 - ct ** 2)
    kz = np.trapezoid(2 * np.trapezoid(dens * -HN.dF3(np.arccos(ct)) * math.sin(ze) * cr / st * sr * rho[:, None], psi, axis=1), u)
    tb = math.acos(math.cos(ze) * math.cos(c0))
    kz += HN.BULGE / l ** 2 * -float(HN.dF3(tb)) * math.sin(ze) * math.cos(c0) / math.sin(tb)
    return kz / (2 * math.pi) / 1e6


def tully(p, S):
    p('\n7. the constant of Tully and Fisher, V^4/(G M_b), for the galaxies with a flat speed')
    cal = [q for q in S.gals if q['calib']]
    for u in (0.5, 0.6, 0.7):
        m = np.array([sum(catalog(q, u).values()) for q in cal])
        a = np.array([q['Vf'] for q in cal]) ** 4 / (G * m) * SI
        b = np.array([np.median(S.law(q, u)[-3:]) for q in cal]) ** 4 / (G * m) * SI
        p('  stellar ratio %.1f, %d galaxies: measured %.2e m/s^2 (median), the law at the same outermost radii %.2e, far out %.2e' % (u, len(cal), np.median(a), np.median(b), 9 / K * C * H70 / 1000 * SI))


def ellipticals(p):
    """65 massive ellipticals of SLACS that act as lenses, as Hernquist spheres on the leaf; the data and the routines for the projected mass
    and the dispersion are those of r520_ellipticals.py. The mean of F3 over a sphere is F3(outer angle) cos(inner angle)."""
    import contextlib
    import io
    import r520_ellipticals as EL

    def added(kind, r, m, a, l):
        l = radius(m)
        m3, x = m * EL.hern_m3(r, a), np.arctan(r / l)
        xm, dm = 0.5 * (x[1:] + x[:-1]), np.diff(m3)
        f = np.cos(2 * xm) / np.sin(xm) * dm
        inside = np.concatenate([[m3[0]], m3[0] + np.cumsum(np.cos(xm) * dm)])
        outside = np.concatenate([np.cumsum(f[::-1])[::-1], [0.0]])
        return r / l * np.tan(x) * (np.cos(x) * (1 + 2 * np.sin(x) ** 2) / np.sin(x) ** 2 * inside + np.sin(x) * outside) - m3
    keep, EL.added = EL.added, added
    with contextlib.redirect_stdout(io.StringIO()):
        S = EL.data()[0]
    p('\n10. %d massive ellipticals that act as lenses, k = %.0f' % (len(S), K))
    for name, q in (('Salpeter', 'mS'), ('Chabrier', 'mC')):
        z = [EL.lens(10 ** d[q], d['re'], d['rE'], d['Rap'], 'L') for d in S]
        ask = [brentq(lambda s: EL.lens(10 ** (d[q] + s), d['re'], d['rE'], d['Rap'], 'L')['ME'] / 10 ** d['lME'] - 1, -1, 1, xtol=1e-3) for d in S]
        p('  stars by the mass function of %s: mass inside the Einstein radius %.2f of the measured one (median), dispersion %.2f, share that the leaf adds %.2f; the lens asks for %.2f times these stars'
          % (name, np.median([a['ME'] / 10 ** d['lME'] for a, d in zip(z, S)]), np.median([a['sig'] / d['sig'] for a, d in zip(z, S)]), np.median([a['fE'] for a in z]), 10 ** np.median(ask)))
    EL.added = keep


def fbar(S):
    """The phase average of F3 at sin^2(delta) = S."""
    from scipy.special import ellipe, ellipkm1
    return 2 / math.pi * (ellipkm1(S) - 2 * ellipe(1.0 - S))


def product(a, b):
    return np.concatenate([[a[0] * b[0] - a[1:] @ b[1:]], a[0] * b[1:] + b[0] * a[1:] + np.cross(a[1:], b[1:])])


def circles(p, n=200):
    p('\n8. phase circles in every direction')
    r = np.random.default_rng(11)
    J = np.diag([1.0, 1.0, -1.0])
    ip = lambda a, b: np.conj(a) @ J @ b
    worst = 0.0
    for _ in range(n):
        z = r.normal(size=2) + 1j * r.normal(size=2)
        z /= np.linalg.norm(z)
        h = np.array([-np.conj(z[1]), np.conj(z[0])])
        a, b = r.normal(), r.normal() + 1j * r.normal()
        v = 1j * a * z + b * h
        v /= np.linalg.norm(v)
        Z, V = np.append(z, 1.0), np.append(v, 0.0)
        s = -(1.0 + r.uniform(0.1, 3)) / (2 * (np.conj(z) @ v).imag)                  # makes the reference negative
        T1 = V + 1j * s * Z if ip(V + 1j * s * Z, V + 1j * s * Z).real < 0 else V - 1j * s * Z
        T1 = T1 / math.sqrt(-ip(T1, T1).real)
        t = -ip(T1, Z)
        z1 = (Z - t * T1) / t
        L = lambda q: (lambda w: w[:2] / w[2])(T1 + np.exp(1j * q) * z1)              # the phase circle of T1 through Z, as lifts at T
        d = (L(1e-5) - L(-1e-5)) / 2e-5
        d /= np.linalg.norm(d)
        worst = max(worst, abs(abs((np.conj(d) @ v).real) - 1), abs(np.linalg.norm(L(0.7)) - 1), np.linalg.norm(L(0.0) - z))
    p('  %d random directions off the contact plane at random null lines: a reference whose phase circle has that direction, error %.0e' % (n, worst))
    r, worst = np.random.default_rng(3), 0.0
    ph = np.arange(200000) / 200000 * 2 * np.pi
    for _ in range(8):
        s, q, J = r.normal(size=4), r.normal(size=4), r.normal(size=3)
        s, q, J = s / np.linalg.norm(s), q / np.linalg.norm(q), J / np.linalg.norm(J)
        fiber = np.cos(ph)[:, None] * s + np.sin(ph)[:, None] * product(s, np.concatenate([[0.0], J]))
        rel = product(s * np.array([1, -1, -1, -1]), q)
        th = math.acos(rel[0])
        g = math.sqrt(1 - (rel[1:] / math.sin(th) @ J) ** 2)
        worst = max(worst, abs(np.mean(1 / np.sum((fiber - q) ** 2, 1)) * 2 * math.sin(th) * g - 1))
    p('  a star spread along one circle, potential 1/x^2 of four dimensions: 1/(2 sin(theta) sin(gamma)) on the leaf, relative error %.0e' % worst)
    m = quad(lambda y: 0.5 / math.sqrt(1 - y * y), -1, 1)[0]
    p('  the mean of 1/sin(gamma) over the directions is %.8f, pi/2 = %.8f, so the mean potential is pi/(4 sin(theta)), Newton\'s law on the leaf' % (m, np.pi / 2))
    c = (np.arange(400000) + 0.5) / 400000 * np.pi
    s = np.array([np.mean(0.5 * np.pi * np.sin(c) * fbar(np.sin(x) ** 2 * np.sin(c) ** 2)) for x in (1e-4, 2e-4)])
    p('  the same with F3 along each circle: near the star the mean falls by %.5f when the distance doubles, (2/pi) ln 2 = %.5f' % (s[0] - s[1], 2 / np.pi * math.log(2)))


def small(p, m=6.03e10):
    gm, au, kpc, yr = 1.32712e20, 1.495979e11, 3.0857e19, 1.989e30
    l = radius(m)
    L = l * kpc
    p('\n9. the Sun and the planets on the leaf of our galaxy, M_b = %.2e Msun, l = %.1f kpc; the Sun stands at %.0f degrees' % (m, l, math.degrees(math.atan(HN.R0 / l))))
    p('  extra pull on a circular orbit 2 G M/l^2 = %.1e m/s^2; Kepler\'s third law off by 2 r^2/l^2 = %.1e at the Earth, %.1e at Neptune; Mercury\'s apsides back by 3 pi r^2/l^2 = %.1e rad per orbit' % (2 * gm / L ** 2, 2 * (au / L) ** 2, 2 * (30.07 * au / L) ** 2, 3 * math.pi * (0.387 * au / L) ** 2))
    p('  9 G M/l^2 = %.1e m/s^2 for the Sun, %.2e for the galaxy; five eighteenths of the latter %.1e; wide binary at 10 kAU: excess %.1e' % (9 * gm / L ** 2, 9 * G * m / l ** 2 * SI, 5 / 18 * 9 * G * m / l ** 2 * SI, 2 * (1e4 * au / L) ** 2))
    own_leaf = 8 * G * m / (3 * math.pi * C ** 2)
    cnt = 3 * math.pi / 8 * l * C ** 2 / G
    p('  the visible matter by itself closes a leaf of %.0f AU; the leaf of %.1f kpc counts %.1e Msun, %.1e times the visible matter, %.3f sqrt(M_b c^3/(G H0)); (3 pi/8) sqrt(k) = %.3f'
      % (own_leaf * kpc / au, l, cnt, cnt / m, cnt / math.sqrt(m * C ** 3 / (G * H70 / 1000.0)), 3 * math.pi / 8 * math.sqrt(K)))
    li = math.sqrt(G * m / (C * H70 / 1000.0))
    p('  the radius of the inversion for H0 = 70: %.2f kpc = l/%.2f' % (li, l / li))
    ly = 3261.56
    p('  light that only ran round the leaf would show our own place at %.0f thousand light years and a second galactic center %.0f thousand years older than the first; the lanes differ by %.1e rad for each meter'
      % (math.pi * l * ly / 1000, (math.pi - 2 * math.atan(HN.R0 / l)) * l * ly / 1000, 2 / L))


# ------------------------------------------------------------------------------------------------ the matter that the orbits ask for

SHARES = np.arange(1, 11) / 10.0                                                     # radii as shares of the last measured one


def mass_within(tot, l):
    """Mass inside the nodes of a disk on the leaf with the density tot."""
    f = tot * np.sin(XN)
    return np.concatenate([[0.0], np.cumsum(0.5 * (f[1:] + f[:-1]) * np.diff(XN))]) * 2 * np.pi * l * l


def light_on_leaf(S, q, u=0.5, k=K):
    """Density of the visible matter on the leaf and the radius of the leaf."""
    c = catalog(q, u)
    l, w, tot = radius(sum(c.values()), k), volume(XN), np.zeros_like(XN)
    for n, m in c.items():
        if n in S.parts[q['name']]:
            d = image(S.parts[q['name']][n], l * np.tan(XN)) * w
            a = 2 * np.pi * l * l * (AREA @ d)
            tot += d * m / a if a > 0 else 0.0
    return tot, l


def free_matter(S, q, n=8, light=True, u=0.5, k=K, w=1.0, l=None, idx=None, smooth=None):
    """The density on the leaf that meets the speeds idx best: a start times exp(g) with g piecewise linear in ln R on n knots between the
    first and the last radius. The start is the visible matter, or, with light False, a plain disk exp(-4 R/R_last) whose scale is free too,
    so that nothing goes in of where the light is. A weak smoothness keeps g quiet where the speeds say nothing."""
    N, last = q['N'], q['R'][-1]
    idx = np.arange(N) if idx is None else idx
    V, e = q['V'][idx], np.maximum(q['eV'][idx], 0.03 * q['V'][idx] + 1.0)
    if light:
        start, l = light_on_leaf(S, q, u, k)
    else:
        l = radius(sum(catalog(q, u).values()), k) if l is None else l
    y = YN + math.log(l)
    rr = np.minimum(np.exp(y) / last, 60.0)
    A = 2 * np.pi * G * l * S.spline(w)(np.clip(np.log(q['R'] / l), YE[0], YE[-1]))
    kn = np.linspace(math.log(max(q['R'][0], last / 40)), math.log(last), n)
    B = np.array([np.interp(y, kn, np.eye(n)[i]) for i in range(n)]) if n > 1 else np.ones((1, len(y)))
    a, b = smooth or ((1.0, 1.0) if light else (0.3, 0.03))
    reg = [1e-3 * np.eye(n)] + ([math.sqrt(b) * np.diff(np.eye(n), 1, axis=0)] if n > 1 else []) + ([math.sqrt(a) * np.diff(np.eye(n), 2, axis=0)] if n > 2 else [])
    reg = np.vstack(reg)
    if not light:
        start = np.exp(-4.0 * rr) * volume(XN)
        start *= q['V'][-1] ** 2 / max((A @ start)[-1], 1e-30)
        B = np.vstack([B, -rr[None, :]])
        reg = np.vstack([np.hstack([reg, np.zeros((len(reg), 1))]), 0.05 * np.eye(n + 1)[-1:]])
    speed = lambda g, m: np.sqrt(np.clip(m @ (start * np.exp(g @ B)), 1e-6, None))
    cost = lambda g: float(np.sum(((speed(g, A[idx]) - V) / e) ** 2) + np.sum((reg @ g) ** 2))
    g, damp = np.zeros(len(B)), 1e-2
    c = cost(g)
    for _ in range(80):
        v = speed(g, A[idx])
        J = (A[idx] @ ((start * np.exp(g @ B))[None, :] * B).T) / (2 * v[:, None]) / e[:, None]
        H, r = J.T @ J + reg.T @ reg, J.T @ ((V - v) / e) - reg.T @ (reg @ g)
        for _ in range(14):
            step = np.clip(np.linalg.solve(H + damp * np.diag(np.diag(H)), r), -1.5, 1.5)
            c2 = cost(g + step)
            if c2 <= c:
                break
            damp *= 6
        else:
            break
        gain, g, c, damp = c - c2, g + step, c2, max(damp / 6, 1e-7)
        if gain < 1e-7 * (1 + c):
            break
    tot = start * np.exp(g @ B)
    fine = lambda R: np.sqrt(np.clip(2 * np.pi * G * l * (S.spline(w)(np.clip(np.log(R / l), YE[0], YE[-1])) @ tot), 0.0, None))
    return dict(v=speed(g, A), tot=tot, l=l, y=y, m=mass_within(tot, l), ln=g @ B, curve=fine)


def weigh(S, q, k=K):
    """Mass, distribution and size of the leaf from the speeds and the one constant alone."""
    lo, hi = math.log(radius(1e6, k)), math.log(radius(1e13, k))
    while hi - lo > 2e-3:
        mid = 0.5 * (lo + hi)
        f = free_matter(S, q, light=False, l=math.exp(mid))
        lo, hi = (mid, hi) if radius(f['m'][-1], k) > math.exp(mid) else (lo, mid)
    return f


def over_visible(S, q, f, u=0.5, k=K):
    """Matter f inside shares of the last radius over the visible matter there."""
    (tot, l), x = light_on_leaf(S, q, u, k), np.log(SHARES * q['R'][-1])
    return np.interp(x, f['y'], f['m']) / np.interp(x, YN + math.log(l), mass_within(tot, l))


def shares(S, light, u=0.5, **kw):
    """Matter inside shares of the last radius: asked for by the orbits over visible, for each galaxy."""
    return np.array([over_visible(S, q, free_matter(S, q, light=light, u=u, **kw), u, kw.get('k', K)) for q in S.fc])


def picture_parts(S, q, u=0.5):
    """Visible matter for each unit of ln R as the picture shows it, component by component, each at its cataloged mass; and ln R."""
    y = np.linspace(-9.0, 6.0, 2600) + math.log(q['R'][-1])
    R, out = np.exp(y), []
    for n, m in catalog(q, u).items():
        if n in S.parts[q['name']]:
            d = image(S.parts[q['name']][n], R) * R * R
            t = np.trapezoid(d, y)
            if t > 0:
                out.append((S.parts[q['name']][n], m * d / t))
    return y, out


def over_picture(S, q, f, u=0.5):
    """Matter f inside shares of the last radius over the visible matter there when every ring of the picture keeps its mass."""
    y, c = picture_parts(S, q, u)
    d, x = sum(m for _, m in c), np.log(SHARES * q['R'][-1])
    return np.interp(x, f['y'], f['m']) / np.interp(x, y, np.concatenate([[0.0], np.cumsum(0.5 * (d[1:] + d[:-1]) * np.diff(y))]))


def brightness_kept(S, k=K):
    """The picture as an image that keeps its brightness and stretches the areas of the leaf by cos^-3: a place holds the mass that is left,
    and the leaf takes the size of that mass. Share of the cataloged mass on the leaf of the law, number of galaxies that have a leaf, and
    the outer error on these."""
    share, err, n, have = [], 0.0, 0, 0
    for q in S.fc:
        y, c = picture_parts(S, q)
        R, M0 = np.exp(y), sum(catalog(q, 0.5).values())
        left = lambda l: [np.trapezoid(m * (1 + (R / l) ** 2) ** -1.5, y) for _, m in c]
        share.append(sum(left(radius(M0, k))) / M0)
        ls = np.linspace(math.log(radius(M0, k)) + 0.01, math.log(q['R'][-1] / 60), 160)
        g = lambda x: math.log(radius(max(sum(left(math.exp(x))), 1e-6), k)) - x
        v = np.array([g(x) for x in ls])
        i = np.where((v[:-1] < 0) & (v[1:] >= 0))[0]
        if len(i):
            l = math.exp(brentq(g, ls[i[0] + 1], ls[i[0]]))
            w = np.sqrt(pull([(a, m) for (a, _), m in zip(c, left(l))], l, q['R'], S.spline(), dens=power(3)))
            err, n, have = err + np.sum((w - q['V'])[q['ntrain']:] ** 2), n + q['N'] - q['ntrain'], have + 1
    return np.median(share), have, math.sqrt(err / n)


def planted(S, factor, seed=3):
    """The same for speeds that were computed from the visible matter times factor(R/R_last), with the quoted errors added: what comes back
    and what was put in. With factor None the speeds are those of the visible matter under Newton's law."""
    rng, got, put = np.random.default_rng(seed), [], []
    for q in S.fc:
        tot, l = light_on_leaf(S, q)
        t = tot * (1.0 if factor is None else factor(np.exp(YN + math.log(l)) / q['R'][-1]))
        A = 2 * np.pi * G * l * S.spline(1.0)(np.clip(np.log(q['R'] / l), YE[0], YE[-1]))
        v = q['Vcat'] if factor is None else np.sqrt(np.clip(A @ t, 1.0, None))
        fake = dict(q, V=np.clip(v + rng.normal(size=len(v)) * q['eV'], 2.0, None))
        got.append(over_visible(S, q, free_matter(S, fake, light=False)))
        put.append(over_visible(S, q, dict(y=YN + math.log(l), m=mass_within(t, l))))
    return np.array(got), np.array(put)


def empirical_shares(S, a=A0, u=0.5):
    """The empirical relation turned round: the pull that the speeds ask for over that of the visible matter, at the same shares."""
    out = []
    for q in S.fc:
        b = q['Vgas'] * np.abs(q['Vgas']) + u * q['Vdisk'] * np.abs(q['Vdisk']) + 1.4 * u * q['Vbul'] * np.abs(q['Vbul'])
        gb, go = np.maximum(b, 1.0) / q['R'] * SI, q['V'] ** 2 / q['R'] * SI
        lo, hi = np.full_like(go, 1e-18), np.maximum(go, 1e-17)
        for _ in range(100):
            mid = np.sqrt(lo * hi)
            up = mid * M.nu_rar(np.clip(mid / a, 1e-9, None)) > go
            lo, hi = np.where(up, lo, mid), np.where(up, mid, hi)
        out.append(np.interp(np.log(SHARES * q['R'][-1]), np.log(q['R']), np.log(np.sqrt(lo * hi) / gb)))
    return np.exp(np.array(out))


def flat_shares(S):
    """The same in flat space: the factor by which the pull of the visible matter falls short, V^2 observed over V^2 of Newton's law."""
    return np.array([np.interp(np.log(SHARES * q['R'][-1]), np.log(q['R']), q['V'] ** 2 / np.maximum(q['Vcat2'], 1.0)) for q in S.fc])


def matter(p, S):
    p('\n11. the matter that the orbits ask for, %d speeds of %d galaxies' % (sum(q['N'] for q in S.fc), len(S.fc)))
    line = [np.sum((np.interp(q['R'][1::2], q['R'][::2], q['V'][::2]) - q['V'][1::2]) ** 2) for q in S.fc]
    p('  the visible matter times a free function of the radius, n numbers for each galaxy (one number is a zoom)')
    for n in (1, 3, 5, 8, 12):
        a, b, c, z, miss, ln = 0.0, 0.0, 0.0, [], [], []
        for q in S.fc:
            f, i = free_matter(S, q, n), np.arange(q['N'])
            a += np.sum((f['v'] - q['V']) ** 2)
            b += np.sum((free_matter(S, q, n, idx=i[::2])['v'][1::2] - q['V'][1::2]) ** 2)
            c += np.sum((free_matter(S, q, n, idx=i[:q['ntrain']])['v'] - q['V'])[q['ntrain']:] ** 2)
            z += list(np.abs(f['v'] - q['V']) / np.maximum(q['eV'], 1e-9))
            miss += list(np.abs(f['v'] / np.maximum(q['V'], 1.0) - 1))
            x = np.interp(np.log(SHARES * q['R'][-1]), f['y'], f['ln'])
            ln += list(np.abs(x - x.mean())[2:])
        z = np.array(z)
        p('    n = %2d: %.2f km/s, median miss %.1f%%, within one quoted error %.0f%%, two %.0f%%; every other speed from the others %.2f; the outer third from the inner two thirds %.2f; after one factor the density changes by %.0f%% (median)'
          % (n, math.sqrt(a / sum(q['N'] for q in S.fc)), 100 * np.median(miss), 100 * np.mean(z < 1), 100 * np.mean(z < 2), math.sqrt(b / sum(q['N'] // 2 for q in S.fc)), math.sqrt(c / S.n), 100 * (math.exp(np.median(ln)) - 1)))
    p('    a straight line between the neighbors gives every other speed to %.2f; quoted errors: median %.1f km/s' % (math.sqrt(sum(line) / sum(q['N'] // 2 for q in S.fc)), np.median(np.concatenate([q['eV'] for q in S.fc]))))
    row = lambda x: ' '.join('%.2f' % m for m in np.median(x, 0))
    pc = lambda x, i: '%.2f to %.2f' % tuple(np.percentile(x[:, i], [16, 84]))
    free = shares(S, False)
    p('  nothing told of where the light is: matter inside 0.1, 0.2, ... 1 of the last radius over the visible matter there, medians: %s; two galaxies in three %s at half, %s at the end' % (row(free), pc(free, 4), pc(free, 9)))
    err = [np.sum((free_matter(S, q, light=False)['v'] - q['V']) ** 2) for q in S.fc]
    p('    error of these fits %.2f km/s; stiffer or softer: %s; %s' % (math.sqrt(sum(err) / sum(q['N'] for q in S.fc)), row(shares(S, False, smooth=(1.0, 0.3))), row(shares(S, False, n=12, smooth=(0.1, 0.03)))))
    flat = flat_shares(S)
    p('    the same in flat space: %s; %s at half, %s at the end' % (row(flat), pc(flat, 4), pc(flat, 9)))
    p('    other functions at the constant that light gives them: F0 with 6.5 %s; 1/sin with 4 %s' % (row(shares(S, False, w=0.0, k=6.5)), row(shares(S, False, w=-1.0, k=4.0))))
    err = lambda x: ' '.join('%.2f-%.2f' % tuple(z) for z in np.percentile(np.median(x[S.boots], 1), [2.5, 97.5], axis=0).T)
    p('    95%% intervals of the medians on the leaf: %s' % err(free))
    ring = np.array([over_picture(S, q, free_matter(S, q, light=False)) for q in S.fc])
    p('    over the visible matter when every ring of the picture keeps its mass: %s; two in three %s at the end' % (row(ring), pc(ring, 9)))
    a = brightness_kept(S)
    p('    a picture that keeps its brightness and stretches areas alone leaves %.2f of the cataloged mass (median); then %d of %d galaxies have a leaf, and their outer error is %.1f km/s' % (a[0], a[1], len(S.fc), a[2]))
    for u in (0.6, 0.7):
        k = from_light(u)[0][0]
        p('    stellar ratio %.1f, with light read alike (k = %.1f): %s' % (u, k, row(shares(S, False, u=u, k=k))))
    p('  is the answer built in? matter planted on the leaf, speeds with the quoted errors added: put in, and asked for by the orbits')
    for name, f in (('visible', lambda r: 1 + 0 * r), ('twice', lambda r: 2 + 0 * r), ('half', lambda r: 0.5 + 0 * r), ('a halo', lambda r: 1 + 6 * np.minimum(r, 3.0))):
        got, put = planted(S, f)
        p('    %-8s %s\n             %s (off by %.0f%% at most)' % (name, row(put), row(got), 100 * np.max(np.abs(np.median(got, 0) / np.median(put, 0) - 1))))
    p('    speeds of the visible matter under Newton\'s law: %s' % row(planted(S, None)[0]))
    w = [weigh(S, q) for q in S.fc]
    x = np.array([math.log10(f['m'][-1] / sum(catalog(q, 0.5).values())) for q, f in zip(S.fc, w)])
    p('  a galaxy weighed by its speeds and the one constant alone, over its cataloged mass: median %.2f, two in three %.2f to %.2f' % tuple(10 ** np.percentile(x, [50, 16, 84])))
    w = np.array([over_visible(S, q, f) for q, f in zip(S.fc, w)])
    p('    at the ten radii: %s; two in three %s at the end; 95%% intervals %s' % (row(w), pc(w, 9), err(w)))
    for name, a in (('published constant', A0), ('constant from light', from_light()[1][0])):
        e = empirical_shares(S, a)
        p('    the empirical relation turned round, %s %.2fe-10: %s; two in three %s at the end; 95%% intervals %s' % (name, 1e10 * a, row(e), pc(e, 9), err(e)))
    gas = np.array([catalog(q, 0.5).get('gas', 0.0) / sum(catalog(q, 0.5).values()) for q in S.fc])
    third = np.array_split(np.argsort(gas), 3)
    p('  thirds of the galaxies by their share of gas (up to %.2f, %.2f, %.2f), at the last radius:' % tuple(gas[t].max() for t in third))
    for u in (0.5, 0.7):
        k = from_light(u)[0][0]
        x = shares(S, False, u=u, k=k)[:, 9]
        p('    leaf, stellar ratio %.1f (k = %.1f): %s; rank correlation with the share of gas %+.2f (p %.0e)' % ((u, k, ' '.join('%.2f' % np.median(x[t]) for t in third)) + tuple(spearmanr(gas, x))))
    x = empirical_shares(S)[:, 9]
    p('    the empirical relation, published constant: %s; %+.2f (p %.0e)' % ((' '.join('%.2f' % np.median(x[t]) for t in third),) + tuple(spearmanr(gas, x))))


def one_map(p, S):
    """The count star for star: every ring keeps its mass. The gnomonic picture, a family of steeper ones, and one free map for all galaxies,
    R = l tan(x) exp(h(x)) with h a monotone interpolation of five numbers at 20, 40, 60, 75 and 90 degrees and h(0) = 0."""
    p('\n12. counted star for star: which picture do the orbits want?')
    ring = lambda f, df: (lambda x: np.maximum(f(x) * df(x), 0) / np.sin(np.clip(x, 1e-300, None)))
    f0, d0 = np.tan, (lambda x: 1 / np.cos(x) ** 2)
    ks = np.arange(16, 91, 2.0)
    s = S.scan(ks, dens=ring(f0, d0))
    p('  gnomonic: %.2f with k = 35, best constant %.0f (%.0f to %.0f): %.2f' % (S.rms(S.misses(lambda q: S.law(q, dens=ring(f0, d0)))), s[0], s[1], s[2], s[3]))
    for e in (2.0, 3.0):
        f, d = (lambda x: np.sin(x) / np.cos(x) ** e), (lambda x: np.cos(x) ** (1 - e) + e * np.sin(x) ** 2 * np.cos(x) ** (-1 - e))
        s = S.scan(ks, dens=ring(f, d), picture=f)
        p('  R = l sin x/cos^%.0f x: %.2f with k = 35, best constant %.0f (%.0f to %.0f): %.2f' % (e, S.rms(S.misses(lambda q: S.law(q, dens=ring(f, d), picture=f))), s[0], s[1], s[2], s[3]))
    nd = np.radians([0, 20, 40, 60, 75, 89.9])
    grid = np.linspace(1e-3, nd[-1], 400)

    def free(g):
        h = PchipInterpolator(nd, np.concatenate([[0.0], g]))
        dh = h.derivative()
        c = lambda x: np.clip(x, 0, nd[-1])
        f = lambda x: np.tan(x) * np.exp(h(c(x)))
        return f, (lambda x: np.exp(h(c(x))) * (1 / np.cos(x) ** 2 + np.tan(x) * dh(c(x))))

    def score(g, sel):
        f, d = free(g)
        if np.any(d(grid) <= 0):
            return 80.0
        m = S.misses(lambda q: S.law(q, dens=ring(f, d), picture=f))
        return math.sqrt(m[sel].sum() / S.out[sel].sum())
    full = np.arange(len(S.fc))
    fit = lambda sel, g, n: minimize(lambda z: score(z, sel) + 0.02 * float(np.sum(np.diff(np.concatenate([[0], z]), 2) ** 2)), g, method='Nelder-Mead', options=dict(maxfev=n, xatol=5e-3, fatol=1e-3)).x
    g = fit(full, np.array([0.05, 0.25, 0.7, 1.4, 5.0]), 500)
    f = free(g)[0]
    p('  one free map for all, k = 35: %.2f; R/(l tan x) at 10, 20, ... 80 degrees: %s' % (score(g, full), ' '.join('%.2f' % (f(a) / math.tan(a)) for a in np.radians(np.arange(10, 90, 10)))))
    rng, tot, n, base = np.random.default_rng(3), 0.0, 0, S.misses(lambda q: S.law(q))
    b0 = 0.0
    for _ in range(2):
        m = rng.permutation(len(S.fc))
        for a, b in ((m[:66], m[66:]), (m[66:], m[:66])):
            tot += score(fit(a, g, 160), b) ** 2 * S.out[b].sum()
            n += S.out[b].sum()
            b0 += base[b].sum()
    p('  one half of the galaxies from the other half: %.2f; the law of the paper on the same halves %.2f' % (math.sqrt(tot / n), math.sqrt(b0 / n)))


# ------------------------------------------------------------------------------------------------ figures

def beside_the_rule(p, S):
    """Milgrom's rule V^2 = nu(g/a) g R with the function of the leaf, nu(y) = (1 + 1/3y)/sqrt(1 + 1/9y), the constant a = 9 G M_b/l^2 and the pull g
    of the picture in flat space, every ring at its own mass. For round matter it is the point law on a leaf that belongs to the mass inside R."""
    p('\n13. the law beside Milgrom\'s rule: the same matter, the same function and the same constant')
    nu, a = M.nu_leaf, 9 * C * H70 / 1000.0 / K                                       # (km/s)^2 per kpc
    x = np.geomspace(0.02, 9, 200)
    m = x ** 3 / (x ** 3 + 0.3)                                                      # any round matter: the mass inside x, G M = l = 1
    point = lambda t: (1 + 3 * t * t) / (t * np.sqrt(1 + t * t))
    p('  round matter: the rule is the point law on the leaf that belongs to the mass inside, to %.0e' % np.max(np.abs(np.sqrt(m) * point(x / np.sqrt(m)) / (nu(m / x ** 2 / 9) * m / x) - 1)))
    row = []
    for chi in (0.3, math.asin(1 / math.sqrt(3)), 0.9, 1.2):                          # a thin ring of the radius r = 0.03 l seen from outside
        r, h, ph = 0.03, 1e-4, (np.arange(4000) + 0.5) * np.pi / 4000
        ang = lambda c: np.cos(c) * math.cos(math.atan(r)) + np.sin(c) * math.sin(math.atan(r)) * np.cos(ph)
        F = lambda c: np.mean((2 * ang(c) ** 2 - 1) / np.sqrt(1 - ang(c) ** 2))
        R, s2 = math.tan(chi), math.sin(chi) ** 2
        g = np.mean((R - r * np.cos(ph)) / (R * R + r * r - 2 * R * r * np.cos(ph)) ** 1.5)
        row.append('%+.2f (%+.2f)' % ((-R * (F(chi + h) - F(chi - h)) / (2 * h) / (nu(g / 9) * g * R) - 1) / (math.atan(r) ** 2 / 4), (1 - 3 * s2) * (5 - 2 * s2) / (2 + 4 * s2)))
    p('  outside of a small ring the two differ in V^2 by its mean squared angle over 4, times (1 - 3 s^2)(5 - 2 s^2)/(2 + 4 s^2), s = sin(chi): at 17, 35, 52, 69 degrees %s' % ', '.join(row))
    from scipy.special import i0e, i1e, k0e, k1e
    U = S.spline()
    for h in (0.05, 0.1, 0.2, 0.3):
        t = np.linspace(0.7 * h, 7 * h, 80)
        y = t / (2 * h)
        v2 = 2 / h * y * y * (i0e(y) * k0e(y) - i1e(y) * k1e(y))
        v, row = np.sqrt(nu(v2 / t / 9) * v2), []
        for n in (0, 2, 2.5, 3, 4):
            s = np.exp(-np.minimum(np.tan(XN) / h, 700)) * power(n)(XN)
            row.append('%.1f' % (100 * np.max(np.abs(np.sqrt((U(np.log(t)) @ s) / (AREA @ s)) / v - 1))))
        p('  a thin exponential disk of the scale %.2f l, 0.7 to 7 scales: largest difference of the two speeds, percent, for the ring weights c^0, c^2, c^2.5, c^3, c^4: %s' % (h, ', '.join(row)))
    KI = M.KernelImg(M.stage_kernel_img(S.cache, lambda *q: None))

    def flat(q, u):                                                                  # Newton's V^2 of the rings of the law, each component at its cataloged mass
        D, c = M.decompose_baryons(KI, q, M.baryon_basis(q)), catalog(q, u)
        return sum(D[n]['newt'] * m / D[n]['M'] for n, m in c.items() if n in D)

    def rule(q, u=0.5, k=K):
        v = np.maximum(flat(q, u), 1e-9)
        return np.sqrt(nu(v / q['R'] / (9 * C * H70 / 1000.0 / k)) * v)
    outer = lambda f: np.concatenate([f(q)[q['ntrain']:] for q in S.fc])
    ru, v0 = outer(rule), outer(lambda q: q['V'])
    rms = lambda x: math.sqrt(np.mean(np.square(x)))
    p('  the outer speeds with the constant %.2fe-10 m/s^2: the rule misses the data by %.2f km/s' % (1e10 * a * SI, rms(ru - v0)))
    for n in (0, 2, 3, 4):
        v = outer(lambda q: S.law(q, dens=power(n)))
        p('      ring weight c^%d: typical difference of the two laws %.1f%%, %.1f km/s apart; the law misses the data by %.2f' % (n, 100 * np.median(np.abs(v / ru - 1)), rms(v - ru), rms(v - v0)))
    for u in (0.5, 0.6, 0.7):
        k = from_light(u)[0][0]
        A, B = S.misses(lambda q: S.law(q, u, k)), S.misses(lambda q: rule(q, u, k))
        gas = np.array([catalog(q, u).get('gas', 0) / sum(catalog(q, u).values()) for q in S.fc])
        row = []
        for s in (gas < 0.4, gas >= 0.4):
            i = np.where(s)[0]
            b = i[np.random.default_rng(1496).integers(0, len(i), (4000, len(i)))]
            q = np.sqrt(A[b].sum(1) / B[b].sum(1))
            row.append('%d galaxies: law %.1f, rule %.1f, ratio %.2f (%.2f to %.2f)' % (len(i), math.sqrt(A[i].sum() / S.out[i].sum()), math.sqrt(B[i].sum() / S.out[i].sum()), math.sqrt(A[i].sum() / B[i].sum()), *np.percentile(q, [2.5, 97.5])))
        p('      stellar ratio %.1f, k = %.1f from light: law %.2f, rule %.2f; less than 40%% gas, %s; more gas, %s' % (u, k, S.rms(A), S.rms(B), row[0], row[1]))


def plateau(p, S):
    """Far out V^2 is C times G m/l for each ring, with a number C that goes with its place: 3 at the center, and without bound toward the equator.
    Whether one mass has one speed thus hangs on how the picture is laid on the leaf."""
    p('\n14. the plateau of a ring, and one speed for one mass')
    from scipy.integrate import quad

    def ring_c(a):                                                                   # second derivative of F3 at the equator, averaged over the ring; a = sin(chi')
        f = lambda t: 3 * (1 - a * a) / (1 - (a * math.cos(t)) ** 2) ** 2.5 - (a * math.cos(t)) ** 2 * (3 - 2 * (a * math.cos(t)) ** 2) / (1 - (a * math.cos(t)) ** 2) ** 1.5
        return quad(f, 0, math.pi, limit=300)[0] / math.pi
    p('  C of a ring at the angle x: ' + ', '.join('%d deg %.3f' % (x, ring_c(math.sin(math.radians(x)))) for x in (0, 10, 20, 30, 40, 50, 60, 70, 80)))
    x = np.linspace(0.3, 1.2, 1801)
    c = np.array([ring_c(math.sin(v)) for v in x])
    i = int(np.argmin(c))
    p('  least %.3f at %.0f deg, 3 again at %.0f deg; toward the equator C cos^2(x) goes to %.4f, 2/pi = %.4f' % (c[i], math.degrees(x[i]), math.degrees(np.interp(3, c[i:], x[i:])), ring_c(math.cos(0.01)) * math.sin(0.01) ** 2, 2 / math.pi))
    a = np.sin(XN)
    use = a < 0.9995
    C1 = np.array([ring_c(v) if v < 0.9995 else 0.0 for v in a])
    ratio = lambda q, n, R=1e9: (S.law(q, R=np.array([R]), dens=power(n))[0] / math.sqrt(3 * G * sum(catalog(q, 0.5).values()) / radius(sum(catalog(q, 0.5).values())))) ** 4
    worst = 0.0
    for q in S.gals:                                                                 # the same from the rings themselves
        cat = catalog(q, 0.5)
        l, tot = radius(sum(cat.values())), np.zeros_like(a)
        for n, m in cat.items():
            if n in S.parts[q['name']]:
                s = image(S.parts[q['name']][n], l * np.tan(XN)) * volume(XN)
                tot += s * m / (AREA @ s)
        w = AREA * tot
        worst = max(worst, abs(((w * C1)[use].sum() / w[use].sum() / 3) ** 2 - ratio(q, 4)))
    v = np.array([ratio(q, 4) for q in S.gals])
    p('  V^4 far out over that of a point of the same mass, %d galaxies: %.2f to %.2f, median %.3f; from the rings one by one the same to %.0e' % (len(v), v.min(), v.max(), np.median(v), worst))
    for n in (0, 1, 2, 3, 4):
        y = np.log10([ratio(q, n) for q in S.fc])
        p('      ring weight c^%d: scatter of V^4 at one mass, %d galaxies: %.3f dex (%.3f by the middle two thirds), largest V^4 %.2f times that of a point' % (n, len(y), y.std(), (np.percentile(y, 84.1) - np.percentile(y, 15.9)) / 2, 10 ** y.max()))


def figures(folder, data, S):
    import r520_figures as F
    import matplotlib.pyplot as plt
    F.house_style()
    pick = M.select_showcase(S.gals)
    fig, ax = plt.subplots(2, 3, figsize=(6.6, 4.3))
    for a, q in zip(ax.ravel(), pick):
        i = q['ntrain']
        R = np.linspace(0.02 * q['R'][-1], 1.02 * q['R'][-1], 160)
        v = S.law(q, R=R)
        s = q['V'][i - 1] / S.law(q)[i - 1]
        a.axvspan(0.5 * (q['R'][i - 1] + q['R'][i]), 1.04 * q['R'][-1], color=F.SHADE, lw=0)
        a.plot(q['R'], q['Vcat'], color=F.BRICK, lw=1.1, ls=(0, (4, 2)))
        a.plot(R, v, color=F.TEAL, lw=1.9)
        a.plot(R, v * s, color=F.PURPLE, lw=1.3, ls=(0, (1.5, 1.2)))
        x = np.linspace(q['R'][0], q['R'][-1], 260)
        a.plot(x, free_matter(S, q)['curve'](x), color=F.OCHRE, lw=1.5, zorder=4)
        a.errorbar(q['R'], q['V'], yerr=q['eV'], fmt='o', ms=2.4, color=F.POINT, lw=0.6, zorder=5)
        a.set_xlim(0, 1.04 * q['R'][-1])
        a.set_ylim(0, 1.28 * max(q['V'].max(), v.max()))
        a.set_title(F.pretty(q['name']))
    for a in ax[1]:
        a.set_xlabel('radius (kpc)')
    for a in ax[:, 0]:
        a.set_ylabel('speed (km/s)')
    q = pick[0]
    h = [plt.Line2D([], [], color=F.POINT, marker='o', ms=3, lw=0), plt.Line2D([], [], color=F.TEAL, lw=1.9), plt.Line2D([], [], color=F.PURPLE, lw=1.3, ls=(0, (1.5, 1.2))), plt.Line2D([], [], color=F.OCHRE, lw=1.5), plt.Line2D([], [], color=F.BRICK, lw=1.1, ls=(0, (4, 2)))]
    fig.tight_layout(w_pad=0.8, h_pad=0.8, rect=(0, 0.085, 1, 1))
    fig.legend(h, ['measured', 'leaf, nothing fitted', 'leaf, zoomed to one speed', 'leaf, matter left free', "visible matter, Newton's law"], loc='lower center', ncol=3, handlelength=2.0, columnspacing=1.6, labelspacing=0.3)
    fig.savefig(os.path.join(folder, 'fig_leaf_curves.png'))
    one = fig
    fig, (a, b, c) = plt.subplots(1, 3, figsize=(6.6, 2.55))
    m = np.geomspace(7e9, 3.2e11, 60)
    a.plot(m, [lens_speed(kernel(1.0), x, K) for x in m], color=F.TEAL, lw=1.9, label='the leaf')
    a.plot(m, [far_empirical(x) for x in m], color=F.OCHRE, lw=1.2, ls=(0, (4, 2)), label='empirical')
    a.errorbar([10 ** q_[0] for q_ in LENSING], [q_[1] for q_ in LENSING], yerr=[q_[2] for q_ in LENSING], fmt='o', ms=3.6, color=F.POINT, lw=0.9, zorder=5, label='measured')
    a.set_xscale('log')
    a.set_xticks([1e10, 1e11])
    a.set_xticklabels([r'$10^{10}$', r'$10^{11}$'])
    a.minorticks_off()
    a.set_xlabel(r'visible mass ($M_\odot$)')
    a.set_ylabel('speed, 50 to 300 kpc (km/s)')
    a.set_ylim(95, 335)
    a.set_title('Bending of light')
    a.legend(loc='upper left', handlelength=1.8, borderaxespad=0.2, labelspacing=0.25)
    ws = [-1.0, 0.0, 0.5, 0.75, 1.0, 1.25, 1.5]
    grids = {-1.0: np.arange(2, 26, 1.0), 0.0: np.arange(4, 31, 1.0), 0.5: np.arange(6, 45, 1.0), 0.75: np.arange(10, 60, 2.0), 1.0: np.arange(16, 71, 1.0), 1.25: np.arange(20, 130, 3.0), 1.5: np.arange(40, 330, 6.0)}
    lo = []
    for w in ws:
        s = S.scan(grids[w], w=w)
        g = lens_fit(lambda lm, k: lens_speed(kernel(w), 10 ** lm, k), np.arange(1.0, 400.0, 0.5))
        lo.append((s[0] / g[0], s[1] / g[0], s[2] / g[0], 1.0, g[1] / g[0], g[2] / g[0]))
    lo = np.array(lo)
    b.fill_between(ws, lo[:, 4], lo[:, 5], color=F.OCHRE, alpha=0.25, lw=0)
    b.errorbar(ws, lo[:, 0], yerr=[lo[:, 0] - lo[:, 1], lo[:, 2] - lo[:, 0]], fmt='o-', ms=3.6, color=F.TEAL, lw=1.2, elinewidth=0.9)
    b.set_yscale('log')
    b.set_yticks([0.5, 1, 2, 4])
    b.set_yticklabels(['0.5', '1', '2', '4'])
    b.minorticks_off()
    b.set_ylim(0.45, 4.6)
    b.set_xlim(-1.15, 1.65)
    b.set_xticks([-1, 0, 1])
    b.set_xticklabels([r'$-1$' + '\n' + r'$1/\sin\chi$', '0\n' + r'$F_0$', '1\n' + r'$F_3$'])
    b.set_xlabel('weight of the function')
    b.set_ylabel('constant of curves / of light')
    b.set_title('One function for both')
    zi = np.array([math.sqrt(math.exp(2 * math.log(q['V'][q['ntrain'] - 1] / S.law(q)[q['ntrain'] - 1]))) for q in S.fc])
    zo = np.array([math.exp(np.mean(np.log(q['V'][q['ntrain']:] / S.law(q)[q['ntrain']:]))) for q in S.fc])
    c.plot([0.31, 1.6], [0.31, 1.6], color=F.MUTED, lw=0.9, ls=(0, (4, 2)))
    c.plot(zi, zo, 'o', ms=3.0, color=F.PURPLE, mec='white', mew=0.4)
    for f_ in (c.set_xscale, c.set_yscale):
        f_('log')
    for t_, l_ in ((c.set_xticks, c.set_xticklabels), (c.set_yticks, c.set_yticklabels)):
        t_([0.4, 0.6, 1, 1.5])
        l_(['0.4', '0.6', '1', '1.5'])
    c.minorticks_off()
    c.set_xlim(0.31, 1.6)
    c.set_ylim(0.31, 1.6)
    c.set_xlabel('observed / law at one speed')
    c.set_ylabel('observed / law farther out')
    c.set_title('One zoom per galaxy')
    fig.tight_layout(w_pad=1.3)
    fig.savefig(os.path.join(folder, 'fig_leaf_law.png'))
    two = fig
    # the lead figure: what the orbits ask for, and the one number of light and orbits
    fig, (a, b) = plt.subplots(1, 2, figsize=(6.6, 2.85))
    fit = [free_matter(S, q, light=False) for q in S.fc]
    leaf, flat = np.array([over_visible(S, q, f) for q, f in zip(S.fc, fit)]), flat_shares(S)
    ring = np.array([over_picture(S, q, f) for q, f in zip(S.fc, fit)])
    for y, col, ls in ((flat, F.BRICK, (0, (4, 2))), (leaf, F.TEAL, '-')):
        a.fill_between(SHARES, np.percentile(y, 16, axis=0), np.percentile(y, 84, axis=0), color=col, alpha=0.16, lw=0)
        a.plot(SHARES, np.median(y, 0), color=col, lw=1.9 if col == F.TEAL else 1.4, ls=ls)
    a.plot(SHARES, np.median(ring, 0), color=F.TEAL, lw=1.1, ls=(0, (1, 1.5)))
    a.axhline(1.0, color=F.MUTED, lw=0.8)
    a.set_yscale('log')
    a.set_yticks([0.5, 1, 2, 4, 8])
    a.set_yticklabels(['0.5', '1', '2', '4', '8'])
    a.minorticks_off()
    a.set_ylim(0.45, 11)
    a.set_xlim(0.1, 1.0)
    a.set_xticks([0.2, 0.4, 0.6, 0.8, 1.0])
    a.text(0.55, 7.7, 'in flat space', color=F.BRICK, ha='center', va='center')
    a.text(0.55, 0.555, 'on the leaf', color=F.TEAL, ha='center', va='center')
    a.text(0.985, 1.5, 'counted ring by ring', color=F.TEAL, ha='right', va='center', fontsize=7)
    a.set_xlabel('share of the last measured radius')
    a.set_ylabel('matter asked for / visible')
    a.set_title('What the orbits ask for')
    aa = np.arange(0.4, 2.6, 0.02) * 1e-10
    for name, col, mk, dx in (('the leaf', F.TEAL, 'o', -0.011), ('empirical relation', F.OCHRE, 's', 0.011)):
        for u in (0.5, 0.6, 0.7):
            kl, al = from_light(u)
            if mk == 'o':
                s = S.scan(np.arange(16, 91, 1.0), u=u)
                r, e = kl[0] / s[0], math.hypot(math.log(kl[2] / kl[1]) / 2, math.log(s[2] / s[1]) / 2)
            else:
                E = np.array([S.misses(lambda q: S.empirical(q, u, x)) for x in aa])
                h = np.percentile(aa[np.argmin(np.array([z[S.boots].sum(1) for z in E]), 0)], [2.5, 97.5])
                r, e = aa[int(np.argmin(E.sum(1)))] / al[0], math.hypot(math.log(al[2] / al[1]) / 2, math.log(h[1] / h[0]) / 2)
            b.errorbar([u + dx], [r], yerr=[[r - r * math.exp(-e)], [r * math.exp(e) - r]], fmt=mk, ms=4.2, color=col, lw=1.1, label=name if u == 0.5 else None, zorder=4)
            print('  figure: %s, stellar ratio %.1f: acceleration of the curves over that of light %.2f (%.2f to %.2f)' % (name, u, r, r * math.exp(-e), r * math.exp(e)), flush=True)
    b.axhline(1.0, color=F.MUTED, lw=0.8)
    b.set_xlim(0.45, 0.75)
    b.set_xticks([0.5, 0.6, 0.7])
    b.set_ylim(0.35, 1.6)
    b.set_yticks([0.4, 0.6, 0.8, 1.0, 1.2, 1.4])
    b.set_xlabel('mass of the stars / their light')
    b.set_ylabel('acceleration, curves / light')
    b.set_title('One number for light and orbits')
    b.legend(loc='upper right', borderaxespad=0.2, labelspacing=0.3, handlelength=1.2)
    fig.tight_layout(w_pad=1.8)
    fig.savefig(os.path.join(folder, 'fig_matter.png'))
    return one, two, fig


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--cache', required=True)
    ap.add_argument('--data', default=os.path.join(HERE, 'data'))
    ap.add_argument('--figures')
    ap.add_argument('--build', type=float)
    a = ap.parse_args(argv)
    if a.build is not None:
        table(a.cache, a.build)
        return
    p, t0 = (lambda s='': print(s, flush=True)), time.time()
    S = Sample(a.data, a.cache)
    series(p)
    lensing(p, S)
    curves(p, S)
    accelerations(p, S)
    zooms(p, S)
    family(p, S)
    galaxy(p, S, a.data)
    tully(p, S)
    circles(p)
    small(p)
    ellipticals(p)
    matter(p, S)
    one_map(p, S)
    beside_the_rule(p, S)
    plateau(p, S)
    if a.figures:
        figures(a.figures, a.data, S)
    p('%.0f s' % (time.time() - t0))


if __name__ == '__main__':
    main()
