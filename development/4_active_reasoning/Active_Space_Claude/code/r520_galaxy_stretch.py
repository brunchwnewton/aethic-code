#!/usr/bin/env python3
"""r520 -- one radial function for each galaxy (Paper III, Subsection "A picture stretched along the radius"): how much must a picture be
stretched before the law of the leaf meets every speed?

A galaxy is seen at the radii R. Before the law is applied the picture is undone by a smooth monotone stretch, ln r = ln R - s(ln R), with
n numbers for each galaxy (s a cubic spline with level ends, constant beyond the measured radii). Four uses of one function:
  image   the stretch of an image: a place keeps its brightness, so the masses change with the areas (a constant s is the zoom of the paper)
  place   the stretch moves the stars themselves: every ring keeps its mass
  orbit   a conformal factor 1 + w(r) of the metric of space and time: no ray of light and no star moves, V^2 gains d w/d ln sin(chi)
  matter  the density of the visible matter times exp(g(R)), nothing moves (stars: that of the stars alone)
and three laws: the leaf (Paper III, constant k), Newton's law in the flat picture, and the empirical relation of the modified dynamics.

  1  errors against the numbers given to each galaxy, on all speeds, on every other speed from the others, on the outer third from the rest;
  2  the functions left nearly free;
  3  control: the light of one galaxy with the speeds of another;
  4  what an image stretched so would do to stars of one kind, and the size of the conformal factor;
  5  what the zoom and the tilt of the stretch go with.

Usage:  python r520_galaxy_stretch.py --cache DIR [--data DIR] [--figure FILE]
        (DIR as for r520_leaf_law.py, which must lie in the same folder; about four minutes on two cores once its tables are built)"""
import argparse
import math
import os
import sys
import time
from multiprocessing import Pool

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.special import ellipkm1
from scipy.stats import chi2, spearmanr

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r520_leaf_law as L                                                            # noqa: E402
import r520_sparc_leaf_fits as M                                                     # noqa: E402

G = L.G
D = 0.08                                                                             # spacing of the flat table in ln R
YF = np.arange(-9.0, 6.0 + D / 2, D)                                                 # nodes in ln(R/R_last)


def flat_table():
    """V^2 = 2 pi G R_n (F @ density) at the nodes for a flat disk whose density is piecewise linear in ln R; the kernel knows ratios only."""
    n = len(YF)
    x, w = np.polynomial.legendre.leggauss(12)

    def psi(d):                                                                      # potential at ln R = d of the hats at the nodes k D, k = -n..n
        ks = np.arange(-n, n + 1)
        near = D * 0.5 ** np.arange(30)
        edges = np.unique(np.concatenate([ks * D, [d], d + near, d - near]))
        edges = edges[(edges >= -n * D) & (edges <= n * D)]
        a, b = edges[:-1], edges[1:]
        y = (0.5 * (a + b)[:, None] + 0.5 * (b - a)[:, None] * x).ravel()
        g = (0.5 * (b - a)[:, None] * w).ravel()
        u = np.exp(y - d)                                                            # R'/R
        q = ((1 - u) / (1 + u)) ** 2                                                 # 1 - m
        f = np.exp(2 * y) * (2 / np.pi) * ellipkm1(np.maximum(q, 1e-300)) / (np.exp(d) * (1 + u)) * g
        s = y / D + n
        i = np.clip(np.floor(s).astype(int), 0, 2 * n - 1)
        fr = s - i
        out = np.zeros(2 * n + 1)
        np.add.at(out, i, f * (1 - fr)); np.add.at(out, i + 1, f * fr)
        return out
    h = 0.01
    p = [psi(c * h) for c in (-2, -1, 1, 2)]
    row = -(p[0] - 8 * p[1] + 8 * p[2] - p[3]) / (12 * h)                            # V^2/(2 pi G) at R = 1 of the hat at the node k
    F = np.zeros((n, n))
    for i in range(n):
        F[i] = np.exp(YF[i]) * row[n + np.arange(n) - i]                             # scale: V^2 = 2 pi G Sigma R f(ratio)
    return F


class Galaxy:
    """One galaxy: its picture component by component, and the laws applied to an undone picture."""

    def __init__(self, S, q, u=0.5, k=L.K, a0=L.A0, flat=None):
        self.q, self.k, self.a0 = q, k, a0
        self.lnR, self.V, self.last = np.log(q['R']), q['V'], q['R'][-1]
        self.e = np.maximum(q['eV'], 0.03 * q['V'] + 1.0)
        self.y = np.linspace(-9.5, 6.5, 2401) + math.log(self.last)
        R = np.exp(self.y)
        self.c, self.star = [], []
        for n, m in L.catalog(q, u).items():
            if n in S.parts[q['name']]:
                d = L.image(S.parts[q['name']][n], R)
                t = 2 * np.pi * np.trapezoid(d * R * R, self.y)
                if t > 0:
                    self.c.append((m, d * m / t)); self.star.append(n != 'gas')
        self.M = sum(m for m, _ in self.c)
        self.sp, self.flat = S.spline(1.0), flat
        self.fs = CubicSpline(YF, flat, axis=0) if flat is not None else None

    # ---- the picture undone: surface densities at the true radii r, and the masses they hold
    def undo(self, lnr, s, use):
        """s: values on the grid self.y. Returns the densities at the radii lnr, component by component, and the mass of each."""
        z = self.y - s                                                               # ln r of the grid of the picture
        out = []
        for m, d in self.c:
            if use == 'place':
                j = np.exp(2 * (self.y - z)) / np.gradient(z, self.y)
                t, mt = d * j, m
            else:
                t = d
                mt = 2 * np.pi * np.trapezoid(d * np.exp(2 * z) * np.gradient(z, self.y), self.y)
            out.append((mt, np.interp(lnr, z, t)))
        return out

    def speed2(self, s, sR, use='image', law='leaf', g=None, l=None, stars=False):
        """Squared speeds at the measured radii; s on the grid, sR at the radii; g: ln of a factor of the density on the grid of the picture,
        of the stars alone if stars."""
        lnr = self.lnR - sR
        if law == 'leaf':
            z = self.y - s
            if use == 'place' or not np.any(s):
                Mt = self.M
            else:
                Mt = sum(2 * np.pi * np.trapezoid(d * np.exp(2 * z) * np.gradient(z, self.y), self.y) for _, d in self.c)
            l = L.radius(Mt, self.k) if l is None else l
            nodes = L.YN + math.log(l)
            tot = np.zeros(len(L.XN))
            w = np.cos(L.XN)
            f = 1.0 if g is None else np.exp(np.interp(nodes, z, g))
            for (mt, d), star in zip(self.undo(nodes, s, use), self.star):
                a = 2 * np.pi * l * l * (L.AREA @ (d * w))
                if a > 0:
                    tot += d * w * mt / a * (f if star or not stars else 1.0)
            return 2 * np.pi * G * l * (self.sp(np.clip(lnr - math.log(l), L.YE[0], L.YE[-1])) @ tot)
        nodes = YF + math.log(self.last)
        tot = sum(d for _, d in self.undo(nodes, s, use))
        if g is not None:
            tot = tot * np.exp(np.interp(nodes, self.y - s, g))
        v2 = 2 * np.pi * G * self.last * (self.fs(np.clip(lnr - math.log(self.last), YF[0], YF[-1])) @ tot)
        if law == 'newton':
            return v2
        gN = np.maximum(v2, 1e-6) / np.exp(lnr) * L.SI
        return v2 * M.nu_rar(np.clip(gN / self.a0, 1e-9, None))


TOP = 0.9                                                                            # largest d s/d ln R: a ring at most ten times as wide as in the picture undone


def basis(gal, idx, n):
    """Splines with level ends on n knots over the radii idx, constant beyond: values on the grid and at all radii."""
    a, b = gal.lnR[idx[0]], gal.lnR[idx[-1]]
    a = max(a, b - math.log(40.0))
    if n == 1:
        return np.ones((1, len(gal.y))), np.ones((1, len(gal.lnR)))
    kn = np.linspace(a, b, n)
    f = CubicSpline(kn, np.eye(n), bc_type='clamped')
    return f(np.clip(gal.y, a, b)).T, f(np.clip(gal.lnR, a, b)).T


def fit(gal, n, use='image', law='leaf', idx=None, reg=1.0, e=None, extra=None, start=None):
    """Least squares with a weak smoothness. use: image, place, orbit, matter; extra: None or 'zoom' (matter and place get one zoom besides)."""
    N = len(gal.V)
    idx = np.arange(N) if idx is None else idx
    e = gal.e if e is None else e
    B, BR = basis(gal, idx, n)
    ka = max(gal.lnR[idx[0]], gal.lnR[idx[-1]] - math.log(40.0))
    dk = (gal.lnR[idx[-1]] - ka) / max(n - 1, 1)
    BR_knots = np.eye(n)
    zero, zR = np.zeros(len(gal.y)), np.zeros(N)
    base = gal.speed2(zero, zR, 'image', law) if use == 'orbit' else None
    v0 = gal.V[idx][-1] ** 2
    more = 1 if extra else 0

    def v2(p):
        c, z = p[:n], (p[n] if more else 0.0)
        if use == 'orbit':
            out = base + v0 * (c @ BR)
        elif use in ('matter', 'stars'):
            out = gal.speed2(zero, zR, 'image', law, g=c @ B, stars=use == 'stars')
        else:
            s, sR = c @ B, c @ BR
            d = np.gradient(s, gal.y)
            if d.max() > TOP:                                                        # the stretch must stay one to one: soften the steepest rises
                m = np.where(d > TOP, TOP, d)
                s = s[0] + np.concatenate([[0.0], np.cumsum(0.5 * (m[1:] + m[:-1]) * np.diff(gal.y))])
                sR = np.interp(gal.lnR, gal.y, s)
            out = gal.speed2(s, sR, use, law)
        return out * math.exp(-z)
    W = [1e-3 * np.eye(n)] + ([np.diff(np.eye(n), 1, axis=0) * math.sqrt(reg)] if n > 1 else []) + ([np.diff(np.eye(n), 2, axis=0) * math.sqrt(reg)] if n > 2 else [])
    W = np.vstack(W)
    if use in ('image', 'place'):                                                    # and pull back from there
        steep = lambda p: 30.0 * np.maximum(np.diff(p[:n] @ BR_knots) / dk - 0.8, 0.0) if n > 1 else np.zeros(0)
    else:
        steep = lambda p: np.zeros(0)
    if more:
        W = np.hstack([W, np.zeros((len(W), 1))])

    def res(p):
        x = v2(p)
        if x is None or not np.all(np.isfinite(x)):
            return None
        return np.concatenate([(np.sqrt(np.clip(x, 1e-6, None))[idx] - gal.V[idx]) / e[idx], W @ p, steep(p)])
    p = np.zeros(n + more) if start is None else np.array(start, float)
    r = res(p)
    c, damp = float(r @ r), 1e-2
    for _ in range(60):
        J = np.empty((len(r), len(p)))
        for j in range(len(p)):
            h = 1e-4
            q = p.copy(); q[j] += h
            t = res(q)
            if t is None:
                h = -h; q = p.copy(); q[j] += h; t = res(q)
            J[:, j] = (t - r) / h if t is not None else 0.0
        H, gr = J.T @ J, J.T @ r
        ok = False
        for _ in range(16):
            step = -np.linalg.solve(H + damp * np.diag(np.diag(H) + 1e-9), gr)
            step = np.clip(step, -0.7, 0.7)
            t = res(p + step)
            if t is not None and t @ t < c:
                ok = True
                break
            damp *= 5
        if not ok:
            break
        gain, p, r, c, damp = c - t @ t, p + step, t, float(t @ t), max(damp / 5, 1e-8)
        if gain < 1e-6 * (1 + c):
            break
    x = v2(p)
    return dict(p=p, v=np.sqrt(np.clip(x, 0, None)), s=(p[:n] @ BR), grid=(p[:n] @ B), knots=ka + dk * np.arange(n), chi2=float(np.sum(((np.sqrt(np.clip(x, 0, None)) - gal.V) / e)[idx] ** 2)))


def climb(gal, ns, use='image', law='leaf', idx=None, reg=1.0, e=None):
    """Fits with more and more numbers, each started from the last one."""
    out, f = {}, None
    for n in ns:
        st = None
        if f is not None:
            q = fit_knots(gal, n, idx)
            st = np.interp(q, f['knots'], f['p'][:len(f['knots'])])
        a = fit(gal, n, use, law, idx, reg, e, start=st)
        if f is not None and a['chi2'] > f['chi2'] * 1.02 + 0.5:                      # never worse than with fewer numbers
            b = fit(gal, n, use, law, idx, reg, e)
            a = b if b['chi2'] < a['chi2'] else a
        out[n] = f = a
    return out


def fit_knots(gal, n, idx=None):
    i = np.arange(len(gal.V)) if idx is None else idx
    b = gal.lnR[i[-1]]
    a = max(gal.lnR[i[0]], b - math.log(40.0))
    return np.linspace(a, b, n) if n > 1 else np.array([a])


# ------------------------------------------------------------------------------------------------ the sample and the runs

HERE = os.path.dirname(os.path.abspath(__file__))
NS = (1, 2, 3, 4, 5, 6, 8, 10)
JOBS = (('image', 'leaf'), ('orbit', 'leaf'), ('matter', 'leaf'), ('stars', 'leaf'), ('place', 'leaf'), ('image', 'newton'), ('image', 'mond'))
NAME = {('image', 'leaf'): 'stretch of the image, leaf', ('orbit', 'leaf'): 'conformal factor, leaf', ('matter', 'leaf'): 'density, leaf', ('stars', 'leaf'): 'density of the stars alone, leaf', ('place', 'leaf'): 'stretch that keeps every mass, leaf',
        ('image', 'newton'): "stretch of the image, Newton's law", ('image', 'mond'): 'stretch of the image, empirical relation'}
GAL = []


def setup(data, cache):
    S, F = L.Sample(data, cache), flat_table()
    GAL[:] = [Galaxy(S, q, flat=F) for q in S.fc]
    return S


def one(a):
    i, use, law = a
    g = GAL[i]
    k, nt = np.arange(len(g.V)), g.q['ntrain']
    out = {}
    for name, idx in (('all', k), ('even', k[::2]), ('odd', k[1::2]), ('inner', k[:nt])):
        c = climb(g, [n for n in NS if n <= max(len(idx) - 1, 1)] or [1], use, law, idx)
        out[name] = {n: dict(v=f['v'], p=f['p'], knots=f['knots']) for n, f in c.items()}
    return (use, law, i), out


def nearly_free(a):
    i, use = a
    g = GAL[i]
    e = np.maximum(g.q['eV'], 1.0)
    c = climb(g, [n for n in (1, 2, 3, 4, 6, 8, 12, 16, 24) if n <= len(g.V)], use, 'leaf', reg=0.003, e=e)
    return use, i, min(c.values(), key=lambda f: f['chi2'])['v']


pick = lambda d, n: d[max(m for m in d if m <= n)]


def misses(R, use, law, n, kind):
    e = []
    for i, g in enumerate(GAL):
        r = R[(use, law, i)]
        if kind == 'all':
            e.append(pick(r['all'], n)['v'] - g.V)
        elif kind == 'other':
            d = np.empty(len(g.V))
            d[1::2], d[::2] = (pick(r['even'], n)['v'] - g.V)[1::2], (pick(r['odd'], n)['v'] - g.V)[::2]
            e.append(d)
        else:
            e.append((pick(r['inner'], n)['v'] - g.V)[g.q['ntrain']:])
    return e


rms = lambda e: float(np.sqrt(np.mean(np.concatenate(e) ** 2)))
spread = lambda x: 1.4826 * float(np.median(np.abs(x - np.median(x))))


def donor(g, h):
    """The light of g with the speeds of h, at the same shares of the last radius and with the same last speed."""
    x = np.clip(g.lnR - g.lnR[-1], h.lnR[0] - h.lnR[-1], 0)
    k = Galaxy.__new__(Galaxy)
    k.__dict__.update(g.__dict__)
    k.V = np.interp(x, h.lnR - h.lnR[-1], h.V) * g.V[-1] / h.V[-1]
    k.e = np.maximum(g.q['eV'], 0.03 * k.V + 1.0)
    return k


def stretched(f, g):
    """The stretch s and its slope at 200 radii up to the last one."""
    lr = np.linspace(max(g.lnR[0], g.lnR[-1] - math.log(40)), g.lnR[-1], 200)
    kn = f['knots']
    if len(kn) == 1:
        return lr, np.full(200, f['p'][0]), np.zeros(200)
    c = CubicSpline(kn, f['p'][:len(kn)], bc_type='clamped')
    return lr, c(lr), c(lr, 1)


def swapped(a):
    i, j = a
    k = GAL[i] if i == j else donor(GAL[i], GAL[j])
    c = climb(k, (1, 2, 3), 'image', 'leaf')
    lr, s, _ = stretched(c[3], k)
    w = lr > lr[-1] - math.log(10)
    return [float(np.median(np.abs(c[n]['v'] / k.V - 1))) for n in (1, 3)] + [float(np.median(np.abs(s[w] - np.median(s[w]))))] + [((c[n]['v'] - k.V) / k.e) for n in (1, 3)]


def rank(x):
    return (np.argsort(np.argsort(x)) - (len(x) - 1) / 2) / len(x)


def adds(y, x, controls, n=4000, seed=1):
    """Rank correlation of x with y once the controls are known, and how often a random order does as well."""
    C = np.column_stack([np.ones(len(y))] + [rank(c) for c in controls])
    ry, rx = (rank(v) - C @ np.linalg.lstsq(C, rank(v), rcond=None)[0] for v in (y, x))
    r, g = np.corrcoef(rx, ry)[0, 1], np.random.default_rng(seed)
    return r, float(np.mean([abs(np.corrcoef(g.permutation(rx), ry)[0, 1]) >= abs(r) for _ in range(n)]))


def report(p, pool):
    N = len(GAL)
    p('%d galaxies, %d speeds; k = %.0f, stellar ratio 0.5, H0 = %.0f' % (N, sum(len(g.V) for g in GAL), L.K, L.H70))
    R = dict(pool.imap_unordered(one, [(i, u, l) for u, l in JOBS for i in range(N)], chunksize=4))
    p('\n1. error (km/s) against the numbers given to each galaxy: on all speeds; on every other speed from the others; on the outer third from the inner two thirds')
    for u, l in JOBS:
        p('  %-42s %s' % (NAME[(u, l)], '  '.join('%d: %.1f, %.1f, %.1f' % ((n,) + tuple(rms(misses(R, u, l, n, k)) for k in ('all', 'other', 'outer'))) for n in NS)))
    gas = np.array([1.33 * g.q['MHI'] / (1.33 * g.q['MHI'] + 0.5 * g.q['L36']) for g in GAL])
    rich = np.argsort(np.argsort(gas)) >= N - N // 3
    for u in ('image', 'matter', 'stars'):
        p('  the third richest in gas (%d galaxies, median share %.2f), %-32s %s' % (rich.sum(), np.median(gas[rich]), NAME[(u, 'leaf')], '  '.join('%d: %.1f, %.1f' % ((n,) + tuple(
            rms([e for e, r in zip(misses(R, u, 'leaf', n, k), rich) if r]) for k in ('all', 'other'))) for n in (1, 2, 3, 5))))
    for n in (1, 2, 3, 5):
        c = [(float(np.sum((pick(R[('image', 'leaf', i)]['all'], n)['v'] - g.V) ** 2 / (g.q['eV'] ** 2 + (0.05 * g.V) ** 2))), len(g.V) - n) for i, g in enumerate(GAL)]
        p('  with 5%% of the speed added to its quoted error, a stretch of the image with %d numbers meets %d of %d galaxies (chance above 0.01)' % (n, sum(chi2.sf(a, max(b, 1)) > 0.01 for a, b in c), N))
    for l in ('leaf', 'newton', 'mond'):
        t = []
        for i, g in enumerate(GAL):
            lr, x, _ = stretched(pick(R[('image', l, i)]['all'], 3), g)
            w = lr > lr[-1] - math.log(10)
            t.append(np.median(np.abs(x[w] - np.median(x[w]))))
        p('  a stretch with three numbers moves the typical ring of the typical galaxy, besides the zoom, by %.0f%% (%s)' % (100 * np.median(t), NAME[('image', l)].split(', ')[1]))
    p('\n2. nearly free, up to 24 numbers')
    free = {u: [None] * N for u in ('image', 'orbit', 'matter', 'place')}
    for u, i, v in pool.imap_unordered(nearly_free, [(i, u) for u in free for i in range(N)], chunksize=4):
        free[u][i] = v
    for u, V in free.items():
        ok = [np.abs(v - g.V) <= np.maximum(g.q['eV'], 1.0) for v, g in zip(V, GAL)]
        p('  %-42s %.1f km/s, %.0f%% of the speeds within one quoted error, every speed of the galaxy in %d of %d' % (NAME[(u, 'leaf')], rms([v - g.V for v, g in zip(V, GAL)]), 100 * np.mean(np.concatenate(ok)), sum(o.all() for o in ok), N))
    p('\n3. the light of one galaxy with the speeds of another, stretch of the image on the leaf')
    rng, own, other = np.random.default_rng(11), None, []
    own = pool.map(swapped, [(i, i) for i in range(N)], chunksize=4)
    for _ in range(3):
        m = rng.permutation(N)
        other += pool.map(swapped, [(i, int(m[i])) for i in range(N) if m[i] != i], chunksize=4)
    for name, a in (('its own light', own), ("another galaxy's light", other)):
        p('  %-24s typical miss after one zoom %.1f%%, with three numbers %.1f%%; typical shift of a ring with three numbers %.0f%%; chi^2 for each speed %.1f and %.1f' % (
            name, 100 * np.median([x[0] for x in a]), 100 * np.median([x[1] for x in a]), 100 * np.median([x[2] for x in a]), np.mean(np.concatenate([x[3] for x in a]) ** 2), np.mean(np.concatenate([x[4] for x in a]) ** 2)))
    p('\n4. what would be seen')
    fD = np.array([g.q['fD'] for g in GAL])
    for n in (2, 3, 5):
        edge, across, q = [], [], []
        for i, g in enumerate(GAL):
            lr, s, d = stretched(pick(R[('image', 'leaf', i)]['all'], n), g)
            A = 1.0857 * (2 * s - np.log(1 - np.minimum(d, 0.9)))
            at = lambda x: np.interp(np.log(x) + g.lnR[-1], lr, A)
            edge.append(at(np.linspace(0.2, 0.7, 40)).mean() - 1.0857 * 2 * s[-1]); across.append(at(np.linspace(0.2, 1, 60)).std())
            q.append(np.median(np.abs(1 / (1 - np.minimum(d[lr > lr[-1] - math.log(10)], 0.9)) - 1)))
        p('  %d numbers: stars of one kind in the disk (0.2 to 0.7 of the last radius) against the edge, spread over the galaxies %.2f mag; scatter across one disk %.2f mag (median); round things drawn out by %.0f%% (median)' % (n, spread(np.array(edge)), np.median(across), 100 * np.median(q)))
    w = []
    for g in GAL:
        l = L.radius(g.M, L.K)
        x = np.arctan(np.exp(g.lnR) / l)
        y = (g.V ** 2 - g.speed2(np.zeros(len(g.y)), np.zeros(len(g.V)))) / L.C ** 2 / np.tan(x)
        c = np.concatenate([[0.0], np.cumsum(0.5 * (y[1:] + y[:-1]) * np.diff(x))])
        w.append(c.max() - c.min())
    p('  the conformal factor that meets every speed changes over a galaxy by %.0e (median), %.0e at most' % (np.median(w), max(w)))
    p('\n5. what the zoom and the tilt of the stretch (outer less inner of two numbers) go with: rank correlations')
    q = {k: np.array([g.q[k] for g in GAL], float) for k in ('T', 'Inc', 'D', 'L36', 'MHI', 'SBeff')}
    z = np.array([R[('image', 'leaf', i)]['all'][1]['p'][0] for i in range(N)])
    t = np.array([np.diff(R[('image', 'leaf', i)]['all'][2]['p'])[0] for i in range(N)])
    known = [q['L36'], q['SBeff'], gas]
    for name, y in (('zoom', z), ('tilt', t)):
        p('  %s: %s; type once light, surface brightness and gas are known %+.2f (p %.2f)' % ((name, ', '.join('%s %+.2f (p %.0e)' % ((a,) + tuple(spearmanr(b, y))) for a, b in (('type', q['T']), ('gas', gas), ('light', q['L36']), ('surface brightness', q['SBeff']), ('inclination', q['Inc']), ('distance', q['D'])))) + adds(y, q['T'], known)))
    c = np.isin(fD, (2, 3, 5))
    p('  spread of ln zoom: %.2f; distances from single stars and supernovae (%d galaxies) %.2f, from the Hubble flow (%d) %.2f' % (spread(z), c.sum(), spread(z[c]), (fD == 1).sum(), spread(z[fD == 1])))
    return R, own, other


def figure(name, R, own, other):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    plt.rcParams.update({'font.size': 8.5, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.linewidth': .7, 'legend.frameon': False})
    blue, red, gray, green = '#0072B2', '#C04F15', '#6B6B6B', '#1B7F5C'
    fig, ax = plt.subplots(1, 3, figsize=(8.3, 2.9), gridspec_kw=dict(width_ratios=(1.05, 1.0, 1.05), wspace=.36))
    a = ax[0]
    for (u, l), col, mk in ((('image', 'leaf'), blue, 'o'), (('orbit', 'leaf'), green, 's'), (('matter', 'leaf'), red, '^'), (('image', 'newton'), gray, 'D')):
        a.plot(NS, [rms(misses(R, u, l, n, 'all')) for n in NS], '-' + mk, color=col, ms=3.4, lw=1.2)
    a.set_yscale('log'); a.set_yticks([5, 10, 20, 40], ['5', '10', '20', '40']); a.minorticks_off(); a.set_ylim(4.6, 42); a.set_xticks([1, 2, 3, 5, 8, 10]); a.set_xlim(.6, 10.4)
    a.set_xlabel('numbers for each galaxy'); a.set_ylabel('error, all speeds (km/s)')
    a.text(2.15, 25, "Newton's law,\nstretched", color=gray, fontsize=8, va='center')
    a.text(5.2, 16.2, 'the leaf, with', color='black', fontsize=8); a.text(5.2, 13.9, 'a stretch', color=blue, fontsize=8); a.text(5.2, 11.9, 'a factor', color=green, fontsize=8); a.text(5.2, 10.2, 'a density', color=red, fontsize=8)
    b = ax[1]
    for d, col, tx in (([x[0] for x in own], blue, 'own'), ([x[0] for x in other], red, 'other')):
        d = np.sort(100 * np.array(d)); b.plot(d, np.arange(1, len(d) + 1) / len(d), color=col, lw=1.6)
    b.set_xlim(0, 30); b.set_ylim(0, 1); b.set_yticks([0, .5, 1], ['0', '0.5', '1']); b.set_xticks([0, 10, 20, 30])
    b.set_xlabel('typical miss after one zoom (%)'); b.set_ylabel('share of galaxies')
    b.text(1.2, .88, 'its own\nlight', color=blue, fontsize=8, ha='left', va='center'); b.text(15.5, .5, "another\ngalaxy's light", color=red, fontsize=8, ha='left', va='center')
    c = ax[2]
    i = [g.q['name'] for g in GAL].index('NGC5055'); g = GAL[i]; r = g.q['R']
    c.errorbar(r, g.V, yerr=g.q['eV'], fmt='o', ms=2.6, color=gray, lw=.7, zorder=1)
    c.plot(r, np.sqrt(np.clip(g.speed2(np.zeros(len(g.y)), np.zeros(len(g.V))), 0, None)), color='black', lw=1.1, ls=(0, (1, 1.5)))
    for n, col, ls in ((1, red, (0, (4, 2))), (3, blue, '-')):
        c.plot(r, R[('image', 'leaf', i)]['all'][n]['v'], color=col, lw=1.5, ls=ls)
    c.set_xlim(0, r[-1] * 1.02); c.set_ylim(0, 245); c.set_xlabel('radius (kpc)'); c.set_ylabel('speed (km/s)')
    c.text(.97, .37, 'the law', color='black', fontsize=8, transform=c.transAxes, ha='right'); c.text(.97, .27, 'one zoom', color=red, fontsize=8, transform=c.transAxes, ha='right'); c.text(.97, .17, 'three numbers', color=blue, fontsize=8, transform=c.transAxes, ha='right'); c.text(.97, .07, 'measured', color=gray, fontsize=8, transform=c.transAxes, ha='right')
    for a_, l, t in zip(ax, 'abc', ('How much freedom', 'Whose light', 'NGC 5055')):
        a_.set_title(t, loc='left', fontsize=8.5, pad=8); a_.text(-.02, 1.075, l, transform=a_.transAxes, fontweight='bold', fontsize=9.5, ha='right')
    fig.savefig(name, dpi=400, bbox_inches='tight')
    return fig


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[1])
    ap.add_argument('--cache', required=True); ap.add_argument('--data', default=os.path.join(HERE, 'data')); ap.add_argument('--figure')
    a = ap.parse_args(argv)
    t0 = time.time()
    setup(a.data, a.cache)
    with Pool(max(os.cpu_count() or 1, 1)) as pool:
        out = report(lambda *x: print(*x, flush=True), pool)
    if a.figure:
        figure(a.figure, *out)
    print('%.0f s' % (time.time() - t0))
    return out


if __name__ == '__main__':
    main()
