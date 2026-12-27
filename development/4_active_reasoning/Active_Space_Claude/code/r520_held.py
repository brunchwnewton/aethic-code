#!/usr/bin/env python3
"""r520 -- what is held: records, clocks, quanta, diagrams, horizons and time (paper "Unitarity in Response to Records", active_held).

Numerical checks of the propositions of the paper, each against a bound. NumPy and SciPy, about ten seconds.
Usage:  python r520_held.py
"""
import itertools
import math

import numpy as np
from scipy.integrate import quad
from scipy.linalg import expm

rng = np.random.default_rng(20261225)
OK = []


def check(name, value, bound, text=''):
    good = bool(value < bound)
    OK.append(good)
    print('%-4s %-100s %9.1e  (bound %.0e) %s' % ('ok' if good else 'FAIL', name, value, bound, text))


cr = lambda *s: rng.normal(size=s) + 1j * rng.normal(size=s)
H = lambda a: a.conj().T


def unitary(n):
    q, r = np.linalg.qr(cr(n, n))
    return q * (np.diag(r) / abs(np.diag(r)))


def entropy(r):
    w = np.linalg.eigvalsh(r)
    w = w[w > 1e-15]
    return float(-(w * np.log(w)).sum())


# ---------------------------------------------------------------------------------------------- 1. a record ends the unitarity
def records():
    n = 6
    U = [unitary(n) for _ in range(4)]
    split = [[0, 1], [2], [3, 4, 5]]
    P = [np.diag([1.0 if i in s else 0.0 for i in range(n)]) for s in split]
    Q0 = unitary(n)
    P2 = [Q0 @ np.diag([1.0 if i < 2 else 0.0 for i in range(n)]) @ H(Q0), Q0 @ np.diag([0.0 if i < 2 else 1.0 for i in range(n)]) @ H(Q0)]
    C = [U[2] @ b @ U[1] @ a @ U[0] for a in P for b in P2]
    check('1  the parts of an evolution with two records add up to one, sum C^+ C = 1', np.abs(sum(H(c) @ c for c in C) - np.eye(n)).max(), 1e-12)
    psi = cr(n); psi /= np.linalg.norm(psi)
    p = np.array([np.linalg.norm(c @ psi) ** 2 for c in C])
    rho = sum(np.outer(c @ psi, (c @ psi).conj()) for c in C)
    S, Hp = entropy(rho), float(-(p * np.log(p)).sum())
    check('1  the entropy that two records bring is at most that of their values', S - Hp, 1e-12, 'S = %.3f, values %.3f' % (S, Hp))
    rho1 = sum(np.outer(c @ psi, (c @ psi).conj()) for c in [U[2] @ a @ U[0] for a in P])
    p1 = np.array([np.linalg.norm(a @ U[0] @ psi) ** 2 for a in P])
    check('1  one record kept to the end brings all of it', abs(entropy(rho1) + float((p1 * np.log(p1)).sum())), 1e-12)
    W = np.vstack([c for c in C])                                                    # psi -> sum C_r psi (x) r
    check('1  with the system that keeps the records counted in, nothing is lost: an isometry', np.abs(H(W) @ W - np.eye(n)).max(), 1e-12)
    s = np.array([np.linalg.svd(c, compute_uv=False) for c in C])
    check('1  no part is a multiple of a unitary: each has a kernel (largest of the smallest singular values)', s[:, -1].max(), 1e-12)


# ---------------------------------------------------------------------------------------------- 2. what is held fixes the clock
J = np.block([[np.zeros((2, 2)), np.eye(2)], [np.eye(2), np.zeros((2, 2))]]).astype(complex)
sig = [np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]])]
herm = lambda x: sum(a * s for a, s in zip(x, sig)).astype(complex)                   # t + x.sigma
plane = lambda x: np.vstack([np.eye(2), 1j * herm(x)])                               # the event x: vectors (v, i x v)
INF = np.vstack([np.zeros((2, 2)), np.eye(2)]).astype(complex)                       # the event at infinity
form = lambda a, b: H(a) @ J @ b
K = 0.5 * np.diag([-1, -1, 1, 1]).astype(complex)                                    # the clock that holds 0 and infinity


def rank(a, tol=1e-9):
    return int((np.linalg.svd(a, compute_uv=False) > tol).sum())


def algebra():
    """A real basis of su(2,2)."""
    E = []
    for i in range(4):
        for j in range(4):
            for z in (1, 1j):
                m = np.zeros((4, 4), complex); m[i, j] = z
                E.append(m)
    A = np.array([np.concatenate([(H(m) @ J + J @ m).real.ravel(), (H(m) @ J + J @ m).imag.ravel(), [np.trace(m).real, np.trace(m).imag]]) for m in E]).T
    _, s, vt = np.linalg.svd(A)
    null = vt[(s > 1e-9).sum():]
    return [sum(c * m for c, m in zip(v, E)) for v in null]


def keeps(B, planes):
    """The elements of the algebra B that keep every given plane."""
    rows = []
    for m in B:
        r = []
        for L in planes:
            q, _ = np.linalg.qr(L)
            x = (np.eye(4) - q @ H(q)) @ m @ q
            r += [x.real.ravel(), x.imag.ravel()]
        rows.append(np.concatenate(r))
    _, s, vt = np.linalg.svd(np.array(rows).T)
    k = (s > 1e-9).sum()
    return [sum(c * m for c, m in zip(v, B)) for v in vt[k:]]


def center(B):
    rows = [np.concatenate([np.concatenate([(a @ b - b @ a).real.ravel(), (a @ b - b @ a).imag.ravel()]) for b in B]) for a in B]
    _, s, vt = np.linalg.svd(np.array(rows).T)
    k = (s > 1e-9).sum()
    return [sum(c * m for c, m in zip(v, B)) for v in vt[k:]]


def clocks():
    B = algebra()
    p, q = plane([0.3, 0.1, -0.2, 0.4]), plane([2.1, 0.5, 0.3, 0.2])
    pos = np.vstack([np.eye(2), 1j * herm([0.2 - 0.9j, 0.1, 0.0, 0.3])])              # a plane on which the form is positive
    dims = len(B), len(keeps(B, [p])), len(keeps(B, [p, q])), len(center(keeps(B, [p, q]))), len(keeps(B, [pos])), len(center(keeps(B, [pos])))
    check('2  changes of reference: all, that keep one event, two, clocks among these that commute with all, for a positive plane', float(dims != (15, 11, 7, 1, 7, 1)), 0.5, str(dims))
    X = center(keeps(B, [p, q]))[0]
    w = np.sort(np.linalg.eigvals(X).real)
    X = X / (w[-1] * 2)
    w = np.sort(np.linalg.eigvals(X).real)
    check('2  the clock of two held events has the values -1/2, -1/2, 1/2, 1/2', np.abs(w - [-.5, -.5, .5, .5]).max(), 1e-10)
    check('2  its full turn is -1 on V', np.abs(expm(2j * math.pi * X) + np.eye(4)).max(), 1e-9)
    # which events are held: by K, 0, infinity and those on a ray with both; by a translation, infinity alone
    held = lambda M, L: rank(np.hstack([L, M @ L])) == 2
    n = rng.normal(size=3); n /= np.linalg.norm(n)
    v = np.linalg.eigh(herm([0, *n]))[1]
    edge = np.column_stack([np.concatenate([v[:, 0], [0, 0]]), np.concatenate([[0, 0], v[:, 1]])])
    check('2  an event that shares a line with both held events is held too', float(not (np.abs(form(edge, edge)).max() < 1e-12 and held(K, edge) and rank(np.hstack([edge, plane([0, 0, 0, 0])])) == 3 and rank(np.hstack([edge, INF])) == 3)), 0.5)
    T = np.zeros((4, 4), complex); T[2:, :2] = 1j * herm([1, 0.2, 0.1, -0.3])
    bad = sum(held(K, plane(rng.normal(size=4))) for _ in range(50)) + sum(held(T, plane(rng.normal(size=4))) for _ in range(50)) + held(T, edge) + (not held(T, INF))
    check('2  other events move; a translation along a time holds the event at infinity alone', float(bad), 0.5)
    g = expm(0.7 * K)
    x = [2.0, 0.3, -0.4, 0.5]
    check('2  K carries an event x to e^s x, from the one held event toward the other', 2 - np.linalg.svd(H(np.linalg.qr(g @ plane(x))[0]) @ np.linalg.qr(plane([math.exp(.7) * a for a in x]))[0], compute_uv=False).sum(), 1e-10)
    U = unitary(2)
    Jd = np.diag([1, 1, -1, -1]).astype(complex)                                     # the same form, diagonal: the closed leaf
    cl = lambda s: np.diag(np.exp(1j * s * np.array([.5, .5, -.5, -.5])))
    L = np.vstack([np.eye(2), U])
    check('2  the clock of a closed leaf: every event is back after 2 pi, none is held', abs(rank(np.hstack([L, cl(2 * math.pi) @ L])) - 2) + float(rank(np.hstack([L, cl(1.0) @ L])) == 2) + np.abs(H(L) @ Jd @ L).max(), 1e-9)


# ---------------------------------------------------------------------------------------------- 3. a body and its background
eta = np.diag([-1.0, 1, 1, 1, 1, -1])                                                # R^{4,2}: t, x, y, z, and two more
dot = lambda a, b: a @ eta @ b
cone = lambda x: np.concatenate([x, [(1 - (x[1:] @ x[1:] - x[0] ** 2)) / 2, (1 + (x[1:] @ x[1:] - x[0] ** 2)) / 2]])


def parts(line, Q):
    """The space W of a line of null vectors, and the parts of Q in it and off it."""
    u, s, _ = np.linalg.svd(np.array(line).T, full_matrices=False)
    W = u[:, s > 1e-7 * s[0]]
    G = W.T @ eta @ W
    QW = W @ np.linalg.solve(G, W.T @ eta @ Q)
    return W, QW, Q - QW


def bodies():
    Q = np.array([0, 0, 0, 0, 1.0, -1.0])
    a = 0.7
    t = np.linspace(-2, 2, 9)
    acc = [cone(np.array([math.sinh(a * s) / a, 0, 0, math.cosh(a * s) / a])) for s in t]
    W, QW, QN = parts(acc, Q)
    sg = np.sort(np.linalg.eigvalsh(W.T @ eta @ W))
    e = abs(W.shape[1] - 3) + abs((sg > 0).sum() - 1) + max(abs(dot(x, Q) - 1) for x in acc)
    check('3  the line of a uniformly accelerated body spans three dimensions, one plus and two minus', e, 1e-9)
    check('3  its acceleration is the part of the background off its space, and in flat space the rate of its clock is the same', max(abs(dot(QN, QN) - a * a), abs(-dot(QW, QW) - a * a)), 1e-9)
    chord = [2 * dot(acc[0], x) / (4 / a ** 2 * math.sinh(a * (s - t[0]) / 2) ** 2) - 1 for x, s in zip(acc[1:], t[1:])]
    check('3  the pairing of two events on its line is (4/k^2) sinh^2(k tau/2)', max(map(abs, chord)), 1e-8)
    ine = [cone(np.array([1.25 * s, 0.75 * s, 0.4, 0.1])) for s in t]
    W, QW, QN = parts(ine, Q)
    check('3  an inertial line holds the event at infinity in its own space', max(np.abs(QN).max(), abs(dot(QW, QW))), 1e-8)
    # curved backgrounds: Q^2 = -Lambda/3; the line X(s) = M (sinh s, 0, 0, cosh s, 0, 1) read where X.Q = 1
    err, seen = 0, 0
    while seen < 30:
        A = rng.normal(size=(6, 6)) * .35
        M = expm((A - A.T) @ eta)
        q = rng.normal(size=6)
        q *= math.sqrt(0.2 / abs(dot(q, q)))

        def f(s):
            y = M @ np.array([math.sinh(s), 0, 0, math.cosh(s), 0, 1.0])
            return y / dot(y, q)
        s = np.linspace(-.3, .3, 13)
        y = [dot(M @ np.array([math.sinh(u), 0, 0, math.cosh(u), 0, 1.0]), q) for u in s]
        if min(map(abs, y)) < .3 or max(y) * min(y) < 0:
            continue
        W, QW, QN = parts([f(u) for u in s], q)
        k2, lam, a2 = -dot(QW, QW), -dot(q, q), dot(QN, QN)
        h = 1e-3
        v = lambda u: (8 * (f(u + h) - f(u - h)) - (f(u + 2 * h) - f(u - 2 * h))) / (12 * h)
        g, w = np.polynomial.legendre.leggauss(16)
        if min(-dot(v(u), v(u)) for u in s) <= 0:
            continue
        tau = .1 * sum(b * math.sqrt(-dot(v(.1 + .1 * u), v(.1 + .1 * u))) for u, b in zip(g, w))
        want = 4 / k2 * math.sinh(math.sqrt(k2) * tau / 2) ** 2 if k2 > 0 else 4 / -k2 * math.sin(math.sqrt(-k2) * tau / 2) ** 2
        # the acceleration from the line itself: second derivative in proper time, without its parts along X and Q
        n = lambda u: v(u) / math.sqrt(-dot(v(u), v(u)))
        acc2 = (8 * (n(h) - n(-h)) - (n(2 * h) - n(-2 * h))) / (12 * h) / math.sqrt(-dot(v(0), v(0)))
        G = np.array([[0, 1], [1, dot(q, q)]])
        c = np.linalg.solve(G, [dot(acc2, f(0)), dot(acc2, q)])
        t = acc2 - c[0] * f(0) - c[1] * q
        err = max(err, abs(2 * dot(f(0), f(.2)) / want - 1), abs(k2 - a2 - lam), abs(dot(t, t) - a2) / (1 + abs(a2)))
        seen += 1
    check('3  rate^2 = a^2 + Lambda/3 in curved backgrounds, with a from the line itself and the pairing on it', err, 1e-6)
    # the accelerated line is inertial if one of its own events is blown up instead
    I2 = acc[3]
    W, QW, QN = parts(acc, I2)
    check('3  the accelerated line is inertial for the background of an event of its own', max(np.abs(QN).max(), abs(dot(QW, QW))), 1e-8)


# ---------------------------------------------------------------------------------------------- 4. remainder and source
def source():
    """What pruning leaves: the paths that meet a place, on random networks with real weights and with oscillating ones."""
    m, N, a = 14, 5, 2
    W = np.triu(rng.random((m, m)) * (rng.random((m, m)) < .5), 1)
    W = W + W.T
    L = np.diag(W.sum(1) + .3) - W
    e = [0.0] * 3
    for D in (L.astype(complex), 1j * (L - 1.9 * np.eye(m)) + 1e-3 * np.eye(m)):
        G = np.linalg.inv(D)
        meet = np.outer(G[:, N], G[N]) / G[N, N]
        rest = [i for i in range(m) if i != N]
        miss = np.zeros_like(G)
        miss[np.ix_(rest, rest)] = np.linalg.inv(D[np.ix_(rest, rest)])               # the network without the place
        q, one = G[N, a] / G[N, N], np.eye(m)
        for i, x in enumerate((G - meet - miss, (D @ meet)[:, a] - q * one[N], (D @ miss)[:, a] - one[a] + q * one[N])):
            e[i] = max(e[i], float(np.abs(x).max()))
    check('4  the paths that meet a place and those that miss it add up to all', e[0], 1e-11)
    check('4  those that meet it have one source, there, and none where they began', e[1], 1e-11)
    check('4  those that miss it have the opposite source there', e[2], 1e-11)
    P = W / (W.sum(1, keepdims=True) + .3)
    tot, miss, c, d = np.zeros((m, m)), np.zeros((m, m)), np.eye(m), np.eye(m)
    d[N, N] = 0
    for _ in range(3000):                                                            # path by path, of every length
        tot += c; miss += d
        c, d = c @ P, d @ P
        d[:, N] = 0
    G = np.linalg.inv(np.eye(m) - P)
    check('4  the same with the paths added one length after the other', max(np.abs(tot - G).max(), np.abs(miss - G + np.outer(G[:, N], G[N]) / G[N, N]).max()), 1e-11)
    from scipy.linalg import null_space
    p = plane(rng.normal(size=4))
    pp = null_space(H(p) @ J)
    n = p @ cr(2)
    B = null_space((n.conj() @ J)[None, :])
    B = np.linalg.svd(B - np.outer(n, n.conj() @ B) / (n.conj() @ n).real)[0][:, :2]
    w = np.linalg.eigvalsh(form(B, B))
    check('4  an event is its own complement, and a ray leaves a space with one plus and one minus sign', float(not (pp.shape[1] == 2 and rank(np.hstack([p, pp])) == 2 and w[0] < 0 < w[1])), 0.5)
    B = algebra()
    dims = [len(B)] + [len(keeps(B, [plane([t, 0, 0, 0]) for t in ts])) for ts in ((0,), (0, 1), (0, 1, 3))]
    check('4  changes of reference that none, one, two and three events on the line of a body leave', float(dims != [15, 11, 7, 3]), 0.5, str(dims))


# ---------------------------------------------------------------------------------------------- 5, 6. quanta and heat
def quanta():
    E = lambda X, v: (-1j * (v.conj() @ J @ X @ v)).real
    T = np.zeros((4, 4), complex); T[2:, :2] = 1j * herm([1, 0.3, 0.2, -0.5])
    el = 0.5j * np.block([[np.zeros((2, 2)), np.eye(2)], [np.eye(2), np.zeros((2, 2))]])
    vs = [cr(4) for _ in range(4000)]
    a = [min(E(X, v) / np.linalg.norm(v) ** 2 for v in vs) for X in (T, el, K)]
    b = max(E(K, v) / np.linalg.norm(v) ** 2 for v in vs)
    check('5  the energy of a translation and of the closed clock is never negative on V, that of K takes both signs', float(not (a[0] >= -1e-12 and a[1] > 0 and a[2] < -.3 and b > .3)), 0.5, 'least %.3f %.3f %.3f' % tuple(a))
    turn = T * 0
    turn[2:, :2] = 1j * np.eye(2)
    rot = turn + .35j * np.kron(np.eye(2), sig[3])                                   # time and a turn about an axis together
    e = [E(rot, v) / np.linalg.norm(v) ** 2 for v in vs]
    hold = lambda L: rank(np.hstack([L, rot @ L])) == 2
    bad = (not hold(INF)) + sum(hold(plane(rng.normal(size=4))) for _ in range(50)) + sum(hold(np.column_stack([np.concatenate([[0, 0], b]), np.concatenate([a, c * a])])) for a, b in (([1, 0], [0, 1]), ([0, 1], [1, 0])) for c in (0, 1j, -2j) for a, b in ((np.array(a), np.array(b)),))
    check('5  a clock that also turns about an axis holds infinity alone, and its energy has both signs', float(bad) + float(not (min(e) < -.05 and max(e) > .05)), 0.5, 'from %.2f to %.2f' % (min(e), max(e)))
    x = [2.0, 0.3, -0.4, 0.5]
    m = 9.0
    for s in np.linspace(0.05, math.pi - .05, 40):
        L = expm(-1j * s * K) @ plane(x)
        m = min(m, np.linalg.eigvalsh(form(L, L))[0])
    check('6  between the angles 0 and pi the turned clock carries the events between the two held ones to positive planes', float(m <= 0), 0.5, 'least %.3f' % m)
    L = expm(-1j * math.pi * K) @ plane(x)
    check('6  and at pi to the far side of the edge, x to -x', rank(np.hstack([L, plane([-a for a in x])])) - 2.0 + 1e-16, 1e-9)
    # response of a body: the pairing to the power 2|h| + 2 along its line, frequencies in units of its clock
    err = 0
    for two_h in (0, 1, 2):
        k = two_h + 2
        for nu in (0.3, 0.8, 1.7):
            f = lambda t, n: np.exp(-1j * n * (t - 1j * math.pi / 2)) / (2j * np.sinh((t - 1j * math.pi / 2) / 2)) ** k          # shifted below the real line
            F = [quad(lambda t: (f(t, n)).real, -60, 60, limit=400)[0] for n in (nu, -nu)]
            sign = (-1) ** two_h
            poly = {0: nu / (1), 1: (nu * nu + .25), 2: nu * (nu * nu + 1)}[two_h]
            th = poly / (math.exp(2 * math.pi * nu) - sign)
            err = max(err, abs(F[1] / F[0] / math.exp(2 * math.pi * nu) - 1), abs(abs(F[0]) / th / {0: 2 * math.pi, 1: math.pi, 2: math.pi / 3}[two_h] - 1))
    check('6  helicity 0, 1/2 and 1: the chances are thermal at 1/2 pi, with the sign (-1)^(2h) that the full turn has', err, 1e-6)
    err = max(abs(sum(s ** (w + 1) * math.exp(-2 * math.pi * n * w) for w in range(1, 400)) - 1 / (math.exp(2 * math.pi * n) - s)) for n in (.1, .5, 1.3) for s in (1, -1))
    check('6  the thermal number is the sum over the turns around the edge', err, 1e-12)
    r, N = math.exp(-math.pi * .4), 60
    ps = np.array([r ** n for n in range(N)]) * math.sqrt(1 - r * r)
    check('6  pairs with the strength e^(-pi nu) for each: mean number 1/(e^(2 pi nu) - 1)', abs((ps ** 2 * np.arange(N)).sum() - 1 / (math.exp(2 * math.pi * .4) - 1)), 1e-12)


# ---------------------------------------------------------------------------------------------- 7, 11. a line is the sum of its windings
def GK(th, xi, xj, z):
    ch = (xi * xi + xj * xj + z * z) / (2 * xi * xj)
    al = math.acosh(ch)
    return al / (4 * math.pi ** 2 * xi * xj * math.sinh(al) * (al * al + th * th))


def windings():
    err = lap = 0
    for _ in range(20):
        xi, xj, z, th = rng.uniform(.3, 2), rng.uniform(.3, 2), rng.uniform(.2, 2), rng.uniform(-3, 3)
        d2 = xi ** 2 + xj ** 2 - 2 * xi * xj * math.cos(th) + z * z
        M = 4000
        s = sum(GK(th + 2 * math.pi * w, xi, xj, z) for w in range(-M, M + 1))
        ch = (xi * xi + xj * xj + z * z) / (2 * xi * xj); al = math.acosh(ch)
        s += 2 * al / (4 * math.pi ** 2 * xi * xj * math.sinh(al)) / (4 * math.pi ** 2) / (M + .5)                                  # the rest of the series
        err = max(err, abs(s * 4 * math.pi ** 2 * d2 - 1))
        h = 1e-3
        f = lambda a, b, c, e: GK(e, a, xj, math.hypot(b, c))
        g0 = f(xi, z, 0, th)
        L = (f(xi + h, z, 0, th) + f(xi - h, z, 0, th) - 2 * g0) / h ** 2 + (f(xi + h, z, 0, th) - f(xi - h, z, 0, th)) / (2 * h * xi) + (f(xi, z, 0, th + h) + f(xi, z, 0, th - h) - 2 * g0) / h ** 2 / xi ** 2
        L += (f(xi, z + h, 0, th) + f(xi, z - h, 0, th) - 2 * g0) / h ** 2 + (f(xi, z, h, th) + f(xi, z, -h, th) - 2 * g0) / h ** 2
        lap = max(lap, abs(L) / abs(g0))
    check('7  the propagator of flat space is the sum of the propagators with w turns around the edge', err, 1e-8)
    check('7  each of them solves the same wave equation', lap, 2e-4)
    # a loop of two lines between places at given distances from the edge
    xi, xj, z = .8, 1.3, .6
    d2 = lambda th: xi ** 2 + xj ** 2 - 2 * xi * xj * math.cos(th) + z * z
    left = quad(lambda t: (1 / (4 * math.pi ** 2 * d2(t))) ** 2, -math.pi, math.pi, epsabs=1e-14)[0]
    ch = (xi * xi + xj * xj + z * z) / (2 * xi * xj); al = math.acosh(ch); c = al / (4 * math.pi ** 2 * xi * xj * math.sinh(al))
    conv = lambda b: c * c * 2 * math.pi / al / ((2 * al) ** 2 + b * b)                                                      # integral of the product of two such lines, b apart
    num = quad(lambda t: GK(t, xi, xj, z) * GK(t + 2 * math.pi, xi, xj, z), -np.inf, np.inf, epsabs=1e-14)[0]
    s = sum(conv(2 * math.pi * w) for w in range(-20000, 20001))
    check('11 a loop of flat space is the sum over its turns, one whole number for the loop', max(abs(s / left - 1), abs(num / conv(2 * math.pi) - 1)), 1e-4)


# ---------------------------------------------------------------------------------------------- 8. one click
def click(kap, Om, T):
    """The one-quantum state that a body with the rate kap leaves when it gains Om, coupled for the time T; quanta that move to the right in
    1+1 dimensions. The path of the proper time is moved off the real axis, where nothing oscillates."""
    tau = np.linspace(-7 * T, 7 * T, int(60 * T) + 1)
    z = tau + .5j * math.pi / kap
    c = np.exp(-z ** 2 / (2 * T ** 2) + 1j * Om * z)
    lw = np.linspace(-8 * T * kap, 8 * T * kap, int(110 * T * kap) + 1)
    psi = np.array([np.exp(-np.exp(np.minimum(l - kap * tau, 7.0)) / kap) @ c for l in lw]) * (tau[1] - tau[0]) * np.exp(-lw / 2) / math.sqrt(4 * math.pi)
    d = lw[1] - lw[0]
    n = float((np.abs(psi) ** 2 * np.exp(lw)).sum() * d)
    K1 = float((psi.conj() * 1j * kap * (np.gradient(psi, lw) + .5 * psi) * np.exp(lw)).sum().real * d) / n
    return K1, n / (math.sqrt(math.pi) * T)


def clicks():
    e, r, t = [], [], []
    for kap, Om in ((1.0, .7), (2.0, 1.1), (.8, .5)):
        a, b = (click(kap, Om, T / kap) for T in (15, 30))                            # the error falls as 1/T^2: take it out
        e.append(abs((4 * b[0] - a[0]) / 3 + Om)); heat = 1 / (2 * Om * (math.exp(2 * math.pi * Om / kap) - 1))
        r.append(abs((4 * b[1] - a[1]) / 3 / heat - 1)); t.append(abs(sum(math.exp(-2 * math.pi * w * Om / kap) for w in range(1, 200)) / (2 * Om) / heat - 1))
    check('8  a body that gains Omega leaves one quantum behind, of the energy -Omega in the clock of the body', max(e), 3e-3)
    check('8  as often as the heat would be absorbed', max(r), 1e-2)
    check('8  which is the sum over the turns around the edge', max(t), 1e-12)


# ---------------------------------------------------------------------------------------------- 9. what nobody holds leaves no trace
def wight(t, om=1.3):
    return np.exp(-1j * om * t) / (2 * om)


def line(a, b, sa, sb):
    """The line between the times a and b on the sides sa and sb (+1 or -1): the order along the two-sided path."""
    if sa == sb:
        late, early = (a, b) if a >= b else (b, a)
        return wight(late - early) if sa == 1 else wight(early - late)
    return wight(a - b) if sa == -1 else wight(b - a)


def two_sided():
    worst, hold = 0, []
    for trial in range(12):
        n = int(rng.integers(3, 6))
        tm = rng.uniform(0, 4, n)
        edges = [(i, j) for i, j in itertools.combinations(range(n), 2) if rng.uniform() < .75] or [(0, 1)]
        late = int(np.argmax(tm))
        if not any(late in e for e in edges):
            edges.append((late, (late + 1) % n))

        def total(held=()):
            tot, size = 0, 0
            for s in itertools.product((1, -1), repeat=n):
                if any(s[i] != 1 for i in held):
                    continue
                x = np.prod([1j * a for a in s]) * np.prod([line(tm[i], tm[j], s[i], s[j]) for i, j in edges])
                tot, size = tot + x, size + abs(x)
            return abs(tot) / size
        worst = max(worst, total())
        hold.append(total((late,)))
    check('9  the sum over both sides vanishes for every diagram in which the latest vertex is not held', worst, 1e-12)
    check('9  and not if it is held', 1e-3 / max(hold), 1, 'least %.1e, largest %.2f' % (min(hold), max(hold)))
    # the same for a system with a finite number of states: what comes after the last record drops out
    n = 5
    U1, U2 = unitary(n), unitary(n)
    P = np.diag([1.0, 1, 0, 0, 0])
    psi = cr(n); psi /= np.linalg.norm(psi)
    p1 = np.linalg.norm(P @ U1 @ psi) ** 2
    p2 = np.linalg.norm(U2 @ P @ U1 @ psi) ** 2
    check('9  the chance of a record does not depend on what happens after it', abs(p1 - p2), 1e-13)


# ---------------------------------------------------------------------------------------------- 10. a single diagram is no alternative
def variables():
    g, m, worst, size = .37, 1.1, 0, []
    for _ in range(50):
        E = rng.uniform(1.2, 4)
        k = math.sqrt(E * E - m * m)
        n1, n2 = rng.normal(size=3), rng.normal(size=3)
        n1 /= np.linalg.norm(n1); n2 /= np.linalg.norm(n2)
        P = [np.array([E, *(k * n1)]), np.array([E, *(-k * n1)]), -np.array([E, *(k * n2)]), -np.array([E, *(-k * n2)])]        # all incoming
        md = lambda a, b: a[0] * b[0] - a[1:] @ b[1:]

        def v3(a, b, c):
            return g * (2 * (-2) * (md(a, b) + md(a, c) + md(b, c)) - 6 * m * m)

        def v4(ps):
            return 2 * g * g * (-4) * sum(md(a, b) for a, b in itertools.combinations(ps, 2)) - 12 * m * m * g * g
        parts_ = []
        for (a, b), (c, d) in (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))):
            q = P[a] + P[b]
            parts_.append((-1) * v3(P[a], P[b], -q) * v3(P[c], P[d], q) / (md(q, q) - m * m))
        parts_.append(v4(P))
        worst = max(worst, abs(sum(parts_)) / max(map(abs, parts_)))
        size.append(max(map(abs, parts_)))
        s = md(P[0] + P[1], P[0] + P[1])
        worst = max(worst, abs(parts_[0] + 4 * g * g * (s - m * m)) / abs(parts_[0]), abs(parts_[3] / (4 * g * g * m * m) - 1))
    check('10 a free field in other variables: four diagrams for two quanta that meet, none zero, and their sum is', worst, 1e-9, 'largest diagram %.1f' % max(size))


# ---------------------------------------------------------------------------------------------- 12, 13. horizons
def horizons():
    M = 1.7
    err = 0
    for Q in (0, .4, 1.0, 1.6):
        d = math.sqrt(M * M - Q * Q)
        rp, rm = M + d, M - d
        S, T = math.pi * rp ** 2, (rp - rm) / (4 * math.pi * rp ** 2)
        Y = np.array([[M, Q], [-Q, -M]], float)                                     # the vector of the body in its two hands, signature (1,1)
        ev = np.linalg.eigvals(Y)
        err = max(err, abs(2 * S * T - d), abs(max(abs(ev)) - d))
    check('13 the two held lines of a charged hole part with the rate 2ST = sqrt(M^2 - Q^2)', err, 1e-12)
    err = 0
    for a, Q in ((0, 0), (.6, 0), (.5, .7), (1.2, .9)):
        d = math.sqrt(M * M - a * a - Q * Q)
        rp = M + d
        area, kap = 4 * math.pi * (rp * rp + a * a), d / (rp * rp + a * a)
        err = max(err, abs(d * math.pi / kap - area / 4))
    check('13 the phase at the rate of the two held lines, over half a turn of the clock, is a quarter of the area', err, 1e-12)
    n, k = 5, 7
    psi = cr(n, k); psi /= np.linalg.norm(psi)
    rho = psi @ H(psi)
    anc = np.zeros((3, 3)); anc[0, 0] = 1
    V = unitary(n * 3)
    out = V @ np.kron(rho, anc) @ H(V)
    check('12 nothing that is done outside changes the entropy that the inside holds', abs(entropy(out) - entropy(rho)), 1e-10)
    u, s, vh = np.linalg.svd(psi)
    A = cr(n, n); A = A + H(A)
    check('12 alternatives that the inside tells apart do not interfere outside', abs(np.trace(rho @ A) - sum(s[i] ** 2 * (u[:, i].conj() @ A @ u[:, i]) for i in range(n))), 1e-12)
    p = rng.dirichlet(np.ones(6))
    g = cr(6, 9); g /= np.linalg.norm(g, axis=1)[:, None]
    full = np.sqrt(p)[:, None] * g
    r = full @ H(full)
    check('12 purity of the light = mean overlap of the states of everything else', abs(np.trace(r @ r).real - sum(p[a] * p[b] * abs(g[a].conj() @ g[b]) ** 2 for a in range(6) for b in range(6))), 1e-12)
    check('12 and its entropy is at most the logarithm of the number of states of everything else', entropy(r) - math.log(min(6, 9)), 1e-12)


# ---------------------------------------------------------------------------------------------- 14. a sum over edges
def cycles(p):
    left, c = set(range(len(p))), 0
    while left:
        i = left.pop(); c += 1
        while p[i] in left:
            i = p[i]; left.discard(i)
    return c


def shared(n, k, D, own=False):
    """A test of the light on n copies: all ways in which the copies share their edges, or one edge for each."""
    ways = [tuple(range(n))] if own else list(itertools.permutations(range(n)))
    num = den = 0.0
    for p in ways:
        inv = [p.index(i) for i in range(n)]
        num += D ** cycles(p) * k ** cycles([(inv[i] + 1) % n for i in range(n)])
        den += (k * D) ** cycles(p)
    return num / den


def edges():
    e = max(abs(sum(7.0 ** cycles(p) for p in itertools.permutations(range(n))) / math.prod(7 + i for i in range(n)) - 1) for n in (1, 2, 3, 4, 5, 6))
    check('14 all ways to share the edges, counted without a test, are x(x+1)...(x+N-1) with x = Dk', e, 1e-12)
    a = b = 0.0
    for k, D, m in ((3, 5, 40000), (6, 4, 40000), (9, 3, 30000)):
        g = cr(m, k, D)
        w = np.linalg.svd(g, compute_uv=False) ** 2
        w /= w.sum(1, keepdims=True)
        a = max([a] + [abs(np.mean((w ** n).sum(1)) / shared(n, k, D) - 1) for n in (2, 3, 4)])
        lo, hi = min(k, D), max(k, D)
        page = sum(1 / j for j in range(hi + 1, k * D + 1)) - (lo - 1) / (2 * hi)
        b = max(b, abs(np.mean(-(w * np.log(w)).sum(1)) / page - 1))
    check('14 with the test they are the mean over all pure states of light and hole', a, 1e-2)
    check("14 whose entropy is Page's", b, 3e-3)
    check('14 one copy tells nothing, and with the hole gone every test finds a pure state', max(abs(shared(1, 7, 9) - 1), *(abs(shared(n, 7, 1) - 1) for n in (2, 3, 4, 5))), 1e-12)
    check('14 one edge for each copy gives k^(1-N), and so do all ways if a hole could hold any number of records', max(max(abs(shared(n, 7, 9, True) * 7 ** (n - 1) - 1), abs(shared(n, 7, 1e9) * 7 ** (n - 1) - 1)) for n in (2, 3, 4)), 1e-6)


# ---------------------------------------------------------------------------------------------- 15. time
def time_():
    n, d = 64, 3                                                                    # a clock with n equally spaced readings, a system with energies on its grid
    E = np.array([3, 7, 12])
    clock = 2 * math.pi * np.arange(n) / n
    B = unitary(d)
    HS = B @ np.diag(E) @ H(B)
    psi0 = cr(d); psi0 /= np.linalg.norm(psi0)
    F = np.exp(-1j * np.outer(clock, np.arange(n))) / math.sqrt(n)                   # the reading t in terms of the clock's energies -k
    Psi = np.array([expm(-1j * HS * t) @ psi0 for t in clock]) / math.sqrt(n)        # |Psi> = sum_t |t> U(t) psi0
    HC = F @ np.diag(-np.arange(n)).astype(complex) @ H(F)                           # the clock's energy: moves the reading on
    tot = HC @ Psi + Psi @ HS.T
    e = np.abs(tot).max()
    check('15 the state of clock and rest together has the energy zero', e, 1e-9)
    c = Psi[17] / np.linalg.norm(Psi[17])
    w = expm(-1j * HS * clock[17]) @ psi0
    check('15 with the reading t held the rest is where its own equation takes it', 1 - abs(c.conj() @ w), 1e-12)
    P = np.outer(B[:, 0], B[:, 0].conj()); R = np.eye(d)
    a, b = np.zeros(d, complex), np.zeros(d, complex); a[0] = 1; b[1] = 1
    t1, t2 = clock[9], clock[40]
    psi1 = expm(-1j * HS * t1) @ psi0
    joint = abs(b.conj() @ expm(-1j * HS * (t2 - t1)) @ a) ** 2 * abs(a.conj() @ psi1) ** 2
    mem = np.zeros((d, d), complex)                                                  # the first record written into a system of its own and carried along
    for i in range(d):
        ei = np.zeros(d, complex); ei[i] = 1
        mem[:, i] = expm(-1j * HS * (t2 - t1)) @ ei * (ei.conj() @ psi1)
    check('15 two held readings: the joint chance is that of the time between them', abs(abs(b.conj() @ mem[:, 0]) ** 2 - joint), 1e-13)


# ---------------------------------------------------------------------------------------------- 16. gravity
def gravity():
    N = 7
    x = rng.normal(size=(N, 4)); x /= np.linalg.norm(x, axis=1)[:, None]
    p = rng.uniform(.2, 1, N)
    G = lambda a, b: 1 / np.linalg.norm(a - b)
    psi = lambda y: sum(q * G(y, z) for q, z in zip(p, x))
    own = np.array([sum(p[j] * G(x[i], x[j]) for j in range(N) if j != i) for i in range(N)])
    m = 2 * p * own
    pair = sum(m[i] * m[j] * G(x[i], x[j]) / (own[i] * own[j]) for i in range(N) for j in range(i))
    y = rng.normal(size=4); y /= np.linalg.norm(y)
    s = sum(m[j] * G(y, x[j]) / (psi(y) * own[j]) for j in range(N))
    check('16 the masses, each with its propagator, add up to two at an empty place', abs(s - 2), 1e-12)
    check('16 rest energies and energies of the pairs cancel', abs(m.sum() - pair) / m.sum(), 1e-12)
    tiny = [sum(eps * q * G(y, z) for q, z in zip(p, x)) for eps in (1, 1e-3, 1e-6)]
    check('16 with the bodies taken away the scale of the leaf goes to zero in proportion', abs(tiny[2] / tiny[0] - 1e-6) / 1e-6, 1e-9)


def two_masses():
    """Two masses, each at one of two places, with the four phases of their pull and marks of their places that overlap by s."""
    sy = np.array([[0, -1j], [1j, 0]]); Y = np.kron(sy, sy); worst = 0
    for k in range(2000):
        ph = rng.uniform(-4, 4, 4); s = 1. if k % 4 == 0 else rng.uniform(0, 1); D = ph[0] + ph[3] - ph[1] - ph[2]; r = np.zeros((4, 4), complex)
        for i in range(4):
            for j in range(4): r[i, j] = .25 * np.exp(1j * (ph[i] - ph[j])) * s ** ((i // 2 != j // 2) + (i % 2 != j % 2))
        l = np.sort(np.sqrt(np.abs(np.linalg.eigvals(r @ Y @ r.conj() @ Y).real)))[::-1]; worst = max(worst, abs(max(0, l[0] - l[1] - l[2] - l[3]) - max(0, s * abs(np.sin(D / 2)) - (1 - s * s) / 2)))
    check('two masses at two places each, marks of the overlap s: concurrence s|sin(D/2)| - (1 - s^2)/2', worst, 1e-6)


def common_mode():
    """A mode that both masses push and that swings back once: it leaves the mixed phase and no mark."""
    n = 44; a = np.diag(np.sqrt(np.arange(1, n)), 1); x = (a + a.T) / math.sqrt(2); h = np.diag(np.arange(n) + .5); v = np.eye(n)[:, 0]; A, B = (.31, -.12), (.22, -.4); amp = {}
    for i in range(2):
        for j in range(2): amp[i, j] = expm(-2j * math.pi * (h - (A[i] + B[j]) * x)) @ v
    away = max(np.linalg.norm(q[1:]) for q in amp.values()); D = np.angle(amp[0, 0][0] * amp[1, 1][0] / amp[0, 1][0] / amp[1, 0][0])
    check('a common mode pushed by A_i + B_j is back after one period', away, 1e-9); check('and leaves the mixed phase T (A_0 - A_1)(B_0 - B_1)/k', abs(D - 2 * math.pi * (A[0] - A[1]) * (B[0] - B[1])), 1e-9)


if __name__ == '__main__':
    for f in (records, clocks, bodies, source, quanta, windings, clicks, two_sided, variables, horizons, edges, time_, gravity, two_masses, common_mode):
        f()
    print('%d of %d checks hold' % (sum(OK), len(OK)))
