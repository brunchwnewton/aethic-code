#!/usr/bin/env python3
"""r520 -- a tree of galaxies (Paper III, Subsection "A tree of galaxies"): how few distributions of matter do 132 galaxies need?

Galaxies that are most alike are blurred into one, then groups of them, up to a single one. The members of a group have one distribution of
matter on the leaf, each in its own mass. What sets a member apart is a stretch of its picture along the radius that stays close to one, and
one zoom. The light and the speed of a ring are read through the same stretch: a ring seen at the radius R stands at r(R), has the brightness
that the common distribution has there, and the speed that the law gives there.

  1  the tree: at every level the speeds, the light and the stretch, for the real galaxies and for the light of one with the speeds of another;
  2  the test: the outer third of the speeds of galaxies left out, from their light, their inner speeds and the other members of their group;
  3  the three groups at the top, and all galaxies as one sequence in one number, the reach on the leaf;
  4  the function that they share: in which coordinate it is straight (raw starlight), and one function with one scale for each galaxy;
  5  whether the deviations of the light from that function are matter, a stretch, or neither: the speeds decide, with one zoom for each galaxy;
  6  where a disk of this form is steady on the leaf, and where the survey has bulges.

Usage:  python r520_galaxy_tree.py --cache DIR [--data DIR] [--figure FILE]
        (DIR as for r520_leaf_law.py; r520_leaf_law.py, r520_galaxy_stretch.py and r520_sparc_leaf_fits.py must lie in the same folder;
        about seven minutes on two cores)"""
import argparse
import math
import os
import sys
import time
from multiprocessing import Pool

import numpy as np
from scipy.interpolate import CubicSpline

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r520_galaxy_stretch as X                                                      # noqa: E402
import r520_leaf_law as L                                                            # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
NX = 260
XX = np.linspace(math.log(0.004), math.log(30.0), NX)                                # ln tan(chi) = ln(R/l)
DX = XX[1] - XX[0]
CHI, RR = np.arctan(np.exp(XX)), np.exp(XX)
KN = np.linspace(-4.6, 1.9, 14)                                                      # knots of a common profile
ND = 5                                                                               # numbers of a stretch
SB, SD = 0.15, 0.10                                                                  # tolerance of the light and of the stretch, both in ln
COSN = np.cos(L.XN)
OUT = L.YN > XX[-1]
LAWT = None


def _basis():
    f = CubicSpline(KN, np.eye(len(KN)), bc_type='natural')
    B = f(np.clip(XX, KN[0], KN[-1])) + np.where(XX > KN[-1], XX - KN[-1], 0.0)[:, None] * f(KN[-1], 1)[None, :]
    return np.column_stack([B, -(RR - 1.0)])


BP = _basis()                                                                        # ln of a profile: a spline and an exponential
NT = BP.shape[1]
_i = np.clip(np.searchsorted(XX, L.YN) - 1, 0, NX - 2)
_f = np.clip((L.YN - XX[_i]) / DX, 0.0, 1.0)[:, None]
BN = BP[_i] * (1 - _f) + BP[_i + 1] * _f


def model(th):
    """ln density of the picture in units M/l^2 and ln V in units of the leaf on the grid, with their derivatives"""
    mu = np.where(OUT, 0.0, np.exp(np.clip(BN @ th, -80, 60))) * COSN
    A = 2 * np.pi * L.AREA * mu
    tot = A.sum()
    mean = (A @ BN) / tot
    v2 = np.maximum(2 * np.pi * (LAWT @ (mu / tot)), 1e-6)
    dv = 2 * np.pi * (LAWT * (mu / tot)) @ (BN - mean)
    return BP @ th - math.log(tot), BP - mean, 0.5 * np.log(v2), 0.5 * dv / v2[:, None]


def named(lp):
    """the same for a given function on the grid, without derivatives"""
    mu = np.exp(np.clip(np.where(OUT, -80, np.interp(L.YN, XX, lp)), -80, 60)) * COSN
    tot = (2 * np.pi * L.AREA * mu).sum()
    return lp - math.log(tot), 0.5 * np.log(np.maximum(2 * np.pi * (LAWT @ (mu / tot)), 1e-6))


class Member:
    """What is measured of one galaxy, in units of its own leaf. speeds: 'all', 'inner' (the outer third unknown) or 'none'."""

    def __init__(self, g, speeds='all', sb=SB):
        self.l = L.radius(g.M)
        self.vm = math.sqrt(L.G * g.M / self.l)
        self.x, self.V, self.e = g.lnR - math.log(self.l), g.V, g.e.copy()
        if speeds != 'all':
            self.e[g.q['ntrain'] if speeds == 'inner' else 0:] = 1e6
        nodes, tot = L.YN + math.log(self.l), np.zeros(len(L.XN))
        for m, d in g.c:
            dn = np.interp(nodes, g.y, d) * COSN
            tot += dn * m / (2 * np.pi * self.l ** 2 * (L.AREA @ dn))
        self.LP = np.interp(XX, L.YN, np.log(np.maximum(tot * self.l ** 2 / g.M / COSN, 1e-14)))
        x = self.x
        far = np.concatenate([np.arange(x[-1] + .15, min(x[-1] + 1.0, 2.6), .15), np.arange(max(x[0] - 1.5, -4.6), x[0] - .1, .3)])
        self.xl = np.concatenate([x, far])                                           # light: at the measured radii, more loosely outside them
        self.yl = np.interp(self.xl, XX, self.LP)
        self.sl = np.concatenate([np.full(len(x), sb), np.full(len(far), 0.6)])
        a, b = max(x[0], x[-1] - math.log(40.0)), x[-1]
        self.nd = nd = min(ND, max(len(x) - 1, 1))
        f = CubicSpline(np.linspace(a, b, nd), np.eye(nd), bc_type='clamped') if nd > 1 else (lambda z: np.ones((len(z), 1)))
        self.Bv, self.Bl = f(np.clip(x, a, b)), f(np.clip(self.xl, a, b))

    def prior(self, sd):
        """a stretch close to one: its mean within a tenth, its numbers within sd of their mean, neighbors alike"""
        n = self.nd
        return np.vstack([np.ones((1, n)) / n / 0.10, (np.eye(n) - 1.0 / n) / sd] + ([np.diff(np.eye(n), 1, axis=0) * 0.7 / sd] if n > 1 else []))


def at(D, z):
    i = np.clip(((z - XX[0]) / DX).astype(int), 0, NX - 2)
    f = np.clip((z - XX[i]) / DX, 0, 1)[:, None]
    return D[i] * (1 - f) + D[i + 1] * f


def group(ms, T=None, sd=SD, it=40, tol=1e-4):
    """Least squares for galaxies that share their matter: the profile for all, a stretch and a zoom for each. With T (one row for each
    galaxy) the profile is the sum of T[a] times profile a. Returns the cost, the profiles and the numbers of each member."""
    T = np.ones((len(ms), 1)) if T is None else T
    q = T.shape[1]
    s = (XX > -4.7) & (XX < 2.6)
    A, b = [1e-3 * np.eye(q * NT)], [np.zeros(q * NT)]
    for m, t in zip(ms, T):
        w = np.where((XX > m.x[0] - .05) & (XX < m.x[-1] + .05), 1.0, 0.17)[s] / math.sqrt(len(ms))
        A.append(np.kron(t, BP[s]) * w[:, None]); b.append(m.LP[s] * w)
    th = np.linalg.lstsq(np.vstack(A), np.concatenate(b), rcond=None)[0]
    P = [np.zeros(m.nd + 1) for m in ms]
    r1 = np.vstack([np.diff(np.eye(NT)[:, :len(KN)].T, 2, axis=0) * 0.35, 0.02 * np.eye(NT)[-1:]])
    rough = np.kron(np.eye(q), r1)                                                   # a weak wish for smooth profiles
    pri = [m.prior(sd) for m in ms]

    def evaluate(th, P, jac=True):
        c, out, Th = float(np.sum((rough @ th) ** 2)), [], th.reshape(q, NT)
        same = model(Th[0]) if q == 1 else None
        for m, t, p, w in zip(ms, T, P, pri):
            lp, dlp, lv, dlv = same if q == 1 else model(t @ Th)
            d, a = p[:-1], p[-1]
            zv, zl = m.x - m.Bv @ d, m.xl - m.Bl @ d
            v = m.vm * np.exp(a + np.interp(zv, XX, lv))
            r = np.concatenate([(v - m.V) / m.e, (np.interp(zl, XX, lp) - m.yl) / m.sl, w @ d])
            c += float(r @ r)
            if jac:
                glp, glv = np.gradient(lp, DX), np.gradient(lv, DX)
                Jc = np.vstack([(v / m.e)[:, None] * at(dlv, zv), at(dlp, zl) / m.sl[:, None]])
                Jc = np.vstack([np.kron(t[None, :], Jc), np.zeros((len(w), q * NT))])
                Jd = np.vstack([np.column_stack([-(v / m.e * np.interp(zv, XX, glv))[:, None] * m.Bv, v / m.e]),
                                np.column_stack([-(np.interp(zl, XX, glp) / m.sl)[:, None] * m.Bl, np.zeros(len(zl))]), np.column_stack([w, np.zeros(len(w))])])
                out.append((r, Jc, Jd))
        return c, out
    c, bl = evaluate(th, P)
    lam = 1e-3
    for _ in range(it):
        A0, g0, pt = rough.T @ rough, rough.T @ (rough @ th), []
        for r, Jc, Jd in bl:
            D, E, gd = Jd.T @ Jd, Jc.T @ Jd, Jd.T @ r
            A0, g0 = A0 + Jc.T @ Jc, g0 + Jc.T @ r
            pt.append((D, E, gd))
        ok = False
        for _ in range(12):
            S_, h, inv = A0 + lam * np.diag(np.diag(A0) + 1e-6), g0.copy(), []
            for D, E, gd in pt:
                Di = np.linalg.inv(D + lam * np.diag(np.diag(D) + 1e-6))
                S_, h = S_ - E @ Di @ E.T, h - E @ (Di @ gd)
                inv.append(Di)
            st = -np.linalg.solve(S_, h)
            nP = [p + np.clip(-Di @ (gd + E.T @ st), -0.4, 0.4) for p, Di, (D, E, gd) in zip(P, inv, pt)]
            cn, _ = evaluate(th + st, nP, False)
            if np.isfinite(cn) and cn < c:
                ok = True
                break
            lam *= 6
        if not ok:
            break
        gain, th, P, lam = c - cn, th + st, nP, max(lam / 6, 1e-7)
        c, bl = evaluate(th, P)
        if gain < tol * (1 + c):
            break
    return c, th.reshape(q, NT), P


def read(m, lp, lv, p):
    """speeds, misses of the light, stretch at the measured radii and zoom of one member"""
    d = m.Bv @ p[:-1]
    z = m.x - d
    return dict(v=m.vm * np.exp(p[-1] + np.interp(z, XX, lv)), dl=np.interp(z, XX, lp) - np.interp(m.x, XX, m.LP), d=d, a=p[-1])


def members(ms, fit, T=None):
    c, Th, P = fit
    out = []
    for k, m in enumerate(ms):
        lp, _, lv, _ = model(Th[0] if T is None else T[k] @ Th)
        out.append(read(m, lp, lv, P[k]))
    return out


FUN = {'exponential in the celestial radius R': lambda h: -RR / h, 'exponential in the angle on the leaf': lambda h: -CHI / h, 'exponential in the sine of the angle': lambda h: -np.sin(CHI) / h,
       'Gaussian in R': lambda h: -(RR / h) ** 2 / 2, 'power (1 + R/h)^-3': lambda h: -3 * np.log(1 + RR / h), 'exponential in the root of R': lambda h: -3 * np.sqrt(RR / h)}
EXP = 'exponential in the celestial radius R'


def one_function(m, f, sd=SD, it=30):
    """one galaxy with a given function: its scale, a stretch and a zoom; light and speeds through the same stretch"""
    w = m.prior(sd)

    def res(p):
        lp, lv = named(f(math.exp(p[0])))
        d = p[1:-1]
        return np.concatenate([(m.vm * np.exp(p[-1] + np.interp(m.x - m.Bv @ d, XX, lv)) - m.V) / m.e, (np.interp(m.xl - m.Bl @ d, XX, lp) - m.yl) / m.sl, w @ d])
    best = None
    for h0 in (.15, .5, 1.2):
        p = np.concatenate([[math.log(h0)], np.zeros(m.nd + 1)])
        r = res(p)
        c, lam = float(r @ r), 1e-2
        for _ in range(it):
            J = np.column_stack([(res(p + 1e-4 * e) - r) / 1e-4 for e in np.eye(len(p))])
            H, g, ok = J.T @ J, J.T @ r, False
            for _ in range(10):
                st = np.clip(-np.linalg.solve(H + lam * np.diag(np.diag(H) + 1e-6), g), -.4, .4)
                rn = res(p + st)
                if rn @ rn < c:
                    ok = True
                    break
                lam *= 5
            if not ok:
                break
            gain, p, r, c, lam = c - rn @ rn, p + st, rn, float(rn @ rn), max(lam / 5, 1e-7)
            if gain < 1e-4 * (1 + c):
                break
        if best is None or c < best[0]:
            best = (c, p)
    lp, lv = named(f(math.exp(best[1][0])))
    return dict(read(m, lp, lv, best[1][1:]), c=best[0], h=math.exp(best[1][0]))


# ------------------------------------------------------------------------------------------------ the trees

GAL, MS = [], []


def setup(data, cache):
    global LAWT
    S = L.Sample(data, cache)
    LAWT = S.spline(1.0)(np.clip(XX, L.YE[0], L.YE[-1]))                             # V^2 = 2 pi G l (LAWT @ density)
    GAL[:] = [X.Galaxy(S, q) for q in S.fc]
    for g in GAL:
        g.sig = np.sum([d for _, d in g.c], axis=0)
        R = np.exp(g.y)
        f = g.sig * R * R
        cum = 2 * np.pi * np.concatenate([[0.0], np.cumsum(0.5 * (f[1:] + f[:-1]) * np.diff(g.y))])
        g.reach = math.degrees(math.atan(math.exp(np.interp(0.5 * g.M, cum, g.y)) / L.radius(g.M)))       # the angle that holds half of the matter
        g.gas = sum(m for (m, _), s in zip(g.c, g.star) if not s) / g.M
        g.bulge = 1.4 * 0.5 * g.q['Lb'] / g.M
    MS[:] = [Member(g) for g in GAL]
    return S


def mixed(seed):
    perm = np.random.default_rng(seed).permutation(len(GAL))
    return [g if perm[i] == i else X.donor(g, GAL[perm[i]]) for i, g in enumerate(GAL)]


SETS = {}


def fit_set(a):
    key, idx = a
    if key not in SETS:
        SETS[key] = MS if key == 0 else [Member(g) for g in mixed(key)]
    return group([SETS[key][i] for i in idx])


def tree(key, pool):
    """Join the two groups whose union costs least in light, speeds and stretch together. Candidates are the nearest in the light."""
    ms = MS if key == 0 else [Member(g) for g in mixed(key)]
    N = len(ms)
    groups = {i: [i] for i in range(N)}
    prof = {i: (m.LP, ((XX >= m.x[0]) & (XX <= m.x[-1])).astype(float)) for i, m in enumerate(ms)}
    one = pool.map(fit_set, [(key, [i]) for i in range(N)], chunksize=4)
    fits = dict(enumerate(one))

    def far(a, b):
        (pa, wa), (pb, wb) = prof[a], prof[b]
        w = np.minimum(wa, wb) + 1e-3 * np.maximum(wa, wb)
        g = np.gradient(0.5 * (pa + pb), DX)
        return float(np.sum(w * (pa - pb) ** 2 / (SB ** 2 + (1.5 * SD * g) ** 2)) / np.sum(w))
    near = lambda k, n: [j for _, j in sorted((far(k, j), j) for j in groups if j != k)[:n]]
    pairs = sorted({(min(i, j), max(i, j)) for i in range(N) for j in near(i, 14)})
    D = dict(zip(pairs, pool.map(fit_set, [(key, groups[a] + groups[b]) for a, b in pairs], chunksize=8)))
    out, nxt = {N: [([i], fits[i]) for i in range(N)]}, N
    while len(groups) > 1:
        a, b = min(D, key=lambda k: D[k][0] - fits[k[0]][0] - fits[k[1]][0])
        f = D[(a, b)]
        groups[nxt] = groups.pop(a) + groups.pop(b)
        prof[nxt] = (model(f[1][0])[0], prof[a][1] + prof[b][1])
        del prof[a], prof[b], fits[a], fits[b]
        fits[nxt] = f
        D = {k: x for k, x in D.items() if a not in k and b not in k}
        nb = near(nxt, 14 if len(groups) > 25 else 25)
        D.update(zip([(j, nxt) for j in nb], pool.map(fit_set, [(key, groups[j] + groups[nxt]) for j in nb], chunksize=1)))
        nxt += 1
        out[len(groups)] = [(groups[k], fits[k]) for k in groups]
    return ms, out


def light_tree():
    """The same from the light alone, for the test: nothing of the speeds goes in. Returns the groups at every level."""
    LP = np.array([m.LP for m in MS])
    IN = np.array([(XX >= m.x[0]) & (XX <= m.x[-1]) for m in MS])
    W, M_ = IN / IN.sum(1, keepdims=True), np.where(IN, 1.0, 0.03)

    def cost(idx):
        m = np.sum(M_[idx] * LP[idx], 0) / M_[idx].sum(0)
        return float(np.sum(W[idx] * (LP[idx] - m) ** 2 / (SB ** 2 + (np.gradient(m, DX) * SD) ** 2)))
    N = len(MS)
    groups, c = {i: [i] for i in range(N)}, {i: 0.0 for i in range(N)}
    D = {(a, b): cost([a, b]) for a in range(N) for b in range(a + 1, N)}
    out, nxt = {N: [[i] for i in range(N)]}, N
    while len(groups) > 1:
        a, b = min(D, key=D.get)
        new = groups.pop(a) + groups.pop(b)
        cn = cost(new)
        D = {k: x for k, x in D.items() if a not in k and b not in k}
        c.pop(a); c.pop(b)
        for k in groups:
            D[(k, nxt)] = cost(groups[k] + new) - c[k] - cn
        groups[nxt], c[nxt] = new, cn
        nxt += 1
        out[len(groups)] = [list(g) for g in groups.values()]
    return out


LEVELS = {}


def left_out(a):
    """Squared misses on the outer third of the speeds when it is unknown for a quarter of the galaxies at a time; every prediction starts
    from the last known speed."""
    K, seed = a
    if not LEVELS:
        LEVELS.update(light_tree())
    N = len(GAL)
    fold, out = np.random.default_rng(seed).permutation(N) % 4, [None] * N
    for f in range(4):
        H = [Member(g, 'inner' if fold[i] == f else 'all') for i, g in enumerate(GAL)]
        for idx in LEVELS[K]:
            if any(fold[i] == f for i in idx):
                ms = [H[i] for i in idx]
                for i, p in zip(idx, members(ms, group(ms))):
                    if fold[i] == f:
                        n = GAL[i].q['ntrain']
                        out[i] = float(np.sum((p['v'] * GAL[i].V[n - 1] / p['v'][n - 1] - GAL[i].V)[n:] ** 2))
    return a, out


def named_fit(a):
    i, f, speeds, sb, sd = a
    return a, one_function(Member(GAL[i], speeds, sb), FUN[f], sd)


# ------------------------------------------------------------------------------------------------ the report

rms = lambda e: float(np.sqrt(np.mean(np.concatenate(e) ** 2)))


def ratio(a, b, seed=8):
    """root of the summed squares of a over b, with 95 percent of draws of the galaxies, and in how many galaxies a is the smaller"""
    A, B = (np.array([np.sum(np.asarray(x) ** 2) for x in y]) for y in (a, b))
    k = np.random.default_rng(seed).integers(0, len(A), (6000, len(A)))
    q = np.sqrt(A[k].sum(1) / B[k].sum(1))
    return math.sqrt(A.sum() / B.sum()), np.percentile(q, 2.5), np.percentile(q, 97.5), int(np.sum(A < B))


def zoomed(v, g):
    return v * np.sum(v * g.V / g.e ** 2) / np.sum(v * v / g.e ** 2) - g.V


def tell(P, gals):
    e = [p['v'] - g.V for p, g in zip(P, gals)]
    sh = [np.std(p['d']) for p in P]
    return (rms(e), 100 * np.median([np.median(np.abs(x / g.V)) for x, g in zip(e, gals)]), np.median([np.sqrt(np.mean(p['dl'] ** 2)) for p in P]), np.median(sh), np.percentile(sh, 90))


def straight(y, u, w):
    A = np.column_stack([np.ones_like(u), u]) * np.sqrt(w)[:, None]
    c = np.linalg.lstsq(A, y * np.sqrt(w), rcond=None)[0]
    return math.sqrt(np.sum(w * (y - c[0] - c[1] * u) ** 2) / w.sum()), c


def report(p, pool, data):
    N, keep = len(GAL), {}
    reach = np.array([g.reach for g in GAL])
    p('%d galaxies, %d speeds; k = %.0f, stellar ratio 0.5, H0 = %.0f; tolerance of the light %.2f, of the stretch %.2f' % (N, sum(len(g.V) for g in GAL), L.K, L.H70, SB, SD))
    p('\n1. the tree: speeds (km/s), typical miss, light missed (ln), stretch besides the zoom (median and 90 percent of the galaxies)')
    for key, name in ((0, 'the galaxies as they are'), (1, 'the light of one with the speeds of another, first draw'), (2, 'second draw')):
        ms, lev = tree(key, pool)
        gals = GAL if key == 0 else mixed(key)
        p('  ' + name)
        for K in (N, 50, 25, 18, 12, 9, 6, 4, 3, 2, 1):
            P = [None] * N
            for idx, f in lev[K]:
                for i, x in zip(idx, members([ms[i] for i in idx], f)):
                    P[i] = x
            t = tell(P, gals)
            p('    %3d groups: %5.2f, %.1f%%, light %.3f, stretch %.3f and %.3f' % ((K,) + t))
            if key == 0:
                keep.setdefault('tree', {})[K] = t
        if key == 0:
            keep['levels'] = lev

    p('\n2. the outer third of the speeds of galaxies left out, from the last known speed; groups from the light alone, six ways to split')
    out = np.array([len(g.V) - g.q['ntrain'] for g in GAL])
    zero = [np.sqrt(np.clip(g.speed2(np.zeros(len(g.y)), np.zeros(len(g.V))), 1e-6, None)) for g in GAL]
    tail = lambda v, g: (v * g.V[g.q['ntrain'] - 1] / v[g.q['ntrain'] - 1] - g.V)[g.q['ntrain']:]
    own, flat = [tail(v, g) for v, g in zip(zero, GAL)], [tail(np.ones(len(g.V)), g) for g in GAL]
    p('    own light, law and one zoom %.2f; a flat continuation %.2f' % (rms(own), rms(flat)))
    KS = (N, 60, 30, 18, 15, 12, 10, 9, 6, 4, 3, 2)
    R = dict(pool.imap_unordered(left_out, [(K, s) for K in KS for s in range(6)], chunksize=1))
    mean = {K: np.mean([R[(K, s)] for s in range(6)], 0) for K in KS}
    for K in KS:
        each = [math.sqrt(sum(R[(K, s)]) / out.sum()) for s in range(6)]
        a = ratio([[math.sqrt(x)] for x in mean[K]], own)
        b = ratio([[math.sqrt(x)] for x in mean[K]], [[math.sqrt(x)] for x in mean[N]])
        p('    %3d groups: %.2f (%.2f to %.2f); over own light and one zoom %.3f [%.3f, %.3f]; over each galaxy as its own group %.3f [%.3f, %.3f]' % ((K, math.sqrt(mean[K].sum() / out.sum()), min(each), max(each)) + a[:3] + b[:3]))
    keep['held'] = {K: (math.sqrt(mean[K].sum() / out.sum()), min(math.sqrt(sum(R[(K, s)]) / out.sum()) for s in range(6)), max(math.sqrt(sum(R[(K, s)]) / out.sum()) for s in range(6))) for K in KS}
    keep['own'] = rms(own)

    p('\n3. the three groups at the top')
    keep['three'] = []
    for idx, f in sorted(keep['levels'][3], key=lambda a: np.median(reach[a[0]])):
        lp = model(f[1][0])[0]
        a = np.median([MS[i].x[0] for i in idx]); b = np.median([MS[i].x[-1] for i in idx])
        s = (XX > max(a, b - math.log(30))) & (XX < b)
        t = [straight(lp[s], u[s], RR[s])[0] for u in (RR, CHI)]
        p('    %2d galaxies: half-mass angle %.0f deg (%.0f to %.0f), bulge in %d, gas share %.2f, type %.0f, log mass %.1f; ln density straight in R to %.3f, in the angle to %.3f, out to R/l = %.1f' % (
            len(idx), np.median(reach[idx]), *np.percentile(reach[idx], [10, 90]), sum(GAL[i].bulge > .02 for i in idx), np.median([GAL[i].gas for i in idx]), np.median([GAL[i].q['T'] for i in idx]), np.median(np.log10([GAL[i].M for i in idx])), *t, math.exp(b)))
        keep['three'].append((idx, lp, a, b))
    t = np.log(np.tan(np.radians(reach)))
    t = (t - t.min()) / (t.max() - t.min()) * 2 - 1
    for deg in (1, 3):
        T = np.polynomial.chebyshev.chebvander(t, deg)
        P = members(MS, group(MS, T, it=25), T)
        p('    all as one sequence, ln density a polynomial of degree %d in one number, the logarithm of the tangent of the half-mass angle (%d numbers in all): %5.2f, %.1f%%, light %.3f, stretch %.3f and %.3f' % ((deg, NT * (deg + 1)) + tell(P, GAL)))

    p('\n4. the function')
    raw = {}
    for line in open(os.path.join(data, 'MassModels_Lelli2016c.mrt')):
        c = line.split()
        if len(c) == 10:
            try:
                raw.setdefault(c[0], []).append([float(x) for x in c[1:]])
            except ValueError:
                pass
    for name, sel in (('below 22 deg', reach < 22), ('22 to 45 deg', (reach >= 22) & (reach <= 45)), ('above 45 deg', reach > 45)):
        t = []
        for i in np.where(sel)[0]:
            g, q = GAL[i], np.array(raw[GAL[i].q['name']])
            half = math.tan(math.radians(g.reach)) * MS[i].l
            ok = (q[:, 7] > max(.02, 3e-3 * q[:, 7].max())) & (q[:, 1] > .3 * half / 1.678)
            if ok.sum() >= 6:
                r = q[ok, 1]; x = r / MS[i].l; y = np.log(q[ok, 7]); w = np.gradient(r)
                t.append([straight(y, u, w)[0] for u in (x, np.arctan(x), np.sin(np.arctan(x)), np.log(x))] + [x.max()])
        t = np.array(t)
        p('    raw starlight at 3.6 micron, half-mass angle %s (%d galaxies, out to R/l = %.1f): ln brightness straight in R to %.3f, in the angle %.3f, in its sine %.3f, in ln R %.3f; R better than the angle in %d' % (
            name, len(t), np.median(t[:, 4]), *np.median(t[:, :4], 0), np.sum(t[:, 0] < t[:, 1])))
    clean = np.array([g.bulge <= .02 for g in GAL])
    F = dict(pool.imap_unordered(named_fit, [(i, f, s, SB, SD) for f in FUN for s in ('all', 'inner') for i in range(N)], chunksize=8))
    C = np.where(clean)[0]
    p('    one function with one scale for each of the %d galaxies without a bulge, a stretch and a zoom; last: the outer third from the rest' % len(C))
    for f in FUN:
        P = [F[(i, f, 'all', SB, SD)] for i in C]
        o = [tail(F[(i, f, 'inner', SB, SD)]['v'], GAL[i]) for i in C]
        p('      %-38s cost for each galaxy %5.1f; %5.2f, %.1f%%, light %.3f, stretch %.3f and %.3f; outer third %.2f' % ((f, np.mean([x['c'] for x in P])) + tell(P, [GAL[i] for i in C]) + (rms(o),)))
        if f == EXP:
            r = ratio(o, [own[i] for i in C])
            keep['exp_outer'] = (rms(o), rms([own[i] for i in C])) + r
    p('      outer third from own light, law and one zoom %.2f; the exponential over this %.3f [%.3f, %.3f], better in %d of %d' % (keep['exp_outer'][1:] + (len(C),)))
    g_, run = np.array([1., 2, 3, 4, 5, 6]), []
    for i in C:
        x = F[(i, EXP, 'all', SB, SD)]
        r = np.exp(MS[i].x) / x['h']
        run.append(np.where((g_ >= r[0]) & (g_ <= r[-1]), np.interp(g_, r, x['d'] - x['d'].mean()), np.nan))
    run = np.array(run)
    p('      its stretch besides the zoom at 1, 2, ... 6 scale lengths: mean %s, spread %s' % (np.round(np.nanmean(run, 0), 2), np.round(np.nanstd(run, 0), 2)))

    p('\n5. the deviations of the light from the exponential: matter, a stretch, or neither. Scale and stretch from the light alone, one zoom from the speeds')
    B = {}
    for sb, sd in ((SB, 1e-4), (SB, SD), (SB, .05), (SB, .20), (.08, SD)):
        B[(sb, sd)] = [r for _, r in sorted(pool.imap_unordered(named_fit, [(i, EXP, 'none', sb, sd) for i in range(N)], chunksize=8), key=lambda t: t[0][0])]
    full = [zoomed(v, g) for v, g in zip(zero, GAL)]

    def at_z(i, h, z):
        return zoomed(MS[i].vm * np.exp(np.interp(z, XX, named(-RR / h)[1])), GAL[i])

    def partly(i, lam):
        lp0 = named(-RR / B[(SB, 1e-4)][i]['h'])[0]
        return zoomed(MS[i].vm * np.exp(np.interp(MS[i].x, XX, named(lp0 + lam * (MS[i].LP - lp0))[1])), GAL[i])
    for name, sel in (('above 45 deg', reach > 45), ('the others without a bulge', (reach <= 45) & clean), ('with a bulge', ~clean)):
        i_ = np.where(sel)[0]
        S1 = [at_z(i, B[(SB, SD)][i]['h'], MS[i].x - B[(SB, SD)][i]['d']) for i in i_]
        back = [at_z(i, B[(SB, SD)][i]['h'], MS[i].x + B[(SB, SD)][i]['d']) for i in i_]
        O = [full[i] for i in i_]
        sh = {l: [partly(i, l) for i in i_] for l in (0., .25, .5, .75, 1., 1.25)}
        lb = min(sh, key=lambda l: rms(sh[l]))
        p('    %s (%d): all of it matter %.2f; a stretch %.2f, ratio %.3f [%.3f, %.3f], better in %d; the stretch taken backwards %.2f, ratio %.3f [%.3f, %.3f]' % ((name, len(i_), rms(O), rms(S1)) + ratio(S1, O) + (rms(back),) + ratio(S1, back)[:3]))
        p('        taken as matter to the share %s' % ', '.join('%.2f: %.2f' % (l, rms(e)) for l, e in sh.items()))
        if name == 'above 45 deg':
            p('        the stretch over the best share %.3f [%.3f, %.3f]' % ratio(S1, sh[lb])[:3])
            for k in ((SB, .05), (SB, .20), (.08, SD)):
                e = [at_z(i, B[k][i]['h'], MS[i].x - B[k][i]['d']) for i in i_]
                p('        tolerance of the light %.2f, of the stretch %.2f: %.2f, ratio %.3f [%.3f, %.3f]' % (k + (rms(e),) + ratio(e, O)[:3]))
            for lo in (40, 50):
                j_ = np.where(reach > lo)[0]
                e = [at_z(i, B[(SB, SD)][i]['h'], MS[i].x - B[(SB, SD)][i]['d']) for i in j_]
                p('        above %d deg instead (%d): ratio %.3f [%.3f, %.3f]' % ((lo, len(j_)) + ratio(e, [full[i] for i in j_])[:3]))
    h = np.array([B[(SB, SD)][i]['h'] * MS[i].l for i in np.where(reach > 45)[0]])
    a_l = L.C * L.H70 / 1000.0 / L.K
    p('    scale lengths above 45 deg: %.1f kpc (median); a uniform pull c H0/k settles matter to this length if its random speed is %.0f km/s' % (np.median(h), math.sqrt(a_l * np.median(h))))

    p('\n6. exponential disks on the leaf: V_max/(GM/h)^(1/2), above 1.1 for a disk that makes no bar (Efstathiou, Lake and Negroponte)')
    et = np.array([.01, .05, .1, .2, .3, .35, .4, .5, .7, 1.0])
    y = np.array([math.sqrt(e) * math.exp(max(named(-RR / e)[1][RR < 5 * e])) for e in et])
    an = np.degrees(np.arctan(1.678 * et))
    p('    ' + ', '.join('%.0f deg: %.2f' % t for t in zip(an, y)))
    keep['steady'] = float(np.interp(1.1, y, an))
    p('    the value 1.1 is reached at a half-mass angle of %.0f deg' % keep['steady'])
    keep['bulges'] = []
    for a, b in ((0, 10), (10, 20), (20, 30), (30, 40), (40, 50), (50, 90)):
        m = (reach >= a) & (reach < b)
        keep['bulges'].append((a, b, int(np.sum(~clean[m])), int(m.sum())))
    p('    galaxies with more than 2 percent of their matter in a bulge: ' + ', '.join('%d to %d deg %d of %d' % t for t in keep['bulges']))
    p('    below 30 deg %d of %d, above %d of %d' % (np.sum(~clean & (reach < 30)), np.sum(reach < 30), np.sum(~clean & (reach >= 30)), np.sum(reach >= 30)))
    return keep


def figure(name, keep):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    plt.rcParams.update({'font.size': 8.5, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.linewidth': .7, 'legend.frameon': False})
    blue, red, gray, green = '#0072B2', '#C04F15', '#6B6B6B', '#1B7F5C'
    fig, ax = plt.subplots(1, 3, figsize=(8.3, 2.95), gridspec_kw=dict(width_ratios=(1.05, 1.1, 1.0), wspace=.36))
    a = ax[0]
    K = sorted(keep['held'])
    y = np.array([keep['held'][k] for k in K])
    a.axhline(keep['own'], color=gray, lw=1.0, ls=(0, (4, 2)))
    a.errorbar(K, y[:, 0], yerr=[y[:, 0] - y[:, 1], y[:, 2] - y[:, 0]], fmt='-o', color=blue, ms=3.6, lw=1.2, elinewidth=.7)
    a.set_xscale('log'); a.invert_xaxis(); a.set_xticks([100, 30, 10, 3], ['100', '30', '10', '3']); a.minorticks_off()
    a.set_ylim(8.4, 10.4); a.set_yticks([8.5, 9, 9.5, 10]); a.set_xlabel('number of matter distributions'); a.set_ylabel('error on speeds left out (km/s)')
    a.text(140, 8.62, 'dashed: from a\ngalaxy\'s own light', color=gray, fontsize=8, va='center', ha='left')
    b = ax[1]
    for (idx, lp, x0, x1), c, t, (tx, ty) in zip(keep['three'], (red, green, blue), ('compact', 'middle', 'wide'), ((.50, .74), (1.02, .60), (1.75, .47))):
        s = (XX > x0) & (XX < x1)
        l0 = math.log(L.C * L.H70 / 1000.0 / (L.K * L.G) / 1e6)                      # Msun/pc^2 of the unit M/l^2
        b.plot(RR[s], np.exp(lp[s] + l0), color=c, lw=1.6)
        _, k = straight(lp[s], RR[s], RR[s])
        if t == 'wide':
            b.plot(RR[s], np.exp(k[0] + k[1] * RR[s] + l0), color='black', lw=.9, ls=(0, (1, 2)))
        b.text(tx, ty, t, color=c, fontsize=8, transform=b.get_xaxis_transform(), ha='left', va='center')
    b.set_yscale('log'); b.set_xlim(0, 2.6); b.set_ylim(.4, 6000); b.set_yticks([1, 10, 100, 1000], ['1', '10', '100', '1000']); b.minorticks_off(); b.set_xticks([0, 1, 2])
    b.set_xlabel('celestial radius $R/\\ell$'); b.set_ylabel('density (M$_\\odot$/pc$^2$)')
    c = ax[2]
    for lo, hi, n, m in keep['bulges']:
        hi = min(hi, 70)
        c.bar((lo + hi) / 2, n / m, width=hi - lo - 1.0, color=red if n else gray, alpha=.85)
        if n:
            c.text((lo + hi) / 2, n / m + .02, '%d/%d' % (n, m), ha='center', va='bottom', fontsize=8, color='black')
    c.text(52, .02, 'none of %d' % sum(m for _, _, n, m in keep['bulges'] if not n), ha='center', va='bottom', fontsize=8, color='black')
    c.axvline(keep['steady'], color='black', lw=1.0, ls=(0, (4, 2)))
    c.text(keep['steady'] + 1.5, .80, 'steady\non the leaf', fontsize=8, ha='left', va='center')
    c.set_xlim(0, 70); c.set_ylim(0, 1.05); c.set_yticks([0, .5, 1], ['0', '0.5', '1']); c.set_xticks([0, 20, 40, 60])
    c.set_xlabel('half-mass angle (degrees)'); c.set_ylabel('share with a bulge')
    for a_, l, t in zip(ax, 'abc', ('How far up', 'The three at the top', 'Bulges')):
        a_.set_title(t, loc='left', fontsize=8.5, pad=8); a_.text(-.02, 1.075, l, transform=a_.transAxes, fontweight='bold', fontsize=9.5, ha='right')
    fig.savefig(name, dpi=400, bbox_inches='tight')
    return fig


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--cache', required=True); ap.add_argument('--data', default=os.path.join(HERE, 'data')); ap.add_argument('--figure')
    a = ap.parse_args(argv)
    t0 = time.time()
    setup(a.data, a.cache)
    with Pool(max(os.cpu_count() or 1, 1)) as pool:
        out = report(lambda *x: print(*x, flush=True), pool, a.data)
    if a.figure:
        figure(a.figure, out)
    print('%.0f s' % (time.time() - t0))
    return out


if __name__ == '__main__':
    main()
