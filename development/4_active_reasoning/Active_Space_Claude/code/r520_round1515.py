#!/usr/bin/env python3
"""r520_round1515.py   (December 30, 2026)

Checks for what R1515 adds to Papers II and III, to the paper on records and to the network paper.

A  The frames of a closed leaf (Paper II, "A shell alone"): the law for the turning of the frames, read from the
   curvature of the full metric; a shell alone; two shells and the empty space between them; the dragging of
   Brill and Cohen as the flat case; a medium with a flow of its own.
B  Two groups of records (paper on records): where the selected reference lies, how well records tell the two
   apart, and the same sum for marks on a shell and on a second body.
C  The phase of four alternatives is the weight times an area (Paper II).
D  Inside a hole: the line of references and the longest stay (Paper II).
E  The second charge of a family, the two hands, and the anomalies (Paper II).
F  Two sums of the same three records (paper on records).
G  One record and the law of the distance; the link and the correlation of a quantum (network paper).
H  The second density once more (Paper III), and the tides of a leaf summed.
I  Two constants of a test at short distance (ChatGPT's; not in the papers).

Needs NumPy and SciPy, and r520_round1514.py in the same folder (for the curvature of a metric). Under a minute.
"""
import importlib.util
import math
import os

import numpy as np
from scipy.integrate import dblquad, quad, solve_bvp
from scipy.linalg import expm
from scipy.optimize import brentq, minimize, minimize_scalar
from scipy.special import beta as Beta
from scipy.special import gamma as Gamma

rng = np.random.default_rng(1515)
good = all_ = 0


def ok(name, val, note=''):
    global good, all_
    all_ += 1
    good += bool(val)
    print(('  ok    ' if val else '  FAILS ') + name + ('  [' + note + ']' if note else ''))


# ------------------------------------------------------------------------------------------------------------- A
F3p = lambda c: -np.cos(c) * (1 + 2 * np.sin(c) ** 2) / np.sin(c) ** 2          # the derivative of F3 = cos(2 chi)/sin(chi)
Wf = lambda c: 1 / np.tan(c) ** 3 + 3 / np.tan(c)                                # cot^3 + 3 cot


def shells(sh, wid, guess):
    """the rate w(chi) of the frames for thin shells (place, G M/(l c^2), rate), each a bell of the width wid"""
    def rhs(c, y):
        s = 0
        for a, mu, Om in sh:
            s = s + 4 * mu * np.exp(-(c - a) ** 2 / (2 * wid ** 2)) / (wid * math.sqrt(2 * math.pi)) / np.sin(c) ** 2 * (y[0] - Om)
        return np.vstack([y[1] / np.sin(c) ** 4, s * np.sin(c) ** 4])
    x = np.unique(np.r_[np.linspace(1e-3, np.pi / 2, 3000), *[np.linspace(a - 7 * wid, a + 7 * wid, 1500) for a, _, _ in sh]])
    x = x[(x > 0) & (x <= np.pi / 2)]
    return solve_bvp(rhs, lambda ya, yb: np.array([ya[1], yb[1]]), x, np.vstack([np.full_like(x, guess), np.zeros_like(x)]), tol=1e-10, max_nodes=800000)


def frames():
    print('A. The frames of a closed leaf (l = G = c = 1)')
    here = os.path.dirname(os.path.abspath(__file__))
    spec = importlib.util.spec_from_file_location('r1514', os.path.join(here, 'r520_round1514.py'))
    r14 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(r14)
    chi_of = lambda y: 2 * math.atan(np.linalg.norm(y))                         # stereographic coordinates y of the unit three-sphere
    c2, c4 = rng.normal(size=2)
    om = lambda c: 0.3 + c2 * math.cos(c) + 0.5 * c4 * math.cos(2 * c) + 0.2 * math.sin(c) ** 2
    d1 = lambda c: -c2 * math.sin(c) - c4 * math.sin(2 * c) + 0.2 * math.sin(2 * c)
    d2 = lambda c: -c2 * math.cos(c) - 2 * c4 * math.cos(2 * c) + 0.4 * math.cos(2 * c)
    rad = lambda c: 4 * d1(c) / math.tan(c) + d2(c)                              # (sin^4 w')'/sin^4

    def g(x):                                                                   # a leaf at rest whose frames turn at w(chi): the shift is -w times the turn
        y = x[1:]
        h = 4 * np.eye(3) / (1 + y @ y) ** 2
        be = -om(chi_of(y)) * np.array([-y[1], y[0], 0.0])
        G = np.zeros((4, 4))
        G[1:, 1:] = h
        G[0, 1:] = G[1:, 0] = h @ be
        G[0, 0] = -1 + be @ h @ be
        return G
    worst = 0
    for _ in range(6):
        y = rng.normal(size=3) * 0.5
        G, Gi, _, Ric = r14.geometry(g, np.r_[0.0, y], h=2e-3)
        h3 = G[1:, 1:]
        n = np.r_[1.0, -np.linalg.solve(h3, G[0, 1:])]                          # the unit normal of the leaves
        E = np.array([n @ Ric[:, 1 + i] for i in range(3)])
        want = 0.5 * rad(chi_of(y)) * (h3 @ np.array([-y[1], y[0], 0.0]))
        worst = max(worst, np.abs(E - want).max() / np.abs(want).max())
    ok("the Ricci tensor between the normal and the leaf is (1/2) (sin^4 w')'/sin^4 times the turn", worst < 1e-6, 'largest relative difference %.0e at six places' % worst)
    cs = np.array([0.2, 0.7, 1.3])
    ok("cot^3 + 3 cot = -F3'/sin = 1/R^3 + 3/R with R = tan(chi)", np.allclose(Wf(cs), -F3p(cs) / np.sin(cs)) and np.allclose(Wf(cs), 1 / np.tan(cs) ** 3 + 3 / np.tan(cs)))
    out = []
    for mu in (1e-1, 1e-3):
        s = shells([(0.4, mu, 1.0)], 0.012, 0.3)
        v = s.sol(np.linspace(0.01, 1.57, 60))[0]
        out.append(np.abs(v - 1).max())
    ok('a shell alone takes the frames with it altogether, heavy or light (the search starts from 0.3 of its rate)', max(out) < 1e-6, 'largest departure from its rate %.0e' % max(out))

    def series(a, mua, Oa, b, mub, Ob):                                         # two thin shells, moments (2/3) M sin^2
        Ia, Ib, Iab = 2 / 3 * mua * np.sin(a) ** 2, 2 / 3 * mub * np.sin(b) ** 2, 1 / (2 * (Wf(a) - Wf(b)))
        J = (Oa - Ob) / (1 / Ia + 1 / Iab + 1 / Ib)
        return Oa - J / Ia, Ob + J / Ib
    fine, txt = True, []
    for sh in (((0.3, 2e-2, 1.0), (1.1, 5e-2, 0.0)), ((0.8, 0.1, -0.5), (1.2, 0.02, 1.0))):
        p = series(*sh[0], *sh[1])
        err = []
        for wid in (0.012, 0.004):
            s = shells(sh, wid, 0.0)
            err.append(np.array([s.sol(sh[0][0] / 3)[0] - p[0], s.sol((sh[1][0] + np.pi / 2) / 2)[0] - p[1]]))
        thin = err[1] - (err[0] - err[1]) / 2                                   # a bell of no width: the difference falls with the width
        fine &= np.abs(thin).max() < 1e-4 and np.abs(err[1]).max() < 0.4 * np.abs(err[0]).max()
        txt.append('%.1e, %.1e, %.0e' % (np.abs(err[0]).max(), np.abs(err[1]).max(), np.abs(thin).max()))
    ok('two shells exchange J = (Omega_a - Omega_b)/(1/I_a + 1/I_ab + 1/I_b), 1/I_ab = 2 [cot^3 + 3 cot] from b to a', fine, 'rates inside and outside against the formula, for bells of the widths 0.012 and 0.004 and carried on to no width: ' + '; '.join(txt))
    # a light shell at a small angle, a heavy one far out: Brill and Cohen, and Thirring's 4/3
    a, mu = 0.01, 1e-6
    f = (2 / 3 * mu * np.sin(a) ** 2) / (2 / 3 * mu * np.sin(a) ** 2 + 1 / (2 * Wf(a)))
    ok('inside a light shell of the radius R << l, with a heavy shell far outside, the frames turn at (4/3) G M/(R c^2) of its rate', abs(f / (4 / 3 * mu / math.tan(a)) - 1) < 1e-3, 'ratio %.6f' % (f / (4 / 3 * mu / math.tan(a))))
    tab, fine = [], True
    for C in (0.01, 0.1, 0.25, 0.4, 0.48, 0.495):                               # Brill and Cohen's shell in flat space, any compactness
        al = math.sqrt(1 - 2 * C)
        fr = 1 - 3 * al ** 2 / (1 + 2 * al)
        ah = C / 2
        Rb = brentq(lambda r: r * (1 + ah / r) ** 2 - 1, ah, 10)                 # the isotropic radius of their paper
        Is = (1 - al) * (1 + 3 * al) / (6 * al ** 2)
        fine &= abs(fr - 4 * ah * (2 * Rb - ah) / ((3 * Rb - ah) * (Rb + ah))) < 1e-12 and abs(fr - Is / (Is + 0.5)) < 1e-12
        tab.append('%.3f: %.2f%%' % (C, 100 * fr))
    ok("Brill and Cohen's fraction is I_s/(I_s + I_vac) with I_vac = c^2 R^3/(2G), in the areal radius", fine, 'G M/(R c^2): ' + ', '.join(tab) + '; with the dominant energy condition at most 32/35 = %.4f' % (1 - 3 * 0.04 / 1.4))
    # a medium with a flow: (sin^4 w')' = 4 sin^4 w
    c = np.linspace(0.3, 1.5, 7)
    e = 1e-4
    res = 0
    for fn in (lambda x: np.cos(x) / np.sin(x) ** 3, lambda x: (np.sin(x) - x * np.cos(x)) / np.sin(x) ** 3):
        q = lambda x: np.sin(x) ** 4 * (fn(x + e) - fn(x - e)) / (2 * e)
        res = max(res, np.abs((q(c + 1e-3) - q(c - 1e-3)) / 2e-3 - 4 * np.sin(c) ** 4 * fn(c)).max())
    wm = lambda x: ((1 - 2 * x / np.pi) * np.cos(x) + 2 / np.pi * np.sin(x)) / np.sin(x) ** 3
    slope = (wm(np.pi / 2 + 1e-5) - wm(np.pi / 2 - 1e-5)) / 2e-5
    tot = quad(lambda x: np.sin(x) ** 4 * wm(x), 0, np.pi / 2)[0]
    ok('in a medium with the inertia c^2/(4 pi G l^2) a spin alone has the field [(1 - 2 chi/pi) cos + (2/pi) sin]/sin^3, and the medium holds its opposite', res < 1e-5 and abs(slope) < 1e-6 and abs(tot - 0.75) < 1e-9, 'residue %.0e, slope at the equator %.0e, 4 x integral = %.6f = 3' % (res, abs(slope), 4 * tot))
    kpc, Msun, Gn, cl = 3.0857e19, 1.989e30, 6.674e-11, 2.998e8
    Mc = 3 * math.pi * cl ** 2 * 20.8 * kpc / (8 * Gn) / Msun
    frac = 3 * (2 * 2.6 * 220) / (8.5e6 * 20.8) / 220
    ok('such a medium would balance the disk of the Milky Way by turning at less than a millionth of its speed', frac < 1e-6, 'closing mass %.2e suns, moment M l^2/3, speed %.1e of 220 km/s for a disk of the scale 2.6 kpc' % (Mc, frac))


# ------------------------------------------------------------------------------------------------------------- B
def phi(a, z):
    """the map of the ball of C^2 that exchanges 0 and a, on points z of the sphere (rows)"""
    s = math.sqrt(1 - (abs(a) ** 2).sum())
    za = z @ a.conj()
    Pz = np.outer(za, a) / (abs(a) ** 2).sum()
    return (a - Pz - s * (z - Pz)) / (1 - za)[:, None]


def sphere(n):
    z = rng.normal(size=(n, 2)) + 1j * rng.normal(size=(n, 2))
    return z / np.linalg.norm(z, axis=1)[:, None]


def qfi(n, m):
    """quantum Fisher information of the angle between n marks on a shell and m on a second body, the common angle unknown"""
    N = n + m
    def psi(ph):
        v = np.array([1.0 + 0j])
        for i in range(N):
            v = np.kron(v, np.array([1, np.exp(1j * ph)]) / math.sqrt(2))
        return v
    K = 2 * N + 2
    rho = sum(np.outer(psi(2 * math.pi * k / K), psi(2 * math.pi * k / K).conj()) for k in range(K)) / K
    J = np.array([sum((i >> (N - 1 - b)) & 1 for b in range(n)) for i in range(2 ** N)], float)
    lam, U = np.linalg.eigh(rho)
    Jm = U.conj().T @ np.diag(J) @ U
    L = lam[:, None] + lam[None, :]
    return float((2 * (lam[:, None] - lam[None, :]) ** 2 / np.where(L > 1e-12, L, np.inf) * abs(Jm) ** 2).sum())


def records():
    print('B. Two groups of records')
    worst = 0
    for a in (0.1, 0.3, 0.5, 0.8):
        for d in (0.2, 1.0, 3.0):
            f = lambda x: 2 * a * math.log(math.cosh(x)) + 2 * (1 - a) * math.log(math.cosh(d - x))
            x = minimize_scalar(f, bounds=(0, d), method='bounded', options={'xatol': 1e-13}).x
            worst = max(worst, abs(a * math.tanh(x) - (1 - a) * math.tanh(d - x)))
    ok('the least of 2a ln cosh(x_a) + 2(1-a) ln cosh(x_b) lies where a tanh(x_a) = (1-a) tanh(x_b)', worst < 1e-6, 'largest miss %.0e' % worst)
    a, d = 0.3, 1e-3
    f = lambda x: 2 * a * math.log(math.cosh(x)) + 2 * (1 - a) * math.log(math.cosh(d - x))
    x = minimize_scalar(f, bounds=(0, d), method='bounded', options={'xatol': 1e-15}).x
    ok('for a small distance d the reference lies at (1-a) d from the group of the share a, and the cost is a(1-a) d^2', abs(x / ((1 - a) * d) - 1) < 1e-4 and abs(f(x) / (a * (1 - a) * d * d) - 1) < 1e-4)
    n = 200000
    za = np.array([math.tanh(0.8), 0.0])                                        # the reference of the group a, at the distance 0.8 from that of the rest
    kl = np.mean(-np.log(((1 - (abs(za) ** 2).sum()) / abs(1 - sphere(n) @ za.conj()) ** 2) ** 2))
    ok('records without a preferred direction tell a reference at the distance x apart by 4 ln cosh(x) each', abs(kl - 4 * math.log(math.cosh(0.8))) < 0.02, 'sample %.4f, formula %.4f' % (kl, 4 * math.log(math.cosh(0.8))))
    fine, txt = True, []
    for share in (0.2, 0.5):
        z = np.vstack([phi(za, sphere(int(share * n))), sphere(n - int(share * n))])
        F = lambda v: -math.log(1 - v @ v) + np.mean(np.log(abs(1 - z @ (v[:2] - 1j * v[2:])) ** 2)) if v @ v < 1 else 1e9
        v = minimize(F, np.zeros(4), method='Nelder-Mead', options={'xatol': 1e-7, 'fatol': 1e-12, 'maxiter': 4000}).x
        xb = brentq(lambda x: share * math.tanh(0.8 - x) - (1 - share) * math.tanh(x), 0, 0.8)
        fine &= abs(v[0] - math.tanh(xb)) < 0.01 and np.abs(v[1:]).max() < 0.01
        txt.append('share %.1f: %.4f, formula %.4f' % (share, v[0], math.tanh(xb)))
    ok('the reference that %d sampled records select lies where the formula says' % n, fine, '; '.join(txt))
    q = [(n_, m_, qfi(n_, m_)) for n_, m_ in ((1, 1), (2, 1), (2, 2), (3, 2), (3, 0))]
    ok('n marks on a shell and m on a second body tell their angle apart with n m/(n+m), and a shell alone with nothing', all(abs(v - n_ * m_ / (n_ + m_)) < 1e-9 for n_, m_, v in q), ', '.join('(%d,%d): %.4f' % t for t in q))


# ------------------------------------------------------------------------------------------------------------- C
def phases():
    print('C. The phase of four alternatives')
    Jm = np.diag([1, 1, -1.0])
    T = lambda z: np.array([z, 0, 1]) / math.sqrt(1 - abs(z) ** 2)
    ph = lambda k, A, B: -k * np.angle(-(A.conj() @ Jm @ B))                    # the phase of K_k = (-<A,B>)^(-k)
    kite = lambda k, E1, E2, P1, P2: ph(k, E1, P1) + ph(k, E2, P2) - ph(k, E1, P2) - ph(k, E2, P1)
    worst = 0
    for _ in range(20):
        a, b = rng.uniform(0.05, 0.95, 2)
        worst = max(worst, abs(kite(3, T(1j * b), T(-1j * b), T(a), T(-a)) + 12 * math.atan(a * b)))
    ok('two places +-a of one body and two +-ib of another: the phases of the four comparisons add up to -4k arctan(ab)', worst < 1e-12)
    k, xi, eta = 1e8, 0.7, 1.3
    d = kite(k, T(1j * eta / math.sqrt(k)), T(-1j * eta / math.sqrt(k)), T(xi / math.sqrt(k)), T(-xi / math.sqrt(k)))
    ok('for a large weight this is -4 times the product of the two displacements, an area over hbar', abs(d / (-4 * xi * eta) - 1) < 1e-6, 'ratio %.9f' % (d / (-4 * xi * eta)))
    S = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
    g = expm(0.3 * Jm @ (S - S.conj().T))                                       # a move of all references at once
    a, b = 0.6, 0.5
    pts = [T(1j * b), T(-1j * b), T(a), T(-a)]
    ok('a move of all four references together changes nothing', abs(kite(3, *pts) - kite(3, *[g @ p for p in pts])) < 1e-10 and np.allclose(g.conj().T @ Jm @ g, Jm))


# ------------------------------------------------------------------------------------------------------------- D
def hole():
    print('D. Inside a hole (G = c = 1)')
    worst = 0
    for _ in range(20):
        M, q, rho = rng.uniform(0.5, 2), rng.uniform(0, 0.99), rng.uniform(-4, 4)
        Q, dl = q * M, M * math.sqrt(1 - q * q)
        R = M + dl * math.tanh(rho)
        worst = max(worst, abs(R * R - 2 * M * R + Q * Q + dl ** 2 / math.cosh(rho) ** 2))
        r = M * (1 + math.tanh(rho))
        worst = max(worst, abs(1 - 2 * M / r + math.exp(-2 * rho)) / (1 + math.exp(-2 * rho)), abs(2 * r ** 1.5 / (3 * math.sqrt(2 * M)) - 4 * M / 3 * (1 + math.exp(-2 * rho)) ** -1.5))
    ok('between the horizons R = M + delta tanh(rho) and the pairing is -delta^2/cosh^2(rho); without charge 1 - 2M/r = -exp(-2 rho)', worst < 1e-10)
    fine, txt = True, []
    for q in (0.0, 0.5, 0.9, 0.99):
        dl = math.sqrt(1 - q * q)
        v = quad(lambda s: 1 + dl * math.sin(s), -math.pi / 2, math.pi / 2)[0]   # r dr/sqrt(-(r^2 - 2r + q^2)) with r = 1 + delta sin(s)
        u = quad(lambda r: r / math.sqrt(max(-(r * r - 2 * r + q * q), 1e-300)), 1 - dl, 1 + dl, limit=200)[0]
        fine &= abs(v - math.pi) < 1e-10 and abs(u - math.pi) < 1e-5
        txt.append('Q/M = %.2f: %.6f' % (q, u))
    ok('the longest stay between the horizons is pi M for every charge, though the line of references has no end', fine, 'in units of M: ' + ', '.join(txt))


# ------------------------------------------------------------------------------------------------------------- E
def modes(n):
    """the removal of one factor in each of n slots, as matrices on the exterior algebra"""
    a, z, e = np.array([[0, 1], [0, 0.0]]), np.diag([1, -1.0]), np.eye(2)
    out = []
    for i in range(n):
        m = np.array([[1.0]])
        for j in range(n):
            m = np.kron(m, z if j < i else (a if j == i else e))
        out.append(m)
    return out


def family():
    print('E. The second charge, the two hands and the anomalies')
    st = [(k, nr, nc) for k, mult in ((0, 1), (2, 3), (3, 1), (1, 3)) for nr in (0, 1) for nc in (0, 1) for _ in range(mult)]
    Q = np.array([k / 3 - nc for k, nr, nc in st])
    BL = np.array([2 * k / 3 - 1 for k, nr, nc in st])
    Qo = Q - BL
    T3L = np.array([(nr - nc) / 2 for k, nr, nc in st])
    T3R = np.array([(1 - nr - nc) / 2 for k, nr, nc in st])
    lep = sorted({(round(Q[i], 3), round(Qo[i], 3)) for i in range(len(st)) if st[i][0] in (0, 2)})
    ok('Q_o = Q - (B-L) has |Q| + |Q_o| = 1 on all 32 states, and Q = T3_L + T3_R + (B-L)/2', len(st) == 32 and np.allclose(abs(Q) + abs(Qo), 1) and np.allclose(Q, T3L + T3R + BL / 2), '(Q, Q_o) of a family: ' + ', '.join('(%g, %g)' % t for t in lep))
    par = [i for i in range(32) if st[i][0] in (0, 2)]
    gram = np.array([[Q[par] @ Q[par], Q[par] @ Qo[par]], [Q[par] @ Qo[par], Qo[par] @ Qo[par]]])
    ok('over the sixteen states of a family the two charges stand at 60 degrees', np.allclose(gram, 8 / 3 * np.array([[2, 1], [1, 2]])), 'traces 16/3, 8/3, 16/3')
    ar, ac = modes(2)
    N = ar.T @ ar + ac.T @ ac
    Lp, Lm, Rp, Rm = ar.T @ ac, ac.T @ ar, ac @ ar, ar.T @ ac.T
    com = lambda x, y: x @ y - y @ x
    fine = np.allclose(com(Lp, Lm), ar.T @ ar - ac.T @ ac) and np.allclose(com(Rp, Rm), np.eye(4) - N) and all(np.allclose(com(x, y), 0) for x in (Lp, Lm) for y in (Rp, Rm))
    fine &= np.allclose(com(N, Lp), 0) and np.allclose(com(N, Rp), -2 * Rp) and np.allclose(com(N, Rm), 2 * Rm)
    ok('a turn of the lifts keeps the number of factors; the turn of the other hand changes it by two', fine)
    for d, k, name in ((5, 60, 'fifth'), (3, 3, 'third')):
        a = modes(d)
        P = np.eye(2 ** d)
        for x in a:
            P = P @ (np.eye(2 ** d) - 2 * x.T @ x)
        odd = (np.eye(2 ** d) - P) / 2
        herm = lambda: (lambda s: s + s.conj().T)(rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d)))
        lift = lambda A: sum(A[i, j] * a[i].T @ a[j] for i in range(d) for j in range(d))
        A, B, C = herm(), herm(), herm()
        hA, hB, hC = [lift(X) - np.trace(X) / 2 * np.eye(2 ** d) for X in (A, B, C)]
        t = 0.7
        ch = np.trace(odd @ expm(t * hA)) - np.trace((np.eye(2 ** d) - odd) @ expm(t * hA))
        fine = abs(np.trace(odd @ lift(A)) - 2 ** (d - 2) * np.trace(A)) < 1e-9 and abs(ch - np.prod(2 * np.sinh(t * np.linalg.eigvalsh(A) / 2))) < 1e-8
        if d == 5:
            fine &= abs(np.trace(odd @ hA @ hA @ hA)) < 1e-8 and abs(np.trace(odd @ hA @ (hB @ hC + hC @ hB))) < 1e-8 and abs(np.trace(odd @ np.linalg.matrix_power(hA, 5)) - 60 * np.linalg.det(A)) < 1e-6
            ok('five slots: the trace over the left-handed states is 8 times that on the slots, and no cubic trace is left', fine, 'the characters of the two hands differ by the product of 2 sinh(t h/2), which begins with t^5 det')
        else:
            fine &= abs(np.trace(odd @ hA @ hA @ hA) - 3 * np.linalg.det(A)) < 1e-8
            ok('three slots: the same difference begins with t^3 det, the cubic', fine)
    d3 = np.array([(nr - nc) / 2 for k, nr, nc in st])
    left = np.array([(nr + nc) % 2 == 1 and k in (0, 2) for k, nr, nc in st])   # the left-handed doublets of a family
    B = np.array([1 / 3 if k == 2 else 0 for k, nr, nc in st])
    L = np.array([1 if k == 0 else 0 for k, nr, nc in st])
    ok('over the left-handed doublets (B-L) T3^2 adds up to 0 and (B+L) T3^2 to 1', abs(((B - L) * d3 ** 2)[left].sum()) < 1e-12 and abs(((B + L) * d3 ** 2)[left].sum() - 1) < 1e-12)


# ------------------------------------------------------------------------------------------------------------- F
def three():
    print('F. Two sums of the same three records')
    Jm = np.diag([1, 1, -1.0])
    worst = 0
    for it in range(200):
        V = np.zeros((3, 3), complex)
        for i in range(3):
            V[:, i] = np.r_[sphere(1)[0], 1] * (0.5 + rng.uniform()) * np.exp(1j * rng.uniform(0, 6.28))
        a, b = rng.normal(size=3), rng.normal(size=3)
        pr = np.prod([a[i] * b[j] - a[j] * b[i] for i, j in ((0, 1), (1, 2), (2, 0))])
        h = Jm
        if it % 2:                                                              # a positive form in the place of J
            S = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
            h = S @ S.conj().T + np.eye(3)
        A, B = V @ np.diag(a) @ V.conj().T @ h, V @ np.diag(b) @ V.conj().T @ h
        C = A @ B - B @ A
        G = V.conj().T @ h @ V
        c = G[0, 1] * G[1, 2] * G[2, 0]
        want = 2j * np.linalg.det(G) * c.imag * pr
        sc = abs(want) + 1e-9
        worst = max(worst, abs(np.linalg.det(C) - want) / sc, abs(np.trace(C @ C @ C) - 3 * np.linalg.det(C)) / sc)
        if not it % 2:
            worst = max(worst, abs(np.linalg.det(G) - 2 * c.real) / (abs(c) + 1e-9), abs(np.linalg.det(C) - 2j * (c * c).imag * pr) / sc)
    ok('Tr [A,B]^3 = 3 det [A,B] = 6i Im(c^2) times the product of a_i b_j - a_j b_i, c the product of the three pairings', worst < 1e-6, 'largest relative miss %.0e in 200 draws, half of them with a positive form, where det G_h Im c_h stands for Im(c^2)' % worst)


# ------------------------------------------------------------------------------------------------------------- G
def one_record():
    print('G. One record and the law of the distance; the link and the correlation')
    fine, txt = True, []
    for x in (0.1, 0.5, 0.9):                                                   # x = tanh^2 of the distance; u, the part of the direction along the record, is even on the disk
        s = math.sqrt(x)
        P = lambda r, th: (1 - x) ** 2 / abs(1 - s * r * np.exp(-1j * th)) ** 4 * r / math.pi
        i0 = dblquad(lambda th, r: P(r, th), 0, 1, 0, 2 * math.pi, epsabs=1e-10, epsrel=1e-10)[0]
        i1 = dblquad(lambda th, r: r * math.cos(th) * P(r, th), 0, 1, 0, 2 * math.pi, epsabs=1e-10, epsrel=1e-10)[0]
        fine &= abs(i0 - 1) < 1e-7 and abs(i1 - s) < 1e-7
        txt.append('%.1f: %.6f, %.6f' % (x, i0, i1 / s))
    ok('at every distance the chance of a record, averaged over the directions of the reference, is one, and its mean pull on the reference is tanh', fine, ', '.join(txt))
    Bw = 5.0
    Z = lambda B, k: math.pi ** 2 * Gamma(B + k - 2) * Gamma(B - k) / Gamma(B) ** 2
    ok('so a record of weight two leaves the law of the distance as it was and moves the mean reference by 2/K of the way', abs(Z(Bw, 2) / Z(Bw, 0) - 1) < 1e-12 and abs(Beta(3, Bw - 2) / Beta(2, Bw - 2) - 2 / Bw) < 1e-12)
    chi = np.array([0.3, 1.1, 2.5])
    link = 1 / (2 * np.sin(chi / 2))
    eps = 1e-3                                                                  # the sum over the harmonics, damped
    n = np.arange(1, 200001)
    Wsum = np.array([(n / (2 * math.pi ** 2) * np.sin(n * c) / math.sin(c) / (2 * n) * np.exp(-eps * n)).sum() for c in chi])
    ok('the correlation of a massless quantum on the leaf at one time is the square of the link over 4 pi^2', np.allclose(1 / (8 * math.pi ** 2 * (1 - np.cos(chi))), link ** 2 / (4 * math.pi ** 2)) and np.allclose(Wsum, link ** 2 / (4 * math.pi ** 2), rtol=5e-3), 'sum over harmonics with the frequencies j+1: ' + ', '.join('%.5f' % v for v in Wsum / (link ** 2 / (4 * math.pi ** 2))))
    j = np.arange(0, 6)
    ok('twice its inverse is (j+1)/l on harmonics of degree j: the outward derivative of the harmonic extension, j/l, and 1/l', np.allclose(np.sqrt(j * (j + 2) + 1), j + 1))
    # a clock that runs unevenly against the ruler, w = N/Omega: K_w - P w P between the levels n and m
    res = lambda n_, m_, jj: (n_ - m_) ** 2 / 2 - jj * (jj + 2) / 6
    ok('with clocks uneven against the rulers the square of the link stays the correlation only for a constant and a first harmonic', all(res(m_ + jj, m_, jj) == 0 for jj in (0, 1) for m_ in (1, 2, 5)) and all(abs(res(1 + jj, 1, jj) - jj * (jj - 1) / 3) < 1e-12 and res(1 + jj, 1, jj) > 0 for jj in (2, 3, 4)))


# ------------------------------------------------------------------------------------------------------------- H
def density():
    print('H. The second density, and the tides of a leaf summed')
    m2 = lambda c: math.cos(c) * (1 + 2 * math.sin(c) ** 2) - 1
    z = brentq(m2, 1.0, 1.5)
    top = minimize_scalar(lambda c: -m2(c), bounds=(0.1, 1.5), method='bounded').x
    ok('the second density has added sqrt(2) - 1 of the mass at 45 degrees, has given it back at 68.53 and stands at minus the mass at 90', abs(math.degrees(top) - 45) < 1e-3 and abs(m2(top) - (math.sqrt(2) - 1)) < 1e-9 and abs(math.degrees(z) - 68.5293) < 1e-4 and abs(m2(math.pi / 2) + 1) < 1e-12 and abs(math.cos(z) - (math.sqrt(3) - 1) / 2) < 1e-9, 'zero at %.4f degrees; the pull itself, 1 + m2, stays inward' % math.degrees(z))
    Y = {2: lambda c: 4 * np.cos(c) ** 2 - 1, 4: lambda c: np.sin(5 * c) / np.sin(c)}
    c = np.linspace(0.4, 2.6, 9)
    e = 1e-3
    lap = lambda f, x: (np.sin(x + e) ** 2 * (f(x + 2 * e) - f(x)) - np.sin(x - e) ** 2 * (f(x) - f(x - 2 * e))) / (4 * e * e) / np.sin(x) ** 2
    ok('harmonic by harmonic all that pulls is lambda/(lambda - 3) times the matter: nothing for the constant part, 8/5 for the nine quadratic forms, 8/7 next', all(np.allclose(lap(Y[j], c), -j * (j + 2) * Y[j](c), rtol=1e-4) for j in Y), 'lambda = j(j+2)')
    # tides: the trace-free second derivatives of the potential, to second order in the matter
    f = lambda x: 0.01 * (Y[2](x) + 0.3 * Y[4](x))
    d1 = lambda x: (f(x + e) - f(x - e)) / (2 * e)
    d2 = lambda x: (f(x + e) - 2 * f(x) + f(x - e)) / (e * e)
    lhs = quad(lambda x: 2 / 3 * (d2(x) - d1(x) / math.tan(x)) ** 2 * math.sin(x) ** 2, 0, math.pi, limit=200)[0]
    rhs = quad(lambda x: 2 / 3 * lap(f, x) * (lap(f, x) + 3 * f(x)) * math.sin(x) ** 2, 1e-6, math.pi - 1e-6, limit=200)[0]
    ok('the squared tides of a leaf add up to (8 pi G/3) times the matter times all that pulls (weak matter, an even example)', abs(lhs / rhs - 1) < 1e-4, 'ratio %.6f; for one massless scalar the anomaly of the trace is then (2 G^2/45) times that integral' % (lhs / rhs))


# ------------------------------------------------------------------------------------------------------------- I
def short():
    print("I. Two constants of ChatGPT's test at short distance")
    fine = True
    for Bw in (5.0, 6.5):
        v = quad(lambda x: (Bw - 1) * (Bw - 2) * x * (1 - x) ** (Bw - 3) * (1 + 2 * x + x * x / 3) / (1 - x) ** 2, 0, 1)[0]
        fine &= abs(v - Bw * (Bw + 1) / ((Bw - 3) * (Bw - 4))) < 1e-7
    v = math.sqrt(math.pi) * Gamma(4.5) / Gamma(4) * Beta(2.5, 2.5) / Beta(2, 2)
    ok('two records at one point: B(B+1)/((B-3)(B-4)) for B > 4; the self-energy near the edge: 315 pi^2/2048', fine and abs(v - 315 * math.pi ** 2 / 2048) < 1e-12, '%.5f' % v)


if __name__ == '__main__':
    frames()
    records()
    phases()
    hole()
    family()
    three()
    one_record()
    density()
    short()
    print('%d of %d checks hold' % (good, all_))
