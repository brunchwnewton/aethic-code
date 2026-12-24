#!/usr/bin/env python3
"""r520 -- each star once: the function of the leaf alone, star by star (Paper III, Subsection "Each star once"; December 24, 2026).

  1  phase circles in every direction: as the reference moves, the phase circle through a null line takes every direction off one plane;
     a star spread along the circle of one direction, with the potential 1/x^2 of four dimensions, has 1/(2 sin(theta) sin(gamma)) on the
     leaf, and the mean over all directions is pi/(4 sin(theta)), Newton's law;
  2  the 1,079 withheld outer speeds of 132 SPARC galaxies when every star and every part of the gas acts once, from its own place on the
     leaf, through F3 = cos 2x / sin x: the surface density of the image is read point to point, each component is brought back to its
     cataloged mass, and one constant k in c H0 = k G M_b/l^2 is left for all galaxies;
  3  the speeds that weak lensing infers between 50 and 300 kpc, and the constant it returns by itself;
  4  our own galaxy, and the pull toward the plane near the Sun;
  5  the same with Newton's law on the leaf, 1/sin x, and with F0 in place of F3, and with functions of the weights between: the weight at
     which the rotation curves and the lensing return one constant;
  6  what a string of the Sun's own would do to Saturn.

Usage:  python r520_each_star_once.py --cache DIR [--data DIR]        (DIR as for r520_one_function.py; the tables of the functions in 5
        are built there first, about eight minutes, or one at a time with --build newton, w050, w075, w125, w150; then two minutes)
"""
import argparse
import math
import os
import sys
import time

import numpy as np
from scipy.integrate import quad
from scipy.special import ellipe, ellipkm1

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r520_one_function as OF                                                       # noqa: E402

ER, M, HN, G, C = OF.ER, OF.M, OF.HN, OF.G, OF.C


def fbar(S):
    """The phase average of F3 at sin^2(delta) = S."""
    return 2 / math.pi * (ellipkm1(S) - 2 * ellipe(1.0 - S))


def angles(c0, cp):
    """sin^2 of the ray angle and sin of the event angle between points of the disk at the polar angles c0 and cp (column) and the
    azimuths M.PHI (row), without cancellation."""
    h = np.sin(0.5 * M.PHI)[None, :] ** 2
    cp = cp[:, None]
    S = np.sin(c0 - cp) ** 2 + math.sin(2 * c0) * np.sin(2 * cp) * h
    a = np.sin(0.5 * (c0 - cp)) ** 2 + math.sin(c0) * np.sin(cp) * h                  # sin^2(theta/2)
    b = np.cos(0.5 * (c0 + cp)) ** 2 + math.sin(c0) * np.sin(cp) * (1.0 - h)          # cos^2(theta/2)
    return np.clip(S, 1e-300, 1.0), np.maximum(2.0 * np.sqrt(np.maximum(a * b, 0.0)), 1e-150)


def event_angle(c0, cp):
    """The event angle theta itself, from its half-angle, exact near both poles."""
    h = np.sin(0.5 * M.PHI)[None, :] ** 2
    cp = cp[:, None]
    a = np.sin(0.5 * (c0 - cp)) ** 2 + math.sin(c0) * np.sin(cp) * h
    b = np.cos(0.5 * (c0 + cp)) ** 2 + math.sin(c0) * np.sin(cp) * (1.0 - h)
    return 2.0 * np.arctan2(np.sqrt(np.maximum(a, 1e-300)), np.sqrt(np.maximum(b, 1e-300)))


def ring_newton(c0, cp):
    """Integral over the azimuth of 1/sin(theta), Newton's law on the leaf: the ring of F3 and 2 sin(theta) back."""
    _, s = angles(c0, cp)
    return M.ring_leaf(c0, cp) + 4.0 * (s @ M.PHW)


def ring_weight(c0, cp, w):
    """The ring of the kernel of weight w, cos((w+1)(theta - pi/2)) / (cos((w+1) pi/2) sin(theta)); w = 1 is F3, w = -1 is 1/sin."""
    t, (_, s) = event_angle(c0, cp), angles(c0, cp)
    v = w + 1.0
    rest = 2.0 * np.sin(0.5 * v * t) * np.sin(0.5 * v * (np.pi - t)) / (math.cos(0.5 * v * np.pi) * s)
    return ring_newton(c0, cp) + 2.0 * (rest @ M.PHW)


def build(cache, name, ring, log=print, JACS=(0,)):
    """Responses of the image families, per unit sphere mass, for the ring function ring and every weight in JACS, on the grids of
    r520_sparc_leaf_fits.py; one file for each weight."""
    paths = {j: os.path.join(cache, 'r520_once_%s_j%s.npz' % (name, str(j).replace('-', 'm'))) for j in JACS}
    if all(os.path.exists(p) for p in paths.values()):
        return {j: dict(np.load(p)) for j, p in paths.items()}
    t0 = time.time()
    out = {j: dict(kappa=M.IKGRID, t=M.TGRID) for j in JACS}
    for j in JACS:
        for fam, m in M.IMG_FAMILIES:
            out[j]['U_' + fam] = np.zeros((len(M.IKGRID), len(M.TGRID)))
            out[j]['Z_' + fam] = M.img_Z(M.IKGRID, m, j)
    for i, t in enumerate(M.TGRID):
        c0 = math.atan(t)
        h = 1e-3 * min(c0, 0.5 * np.pi - c0, 0.05)
        f = []
        for q in (-2, -1, 1, 2):
            x, w = M.nodes_eq(c0 + q * h)
            g = w * np.sin(x) * ring(c0 + q * h, x) / (2.0 * np.pi)
            f.append({(j, fam): (M.img_raw(x, M.IKGRID, m, j) @ g) / out[j]['Z_' + fam] for j in JACS for fam, m in M.IMG_FAMILIES})
        for j in JACS:
            for fam, _ in M.IMG_FAMILIES:
                a = [q[(j, fam)] for q in f]
                out[j]['U_' + fam][:, i] = -t * (a[0] - 8 * a[1] + 8 * a[2] - a[3]) / (12 * h)
    for j, p in paths.items():
        np.savez(p, **out[j])
    log('  responses %s built in %.0f s' % (name, time.time() - t0))
    return out


# ------------------------------------------------------------------------------------------------------------- the law

def catalog(q, u):
    """Cataloged masses of the gas, the stellar disk (ratio u) and the bulge (1.4 u)."""
    c = dict(gas=1.33 * q['MHI'] * 1e9, disk=u * (q['L36'] * 1e9 - q['Lb']), bulge=1.4 * u * q['Lb'])
    return {a: m for a, m in c.items() if m > 0}


class Sample:
    """SPARC with every component of every galaxy as rings (r520_sparc_leaf_fits.py), and the pull of the rings on the leaf."""

    def __init__(self, data, cache):
        self.gals = M.load(data)
        self.fc = [q for q in self.gals if q['ntrain'] is not None]
        self.KI = M.KernelImg(dict(np.load(os.path.join(cache, 'r520_kernel_img.npz'))))
        self.PP = {u: ER.prepare(self.gals, self.KI, u) for u in (0.5, 0.6, 0.7)}
        self.D = {}
        for q in self.gals:
            b = M.baryon_basis(q)
            self.D[q['name']] = (b, M.decompose_baryons(self.KI, q, b))
        self.n = sum(q['N'] - q['ntrain'] for q in self.fc)
        self.boots = np.random.default_rng(1459).integers(0, len(self.fc), (4000, len(self.fc)))

    def v2(self, q, KR, jac, u, k, R=None):
        """Squared speed at the radii R when each star acts once from its own place: the density of the image read on the leaf with the
        ring weight c^(3 - jac), each component brought back to its cataloged mass, c H0 = k G M_b/l^2."""
        b, D = self.D[q['name']]
        cat = catalog(q, u)
        l = ER.radius(sum(cat.values()), OF.H70, k)
        use = {a: dict(d, tgt=cat[a]) for a, d in D.items() if a in cat}
        gas, star, _ = M.readout_curves(KR, jac, q if R is None else dict(q, R=np.minimum(R, 199 * l)), use, b, l, True, target='tgt')
        return np.clip(gas + star, 0.0, None)

    def law(self, KR, jac, u, k):
        return lambda q: np.sqrt(self.v2(q, KR, jac, u, k))

    def sq(self, f):
        return np.array([np.sum((f(q) - q['V'])[q['ntrain']:] ** 2) for q in self.fc])

    def inner(self, f):
        return math.sqrt(sum(np.sum((f(q) - q['V'])[:q['ntrain']] ** 2) for q in self.fc) / sum(q['ntrain'] for q in self.fc))

    def scan(self, KR, jac, u, ks):
        """Best constant with its bootstrap interval, the least outer error, and the squares at every constant."""
        H = np.array([self.sq(self.law(KR, jac, u, k)) for k in ks])
        i = int(np.argmin(H.sum(1)))
        b = ks[np.argmin(np.array([x[self.boots].sum(1) for x in H]), 0)]
        return ks[i], np.percentile(b, 2.5), np.percentile(b, 97.5), math.sqrt(H[i].sum() / self.n), H, b


LR = np.exp(np.linspace(math.log(50.0), math.log(300.0), 60))                        # kpc, the range of the lensing, uniform in log R


def lens_speed(F, m, k):
    """Root mean square speed between 50 and 300 kpc of a point mass m with the function F."""
    l = ER.radius(m, OF.H70, k)
    x, h = np.arctan(LR / l), 1e-5
    return math.sqrt(np.mean(-G * m / l * np.tan(x) * (F(x + h) - F(x - h)) / (2 * h)))


def lensing(f, ks):
    """Best constant, two-sigma interval and chi^2 of the four lensing speeds for the speeds f(log mass, k)."""
    c = np.array([sum(((v - f(lm, k)) / e) ** 2 for lm, v, e in ER.LENSING) for k in ks])
    i, good = int(np.argmin(c)), ks[c < c.min() + 4]
    return ks[i], good[0], good[-1], c[i]


def own(KR, star, k, R):
    """Our own galaxy with the matter measured near the Sun, each star once: speeds at R and the radius of the leaf."""
    d = HN.visible(star)
    comp = [(d[0][0], d[0][1]), (d[1][0], d[1][1]), (HN.BULGE, 0.05)]
    l = ER.radius(sum(m for m, _ in comp), OF.H70, k)
    return np.sqrt(np.clip(sum(m * G / l * KR.U('U_iexp', l / h, R / l) for m, h in comp), 0, None)), l


def kernel(w):
    """The even function of weight w with a unit pole."""
    if w == 0:
        return lambda x: (1 - 2 * x / np.pi) / np.tan(x)
    v = w + 1.0
    return lambda x: np.cos(v * (x - np.pi / 2)) / (math.cos(v * np.pi / 2) * np.sin(x))


# ------------------------------------------------------------------------------------------------------------- identities

def product(a, b):
    return np.concatenate([[a[0] * b[0] - a[1:] @ b[1:]], a[0] * b[1:] + b[0] * a[1:] + np.cross(a[1:], b[1:])])


def every_direction(p, n=200):
    """For a null line Z = T + z and any tangent direction v off its contact plane a reference T1 is built whose phase circle through Z
    leaves Z along v. The circle of T1 is the set of null lines in the complex line of T1 and Z."""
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
        t = -ip(T1, Z)                                                                # Z = t T1 + rest, the rest across T1
        z1 = (Z - t * T1) / t
        W = lambda q: T1 + np.exp(1j * q) * z1                                        # the phase circle of T1 through Z
        L = lambda q: (lambda w: w[:2] / w[2])(W(q))                                  # its lifts at T
        d = (L(1e-5) - L(-1e-5)) / 2e-5
        d /= np.linalg.norm(d)
        worst = max(worst, abs(abs((np.conj(d) @ v).real) - 1), abs(np.linalg.norm(L(0.7)) - 1), np.linalg.norm(L(0.0) - z))
    p('  %d random directions off the contact plane at random null lines: a reference whose phase circle has that direction, error %.0e' % (n, worst))


def identities(p):
    every_direction(p)
    r = np.random.default_rng(3)
    worst = 0.0
    ph = np.arange(200000) / 200000 * 2 * np.pi
    for _ in range(8):
        s, q, J = r.normal(size=4), r.normal(size=4), r.normal(size=3)
        s, q, J = s / np.linalg.norm(s), q / np.linalg.norm(q), J / np.linalg.norm(J)
        fiber = np.cos(ph)[:, None] * s + np.sin(ph)[:, None] * product(s, np.concatenate([[0.0], J]))
        rel = product(s * np.array([1, -1, -1, -1]), q)
        th = math.acos(rel[0])
        g = math.sqrt(1 - (rel[1:] / math.sin(th) @ J) ** 2)
        worst = max(worst, abs(np.mean(1 / np.sum((fiber - q) ** 2, 1)) * 2 * math.sin(th) * g - 1))
    p('  a star spread along one fiber, potential 1/x^2 of four dimensions: 1/(2 sin(theta) sin(gamma)) on the leaf, relative error %.0e' % worst)
    m = quad(lambda y: 0.5 / math.sqrt(1 - y * y), -1, 1)[0]                          # directions uniform on the sphere: y = cos(gamma) uniform
    p('  fibers in every direction: the mean of 1/sin(gamma) is %.8f, pi/2 = %.8f, so the mean potential is pi/(4 sin(theta))' % (m, np.pi / 2))
    c = (np.arange(400000) + 0.5) / 400000 * np.pi
    t = np.array([1e-4, 2e-4])
    s = np.array([np.mean(0.5 * np.pi * np.sin(c) * fbar(np.sin(x) ** 2 * np.sin(c) ** 2)) for x in t])
    p('  the same with the potential F3 of three dimensions: near the star the mean falls by %.5f when the distance doubles, (2/pi) ln 2 = %.5f' % (s[0] - s[1], 2 / np.pi * math.log(2)))
    x = np.linspace(0.05, 3.09, 50)
    p('  F3 = 1/sin - 2 sin: %.0e' % np.max(np.abs(np.cos(2 * x) / np.sin(x) - (1 / np.sin(x) - 2 * np.sin(x)))))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--cache', required=True)
    ap.add_argument('--data', default=os.path.join(OF.HERE, 'data'))
    ap.add_argument('--build')
    a = ap.parse_args()
    if a.build:                                                                       # one table by itself, to run several at a time
        if a.build.startswith('w'):
            build(a.cache, a.build, lambda c0, cp: ring_weight(c0, cp, float(a.build[1:]) / 100.0))
        else:
            build(a.cache, a.build, ring_newton)
        return
    p, t0 = print, time.time()
    quiet = lambda *x: None
    p('1. fibers in every direction')
    identities(p)
    S = Sample(a.data, a.cache)
    table = lambda n: M.KernelReadout(M.stage_kernel_readout(a.cache, n, quiet))
    T3 = {0: table('F3_j0'), -1: table('F3_jm1')}
    k3 = np.arange(16, 71, 1.0)
    p('\n2. each star once through F3, from its own place on the leaf, one constant k in c H0 = k G M_b/l^2, H0 = 70: %d outer speeds of %d galaxies' % (S.n, len(S.fc)))
    ratio = lambda x, y: (math.sqrt(x.sum() / y.sum()),) + tuple(np.percentile(np.sqrt(x[S.boots].sum(1) / y[S.boots].sum(1)), [2.5, 97.5]))
    for u in (0.5, 0.6, 0.7):
        k, lo, hi, e, H, _ = S.scan(T3[0], 0, u, k3)
        f, emp, two = S.law(T3[0], 0, u, k), (lambda q: ER.empirical(q, S.PP[u])), (lambda q: OF.law(q, S.PP[u]))
        x, y, z = S.sq(f), S.sq(emp), S.sq(two)
        off = np.array([np.mean(np.log10(f(q)[q['ntrain']:] / q['V'][q['ntrain']:])) for q in S.fc])
        lm = np.array([math.log10(sum(catalog(q, u).values())) for q in S.fc])
        sd = lm - np.array([math.log10(2 * math.pi * q['Rd'] ** 2) for q in S.fc])
        p('  stellar ratio %.1f: k = %.0f (95%% %.0f to %.0f), outer %.2f, inner %.2f km/s; with k = 36 outer %.2f' % (u, k, lo, hi, e, S.inner(f), math.sqrt(H[list(k3).index(36.0)].sum() / S.n)))
        p('      over the empirical relation (outer %.2f, inner %.2f) %.2f (%.2f to %.2f), better in %d; over the law of events and rays (outer %.2f) %.2f (%.2f to %.2f), better in %d'
          % ((math.sqrt(y.sum() / S.n), S.inner(emp)) + ratio(x, y) + (int(np.sum(x < y)), math.sqrt(z.sum() / S.n)) + ratio(x, z) + (int(np.sum(x < z)),)))
        p('      slope of log10(law/observed) with log mass %+.3f, with log surface density %+.3f; ring weight c^4 in place of c^3: k = %.0f, outer %.2f'
          % ((np.polyfit(lm, off, 1)[0], np.polyfit(sd, off, 1)[0]) + (lambda r: (r[0], r[3]))(S.scan(T3[-1], -1, u, k3))))
    far = [math.sqrt(S.v2(q, T3[0], 0, 0.5, 34.0, R=np.array([1e9]))[0] / (3 * G * sum(catalog(q, 0.5).values()) / ER.radius(sum(catalog(q, 0.5).values()), OF.H70, 34.0))) for q in S.gals]
    p('  far out the speed over that of a point of the same mass, %d galaxies: %.2f to %.2f for eight in ten' % ((len(far),) + tuple(np.percentile(far, [10, 90]))))

    p('\n3. weak lensing, 50 to 300 kpc: measured %s km/s' % ', '.join('%.0f +- %.0f' % (v, e) for _, v, e in ER.LENSING))
    F3 = kernel(1.0)
    med = {}

    def disks(lm, k):
        if (lm, k) not in med:
            near = [q for q in S.gals if abs(math.log10(sum(catalog(q, 0.5).values())) - lm) < 0.2]
            med[(lm, k)] = float(np.median([math.sqrt(np.mean(S.v2(q, T3[0], 0, 0.5, k, R=LR))) * (10 ** lm / sum(catalog(q, 0.5).values())) ** 0.25 for q in near]))
        return med[(lm, k)]
    for name, f, ks in (('lens galaxies as points', lambda lm, k: lens_speed(F3, 10 ** lm, k), k3), ('as wide as the SPARC galaxies of their mass', disks, np.arange(26, 47, 1.0))):
        r = lensing(f, ks)
        p('  %s: with k = 36 %s, chi^2 %.1f; best k = %.0f (two errors %.0f to %.0f), chi^2 %.1f'
          % ((name, ', '.join('%.0f' % f(lm, 36.0) for lm, _, _ in ER.LENSING), sum(((v - f(lm, 36.0)) / e) ** 2 for lm, v, e in ER.LENSING)) + r))
    p('  for comparison: the law of events and rays, chi^2 %.1f for points; the empirical relation %.1f'
      % (sum(((v - float(OF.far(10 ** lm))) / e) ** 2 for lm, v, e in ER.LENSING), sum(((v - OF.far_empirical(10 ** lm)) / e) ** 2 for lm, v, e in ER.LENSING)))

    E = M.eilers(a.data)
    p('\n4. our own galaxy, 5 to 25 kpc, with the matter measured near the Sun')
    rms = lambda KR, star, k: math.sqrt(np.mean((own(KR, star, k, E['R'])[0] - E['V']) ** 2))
    for star in (38.0, 34.0, 42.0):
        e = np.array([rms(T3[0], star, k) for k in k3])
        i = int(np.argmin(e))
        l = own(T3[0], star, 36.0, E['R'])[1]
        d = HN.visible(star)
        full = [(m / T3[0].sphere_fraction('iexp', l / h, 0), h, 0.0) for m, h, _ in d]
        p('  stars %.0f Msun/pc^2: best k = %.0f, rms %.1f km/s; with k = 36, l = %.1f kpc, rms %.1f; pull toward the plane at 1.1 kpc %.1f Msun/pc^2 for the densities near the Sun, %.1f with the disks at their full masses (measured 68 +- 4, visible matter alone %.1f)'
          % (star, k3[i], e[i], l, rms(T3[0], star, 36.0), HN.round_leaf(d, l, HN.F3, HN.dF3)[1], HN.round_leaf(full, l, HN.F3, HN.dF3)[1], HN.flat_space(d)[1]))

    p('\n5. which function? the constant that each data set returns by itself (stellar ratio 0.5)')
    build(a.cache, 'newton', ring_newton, quiet)
    rows = [(-1.0, '1/sin x', M.KernelReadout(dict(np.load(os.path.join(a.cache, 'r520_once_newton_j0.npz')))), np.arange(2, 25, 0.25)),
            (0.0, 'F0', table('F0_j0'), np.arange(4, 31, 0.5)), (1.0, 'F3', T3[0], k3)]
    for w, name, KR, ks in rows:
        s, g = S.scan(KR, 0, 0.5, ks), lensing(lambda lm, k: lens_speed(kernel(w), 10 ** lm, k), ks)
        m = [ks[int(np.argmin([rms(KR, star, k) for k in ks]))] for star in (38.0, 34.0, 42.0)]
        p('  %-8s (weight %2.0f): rotation curves %.1f (%.1f to %.1f), outer error %.2f; lensing %.1f (%.1f to %.1f); our galaxy %.1f (%.1f to %.1f)'
          % ((name, w) + s[:4] + g[:3] + (m[0], min(m), max(m))))
    p('  between them:')
    W, LS, LG = [], [], []
    for w, ks in ((0.5, np.arange(6, 45, 0.5)), (0.75, np.arange(10, 60, 0.5)), (1.0, np.arange(16, 71, 0.5)), (1.25, np.arange(20, 130, 1.0)), (1.5, np.arange(40, 330, 2.0))):
        KR = T3[0] if w == 1 else M.KernelReadout(build(a.cache, 'w%03d' % round(100 * w), lambda c0, cp: ring_weight(c0, cp, w), quiet)[0])
        s, g = S.scan(KR, 0, 0.5, ks), lensing(lambda lm, k: lens_speed(kernel(w), 10 ** lm, k), ks)
        W.append(w); LS.append(np.log(s[5])); LG.append((math.log(g[0]), math.log(g[2] / g[1]) / 4))
        p('    weight %.2f: rotation curves %.1f (%.1f to %.1f), outer error %.2f; lensing %.1f (%.1f to %.1f)' % ((w,) + s[:4] + g[:3]))
    r = np.random.default_rng(7).normal(size=len(S.boots))
    gap = np.array([x - (c + e * r) for x, (c, e) in zip(LS, LG)])                    # log of the ratio of the two constants, weight by draw
    cross = np.array([np.interp(0.0, g[::1] if g[0] < g[-1] else -g, W) for g in gap.T])
    p('  the two constants are equal at the weight %.2f (95%% %.2f to %.2f)' % ((np.median(cross),) + tuple(np.percentile(cross, [2.5, 97.5]))))
    gm, au = 1.32712e20, 1.495979e11
    p('\n6. the Sun: a string of its own on the leaf of 10.5 kpc would pull Saturn with (2/pi) G M/(l R) = %.1e m/s^2; each star once through F3 leaves 3 G M/l^2 = %.0e or less'
      % (2 / math.pi * gm / (10.5 * 3.0857e19 * 9.537 * au), 3 * gm / (10.5 * 3.0857e19) ** 2))
    p('%.0f s' % (time.time() - t0))


if __name__ == '__main__':
    main()
