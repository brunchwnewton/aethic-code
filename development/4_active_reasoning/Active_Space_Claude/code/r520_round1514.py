#!/usr/bin/env python3
"""r520 -- checks of round R1514: the leaf's law in Newton's words, bodies at rest, and mass that changes along a radial fiber.

  A  Poisson's equation with a second density, -3 Phi/(4 pi G l^2) (Paper III, "In Newton's words")
  B  the potential of any number of bodies in the picture, and the tides at a place where their pulls cancel; the numbers for two to six
     bodies were first computed by ChatGPT
  C  bodies at rest: some balances, and none of them stable (Paper III, "Nothing stays at rest")
  D  a mass that changes along its fiber (Paper III, "The radial fibers")
  E  where the leaves of one body stop being apart (Paper III, "The radial fibers")

Usage:  python r520_round1514.py
NumPy and SciPy. The random steps have a fixed seed. The numbers check the statements and do not prove them.  G = l = 1.
"""
import itertools
import math

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.linalg import expm
from scipy.optimize import brentq, minimize_scalar

good, all_ = 0, 0


def ok(name, val, note=''):
    global good, all_
    all_ += 1
    good += bool(val)
    print('  %s   %s%s' % ('ok ' if val else 'NOT', name, ('  (%s)' % note) if note else ''))


rng = np.random.default_rng(1514)
F = lambda p: (2 * p * p - 1) / np.sqrt(1 - p * p)                                 # F_3 with p = cos chi
K = lambda p: p * (3 - 2 * p * p) / (1 - p * p) ** 1.5                             # its derivative by p
K1 = lambda p: 3 / (1 - p * p) ** 2.5
F3 = lambda c: np.cos(2 * c) / np.sin(c)


def units(n):
    q = rng.normal(size=(n, 4))
    return q / np.linalg.norm(q, axis=1)[:, None]


def tangent(q):
    return np.linalg.svd(q[None])[2][1:]                                          # three unit vectors at right angles to q

# ------------------------------------------------------------------------------------------------------------- A


def newton():
    print("A. In Newton's words")
    unseen = lambda c: quad(lambda x: 3 * F3(x) / (4 * math.pi) * 4 * math.pi * math.sin(x) ** 2, 0, c)[0]     # -3 Phi/4 pi for the mass 1
    f = lambda c: math.cos(c) * (1 + 2 * math.sin(c) ** 2) - 1                      # Gauss: the pull times the area of the sphere, less the mass
    ok('the second density around a body adds up to cos x (1 + 2 sin^2 x) - 1 out to the angle x', max(abs(unseen(c) - f(c)) for c in (0.2, 0.7, 1.1, 1.5)) < 1e-10)
    r = minimize_scalar(lambda c: -unseen(c), bounds=(0.1, 1.5), method='bounded')
    ok('it is largest at 45 degrees, with sqrt 2 - 1 of the mass', abs(math.degrees(r.x) - 45) < 1e-3 and abs(-r.fun - (math.sqrt(2) - 1)) < 1e-9)
    ok('over the whole leaf it is minus the mass, and at a right angle the pull is zero', abs(unseen(math.pi / 2) + 1) < 1e-10 and abs(K(0.0)) < 1e-15)
    up = lambda t: (1 + 3 * t * t) / math.sqrt(1 + t * t) - 1
    ok('in the picture the unseen part inside R = l is 2 sqrt 2 - 1: the flat ruler makes the pull twice as large there', abs(up(1) - (2 * math.sqrt(2) - 1)) < 1e-12 and abs((up(1) + 1) / (f(math.pi / 4) + 1) - 2) < 1e-12)

# ------------------------------------------------------------------------------------------------------------- B


def chart(q, m, X):
    """s Phi in the gnomonic picture about (1, 0, 0, 0), a body at infinity included"""
    s2 = 1 + X @ X
    w = q[:, 0] + q[:, 1:] @ X
    return float(np.sum(m * (s2 - 2 * w * w) / np.sqrt(s2 - w * w)))


def places():
    s3, s5 = math.sqrt(3), math.sqrt(5)
    tet = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]], float)
    a = 2 * np.pi * np.arange(3) / 3
    return {2: np.array([[1, 1, 0, 0], [1, -1, 0, 0]]) / math.sqrt(2),
            3: np.c_[np.ones(3), math.sqrt(2) * np.cos(a), math.sqrt(2) * np.sin(a), np.zeros(3)] / s3,
            4: np.c_[np.ones(4), tet] / 2,
            5: np.array([[s5, math.sqrt(10), 0, -1], [s5, -math.sqrt(10), 0, -1], [s5, 0, math.sqrt(10), 1], [s5, 0, -math.sqrt(10), 1], [0, 0, 0, 4]]) / 4,
            6: np.array([[1] + [math.sqrt(2) * g * (i == j) for j in range(3)] for i in range(3) for g in (1, -1)]) / s3}


def tides():
    print('B. Two to six bodies')
    q, m = units(4), rng.uniform(0.3, 1, 4)
    e1 = e2 = 0
    h = 1e-3
    for _ in range(20):
        X = rng.normal(size=3) * 0.5
        s = math.sqrt(1 + X @ X)
        x = np.r_[1, X] / s
        p = q @ x
        if np.abs(p).max() > 0.93:
            continue
        e1 = max(e1, abs(chart(q, m, X) + s * np.sum(m * F(p))))
        E = np.eye(3) * h
        H = np.array([[(chart(q, m, X + E[i] + E[j]) - chart(q, m, X + E[i] - E[j]) - chart(q, m, X - E[i] + E[j]) + chart(q, m, X - E[i] - E[j])) / (4 * h * h) for j in range(3)] for i in range(3)])
        e2 = max(e2, abs(np.sum((np.eye(3) + np.outer(X, X)) * H)) / np.abs(H).sum())
    ok('with s the length of (1, X) and w = (1, X).q the potential in the picture is the sum of m (s^2 - 2 w^2)/(s^2 - w^2)^(1/2), and between the bodies it obeys (d_ij + X_i X_j) d_i d_j = 0', e1 < 1e-11 and e2 < 1e-4, 'error %.0e, and %.0e of the single terms' % (e1, e2))
    want = {2: (11.314, -5.657, -5.657), 3: (3.980, 3.980, -4.287), 4: (2.309,) * 3, 5: (4.361, 4.361, -0.294), 6: (2.449,) * 3}
    good_ = tr = cancel = even = 0
    out = []
    for n, Q in places().items():
        c, b = Q[:, 0], Q[:, 1:]
        T = np.einsum('i,ij,ik->jk', K1(c), b, b) - np.sum(c * K(c)) * np.eye(3)       # how neighbors are carried apart
        pull = (K(c)[:, None] * b).sum(0)
        P0 = -np.sum(F(c))
        E = np.eye(3) * h
        o = np.ones(n)
        H = np.array([[(chart(Q, o, E[i] + E[j]) - chart(Q, o, E[i] - E[j]) - chart(Q, o, -E[i] + E[j]) + chart(Q, o, -E[i] - E[j])) / (4 * h * h) for j in range(3)] for i in range(3)])
        good_ = max(good_, np.abs(np.diag(T) - want[n]).max(), np.abs(T - np.diag(np.diag(T))).max())
        cancel = max(cancel, np.abs(pull).max())
        tr = max(tr, abs(np.trace(T) - 3 * P0))
        even = max(even, np.abs(T - (P0 * np.eye(3) - H)).max())                      # H are the second derivatives of phi = s Phi at s = 1
        out.append('%d: %s, 3 Phi = %.3f' % (n, ' '.join('%.3f' % x for x in np.diag(T)), 3 * P0))
    ok('at these places the pulls cancel, and the tides are the numbers of ChatGPT', cancel < 1e-14 and good_ < 1e-3, '; '.join(out))
    ok('a tide on the leaf is the one of the picture and an even push Phi/l^2, and in empty space its parts add up to 3 Phi/l^2', tr < 1e-12 and even < 1e-4)
    Q = places()[4]
    ok('for four bodies the picture has no tide at all there: the push is 4 G m/(sqrt 3 l^3) in every direction', abs(-np.sum(F(Q[:, 0])) - 4 / math.sqrt(3)) < 1e-12)

# ------------------------------------------------------------------------------------------------------------- C


def energy(q, m):
    return -sum(m[i] * m[j] * F(q[i] @ q[j]) for i in range(len(q)) for j in range(i))


def pulls(Q, m):
    """first and second derivatives of the energy on the product of the spheres"""
    n = len(Q)
    Tn = [tangent(q) for q in Q]
    G, H = np.zeros(3 * n), np.zeros((3 * n, 3 * n))
    for a, b in itertools.permutations(range(n), 2):
        p = Q[a] @ Q[b]
        k1, k2 = -m[a] * m[b] * K(p), -m[a] * m[b] * K1(p)
        ta, tb = Tn[a] @ Q[b], Tn[b] @ Q[a]
        A, B = slice(3 * a, 3 * a + 3), slice(3 * b, 3 * b + 3)
        G[A] += k1 * ta
        H[A, A] += k2 * np.outer(ta, ta) - k1 * p * np.eye(3)
        H[A, B] += k2 * np.outer(ta, tb) + k1 * Tn[a] @ Tn[b].T
    return G, H, Tn


def rates(Q, m):
    G, H, _ = pulls(Q, m)
    M = np.repeat(m, 3)
    return np.abs(G / M).max(), np.linalg.eigvalsh(-H / np.sqrt(np.outer(M, M)))           # the squares of the rates of growth


def rest():
    print('C. Bodies at rest')
    B9 = []
    for i in range(4):
        for j in range(i):
            S = np.zeros((4, 4))
            S[i, j] = S[j, i] = 1 / math.sqrt(2)
            B9.append(S)
    B9 += [np.diag(np.array(v, float) / np.linalg.norm(v)) for v in ([1, -1, 0, 0], [1, 1, -2, 0], [1, 1, 1, -3])]
    mv = lambda q, S, e: (lambda r: r / np.linalg.norm(r, axis=1)[:, None])(q @ expm(e * S))
    h, w = 1e-3, np.zeros(3)
    for n in (2, 3, 5, 8):
        q, m = units(n), rng.uniform(0.2, 1, n)
        p = lambda x: np.array([x[i] @ x[j] for i in range(n) for j in range(i)])
        d1 = sum(((p(mv(q, S, h)) - p(mv(q, S, -h))) / (2 * h)) ** 2 for S in B9)
        d2 = sum((p(mv(q, S, h)) - 2 * p(q) + p(mv(q, S, -h))) / h ** 2 for S in B9)
        P, mm = p(q), np.array([m[i] * m[j] for i in range(n) for j in range(i)])
        if np.abs(P).max() > 0.97:
            continue
        num = sum((energy(mv(q, S, h), m) - 2 * energy(q, m) + energy(mv(q, S, -h), m)) / h ** 2 for S in B9)
        w = np.maximum(w, [np.abs(d1 - 2 * (1 - P ** 2) ** 2).max(), np.abs(d2 + 2 * P * (1 - P ** 2)).max(), abs(num / (-2 * (mm * (3 - 3 * P ** 2 + 2 * P ** 4) / np.sqrt(1 - P ** 2)).sum()) - 1)])
    ok('over nine symmetric traceless matrices (dp)^2 adds up to 2 (1 - p^2)^2 and ddp to -2 p (1 - p^2), and the second derivatives of the energy to -2 sum m m (3 - 3p^2 + 2p^4)/(1 - p^2)^(1/2)', w[0] < 1e-5 and w[1] < 1e-5 and w[2] < 1e-3, 'errors %.0e %.0e %.0e' % tuple(w))
    g = minimize_scalar(lambda p: (3 - 3 * p ** 2 + 2 * p ** 4) / math.sqrt(1 - p ** 2), bounds=(0, 0.99), method='bounded')
    ok('the last factor is at least (20/9) sqrt(3/2) = 2.72, at p^2 = 1/3, and the moves of one body have squares that add up to 3/2', abs(g.fun - 20 / 9 * math.sqrt(1.5)) < 1e-9 and abs(g.x ** 2 - 1 / 3) < 1e-4 and abs(sum(np.linalg.norm(S @ q[0] - (q[0] @ S @ q[0]) * q[0]) ** 2 for S in B9) - 1.5) < 1e-12)
    bound = lambda m: 4 / 3 * g.fun * (m.sum() ** 2 - (m ** 2).sum()) / 2 / m.sum()
    ok('so for many small bodies something grows at least at the rate 1.35 (G M/l^3)^(1/2)', abs(math.sqrt(4 / 3 * g.fun / 2) - 1.347) < 1e-3)
    m4 = rng.uniform(0.2, 1, 4)
    r4, r4e = rates(np.eye(4), m4), rates(np.eye(4), np.ones(4))
    ok('four bodies at right angles are at rest for any masses; with equal masses the squares of the six rates are 6 G m/l^3', r4[0] < 1e-14 and np.abs(r4e[1][6:] - 6).max() < 1e-10 and r4[1].max() > bound(m4))
    Q5 = np.linalg.svd(np.eye(5) - 0.2)[0][:, :4]
    Q5 /= np.linalg.norm(Q5, axis=1)[:, None]
    r5 = rates(Q5, np.ones(5))
    ok('five equal ones at equal distances are at rest; the squares of the rates are 59 sqrt15/90 four times and 512 sqrt15/225 five times, as ChatGPT found', r5[0] < 1e-13 and np.abs(r5[1][6:10] - 59 * math.sqrt(15) / 90).max() < 1e-9 and np.abs(r5[1][10:] - 512 * math.sqrt(15) / 225).max() < 1e-9 and r5[1].max() > bound(np.ones(5)))
    # look for other balances, with equal and with different masses
    found, least = 0, 9e9
    for trial in range(400):
        n = int(rng.integers(3, 9))
        m = rng.uniform(0.3, 1, n) if trial % 2 else np.ones(n)
        Q, there = units(n), False
        for _ in range(60):
            G, H, Tn = pulls(Q, m)
            if np.abs(G).max() < 1e-12:
                there = True
                break
            x = -np.linalg.lstsq(H, G, rcond=1e-9)[0]
            x *= min(1, 0.3 / np.linalg.norm(x))
            Q = np.array([Q[i] + x[3 * i:3 * i + 3] @ Tn[i] for i in range(n)])
            Q /= np.linalg.norm(Q, axis=1)[:, None]
        if there and (np.abs(Q @ Q.T) - np.eye(n)).max() < 0.995:
            found += 1
            least = min(least, rates(Q, m)[1].max() / bound(m))
    ok('%d other balances of three to eight bodies, found from random places: every one of them is unstable, and the fastest change grows at least as fast as the bound says' % found, found > 300 and least > 1, 'least square of a rate over the bound %.2f' % least)
    f = lambda b, e: 4 * K((4 / (1 + b * b) - 1) / 3) + e * K(1 / math.sqrt(1 + b * b)) * math.sqrt(1 + b * b)
    b = lambda e: brentq(f, 1.5, 3.9, args=(e,), xtol=1e-14)
    ok('with a small body in the middle the four move out to (sqrt3 + 10 e/9) l in the picture, and at equal masses to sqrt15 l, where they are the five', abs((b(1e-5) - math.sqrt(3)) / 1e-5 - 10 / 9) < 1e-3 and abs(b(1.0) - math.sqrt(15)) < 1e-9)

# ------------------------------------------------------------------------------------------------------------- D


def geometry(g, x0, h=2e-3):
    """metric and Ricci tensor at x0 of the metric g(x), by central differences of the fourth order"""
    n = len(x0)
    st = ((-2, 1 / 12), (-1, -2 / 3), (1, 2 / 3), (2, -1 / 12))
    E = np.eye(n) * h
    G = g(x0)
    D = np.array([sum(c * g(x0 + k * E[a]) for k, c in st) / h for a in range(n)])
    DD = np.zeros((n, n) + G.shape)
    for a in range(n):
        DD[a, a] = (-g(x0 + 2 * E[a]) + 16 * g(x0 + E[a]) - 30 * G + 16 * g(x0 - E[a]) - g(x0 - 2 * E[a])) / (12 * h * h)
        for b in range(a):
            DD[a, b] = DD[b, a] = sum(c * d * g(x0 + k * E[a] + m * E[b]) for k, c in st for m, d in st) / h ** 2
    Gi = np.linalg.inv(G)
    low = 0.5 * (np.einsum('bdc->dbc', D) + np.einsum('cdb->dbc', D) - D)
    Gam = np.einsum('ad,dbc->abc', Gi, low)
    dlow = 0.5 * (np.einsum('ebdc->edbc', DD) + np.einsum('ecdb->edbc', DD) - DD)
    dGi = -np.einsum('ab,ebc,cd->ead', Gi, D, Gi)
    dGam = np.einsum('ead,dbc->eabc', dGi, low) + np.einsum('ad,edbc->eabc', Gi, dlow)
    Ric = np.einsum('aabc->bc', dGam) - np.einsum('caba->bc', dGam) + np.einsum('aad,dbc->bc', Gam, Gam) - np.einsum('acd,dba->bc', Gam, Gam)
    return G, Gi, Gam, Ric


def second(f, x0, Gam, h=2e-3):
    n = len(x0)
    st = ((-2, 1 / 12), (-1, -2 / 3), (1, 2 / 3), (2, -1 / 12))
    E = np.eye(n) * h
    d = np.array([sum(c * f(x0 + k * E[a]) for k, c in st) / h for a in range(n)])
    H = np.zeros((n, n))
    for a in range(n):
        H[a, a] = (-f(x0 + 2 * E[a]) + 16 * f(x0 + E[a]) - 30 * f(x0) + 16 * f(x0 - E[a]) - f(x0 - 2 * E[a])) / (12 * h * h)
        for b in range(a):
            H[a, b] = H[b, a] = sum(c * q * f(x0 + k * E[a] + m * E[b]) for k, c in st for m, q in st) / h ** 2
    return H - np.einsum('abc,a->bc', Gam, d)


def along():
    print('D. A mass that changes along its fiber')
    err = np.zeros(2)
    for _ in range(12):
        l0 = rng.uniform(0.8, 1.6)
        A = rng.normal(size=(3, 3)) * 0.4
        H0 = np.eye(3) + A @ A.T + 0.3 * (A + A.T)
        H1 = rng.normal(size=(3, 3, 3)) * 0.15
        H1 = H1 + H1.transpose(0, 2, 1)
        H2 = rng.normal(size=(3, 3, 3, 3)) * 0.15
        H2 = H2 + H2.transpose(0, 1, 3, 2)
        n0, n1, n2 = rng.uniform(0.7, 1.4), rng.normal(size=3) * 0.3, rng.normal(size=(3, 3)) * 0.3
        c0, c1 = rng.normal() * 0.3, rng.normal(size=3) * 0.3
        N0 = lambda x: n0 + n1 @ x + x @ n2 @ x
        cc = lambda x: c0 + c1 @ x
        h0 = lambda x: H0 + np.einsum('k,kij->ij', x, H1) + np.einsum('k,l,klij->ij', x, x, H2)
        gap = lambda y: N0(y[1:]) + cc(y[1:]) * math.log(y[0] / l0)                   # the gap N; every leaf bends evenly, K_ij = h_ij/l

        def g4(y):
            L = math.log(y[0] / l0)
            M = np.zeros((4, 4))
            M[0, 0] = gap(y) ** 2
            M[1:, 1:] = h0(y[1:]) * math.exp(2 * (N0(y[1:]) * L + 0.5 * cc(y[1:]) * L * L))
            return M

        def state(l):                                                                   # what Einstein's equations ask for: mass and tension
            y = np.r_[l, np.zeros(3)]
            G4, Gi, _, R4 = geometry(g4, y)
            S4, N, h3 = np.sum(Gi * R4), gap(y), G4[1:, 1:]
            rho = -(R4[0, 0] / N ** 2 - S4 / 2) / (8 * math.pi)
            S = (R4[1:, 1:] - S4 / 2 * h3) / (8 * math.pi)
            sq = math.sqrt(np.linalg.det(h3))
            return rho * sq, np.sum(np.linalg.inv(h3) * S), h3, N, sq
        m, S, h3, N, sq = state(l0)
        d = 1e-2
        dm = (-state(l0 * math.exp(2 * d))[0] + 8 * state(l0 * math.exp(d))[0] - 8 * state(l0 * math.exp(-d))[0] + state(l0 * math.exp(-2 * d))[0]) / (12 * d)
        Gam3 = geometry(h0, np.zeros(3))[2]
        lap = np.sum(np.linalg.inv(h3) * second(N0, np.zeros(3), Gam3))
        err = np.maximum(err, [abs(dm + N * sq * S), abs(sq * lap - (4 * math.pi * (N * m - dm) + 3 * (1 - N) * sq / l0 ** 2))])
    ok('leaves of any shape that bend evenly: if the mass m of a fiber changes with l, dm/d ln l = -N times the tension', err[0] < 1e-6, 'largest error %.0e' % err[0])
    ok('and Lap N = 4 pi (N m - dm/d ln l) + 3 (1 - N)/l^2, with m the mass on the unit of the leaf: the pull comes from N m - dm/d ln l', err[1] < 1e-5, 'largest error %.0e' % err[1])
    f = lambda t: math.exp(-t * t) + 0.5 * math.exp(-4 * (t - 1.5) ** 2)
    df = lambda t: -2 * t * math.exp(-t * t) - 4 * (t - 1.5) * math.exp(-4 * (t - 1.5) ** 2)
    ok('over all leaves only the mass summed along the fiber and its two ends are left (weak fields)', max(abs(quad(lambda t: f(t) - df(t), a, b)[0] - (quad(f, a, b)[0] - f(b) + f(a))) for a, b in ((-2, 1), (0, 1), (-1, 2.5))) < 1e-10)

# ------------------------------------------------------------------------------------------------------------- E


def leaves():
    print("E. The leaves of one body, Schwarzschild's four-space")
    txt, fine = [], True
    for L in (10.0, 20.0, 100.0, 1000.0):                                              # the size of the leaf in units of the mass
        a1, a2 = sorted(x.real for x in np.roots([1 / L ** 2, 0, -1, 2]) if abs(x.imag) < 1e-9 and x.real > 0)
        rh = lambda s, y: [y[1], 1 / y[0] ** 2 - y[0] / L ** 2, y[3], 3 * (1 - y[2]) / L ** 2 - 2 * y[1] / y[0] * y[3]]
        zero, turn = (lambda s, y: y[2]), (lambda s, y: y[1])
        turn.terminal, turn.direction = True, 1
        s = solve_ivp(rh, [0, 10 * L], [a2, 0, (a2 - 2) / (a2 - 3), 0], rtol=1e-11, atol=1e-13, events=[zero, turn], max_step=L / 50)
        r0 = s.y_events[0][0, 0]
        fine &= abs(s.y[2, -1] - (a1 - 2) / (a1 - 3)) < 1e-6 and 2 < r0 < 2.2
        txt.append('l = %g: %.5f' % (L, r0))
    ok('the gap between the leaves is positive down to just outside the Schwarzschild radius 2 G m/c^2 and turns its sign there', fine, 'in units of G m/c^2, ' + ', '.join(txt))


if __name__ == '__main__':
    newton()
    tides()
    rest()
    along()
    leaves()
    print('%d of %d checks hold' % (good, all_))
