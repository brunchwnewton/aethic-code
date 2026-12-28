#!/usr/bin/env python3
"""r520 -- two meanings of one phase, and the angle of 30 degrees between them
(paper "Charge as a Second Radius", active_ii, Proposition "Two meanings of one phase" and the paragraphs after it).
A = a 1 + b.sigma is the Hermitian matrix by which a field turns the lifts at a reference, dz = i A z; q = z*Az is the rate of the phase
that the null line of z shows; X(A,0) = diag(A, -tr A) is the element of active space with this block.
NumPy, SciPy, SymPy, and Matplotlib for the figure. A few seconds.
Usage:  python r520_angle.py [FIGURE.png]
"""
import sys

import numpy as np
import sympy as sp
from scipy.linalg import expm
from scipy.optimize import brentq

rng = np.random.default_rng(1500)
OK = []
S = [np.array(m, complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]
ONE = np.eye(2, dtype=complex)


def check(name, good):
    OK.append(bool(good))
    print('%-4s %s' % ('ok' if good else 'FAIL', name))


def turn(a, b):
    return a * ONE + sum(x * s for x, s in zip(b, S))


def X(P, b=np.zeros(2)):
    return np.block([[P, np.reshape(b, (2, 1))], [-np.reshape(b, (1, 2)).conj(), -np.trace(P)]])


def B(x, y):
    return np.trace(x @ y).real / 2


def tr(m):
    return np.trace(m).real


def form(A):
    return (tr(A @ A) + tr(A) ** 2) / 6


def lifts(n=14):
    """Points and weights on the sphere of lifts, exact for polynomials of low degree."""
    x, w = np.polynomial.legendre.leggauss(n)
    u, p = (x + 1) / 2, np.arange(n) * 2 * np.pi / n
    U, P, Q = np.meshgrid(u, p, p, indexing='ij')
    W = np.broadcast_to((w / 2)[:, None, None], U.shape) / n ** 2
    return np.stack([np.sqrt(U) * np.exp(1j * P), np.sqrt(1 - U) * np.exp(1j * Q)], -1).reshape(-1, 2), W.ravel()


Z, W = lifts()


def rate(A):
    return np.einsum('ni,ij,nj->n', Z.conj(), A, Z).real


def one_form():
    AB = [(rng.normal(), rng.normal(size=3)) for _ in range(40)]
    check('(a) the mean of q^2 over all lifts is a^2 + |b|^2/3', max(abs(W @ rate(turn(a, b)) ** 2 - a * a - b @ b / 3) for a, b in AB) < 1e-12)
    check('(a) it is a third of the pairing of X(A,0) with itself', max(abs(W @ rate(turn(a, b)) ** 2 - B(X(turn(a, b)), X(turn(a, b))) / 3) for a, b in AB) < 1e-12)
    # curvature at the reference, from the metric of active space in the ball |b| < 1 (cosh of the distance is the overlap)
    x = sp.symbols('x1 y1 x2 y2', real=True)
    z, n = [x[0] + sp.I * x[1], x[2] + sp.I * x[3]], sum(t ** 2 for t in x)
    dz, g = [[1, sp.I, 0, 0], [0, 0, 1, sp.I]], sp.zeros(4)
    for i in range(4):
        for j in range(4):
            h = sum(sp.conjugate(dz[k][i]) * dz[k][j] for k in range(2))
            u, v = (sum(sp.conjugate(z[k]) * dz[k][m] for k in range(2)) for m in (i, j))
            g[i, j] = sp.re(sp.expand(h * (1 - n) + sp.conjugate(u) * v)) / (1 - n) ** 2
    H = np.array([[[[float(sp.diff(g[i, j], x[k], x[l]).subs({t: 0 for t in x})) for l in range(4)] for k in range(4)] for j in range(4)] for i in range(4)])
    R = .5 * (np.einsum('adbc->abcd', H) + np.einsum('bcad->abcd', H) - np.einsum('acbd->abcd', H) - np.einsum('bdac->abcd', H))
    check('(a) sectional curvatures %.1f in a complex line and %.1f in a real plane' % (R[0, 1, 0, 1], R[0, 2, 0, 2]), abs(R[0, 1, 0, 1] + 4) < 1e-9 and abs(R[0, 2, 0, 2] + 1) < 1e-9)
    E = np.array([[1, 1j, 0, 0], [0, 0, 1, 1j]])
    real = lambda A: np.array([[(E[:, i].conj() @ (1j * A @ E[:, j])).real for j in range(4)] for i in range(4)])
    q = [np.einsum('abcd,ab,cd->', R, real(turn(a, b)), real(turn(a, b))) / form(turn(a, b)) for a, b in AB]
    check('(a) the curvature on the turn v -> iAv is a multiple of the same form (%.4f to %.4f)' % (min(q), max(q)), np.ptp(q) < 1e-9 and abs(q[0]) > 1)


def angle():
    e = Z[31]
    f = np.array([-e[1].conj(), e[0].conj()])
    A = ONE - np.outer(e, e.conj())
    q = rate(A)
    check('(b) the rate of A_e is spread evenly between 0 and 1: its powers k = 1 to 8 have the means 1/(k+1)', max(abs(W @ q ** k - 1 / (k + 1)) for k in range(1, 9)) < 1e-10)
    m, s = W @ q, np.sqrt(W @ q ** 2 - (W @ q) ** 2)
    check('(b) mean %.4f, scatter %.4f, angle %.6f degrees' % (m, s, np.degrees(np.arctan2(s, m))), abs(np.arctan2(s, m) - np.pi / 6) < 1e-12)
    g = lambda P, Q: W @ (rate(P) * rate(Q))
    check('(b) the same angle in the form of (a)', abs(np.arccos(g(ONE, A) / np.sqrt(g(ONE, ONE) * g(A, A))) - np.pi / 6) < 1e-10)
    # horizons: at the line n = (1, 0, -1/2) of mass alone, in the basis v0 = (1, 0, 1/2), (0, 1, 0)
    J = np.array([[0, 0, 1], [0, 1, 0], [1, 0, 0]])
    n, v0, c = np.array([1, 0, -.5]), np.array([1, 0, .5]), np.array([0, 1, 0])
    bad = 0
    for M, Q in ((1, 0), (1, .3), (2, 1.7), (1, -.8)):
        for r in (M + np.sqrt(M * M - Q * Q), M - np.sqrt(M * M - Q * Q)):
            v = np.array([r, Q, (r - 2 * M) / 2])
            T = -(n @ J @ v)
            z = np.array([v0 @ J @ v, c @ J @ v]) / T
            bad = max(bad, abs(v @ J @ v), abs(z @ z - 1), abs(z[1] ** 2 - (Q / M) ** 2))
    check('(b) the lift of a horizon at the line of mass alone is a unit vector and shows the rate (Q/M)^2', bad < 1e-12)
    P = A - tr(A) / 3 * ONE                                                    # the motion of active space that turns the lifts by A
    G = X(P)
    keep = [np.r_[r * np.exp(1j * t) * e, 1] for r in (0, .3, .8) for t in (0, 1.1)]
    check('(b) as a motion it keeps the reference and every reference toward e', max(np.linalg.norm(G @ v - (v.conj() @ G @ v) / (v.conj() @ v) * v) for v in keep) < 1e-12)
    check('(b) and it is the tilt about the line orthogonal to these', np.allclose(G, np.outer(np.r_[f, 0], np.r_[f, 0].conj()) - np.eye(3) / 3))
    G = X(ONE - 2 / 3 * ONE)
    check('(b) the common turn is the tilt about the reference', np.allclose(G, np.eye(3) / 3 - np.diag([0, 0, 1.])))


def cubic():
    AB = [(rng.normal(), rng.normal(size=3)) for _ in range(40)]
    bad = 0
    for a, b in AB:
        A = turn(a, b)
        x, th = X(A), np.arctan2(np.linalg.norm(b) / np.sqrt(3), a)
        bad = max(bad, abs(np.linalg.det(x).real + tr(A) * np.linalg.det(A).real), abs(np.linalg.det(x).real + 2 * (B(x, x) / 3) ** 1.5 * np.cos(3 * th)))
    check('(c) the cubic is -tr A det A = -2 (B/3)^(3/2) cos 3 theta', bad < 1e-10)
    e = Z[31]
    w = np.sort(np.linalg.eigvalsh(X(ONE - np.outer(e, e.conj()))))
    check('(c) at A_e the eigenvalues are %s and the cubic vanishes' % np.round(w, 9), np.allclose(w, [-1, 0, 1]))


def weak():
    T = [s / 2 for s in S]
    Y = ONE / 2
    F = rng.normal(size=(6, 4))                                                # field components: 6 of spacetime, turns 1 to 3 and the phase
    mean = sum(W @ rate(sum(F[i, k] * (T + [Y])[k] for k in range(4))) ** 2 for i in range(6))
    check('the mean of what null lines show of a field is W^2/12 + B^2/4, so g^2 = 3 g\'^2 and sin^2 = 1/4', abs(mean - (F[:, :3] ** 2).sum() / 12 - (F[:, 3] ** 2).sum() / 4) < 1e-10)
    forms = {'null lines': form, 'pairing of the motions': lambda A: B(X(A - tr(A) / 3 * ONE), X(A - tr(A) / 3 * ONE)), 'length of dz': lambda A: tr(A @ A) / 2}
    s = {k: g(T[2]) / (g(T[2]) + g(Y)) for k, g in forms.items()}
    check('sin^2 for three forms: ' + ', '.join('%s %.4f' % i for i in s.items()), np.allclose(list(s.values()), [.25, .75, .5]))
    g2, gp = 1 / form(T[2]), 1 / form(Y)
    M = np.linalg.eigvalsh([[g2, -np.sqrt(g2 * gp)], [-np.sqrt(g2 * gp), gp]])
    check('one field without mass, and m_W/m_Z = %.4f' % np.sqrt(g2 / M[1]), abs(M[0]) < 1e-12 and abs(np.sqrt(g2 / M[1]) - np.sqrt(3) / 2) < 1e-12)
    x, t = sp.symbols('x theta')
    left, right = -sp.Rational(1, 2) + x, x                                    # couplings of the Z to the two hands of the electron, T3 - x Q
    check('sizes of the Z couplings to the two hands: difference over sum is 1 - 4 sin^2', sp.simplify((-left - right) / (-left + right) - (1 - 4 * x)) == 0)
    check('1 - 4 sin^2 = cos 3 theta / cos theta', sp.simplify(sp.expand_trig(sp.cos(3 * t)) - sp.cos(t) * (1 - 4 * sp.sin(t) ** 2)) == 0)
    r, m, c, k = sp.symbols('r M Q k', real=True)
    u, v = sp.cos(k) * (r - m) - sp.sin(k) * c, sp.sin(k) * (r - m) + sp.cos(k) * c
    check('an exchange of charge and radius at a fixed mass keeps r^2 - 2Mr + Q^2', sp.simplify(u ** 2 + v ** 2 - m ** 2 - (r ** 2 - 2 * m * r + c ** 2)) == 0)
    # one loop of the standard model above the Z, from alpha^-1 = 127.930 and sin^2 = 0.23122
    a2, ay = 127.930 * .23122, 127.930 * (1 - .23122)
    run = lambda t: (a2 + 19 / 12 / np.pi * t) / (127.930 + (19 - 41) / 12 / np.pi * t)
    t0 = brentq(lambda t: run(t) - .25, 0, 10)
    check('the running angle is 30 degrees at %.2f TeV' % (91.188 * np.exp(t0) / 1e3), 3 < 91.188 * np.exp(t0) / 1e3 < 5)
    for n, s in (('at the mass of the Z', .23122), ('at low energy, from the weak charge of the proton', .2383), ('at low energy, by the running', .23863)):
        print('     %s: sin^2 %.5f, angle %.2f degrees, 1 - 4 sin^2 = %.4f, weight of the state with both %.3f' % (n, s, np.degrees(np.arcsin(np.sqrt(s))), 1 - 4 * s, 1 / (2 * s) - 1))
    u = sp.symbols('u')                                                        # q = u runs evenly from 0 to 1, and sin^2 = (mean of u(1-u)/2) / (mean of u^2)
    E = lambda h: sp.integrate(h, (u, 0, 1))
    d = sp.expand((u * (1 - u) / 2 - sp.Rational(1, 4) * u ** 2) / E(u ** 2))
    var = E(d ** 2) - E(d) ** 2
    N, v = 1000, []
    for _ in range(6000):
        z = rng.normal(size=(N, 2)) + 1j * rng.normal(size=(N, 2))
        w = np.abs(z[:, 0]) ** 2 / (np.abs(z) ** 2).sum(1)
        v.append((w * (1 - w)).mean() / 2 / (w ** 2).mean())
    c = np.std(v) * np.sqrt(N)
    check('with N null lines at random sin^2 scatters about 1/4 by sqrt(%s / N), that is %.4f/sqrt(N); drawn %.4f' % (var, np.sqrt(float(var)), c), var == sp.Rational(3, 40) and abs(c / np.sqrt(float(var)) - 1) < .04)


def count():
    """Neither, radius, charge, both: the three rates and the four states of the exterior algebra of the odd part."""
    three = lambda A: np.r_[np.linalg.eigvalsh(A), tr(A)]
    AB = [turn(rng.normal(), rng.normal(size=3)) for _ in range(40)]
    check('the form of (a) is a sixth of the squares of the three rates, the cubic minus their product', max(abs((three(A) ** 2).sum() / 6 - form(A)) + abs(np.prod(three(A)) - tr(A) * np.linalg.det(A).real) for A in AB) < 1e-10)
    R_, Q_ = np.diag([1., 0]) + 0j, np.diag([0, 1.]) + 0j                        # counts of radius and of charge, on the lift (radius, charge)
    deg = lambda x, y: np.degrees(np.arccos(np.dot(x, y) / np.linalg.norm(x) / np.linalg.norm(y)))
    r, q, one = (np.array(v, float) for v in ((1, 0, 1), (0, 1, 1), (1, 1, 2)))   # on the states radius, charge, both
    check('on radius, charge, both the counts are 1,0,1 and 0,1,1, at %.1f degrees; their sum 1,1,2 is at %.1f from each' % (deg(r, q), deg(one, q)), abs(deg(r, q) - 60) < 1e-10 and abs(deg(one, q) - 30) < 1e-10 and abs(deg(one, r) - 30) < 1e-10)
    a1 = np.kron([[0, 1], [0, 0]], np.eye(2))                                  # the exterior algebra by two annihilation operators
    a2 = np.kron(np.diag([1, -1]), [[0, 1], [0, 0]])
    a = [a1.astype(complex), a2.astype(complex)]
    second = lambda A: sum(A[i, j] * a[i].conj().T @ a[j] for i in range(2) for j in range(2))
    w = np.linalg.eigvalsh(second(AB[0]))
    check('second quantized, a turn has the rates zero, its two eigenvalues and their sum', np.allclose(np.sort(w), np.sort(np.r_[0, three(AB[0])])))
    W_ = second(np.array([[0, 0], [1, 0]], complex))                           # what takes radius into charge
    vac, both = np.eye(4)[0].astype(complex), a1.T @ a2.T @ np.eye(4)[0]
    check('the exchange of radius and charge acts where one of them is alone, and not on neither or both', np.allclose(W_ @ vac, 0) and np.allclose(W_ @ both, 0) and np.linalg.norm(W_) > .9)
    z = 2 * r - q
    t3 = np.array([.5, -.5, 0]) - .25 * -q                                     # T3 - sin^2 Q at 1/4, with the charge -1 for each count
    check('at 30 degrees the Z counts radius twice and takes charge off once: %s, in proportion to T3 - Q/4' % z, np.allclose(z / 4, t3))


def mixed():
    """(d): lines read with the lifts of several renderings."""
    bad = 0
    for _ in range(40):
        n = int(rng.integers(2, 6))
        w = rng.dirichlet(np.ones(n))
        z = rng.normal(size=(n, 2)) + 1j * rng.normal(size=(n, 2))
        z /= np.linalg.norm(z, axis=1)[:, None]
        rho = np.einsum('i,ij,ik->jk', w, z, z.conj())
        A = turn(rng.normal(), rng.normal(size=3))
        g = 0
        U_, WU = haar_grid()
        q = np.einsum('nab,bc,ndc,da->n', U_, rho, U_.conj(), A).real
        g = WU @ q ** 2
        a, b2 = tr(A) / 2, tr(A @ A) / 2 - tr(A) ** 2 / 4
        bad = max(bad, abs(g - a * a - (2 * tr(rho @ rho) - 1) * b2 / 3))
    check('(d) turned into every direction, the mean of (tr rho A)^2 is a^2 + (2 tr rho^2 - 1)|b|^2/3: %.0e' % bad, bad < 1e-10)
    check('(d) two lifts with equal shares: 2 tr rho^2 - 1 = |z1* z2|^2', abs(2 * tr((lambda r: r @ r)((np.outer(z[0], z[0].conj()) + np.outer(z[1], z[1].conj())) / 2)) - 1 - abs(z[0].conj() @ z[1]) ** 2) < 1e-12)
    for n, x in (('at the mass of the Z', .23122), ('at low energy', .2383)):
        s2 = 3 * x / (1 - x)
        print('     %s: s^2 = 3 tan^2 = %.4f, share of the orthogonal lift %.3f, weight of the state with both %.3f' % (n, s2, (1 - np.sqrt(s2)) / 2, (3 - s2) / 2 / s2))
        check('the weight (3 - s^2)/2s^2 of the state with both is 1/(2 sin^2) - 1', abs((3 - s2) / 2 / s2 - (1 / (2 * x) - 1)) < 1e-12)


def disagree():
    """(d): the stray as the disagreement of renderings about the rays, the order of the means, further records, and the cubic of the turn as it is shown."""
    F2 = lambda a, b: abs(a.conj() @ b) ** 2
    bad = 0
    for _ in range(60):
        n = int(rng.integers(2, 6))
        w, z = rng.dirichlet(np.ones(n)), rng.normal(size=(n, 2)) + 1j * rng.normal(size=(n, 2))
        z /= np.linalg.norm(z, axis=1)[:, None]
        rho = np.einsum('i,ij,ik->jk', w, z, z.conj())
        bad = max(bad, abs(2 - 2 * tr(rho @ rho) - 4 * sum(w[i] * w[j] * (1 - F2(z[i], z[j])) for i in range(n) for j in range(i))))
        ph = np.exp(1j * rng.uniform(0, 6.28, n))[:, None] * z[0]
        bad = max(bad, abs(2 * tr((lambda r: r @ r)(np.einsum('i,ij,ik->jk', w, ph, ph.conj()))) - 2))
        A, e = turn(rng.normal(), rng.normal(size=3)), 1e-5
        amp = sum(wi * (zi.conj() @ expm(1j * e * A) @ zi) for wi, zi in zip(w, z))
        bad = max(bad, 1e-6 * abs(np.angle(amp) / e - tr(rho @ A)))
    check('(d) 1 - s^2 = 4 sum w_i w_j (1 - |z_i* z_j|^2), zero for one ray with any phases; the phase of sum w z* exp(iA) z has the rate tr rho A: %.0e' % bad, bad < 1e-10)
    U_, WU = haar_grid()
    w, z = np.array([.7, .3]), np.array([[1, 0], [.6, .8j]], complex)
    rates = lambda A: np.einsum('nab,ib,nac,ic->ni', U_.conj(), z.conj(), (A @ U_.transpose(1, 0, 2).reshape(2, -1)).reshape(2, -1, 2).transpose(1, 0, 2), z).real
    def tan2(kind):
        K = lambda A, B_: WU @ (kind(rates(A)) * kind(rates(B_))) if kind is mean_first else WU @ ((rates(A) * rates(B_)) @ w)
        e = np.diag([1., 0]) + 0j
        c = K(ONE, ONE - e) / np.sqrt(K(ONE, ONE) * K(ONE - e, ONE - e))
        return 1 / c ** 2 - 1
    mean_first = lambda q: q @ w
    s2 = 2 * tr((lambda r: r @ r)(np.einsum('i,ij,ik->jk', w, z, z.conj()))) - 1
    a, b = tan2(mean_first), tan2(None)
    check('(d) rates averaged before the square: tan^2 = %.4f = s^2/3; squares averaged: tan^2 = %.4f, 30 degrees at any mixture' % (a, b), abs(a - s2 / 3) < 1e-12 and abs(b - 1 / 3) < 1e-12)
    n = rng.normal(size=(4000, 3))
    n /= np.linalg.norm(n, axis=1)[:, None]
    fine, coarse = (np.round(n[:, 0] * 3) + 10 * np.round(n[:, 1] * 3)).astype(int), np.round(n[:, 0] * 3).astype(int)
    part = lambda lab: np.array([n[lab == v].mean(0) for v in lab])
    f, c = part(fine), part(coarse)
    d = (f ** 2).sum(1).mean() - (c ** 2).sum(1).mean() - ((f - c) ** 2).sum(1).mean()
    check('(d) further records of the same rays raise s^2, by the mean square of the change of r (%.0e)' % abs(d), abs(d) < 1e-12)
    bad = 0
    for s_ in (.3, .95, 1.):
        As = turn(.5, np.array([0, 0, .5 * s_]))
        y = s_ ** 2 / (3 + s_ ** 2)
        D = np.linalg.det(X(As)).real
        th = np.arctan(s_ / np.sqrt(3))
        bad = max(bad, abs(D + (1 - s_ ** 2) / 4), abs(1 - 4 * y + 12 * D / (3 + s_ ** 2)), abs(D + 2 * (B(X(As), X(As)) / 3) ** 1.5 * np.cos(3 * th)))
    check('(d) the turn A_s as it is shown has the cubic -(1 - s^2)/4 at the angle theta, and 1 - 4 sin^2 = -12 D/(3 + s^2): %.0e' % bad, bad < 1e-12)


def frames():
    """(e) and "What holds the lift": how a frame with the departure d turns, and what shows its time."""
    J = np.diag([1., 1, -1])
    ip = lambda a, b: a.conj() @ J @ b
    real = lambda v: np.r_[v.real, v.imag]
    E = np.kron(np.eye(2), J)
    def mirror(d):                                                             # the reflection in the plane of p + d and i(p - d), p = e3
        p, d = np.array([0, 0, 1.], complex), np.r_[d, 0]
        k = 1 / np.sqrt(1 - ip(d, d).real)
        V = np.stack([real(k * (p + d)), real(1j * k * (p - d))], 1)
        return np.eye(6) + 2 * V @ V.T @ E
    def act(A):                                                                # rotation of the odd part with a tilt about the reference
        a = tr(A) / 2
        g = np.zeros((3, 3), complex)
        g[:2, :2], g[2, 2] = expm(1j * (A - a * ONE)), np.exp(-1j * a)
        return g
    big = lambda g: np.block([[g.real, -g.imag], [g.imag, g.real]])
    bad = 0
    for _ in range(100):
        A = turn(rng.normal(), rng.normal(size=3))
        z, d = (lambda v: v / np.linalg.norm(v))(rng.normal(size=2) + 1j * rng.normal(size=2)), rng.normal(size=2) + 1j * rng.normal(size=2)
        d *= rng.uniform(0, .95) / np.linalg.norm(d)
        g = act(A)
        Z = g @ np.r_[z, 1]
        G = big(g)
        chi = rng.uniform(0, 6)
        d2 = expm(-1j * (tr(A) * ONE - A)) @ d
        z2, chi2 = Z[:2] / Z[2], chi + np.angle(Z[2])
        bad = max(bad, abs(z2 - expm(1j * A) @ z).max(), abs(G @ mirror(d) @ np.linalg.inv(G) - mirror(d2)).max(), abs(np.exp(-2j * chi2) * (z2.conj() @ d2) - np.exp(-2j * chi) * (z.conj() @ d)),
                  abs(np.exp(-2j * (chi2 - chi)) - np.exp(1j * tr(A))))
    check('(e) a turn takes the lifts by exp(iA), the departure by exp(-i(tr A - A)), the phase exp(-2 i chi) by exp(i tr A), and keeps exp(-2 i chi) z* d: %.0e' % bad, bad < 1e-10)
    f = np.array([.6, .8j])
    e = np.array([.8j, .6])
    Ae = np.outer(f, f.conj())
    keep = np.linalg.svd(np.stack([real((tr(M) * ONE - M) @ f) for M in [ONE] + S], 1))[1]
    ray = [M for M in (Ae, np.outer(e, e.conj())) if np.linalg.norm((M @ f) - (f.conj() @ M @ f) * f) < 1e-12]
    check('(e) of the four turns %d leaves a frame with d along f alone, the count of f, which leaves e alone; the ray of f alone is kept by %d' % ((keep < 1e-12).sum() , len(ray)), abs(f.conj() @ e) < 1e-12 and (keep < 1e-12).sum() == 1 and np.linalg.norm((tr(Ae) * ONE - Ae) @ f) < 1e-12 and np.linalg.norm(Ae @ e) < 1e-12 and len(ray) == 2)
    rows = []
    for t in (.05, .6):
        h = 1e-4
        def speed(A):
            d1, d0 = (expm(-1j * x * (tr(A) * ONE - A)) @ (np.tanh(t) * f) for x in (h, -h))
            dM = (mirror(d1) - mirror(d0)) / 2 / h
            return -np.trace(dM @ dM)
        W1, T3 = (np.outer(e, f.conj()) + np.outer(f, e.conj())) / 2, (np.outer(e, e.conj()) - Ae) / 2
        rows.append((speed(W1) / speed(T3), 1 - np.tanh(t) ** 2))
    check('with the invariant metric of the frames m_W^2/m_Z^2 cos^2 = 1 - |d|^2: %s' % ', '.join('%.5f and %.5f' % r for r in rows), all(abs(a - b) < 1e-5 for a, b in rows))
    y = .23122
    s2 = 3 * y / (1 - y)
    K = lambda P, Q: tr(P) * tr(Q) / 4 + s2 / 12 * sum(tr(P @ M) * tr(Q @ M) for M in S)
    Ar = np.outer(e, e.conj())                                                 # the count of radius, the photon of the other choice
    T3 = (Ar - Ae) / 2
    Zg = T3 + y * Ae                                                           # T3 - y Q with Q = -A_e
    across = Ar - K(Ar, Ae) / K(Ae, Ae) * Ae
    check('the Z is half the part of the other photon across ours: %.0e; the cosine of the two photons is 1 - 2 sin^2 = %.4f' % (abs(Zg - across / 2).max(), K(Ar, Ae) / K(Ae, Ae)), np.allclose(Zg, across / 2) and abs(K(Ar, Ae) / K(Ae, Ae) - (1 - 2 * y)) < 1e-12)


def carried():
    """A reference that moves from place to place carries a field of turns with the curvature H + tr H, H = i s ^ s*. With a lift that stays parallel it is flat."""
    J = np.diag([1., 1, -1])
    bad = 0
    for _ in range(40):
        gen = []
        for _ in range(2):
            M = np.zeros((3, 3), complex)
            H = turn(rng.normal(), rng.normal(size=3))
            M[:2, :2], M[2, 2] = 1j * H, -1j * tr(H)
            v = rng.normal(size=2) + 1j * rng.normal(size=2)
            M[:2, 2], M[2, :2] = v, v.conj()
            gen.append(M)
        rel = lambda M: -1j * (M[:2, :2] - M[2, 2] * ONE)
        x, y = gen
        a, b = rel(x), rel(y)
        F = -rel(x @ y - y @ x) + 1j * (a @ b - b @ a)
        s, t = x[:2, 2], y[:2, 2]
        H = 1j * (np.outer(s, t.conj()) - np.outer(t, s.conj()))
        bad = max(bad, abs(F - H - tr(H) * ONE).max())
    q, p = np.sqrt(2) * np.array([1, 1j]), np.array([1, -1j])                  # the one shape with F e = 0 pointwise: q = C p-bar, |C|^2 = 2
    H = 1j * (np.outer([p[0], q[0]], np.conj([p[1], q[1]])) - np.outer([p[1], q[1]], np.conj([p[0], q[0]])))
    F = H + tr(H) * ONE
    eta = 1.
    P1, P2 = np.diag([1., 0]), np.diag([0, 1.])
    two = ((ONE + P1) / 3 - 2 * (ONE + P2) / 3).real * eta
    worst = 0
    for _ in range(20):                                                        # one reference that circles at the distance r about T0 in the direction f: its transport is sinh^2 r (1 + |f><f|) dphi
        f = rng.normal(size=2) + 1j * rng.normal(size=2)
        f /= np.linalg.norm(f)
        r, ph, h = rng.uniform(.2, 1.5), rng.uniform(0, 6), 1e-5
        g_ = np.array([-f[1].conj(), f[0].conj()])
        frame = lambda u: (np.r_[f * np.cosh(r), np.exp(-1j * u) * np.sinh(r)], np.r_[g_, 0], np.r_[np.exp(1j * u) * np.sinh(r) * f, np.cosh(r)])
        A0, A1, A2 = frame(ph - h), frame(ph), frame(ph + h)
        d = [(x - y) / 2 / h for x, y in zip(A2, A0)]
        E, dE = np.array(A1[:2]).T, np.array(d[:2]).T
        rel = -1j * (E.conj().T @ J @ dE + (A1[2].conj() @ J @ d[2]) * ONE)
        B = np.array([f, g_]).T                                                # back from the frame (f, g) to the fixed one
        worst = max(worst, abs(B @ rel @ B.conj().T - np.sinh(r) ** 2 * (ONE + np.outer(f, f.conj()))).max())
    tetra = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(3)
    any_ = 0
    for _ in range(50):                                                        # any turn from eight references with equal shares, two that circle in opposite senses for each of four lifts
        a0, vec = rng.normal(), rng.normal(size=3)
        total = np.zeros((2, 2), complex)
        for n_ in tetra:
            c = a0 / 6 + 1.5 * n_ @ vec
            up = (np.sqrt(1 + (8 * c) ** 2) + 8 * c) / 2                       # sinh^2 of the two distances, both positive
            down = up - 8 * c
            assert up > 0 and down > 0
            total += (up - down) / 8 * (ONE + turn(.5, n_ / 2))
        any_ = max(any_, abs(total - turn(a0, vec)).max())
    check('a reference that circles about another one in the direction f carries sinh^2 r (1 + |f><f|) dphi (%.0e), and the mean over eight such references can be any turn (%.0e)' % (worst, any_), worst < 1e-8 and any_ < 1e-10)
    check('one moving reference: curvature H + tr H (%.0e); two with the shares 1/3 and 2/3 and opposite turns give the photon alone, diag(%.0f, %.0f)' % (bad, abs(two[0, 0]), two[1, 1]), bad < 1e-10 and np.allclose(two, np.diag([0, -1])) and np.allclose(F @ [1, 0], 0) and np.linalg.norm(F) > 1)


def thirds():
    """What (e) rests on, and the paragraph "Charges in thirds": a turn of the lifts fixes the turn of a frame only up to a phase of all vectors."""
    from fractions import Fraction as Fr
    from scipy.linalg import null_space
    Jm = np.diag([1., 1, -1])
    real = lambda v: np.r_[v.real, v.imag]
    E6 = np.kron(np.eye(2), Jm)
    big = lambda g: np.block([[g.real, -g.imag], [g.imag, g.real]])
    def mirror(d):
        p, dd = np.array([0, 0, 1.], complex), np.r_[d, 0]
        k = 1 / np.sqrt(1 - np.vdot(d, d).real)
        V = np.stack([real(k * (p + dd)), real(1j * k * (p - dd))], 1)
        return np.eye(6) + 2 * V @ V.T @ E6
    blk = lambda gV, gL: np.block([[gV, np.zeros((2, 1))], [np.zeros((1, 2)), np.array([[gL]])]])
    unit = lambda v: v / np.linalg.norm(v)
    cv = lambda: rng.normal(size=2) + 1j * rng.normal(size=2)
    bad = 0
    for _ in range(100):
        A = turn(rng.normal(), rng.normal(size=3))
        z, chi, d = unit(cv()), rng.uniform(0, 6), unit(cv()) * rng.uniform(0, .95)
        for b in (0, 1 / 3, 1 / 2, .2):
            L = np.exp(-1j * b * tr(A))
            g = L * blk(expm(1j * A), 1.)
            Zv = g @ (np.exp(1j * chi) * np.r_[z, 1])
            z2, chi2, d2 = Zv[:2] / Zv[2], np.angle(Zv[2]), L ** 2 * expm(1j * A) @ d
            bad = max(bad, abs(z2 - expm(1j * A) @ z).max(), abs(np.exp(1j * (chi2 - chi)) - L), abs(big(g) @ mirror(d) @ np.linalg.inv(big(g)) - mirror(d2)).max(),
                      abs(np.exp(-2j * chi2) * np.vdot(z2, d2) - np.exp(-2j * chi) * np.vdot(z, d)))
    check('a turn of the lifts fixes that of a frame only up to a phase of all vectors: exp(-ib tr A) diag(exp(iA), 1) takes the lifts by exp(iA) for every b, the times by -b tr A and d by exp(-2ib tr A) exp(iA), and keeps the cost: %.0e' % bad, bad < 1e-10)

    def slope(Xg, d, h=1e-6):
        f = lambda t: big(expm(1j * t * Xg)) @ mirror(d) @ np.linalg.inv(big(expm(1j * t * Xg)))
        return ((f(h) - f(-h)) / (2 * h)).ravel()
    gens = [blk(ONE, 0.)] + [blk(s_, 0.) for s_ in S] + [blk(0 * ONE, 1.)]
    d = np.array([0, .4], complex)
    rank = (np.linalg.svd(np.stack([slope(Xg, d) for Xg in gens], 1))[1] > 1e-5).sum()
    keep = max(abs(slope(blk(ONE, -1.), d)).max(), abs(slope(blk(np.diag([1., 0]).astype(complex), 0.), d)).max())
    lost = min(abs(slope(blk(np.diag([0, 1.]).astype(complex), 0.), d)).max(), abs(slope(blk(0 * ONE, 1.), d)).max())
    check('of the five turns of vectors that keep the line of p, %d keep a frame with d along e2: diag(1,1,-1) and the tilt about e1 (%.0e); the tilt about e2 and that about p do not (%.2f)' % (5 - rank, keep, lost), rank == 3 and keep < 1e-9 and lost > .5)
    rows, good = [], True
    want = {0: ((1, 0), (0, -1)), Fr(1, 3): ((.5, 1), (Fr(2, 3), Fr(-1, 3))), Fr(1, 2): ((0, 1), (1, 0))}
    Q = np.diag([0., -1])
    for b, (survivor, charges) in want.items():
        M = np.stack([real((Xb - 2 * float(b) * tr(Xb) * ONE) @ np.array([0, 1.], complex)) for Xb in [ONE] + S], 1)
        ns = null_space(M, rcond=1e-9)
        A0 = sum(c * Xb for c, Xb in zip(ns[:, 0], [ONE] + S))
        A0 = (A0 / A0[np.unravel_index(abs(A0).argmax(), A0.shape)]).real
        ch = np.diag(Q - 2 * float(b) * tr(Q) * ONE).real
        good &= ns.shape[1] == 1 and np.allclose(np.diag(A0), survivor) and np.allclose(ch, [float(c) for c in charges])
        rows.append('b = %s: diag(%g, %g) is left, d has the charges %s and %s' % (b, A0[0, 0], A0[1, 1], Fr(ch[0]).limit_denominator(9), Fr(ch[1]).limit_denominator(9)))
    check('one turn of the lifts is left in each case. ' + '; '.join(rows) + '. With p held (b = 0) it leaves the dated lift e2 alone, with the tilt of (e) (b = 1/2) it turns it', good)

    Y = lambda w: Fr(-w, 6)                                                    # weights under h = exp(i phi) on p-perp and p -> exp(-2 i phi) p; Y = -1/2 for the lifts
    wV, wL = 1, -2
    wE, wD = wV - wL, wV + wL
    lep = {'neither': 0, 'pair': wE, 'both': 2 * wE}
    shift = lambda k: {n: w + k * wL for n, w in lep.items()}
    check('determinant one: Y = %s for p, %s for the lifts, %s for d and %s for d times p; the leptons have %s, and times p^2 %s, as u_R, (u, d)_L and d_R' % (
        Y(wL), Y(wE), Y(wD), Y(wD + wL), ', '.join(str(Y(w)) for w in lep.values()), ', '.join(str(Y(w)) for w in shift(2).values())),
        [Y(wL), Y(wE), Y(wD), Y(wD + wL)] == [Fr(1, 3), Fr(-1, 2), Fr(1, 6), Fr(1, 2)] and list(map(Y, shift(2).values())) == [Fr(2, 3), Fr(1, 6), Fr(-1, 3)] and wD == wE + 2 * wL)
    def anomalies(k, n):
        mods = [(lep, 1), (shift(k), n)]
        return [sum(c * Y(m['pair']) for m, c in mods), sum(c * (2 * Y(m['pair']) ** 3 - Y(m['neither']) ** 3 - Y(m['both']) ** 3) for m, c in mods),
                sum(c * (2 * Y(m['pair']) - Y(m['neither']) - Y(m['both'])) for m, c in mods)]
    sols = [(k, n) for k in range(-12, 16) for n in range(1, 40) if all(a == 0 for a in anomalies(k, n))]
    check('n copies of the leptons times p^k cancel the anomalies of the leptons (weak-weak-Y, Y^3, gravity-gravity-Y) for (k, n) = %s alone; k = 3 is the mirror image, with Y = %s' % (sols, ', '.join(str(Y(w)) for w in shift(3).values())),
          sols == [(2, 3), (3, 1)] and [Y(w) for w in shift(3).values()] == [1, Fr(1, 2), 0])
    charge = lambda m: [Y(m['neither']), Y(m['pair']) + Fr(1, 2), Y(m['pair']) - Fr(1, 2), Y(m['both'])]
    s2 = lambda c: (Fr(1, 2) + 3 * c * Fr(1, 2)) / (sum(q * q for q in charge(lep)) + 3 * c * sum(q * q for q in charge(shift(2))))
    check('counted as in (a), the leptons give sin^2 = %s, and with three such copies %s' % (s2(0), s2(1)), s2(0) == Fr(1, 4) and s2(1) == Fr(3, 8))
    om = np.exp(2j * np.pi / 3)
    g = om * np.eye(3)
    z, d = unit(cv()), unit(cv()) * .5
    Zv = g @ np.r_[z, 1]
    Xa = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
    moved = max(abs(Zv[:2] / Zv[2] - z).max(), abs(g @ Xa @ np.linalg.inv(g) - Xa).max(), abs(np.linalg.det(g) - 1))
    frame = abs(big(g) @ mirror(d) @ np.linalg.inv(big(g)) - mirror(om ** 2 * d)).max()
    alone = [(n, m) for n in range(4) for m in range(4) if n + m and abs(om ** (2 * (n - m)) - 1) < 1e-9]
    check('the cube roots of unity have determinant one and move neither lifts nor the algebra (%.0e); they take d to omega^2 d (%.0e), so products of n such states and m conjugates are left alone for (n, m) = %s' % (moved, frame, alone[:4]),
          moved < 1e-12 and frame < 1e-12 and alone[:4] == [(0, 3), (1, 1), (2, 2), (3, 0)])
    wedge = lambda x, y: x[0] * y[1] - x[1] * y[0]
    worst = 0
    for _ in range(100):
        h = expm(1j * turn(rng.normal(), rng.normal(size=3)))
        dh = np.linalg.det(h)
        a, b_, c_ = cv(), cv(), cv()
        A_E = -1j * logm_u(h * dh)
        worst = max(worst, abs((h / dh @ a) * wedge(h / dh @ b_, h / dh @ c_) - (h / dh ** 2) @ (a * wedge(b_, c_))).max(), abs(expm(-1j * (tr(A_E) * ONE - A_E)) - h / dh ** 2).max())
    vs, ww = [unit(cv()) * rng.uniform(.05, .8) for _ in range(6)], rng.dirichlet(np.ones(6))
    Am = sum(w_ * np.outer(v, v.conj()) for w_, v in zip(ww, vs))
    tri = sum(ww[i] * ww[j] * ww[k] * np.linalg.norm(vs[i] * wedge(vs[j], vs[k])) ** 2 for i in range(6) for j in range(6) for k in range(6))
    check('record: with determinant one the product d1 (d1 ^ d2) of two departures turns as the Higgs field of (e) (%.0e); it vanishes for parallel ones, and its mean square is 2 tr A det A (%.0e)' % (worst, abs(tri - 2 * tr(Am) * np.linalg.det(Am).real)),
          worst < 1e-10 and abs(tri - 2 * tr(Am) * np.linalg.det(Am).real) < 1e-12)
    Bn = lambda n_: 1.5 * ONE + .5 * sum(x * s_ for x, s_ in zip(n_, S))
    five = [Bn((0, 0, 1)), Bn((0, 0, -1))] + [-Bn((np.cos(t), np.sin(t), 0)) for t in 2 * np.pi * np.arange(3) / 3]
    comp = lambda M: np.array([tr(Tb @ M) / 2 for Tb in [ONE] + S])
    mat, nullv = np.column_stack([comp(M) for M in five]), np.array([3., 3, 2, 2, 2])
    worst = 0
    for _ in range(50):
        A = turn(rng.normal(), rng.normal(size=3))
        x = np.linalg.pinv(mat) @ comp(A)
        co = x + np.sqrt(1 + x @ x) * nullv
        worst = max(worst, abs(sum(c * M for c, M in zip(co, five)) - A).max(), -min(co))
    check('record: five references that circle, two one way and three the other, give any turn with positive shares (%.0e), so twenty give any field of turns on a patch of four coordinates' % worst, np.linalg.matrix_rank(mat) == 4 and abs(mat @ nullv).max() < 1e-12 and worst < 1e-10)


def logm_u(u):
    """Hermitian generator times i of a unitary matrix, with phases in (-pi, pi]."""
    w, v = np.linalg.eig(u)
    return v @ np.diag(1j * np.angle(w)) @ np.linalg.inv(v)


def haar_grid(n=4):
    x, w = np.polynomial.legendre.leggauss(n)
    u, p = (x + 1) / 2, np.arange(5) * 2 * np.pi / 5
    U_, P, Q = np.meshgrid(u, p, p, indexing='ij')
    a, b = np.sqrt(U_) * np.exp(1j * P), np.sqrt(1 - U_) * np.exp(1j * Q)
    return np.stack([np.stack([a, -b.conj()], -1), np.stack([b, a.conj()], -1)], -2).reshape(-1, 2, 2), (np.broadcast_to((w / 2)[:, None, None], U_.shape) / 25).ravel()


def cloud():
    """A node of the weight k as a cloud of references with the density |K_k|^2 = cosh^-2k: how much of the direction of a ray is left over it."""
    x, w = np.polynomial.legendre.leggauss(400)
    out = {}
    for k in (6, 10, 20, 40, 100, 400):
        # reference (z, 1)/sqrt(1 - |z|^2) with t = |z|^2; volume t dt/(1 - t)^3, density (1 - t)^k; the ray of the null line (n, 1) there is its lift n-hat
        t, wt = (x + 1) / 2, w / 2
        dens = wt * t * (1 - t) ** (k - 3.)
        out[k] = shrink(t, dens / dens.sum())
    print('     s(k): ' + ', '.join('%d: %.6f' % i for i in out.items()))
    check('the cloud of the weight k leaves s = 1 - 2/k to first order: k(1 - s) = %.3f at k = 100 and %.3f at 400' % (100 * (1 - out[100]), 400 * (1 - out[400])), abs(400 * (1 - out[400]) - 2) < .02 and abs(100 * (1 - out[100]) - 2) < .05)
    check('and is less than one for every k', all(v < 1 for v in out.values()))


def shrink(t, p):
    """Mean of the event of one null line over references at the distance |z|^2 = t in all directions, carried back by the hyperbolic rotation, along the event at the center."""
    cz, wc = np.polynomial.legendre.leggauss(60)
    ph = (np.arange(80) + .5) * 2 * np.pi / 80
    n = np.array([1, 0], complex)
    U_, P = np.meshgrid((cz + 1) / 2, ph, indexing='ij')
    WU = np.broadcast_to((wc / 2)[:, None], U_.shape) / 80
    tot = 0
    for ti, pi_ in zip(t, p):
        if pi_ < 1e-16:
            continue
        r = np.sqrt(ti)
        d = np.stack([np.sqrt(U_) * np.exp(1j * P), np.sqrt(1 - U_) + 0j], -1)  # direction of the displacement, up to the phase that turns nothing here
        # boost that takes the reference back to the center: along d by tanh = r, across unchanged
        nd = np.einsum('ijk,k->ij', d.conj(), n)
        c, s_ = 1 / np.sqrt(1 - ti), r / np.sqrt(1 - ti)
        den = c - s_ * nd
        z = ((c * nd - s_) / den)[..., None] * d + (n - nd[..., None] * d) / den[..., None]
        tot += pi_ * (WU * (abs(z[..., 0]) ** 2 - abs(z[..., 1]) ** 2)).sum()
    return tot


def figure(name):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    plt.rcParams.update({'font.size': 9, 'axes.labelsize': 9, 'xtick.labelsize': 7, 'ytick.labelsize': 7, 'axes.linewidth': .8, 'axes.spines.top': False, 'axes.spines.right': False,
                         'savefig.dpi': 400, 'savefig.bbox': 'tight'})
    INK, GREY, BLUE, ORANGE = '#1f1f1f', '#6B6B6B', '#1f6fb2', '#b5500b'
    fig = plt.figure(figsize=(6.42, 2.35))
    a, b, c = (fig.add_axes(r) for r in ([.012, .06, .315, .78], [.372, .13, .235, .66], [.695, .175, .29, .625]))
    n = 5
    for k in range(n):                                                         # (a) the sphere of rays in bands of equal height
        ys = np.linspace(1 - 2 * (k + 1) / n, 1 - 2 * k / n, 60)
        x = np.sqrt(np.clip(1 - ys ** 2, 0, 1))
        a.fill_betweenx(ys, -x, x, color=plt.cm.Blues(.12 + .16 * k), lw=0)
        if k:
            h = 1 - 2 * k / n
            r, u = np.sqrt(1 - h * h), np.linspace(-1, 1, 80)
            a.plot(r * u, h - .10 * r * np.sqrt(1 - u ** 2), color='white', lw=.9)
    w = np.linspace(0, 2 * np.pi, 300)
    a.plot(np.cos(w), np.sin(w), color=INK, lw=.8)
    a.plot([0, 0], [1, -1], 'o', ms=3.6, color=INK, zorder=5)
    a.text(.12, 1.13, '$Q=0$', fontsize=8, va='center')
    a.text(.12, -1.15, '$|Q|=M$', fontsize=8, va='center')
    a.plot([1.3, 1.3], [-1, 1], color=INK, lw=.8)
    for v, l in ((0, '0'), (.5, '½'), (1, '1')):
        a.plot([1.3, 1.36], [1 - 2 * v] * 2, color=INK, lw=.8)
        a.text(1.41, 1 - 2 * v, l, fontsize=7, va='center')
    a.text(1.68, 0, 'rate $q=(Q/M)^2$', rotation=270, fontsize=8, va='center', ha='center')
    a.set_xlim(-1.03, 1.8)
    a.set_ylim(-1.25, 1.22)
    m, s = .5, 1 / np.sqrt(12)                                                 # (b) mean and scatter as the legs of a right triangle
    b.fill([0, m, m], [0, 0, s], color=plt.cm.Blues(.18), lw=0)
    b.plot([0, m, m, 0], [0, 0, s, 0], color=BLUE, lw=1.6, solid_joinstyle='round')
    b.plot([m - .03, m - .03, m], [0, .03, .03], color=INK, lw=.7)
    t = np.radians(np.linspace(0, 30, 40))
    b.plot(.16 * np.cos(t), .16 * np.sin(t), color=INK, lw=.8)
    b.text(.18, .042, '30°', va='center')
    b.text(m / 2, -.022, 'mean of $q$: ½', fontsize=8, ha='center', va='top')
    b.text(m + .02, s / 2, 'scatter: $1/\\sqrt{12}$', fontsize=8, rotation=270, va='center')
    b.set_xlim(-.01, .6)
    b.set_ylim(-.075, .325)
    for ax in (a, b):
        ax.set_aspect('equal')
        ax.axis('off')
    f = lambda x: np.cos(np.radians(3 * x))                                    # (c) the cubic, and close to its zero the measured angles
    x = np.linspace(0, 60, 241)
    c.axhline(0, color=GREY, lw=.6, zorder=0)
    c.plot(x, f(x), color=BLUE, lw=1.6)
    c.plot([0, 30], [1, 0], 'o', color=BLUE, ms=4.2, clip_on=False, zorder=5)
    c.text(17, .97, 'all lifts alike', fontsize=7, va='center')
    c.text(33.5, .13, 'one lift\nleft alone', fontsize=7, va='bottom', linespacing=1.05)
    c.set(xlim=(-1.5, 61.5), ylim=(-1.12, 1.12), xticks=[0, 30, 60], xticklabels=['0°', '30°', '60°'], yticks=[-1, 0, 1])
    c.set_xlabel('angle between the turns', labelpad=2)
    c.set_ylabel('cubic / value at 0°', labelpad=1)
    i, xx = c.inset_axes([.05, .06, .47, .37]), np.linspace(28, 31, 60)
    i.axhline(0, color=GREY, lw=.5)
    i.plot(xx, f(xx), color=BLUE, lw=1.2)
    i.plot([28.74], [f(28.74)], 's', color=ORANGE, ms=3.8, zorder=5)
    i.plot([29.24], [f(29.24)], 'D', color=ORANGE, ms=3.6, zorder=5)
    i.plot([30], [0], 'o', color=BLUE, ms=3.8, zorder=5)
    i.text(28.83, .083, '28.7°', fontsize=7, va='bottom')
    i.text(29.36, .048, '29.2°', fontsize=7, va='bottom')
    i.text(29.86, -.012, '30°', fontsize=7, va='top', ha='right')
    i.set(xlim=(28.4, 30.7), ylim=(-.05, .125), xticks=[], yticks=[])
    for q in i.spines.values():
        q.set(visible=True, linewidth=.5, color=GREY)
    for l, ti, xo in (('a', 'Every rate is equally frequent', .012), ('b', 'Mean and scatter', .372), ('c', 'The cubic vanishes at 30°', .645)):
        fig.text(xo, .94, l, fontweight='bold', fontsize=10)
        fig.text(xo + .026, .94, ti)
    fig.savefig(name)


if __name__ == '__main__':
    one_form()
    angle()
    cubic()
    count()
    mixed()
    disagree()
    cloud()
    frames()
    thirds()
    carried()
    weak()
    if len(sys.argv) > 1:
        figure(sys.argv[1])
    print('%d of %d hold' % (sum(OK), len(OK)))
    sys.exit(0 if all(OK) else 1)
