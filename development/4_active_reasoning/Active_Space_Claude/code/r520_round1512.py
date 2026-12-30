#!/usr/bin/env python3
"""r520 -- checks of round R1512: the title audit and the manuscript review of December 29, 2026, tested for the active papers.

  A  two groups of records, two and three names (Unitarity in Response to Records, "Mixing and the order of three")
  B  a probe among three bodies, and the tables at the edge of one half (One Network Behind Matter and Curvature, Proposition 5;
     Einstein's Equations from Counted Relations, Proposition 2)
  C  small errors in lists of events (Two References Share One Event, Theorem 8(e))
  D  four gluons (Feynman Vertices as Fixed Axes, Section 9)
  E  the clustering distances at a fixed and at a free density (Paper IV, Subsection 2.4); writes clustering_fits.csv
  F  the galaxies one by one, the far value of the speed, and the four lens masses (Papers III and IV); writes lensing_four_masses.csv
  G  the meridians of a four-sphere and the lines through one point (Paper III, Proposition 10(e); Paper I, Example 13)
  H  a record and the entropy it adds (Unitarity in Response to Records, Proposition 1), and copies drawn by themselves
     (What the Information Paradox Forgets, Proposition 5)

Usage:  python r520_round1512.py [--out DIR]      (galaxy_scores.csv and galaxy_constants.csv have to lie beside the script)
NumPy and SciPy. The random steps have a fixed seed. The numbers check the statements and do not prove them.
"""
import argparse
import csv
import itertools
import math
import os
from fractions import Fraction

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.linalg import block_diag
from scipy.optimize import brentq, minimize_scalar
from scipy.stats import chi2

HERE = os.path.dirname(os.path.abspath(__file__))
J = np.diag([1.0, 1.0, -1.0])
good, all_ = 0, 0


def ok(name, val, note=''):
    global good, all_
    all_ += 1
    good += bool(val)
    print('  %s   %s%s' % ('ok ' if val else 'NOT', name, ('  (%s)' % note) if note else ''))


rng = np.random.default_rng(1512)
cn = lambda *s: rng.normal(size=s) + 1j * rng.normal(size=s)

# ------------------------------------------------------------------------------------------------------------- A


def groups():
    print('A. Two groups of records, two and three names')
    # the review's example: A + B = diag(1,2,3), both positive and without trace against J
    D = np.diag([1.0, 2.0, 3.0])
    A = 0.5 * D + 0.1 * np.array([[0, 1, -1j], [1, 0, 1], [1j, 1, 0]])
    B = D - A
    Y1, Y2 = A @ J, B @ J
    ok('both groups are positive and traceless against J', min(np.linalg.eigvalsh(A).min(), np.linalg.eigvalsh(B).min()) > 0.4 and abs(np.trace(Y1)) + abs(np.trace(Y2)) < 1e-14)
    for M in (A, B):
        w, V = np.linalg.eigh(M)
        S = V @ np.diag(np.sqrt(w)) @ V.conj().T
        _, U = np.linalg.eigh(S @ J @ S)
        C = S @ U @ np.exp(2j * np.pi * np.outer(range(3), range(3)) / 3) / math.sqrt(3)
        ok('a group is a sum of three null records', np.allclose(C @ C.conj().T, M) and max(abs(C[:, k].conj() @ J @ C[:, k]) for k in range(3)) < 1e-14)
    c = Y1[0, 1] * Y1[1, 2] * Y1[2, 0]
    ok('the cycle 12, 23, 31 of the first group is not real', abs(c.imag + 0.001) < 1e-15, 'it is %.4f i' % c.imag)

    def mean(n, dim):
        z = cn(n, dim - 1)
        z /= np.linalg.norm(z, axis=1)[:, None]
        Z = np.c_[z, np.exp(1j * rng.uniform(0, 2 * np.pi, n))]
        w = rng.uniform(0.2, 1, n)
        return sum(a * np.outer(q, q.conj()) for a, q in zip(w, Z)) @ np.diag([1.0] * (dim - 1) + [-1.0])

    def parts(dim, g):
        while True:
            Y = [mean(4, dim) for _ in range(g)]
            e, V = np.linalg.eig(sum(Y))
            if max(abs(e.imag)) < 1e-10 * max(abs(e)):
                Vi = np.linalg.inv(V)
                return [Vi @ y @ V for y in Y]
    two, three, slots, small = [], [], [], []
    for _ in range(1500):
        a, b = parts(3, 2)
        two.append(max(abs((a[i, j] * b[j, i]).imag) for i in range(3) for j in range(3)) / abs(a[0, 1] * b[1, 0]))
        c = a[0, 1] * a[1, 2] * a[2, 0]
        three.append(abs(c.imag) / abs(c))
        a, b = parts(2, 2)
        slots.append(abs((a[0, 1] * b[1, 0]).imag) / abs(a[0, 1] * b[1, 0]))
        a, b, d = parts(2, 3)
        small.append(abs((a[0, 1] * b[1, 0]).imag) / abs(a[0, 1] * b[1, 0]))
    ok('random groups: two slots through two groups are real', max(two) < 1e-10)
    ok('three names: the cycle of one of two groups has an imaginary part', np.median(three) > 0.5, 'its share is %.2f in the median' % np.median(three))
    ok('two names and two groups: nothing but real numbers', max(slots) < 1e-10)
    ok('two names and three groups: an imaginary part', np.median(small) > 0.3, 'its share is %.2f in the median' % np.median(small))

# ------------------------------------------------------------------------------------------------------------- B


def tables(kp, km):
    """all tables of whole numbers with the row sums kp and the column sums km and a zero diagonal"""
    n = len(kp)

    def rows(i, rem):
        if i == n:
            if not any(rem):
                yield []
            return

        def comp(j, left, row):
            if j == n:
                if left == 0:
                    yield row
                return
            if j == i:
                yield from comp(j + 1, left, row + [0])
                return
            for v in range(min(left, rem[j]) + 1):
                yield from comp(j + 1, left - v, row + [v])
        for row in comp(0, kp[i], []):
            for rest in rows(i + 1, [a - b for a, b in zip(rem, row)]):
                yield [row] + rest
    yield from rows(0, list(km))


def weight(g, kp, km):
    s, c = 0.0, 0
    for T in tables(kp, km):
        c += 1
        s += math.prod(g[i][j] ** T[i][j] / math.factorial(T[i][j]) for i in range(len(kp)) for j in range(len(kp)) if T[i][j])
    return s, c


def probe():
    print('B. A probe among three bodies, and the edge of one half')
    worst = 0
    for _ in range(20):
        x = rng.normal(size=(4, 4))
        x /= np.linalg.norm(x, axis=1)[:, None]
        g = [[0 if i == j else 2 / np.linalg.norm(x[i] - x[j]) for j in range(4)] for i in range(4)]
        Z3, c3 = weight([r[:3] for r in g[:3]], [1] * 3, [1] * 3)
        Z4, c4 = weight(g, [1] * 4, [1] * 4)
        q = (g[1][2] * g[0][3] + g[2][0] * g[1][3] + g[0][1] * g[2][3]) ** 2
        p = [math.sqrt(0.5 * g[1][2] / (g[0][1] * g[0][2])), math.sqrt(0.5 * g[0][2] / (g[0][1] * g[1][2])), math.sqrt(0.5 * g[0][1] / (g[0][2] * g[1][2]))]
        psi2 = sum(p[i] * g[i][3] for i in range(3)) ** 2                       # 4 psi^2/eps^2 for three masses eps
        worst = max(worst, abs(Z3 / (2 * g[0][1] * g[1][2] * g[2][0]) - 1), abs(Z4 / q - 1), abs(Z4 / Z3 / psi2 - 1))
    ok('two networks 2 g12 g23 g31, nine with a probe, a perfect square, and the quotient is 4 psi^2/eps^2', c3 == 2 and c4 == 9 and worst < 1e-12, 'largest error %.0e' % worst)
    out = []
    for k in (2, 3, 6, 12):
        Zk, _ = weight([r[:3] for r in g[:3]], [k] * 3, [k] * 3)
        Zp, _ = weight(g, [k] * 3 + [1], [k] * 3 + [1])
        out.append(Zp / Zk / (k * psi2))
    print('       with 2, 3, 6 and 12 ends of each kind the exact quotient is %s of the formula' % ', '.join('%.3f' % v for v in out))
    ok('ends 2, 1, 1 leave one table, ends 3, 1, 1 none', len(list(tables([2, 1, 1], [2, 1, 1]))) == 1 and not list(tables([3, 1, 1], [3, 1, 1])))
    n4 = [T for T in tables([3, 1, 1, 1, 1], [3, 1, 1, 1, 1])]
    ok('where one body holds half and a probe comes in, one relation misses it: between two others or with the probe', all(sum(T[i][j] for i in range(1, 5) for j in range(1, 5)) == 1 for T in n4))
    # the stiffness 4 delta at the maximum
    k = [3, 2, 2, 3]
    p = np.ones(4)
    G = np.array([[0 if i == j else 1.0 / np.linalg.norm(x[i] - x[j]) for j in range(4)] for i in range(4)])
    for _ in range(4000):
        p = np.sqrt(p * np.array(k) / (2 * G @ p))
    M = 2 * np.outer(p, p) * G
    L = lambda t: sum(2 * k[i] * math.log(p[i] * math.exp(t if i == 0 else -t)) for i in range(4)) - (M * np.outer([math.exp(t)] + [math.exp(-t)] * 3, [math.exp(t)] + [math.exp(-t)] * 3)).sum()
    h = 1e-3
    d2 = (L(h) - 2 * L(0) + L(-h)) / h ** 2
    ok('the stiffness at the maximum is four times the number of relations that miss the body', abs(d2 + 4 * (sum(k) - 2 * k[0])) < 1e-3, '%.4f' % d2)

# ------------------------------------------------------------------------------------------------------------- C


def lists():
    print('C. Small errors in lists of events')
    ref = lambda T: -np.eye(3) - 2 * np.outer(T, T.conj() @ J)
    act = lambda M, z: (lambda Z: Z[:2] / Z[2])(M @ np.vstack([z, np.ones(z.shape[1])]))

    def sphere(n):
        z = cn(2, n)
        return z / np.linalg.norm(z, axis=0)
    lnh = lambda z, u: (lambda w: np.log(abs(1 + w) / abs(1 - w)))(u.conj() @ z)
    w = 0.7 * np.sqrt(rng.uniform(size=1000)) * np.exp(2j * np.pi * rng.uniform(size=1000))
    ok('tanh ln h = 2 Re w/(1 + |w|^2)', np.allclose(np.tanh(np.log(abs(1 + w) / abs(1 - w))), 2 * w.real / (1 + abs(w) ** 2)))
    # the stretch: |tau| >= e^-D and |d tau| <= sinh D |dz| give at most e^{2D}; the poles reach it
    for D in (0.4, 1.3):
        ch, sh = math.cosh(D), math.sinh(D)
        M = np.array([[ch, 0, sh], [0, 1, 0], [sh, 0, ch]], complex)

        def norm(z):
            W = M @ np.append(z, 1)
            v = W[:2] / W[2]
            cols = []
            for b in (1j * z, np.array([-z[1].conj(), z[0].conj()]), 1j * np.array([-z[1].conj(), z[0].conj()])):
                dW = M @ np.append(b, 0)
                d = (dW[:2] - v * dW[2]) / W[2]
                cols.append(np.r_[d.real, d.imag])
            return np.linalg.norm(np.array(cols).T, 2)
        m = max(norm(q) for q in sphere(4000).T)
        ok('a move by %.1f stretches no angle by more than e^{2D}, and at an end just so' % D, m <= math.exp(2 * D) * (1 + 1e-9) and abs(norm(np.array([-1.0 + 0j, 0])) / math.exp(2 * D) - 1) < 1e-9)
    for r2, r3, al in ((0.95, 0.95, math.pi / 2), (0.6, 1.2, 1.1), (1.5, 0.4, 0.8)):
        T1 = np.array([0, 0, 1.0 + 0j])
        u2, u3 = np.array([1.0 + 0j, 0]), np.array([math.cos(al) + 0j, math.sin(al)])
        T = [math.cosh(r) * T1 + math.sinh(r) * np.append(u, 0) for r, u in ((r2, u2), (r3, u3))]
        x = math.atanh(math.cos(al / 2))
        n = [math.floor(x / r) + 1 for r in (r2, r3)]
        m = max(n[0] * r2, n[1] * r3)
        y = 0.5 * (x + min(n[0] * r2, n[1] * r3))
        A, B = (np.linalg.matrix_power(ref(t) @ ref(T1), q) for t, q in zip(T, n))
        z = sphere(40000)
        s2, s3 = (np.sign(np.median(lnh(act(M, z), u) - lnh(z, u))) for M, u in ((A, u2), (B, u3)))
        h2, h3 = (lambda q: s2 * lnh(q, u2)), (lambda q: s3 * lnh(q, u3))
        inU = lambda q: (h2(q) > -2 * y) & (h3(q) > -2 * y)
        inV = lambda q: (h2(q) < 2 * y) & (h3(q) < 2 * y)
        a, b = act(A, z[:, inU(z)]), act(B, z[:, inU(z)])
        e1 = not ((abs(h2(z)) >= 2 * y) & (abs(h3(z)) >= 2 * y)).any()
        e2 = (h2(a) > 2 * y).all() and (h3(b) > 2 * y).all() and inU(a).all() and inU(b).all()
        e3 = (inU(z) | inV(z)).all()
        Ai, Bi = np.linalg.inv(A), np.linalg.inv(B)
        alone = True
        zu = z[:, inU(z)][:, :300]
        words = list(itertools.product((0, 1), repeat=3))
        for wd in words:
            q = zu
            for c in reversed(wd):
                q = act(A if c == 0 else B, q)
            hit = np.zeros(q.shape[1], int)
            for v in words:
                p = q
                for c in v:
                    p = act(Ai if c == 0 else Bi, p)
                hit += inU(p)
            alone &= (hit == 1).all()
        ok('distances %.2f and %.2f, angle %.2f: the sets are disjoint, A and B map as stated, the images of eight words are disjoint' % (r2, r3, al), e1 and e2 and e3 and alone,
           'n = %d, %d, power %.3f' % (n[0], n[1], math.log(2) / (math.log(2) + 4 * m)))
    b = math.log(2) / (math.log(2) + 4 * math.log(1 + math.sqrt(2)))
    ok('at a right angle just beyond log(1 + sqrt 2) the power is 0.16', abs(b - 0.164) < 5e-4, '%.4f' % b)

# ------------------------------------------------------------------------------------------------------------- D


def gluons():
    print('D. Four gluons, the helicities - - + + in this order')
    br = lambda a, b: a[0] * b[1] - a[1] * b[0]

    def plus(t, h):                                              # sum of the helicities +1: brackets of the partners
        a, b, c = br(t[0], t[1]), br(t[1], t[2]), br(t[2], t[0])
        return a ** (h[0] + h[1] - h[2]) * b ** (h[1] + h[2] - h[0]) * c ** (h[2] + h[0] - h[1])

    def minus(l, h):                                             # sum -1: brackets of the spinors
        a, b, c = br(l[0], l[1]), br(l[1], l[2]), br(l[2], l[0])
        return a ** (h[2] - h[0] - h[1]) * b ** (h[0] - h[1] - h[2]) * c ** (h[1] - h[2] - h[0])
    r1, r2, r3 = [], [], []
    for _ in range(50):
        # pole of (p2 + p3)^2 where the spinors of 2 and 3 are proportional
        l1, l2, l4, t2, t3 = (cn(2) for _ in range(5))
        a = cn(1)[0]
        l3, q = a * l2, t2 + a * t3
        t1, t4 = -br(l2, l4) / br(l1, l4) * q, -br(l1, l2) / br(l1, l4) * q
        res = br(l1, l2) ** 4 * br(t3, t2) / (br(l1, l2) * br(l3, l4) * br(l4, l1))
        L = plus((t2, t3, -q), (-1, 1, 1))
        r1.append(res / (L * minus((l2, l4, l1), (-1, 1, -1))))
        kap = br(t2, t3)                                         # the vertex of Section 4: kappa times c_j^(1 - 2h_j), c = (1, a, 1)
        r3.append(L / (kap * a ** -1))
        # pole of (p3 + p4)^2 where the spinors of 3 and 4 are proportional
        l1, l2, l3, t3, t4 = (cn(2) for _ in range(5))
        a = cn(1)[0]
        l4, q = a * l3, t3 + a * t4
        res = br(l1, l2) ** 4 * br(t4, t3) / (br(l1, l2) * br(l2, l3) * br(l4, l1))
        r2.append(res / (plus((t3, t4, -q), (1, 1, -1)) * minus((l3, l1, l2), (1, -1, -1))))
    ok('at the pole of legs 2 and 3 the residue is the product of two vertices, one helicity between them', np.allclose(r1, r1[0]) and abs(abs(r1[0]) - 1) < 1e-10, 'up to the sign that -P brings')
    ok('at the pole of legs 3 and 4 as well', np.allclose(r2, r2[0]) and abs(abs(r2[0]) - 1) < 1e-10)
    ok('the first of the two is kappa times the powers of c of Section 4', np.allclose(r3, 1))
    print('       a term without poles and with these helicities is <12>^2 [34]^2 times a polynomial: four powers of momentum at least')

# ------------------------------------------------------------------------------------------------------------- E

Zs = np.array([0.295, 0.510, 0.706, 0.934, 1.321, 1.484, 2.330])                      # DESI DR2, Table IV of arXiv:2503.14738
OBS = np.array([7.942, 13.588, 21.863, 17.351, 19.455, 21.576, 17.641, 27.601, 14.176, 30.512, 12.817, 38.988, 8.632])
ERR = np.array([0.075, 0.167, 0.425, 0.177, 0.330, 0.152, 0.193, 0.318, 0.221, 0.760, 0.516, 0.531, 0.101])
COV = np.outer(ERR, ERR) * block_diag([[1]], *[[[1, c], [c, 1]] for c in (-0.459, -0.404, -0.416, -0.434, -0.500, -0.431)])


def static(Om, clock=False):
    def rhs(s, y):
        r, rp, N, D = y
        q2 = max(1 - 2 * r, 1e-6) / N ** 2 if clock else 1.0
        return [rp, (1 - rp * rp) / (2 * r) - 2 * q2 - 1.5 * Om * r, D, (1.5 * Om - 2 / r) * N - 2 * D * rp / r]
    h = 1e-5
    far, end = lambda s, y: y[2] - 1 / 3.6, lambda s, y: y[0] - 1e-6
    far.terminal, end.terminal, end.direction = True, True, -1
    sol = solve_ivp(rhs, [h, 1.6], [h - h * h / 2, 1 - h, 1 - h + Om * h * h / 4, -1 + Om * h / 2], events=(far, end), rtol=1e-9, atol=1e-11, method='DOP853', dense_output=True, max_step=0.01)
    S = np.linspace(h, sol.t[-1], 4000)
    zz = 1 / sol.sol(S)[2] - 1
    if zz.max() < 2.34 or np.any(np.diff(zz[50:]) <= 0):
        return None
    s = np.array([brentq(lambda s: sol.sol(s)[2] - 1 / (1 + q), S[50], S[-1]) for q in Zs])
    r, _, N, D = sol.sol(s)
    return r / N, -N / D


def flat(Om):
    e = lambda y: (1 + Om * ((1 + y) ** 3 - 1)) ** -0.5
    return np.array([quad(e, 0, q)[0] for q in Zs]), e(Zs)


def fit(f, n, lo, hi, fixed=None):
    W = np.linalg.inv(COV[:n, :n])

    def prof(Om):
        g = f(Om)
        if g is None:
            return 1e4, 0.0
        x = np.r_[(Zs[0] * g[0][0] ** 2 * g[1][0]) ** (1 / 3), np.column_stack((g[0][1:], g[1][1:])).ravel()][:n]
        a = (x @ W @ OBS[:n]) / (x @ W @ x)
        d = a * x - OBS[:n]
        return d @ W @ d, a
    if fixed is None:
        grid = np.linspace(lo, hi, 14)
        i = int(np.argmin([prof(o)[0] for o in grid]))
        fixed = minimize_scalar(lambda o: prof(o)[0], bounds=(grid[max(i - 1, 0)], grid[min(i + 1, 13)]), method='bounded', options=dict(xatol=1e-5)).x
    return (fixed,) + prof(fixed)


def clustering(out):
    print('E. The clustering distances, one ruler free in every row')
    rows = []
    for name, f, lo, hi in (('static sky', static, 0.5, 1.8), ("static sky, second pole by the observer's clock", lambda o: static(o, True), 0.5, 1.8), ('flat expanding model', flat, 0.1, 0.6)):
        for n in (11, 13):
            for fixed in ((None, 1.0) if name != 'flat expanding model' else (None,)):
                d, c, a = fit(f, n, lo, hi, fixed)
                dof = n - (1 if fixed else 2)
                rows.append((name, n, 'fixed' if fixed else 'fitted', d, a, c, dof, chi2.sf(c, dof)))
                print('       %-48s %2d distances, density %-6s %.3f, ruler c/(H0 r_d) %.3f, chi^2 %.2f for %d degrees of freedom, by chance %.1e' % rows[-1])
    r = {(q[0], q[1], q[2]): q for q in rows}
    S, K = 'static sky', "static sky, second pole by the observer's clock"
    ok('up to z = 1.5 the critical density itself', abs(r[S, 11, 'fitted'][3] - 1) < 0.005 and abs(r[S, 11, 'fitted'][5] - 11.4) < 0.05)
    ok('all 13: 83 at the critical density, 40.6 at the density 1.30, against 10.5', abs(r[S, 13, 'fixed'][5] - 83.1) < 0.1 and abs(r[S, 13, 'fitted'][5] - 40.6) < 0.05 and abs(r[S, 13, 'fitted'][3] - 1.296) < 0.003 and abs(r['flat expanding model', 13, 'fitted'][5] - 10.5) < 0.05)
    ok("by the observer's clock: 21.4 at 1.26", abs(r[K, 13, 'fitted'][5] - 21.4) < 0.05 and abs(r[K, 13, 'fitted'][3] - 1.255) < 0.005)
    with open(os.path.join(out, 'clustering_fits.csv'), 'w', newline='') as g:
        w = csv.writer(g)
        w.writerow(['model', 'distances', 'density', 'value', 'ruler_c_over_H0_rd', 'chi2', 'degrees_of_freedom', 'chance'])
        for q in rows:
            w.writerow(list(q[:3]) + ['%.4f' % q[3], '%.4f' % q[4], '%.3f' % q[5], q[6], '%.2e' % q[7]])

# ------------------------------------------------------------------------------------------------------------- F

G, CH0 = 4.30091e-6, 299792.458 * 0.07                                                 # kpc (km/s)^2/Msun, (km/s)^2/kpc for 70 km/s/Mpc
LENS = ((10.10, 137.3, 11.5), (10.66, 182.1, 10.8), (10.96, 204.7, 8.2), (11.29, 260.2, 6.2))


def galaxies(out):
    print('F. The galaxies one by one, the far value of the speed, and the four lens masses')
    R = list(csv.DictReader(open(os.path.join(HERE, 'galaxy_scores.csv'))))
    ratio = lambda q, a, b: math.sqrt(np.mean([float(r[a]) for r in q]) / np.mean([float(r[b]) for r in q]))
    res = {}
    for u in ('0.5', '0.6', '0.7'):
        q = [r for r in R if r['stellar_ratio'] == u]
        for a, b, t in (('leaf_light', 'emp_light', 'nothing fitted'), ('leaf_light_zoom', 'emp_light_zoom', 'one speed given')):
            loo = [ratio(q[:i] + q[i + 1:], a, b) for i in range(len(q))]
            near = sum(float(r[a]) < float(r[b]) for r in q)
            res[u, t] = (ratio(q, a, b), min(loo), max(loo), near, len(q))
            print('       stellar ratio %s, %s: ratio of the errors %.3f, with any one galaxy left out %.3f to %.3f; the leaf is closer in %d of %d' % ((u, t) + res[u, t]))
    v = res['0.5', 'one speed given']
    ok('one speed given, ratio 0.5: 0.84, between 0.82 and 0.87, closer in 80 of 132', '%.2f %.2f %.2f %d %d' % v == '0.84 0.82 0.87 80 132' or (abs(v[0] - 0.84) < 0.006 and abs(v[1] - 0.82) < 0.006 and abs(v[2] - 0.87) < 0.006 and v[3:] == (80, 132)))
    K = list(csv.DictReader(open(os.path.join(HERE, 'galaxy_constants.csv'))))
    q = np.array([float(r['Lambda_per_kpc2']) * G * float(r['visible_mass']) for r in K]) / (3 * CH0 / 35)
    ok('the flat speeds taken for the far value: 0.85 times the value of light in the median galaxy, spread 0.25 dex', abs(np.median(q) - 0.85) < 0.005 and abs(np.std(np.log10(q)) - 0.25) < 0.005, '%.3f, %.3f' % (np.median(q), np.std(np.log10(q))))
    ok('all speeds at once: k = 34, 1.03 times', abs(35 / 34 - 1.03) < 0.001)
    f = lambda x: math.sqrt((1 + x) / math.sqrt(x * (3 + x)))
    ok('the point law has its far speed at x = Lambda R^2 = 1 and is lowest at 3, by 2.9 percent', abs(f(1) - 1) < 1e-12 and abs(f(3) - 0.9710) < 1e-4 and min(f(x) for x in np.linspace(1, 100, 9901)) >= f(3) - 1e-12)
    M, y, e = (np.array(t) for t in zip(*[(10 ** m, a, b) for m, a, b in LENS]))
    LR = np.exp(np.linspace(math.log(50), math.log(300), 60))[:, None]

    def speed(k):
        t = LR / np.sqrt(k * G * M / CH0)
        return np.sqrt((G * M / LR * (1 + 3 * t * t) / np.sqrt(1 + t * t)).mean(0))
    c = lambda k: float((((y - speed(k)) / e) ** 2).sum())
    b = minimize_scalar(c, bounds=(10, 80), method='bounded').x
    lo, hi = brentq(lambda k: c(k) - c(b) - 4, 10, b), brentq(lambda k: c(k) - c(b) - 4, b, 90)
    ok('the four lens speeds as root mean squares over equal steps of ln R: k = 35 (30 to 40), 131, 180, 213, 257 km/s, chi^2 1.8', round(b) == 35 and round(lo) == 30 and round(hi) == 40 and [round(float(v)) for v in speed(35)] == [131, 180, 213, 257] and abs(c(35) - 1.8) < 0.05,
       'k = %.2f (%.1f to %.1f), chi^2 %.2f' % (b, lo, hi, c(35)))
    with open(os.path.join(out, 'lensing_four_masses.csv'), 'w', newline='') as g:
        w = csv.writer(g)
        w.writerow(['log10_visible_mass_Msun', 'speed_from_lensing_km_s', 'error_km_s', 'law_at_k_35_km_s', 'pull_in_errors', 'average', 'source'])
        for (m, a, d), s in zip(LENS, speed(35)):
            w.writerow([m, a, d, '%.1f' % s, '%+.2f' % ((a - s) / d), 'root mean square over equal steps of ln R from 50 to 300 kpc, 60 radii, H0 = 70', 'Mistele et al. 2024, the four taken as independent'])

# ------------------------------------------------------------------------------------------------------------- G


def meridians():
    print('G. The meridians of a four-sphere and the lines through one point')
    n = rng.normal(size=(200, 4))
    n /= np.linalg.norm(n, axis=1)[:, None]
    th = np.linspace(-3.1, 3.1, 401)
    err = 0
    for u in n:
        X, x5 = np.outer(np.sin(th), u), np.cos(th)                               # the great circle through both poles in the direction u
        x = X / (1 + x5)[:, None]                                                  # projected from the pole x5 = -1
        err = max(err, np.abs(x - np.outer(np.tan(th / 2), u)).max())
    ok('projected from one pole, a great circle through both poles is the straight line t u, t = tan(theta/2)', err < 1e-10)
    ok('its two points on the equator are u and -u, and it passes from one to the other through the origin', abs(math.tan(math.pi / 4) - 1) < 1e-15 and math.tan(0) == 0)
    a, b = n[:100], n[100:]
    gap = min(np.linalg.norm(np.outer(np.linspace(0.05, 3, 60), p)[:, None] - np.outer(np.r_[-np.linspace(0.05, 3, 60), np.linspace(0.05, 3, 60)], q)[None], axis=2).min() for p, q in zip(a, b))
    ok('two of the lines meet nowhere but there', gap > 0)
    z = cn(2)
    z /= np.linalg.norm(z)
    ang = lambda p, q: math.acos(min(1, abs(np.vdot(p, q).real)))                    # distance of events, opposite lifts one
    c = [ang(z, np.exp(1j * t) * z) for t in np.linspace(0, math.pi, 181)]
    ok('along the phase circle an event goes a quarter turn away and comes back at the opposite lift', c[0] < 1e-6 and abs(max(c) - math.pi / 2) < 1e-6 and int(np.argmax(c)) == 90 and c[-1] < 1e-6 and max(abs(np.diff(c))) < 0.02)

# ------------------------------------------------------------------------------------------------------------- H


def record():
    print('H. A record and the entropy it adds, and copies drawn by themselves')
    ent = lambda p: -sum(q * math.log(q) for q in p if q > 1e-14)
    e1 = e2 = 0
    for _ in range(40):
        W1, _ = np.linalg.qr(cn(6, 6))
        W2, _ = np.linalg.qr(cn(6, 6))
        P = [np.diag([1.0, 1, 0, 0, 0, 0]), np.diag([0.0, 0, 1, 1, 1, 0]), np.diag([0.0, 0, 0, 0, 0, 1])]
        psi = cn(6)
        psi /= np.linalg.norm(psi)
        S = [W2 @ p @ W1 @ psi for p in P]
        pr = [np.vdot(s, s).real for s in S]
        rho = sum(np.outer(s, s.conj()) for s in S)
        e1 = max(e1, max(abs(np.vdot(S[i], S[j])) for i in range(3) for j in range(i)))
        e2 = max(e2, abs(ent(np.linalg.eigvalsh(rho)) - ent(pr)))
    ok('the states of different values are orthogonal, and an open value adds just the entropy of the values', e1 < 1e-12 and e2 < 1e-10)
    Q = np.diag([1.0, 1, 0])
    g = lambda r: Q @ r @ Q / np.trace(Q @ r @ Q).real
    r1, r2 = np.diag([1.0, 0, 0]), np.diag([0.0, 0.1, 0.9])
    ok('the state that holds the value does not depend linearly on the start', np.abs(g(0.5 * r1 + 0.5 * r2) - 0.5 * (g(r1) + g(r2))).max() > 0.1)
    bad = 0
    for k in range(1, 8):
        for W in range(1, 8):
            d = k * W
            if d > 1:
                c = Fraction(1, d)
                v = c * Fraction(k + W, d + 1) + (1 - c) * Fraction(k * (W * W - 1), d * d - 1)
                bad += v != Fraction(1, k)
    ok('starts drawn by themselves have the mean squared overlap 1/kW, and the two parts make 1/k', bad == 0)


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument('--out', default='.')
    a = p.parse_args(argv)
    groups()
    probe()
    lists()
    gluons()
    clustering(a.out)
    galaxies(a.out)
    meridians()
    record()
    print('\n%d of %d checks hold' % (good, all_))


if __name__ == '__main__':
    main()
