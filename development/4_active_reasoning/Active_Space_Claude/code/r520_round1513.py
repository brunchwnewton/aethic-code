#!/usr/bin/env python3
"""r520 -- checks of round R1513: the leaf with all its radii, the four-space in active space, and the rule for the radial fibers.

  A  active space at a reference: four directions keep it, four move it; its elements as eight functions on the four-space
     (Paper II, "The whole four-space")
  B  the lines T + x as all centrades, and one clock for the phase circle and the radius (Paper II)
  C  light with a radius: its volume, and the likelihood as a sum over the radius (Paper II; Paper I, the likelihood)
  D  the turn between the frames of two events, and the law of galaxies read from it (Paper III)
  E  the four-space made complex: a size and a time; the two missing turns (Paper II)
  F  the bent leaf: Einstein's equations on a leaf that bends evenly, for any matter; one body exactly; many lines to first order
     (Paper III, "The radial fibers")
  G  the numbers of our own galaxy (Paper III)
  H  half a line, and momentum at the point (Paper III)
  I  how well records tell two references apart (Paper I; Unitarity in Response to Records, Proposition 17)
  J  small errors in lists of events, with the inverse maps as well (Two References Share One Event, Theorem 8(e))
  K  the clustering distances with a ruler of its own at each depth (Paper IV, Subsection 2.4); writes clustering_shapes.csv
  L  leaves whose volumes are held together (Paper III, the first open question)

Usage:  python r520_round1513.py [--out DIR]
NumPy and SciPy. The random steps have a fixed seed. The numbers check the statements and do not prove them.
"""
import argparse
import csv
import itertools
import math
import os

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.linalg import expm
from scipy.optimize import brentq, minimize, minimize_scalar
from scipy.stats import chi2

J = np.diag([1.0, 1.0, -1.0])
SIG = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)
good, all_ = 0, 0


def ok(name, val, note=''):
    global good, all_
    all_ += 1
    good += bool(val)
    print('  %s   %s%s' % ('ok ' if val else 'NOT', name, ('  (%s)' % note) if note else ''))


rng = np.random.default_rng(1513)
cn = lambda *s: rng.normal(size=s) + 1j * rng.normal(size=s)
form = lambda a, b: a.conj() @ J @ b
F3 = lambda c: np.cos(2 * c) / np.sin(c)


def unit(n=1):
    z = cn(2, n)
    z = z / np.linalg.norm(z, axis=0)
    return z if n > 1 else z[:, 0]


def element(E, p, b):
    P = E * np.eye(2) - np.tensordot(p, SIG, 1)
    X = np.zeros((3, 3), complex)
    X[:2, :2], X[:2, 2], X[2, :2], X[2, 2] = P, b, -b.conj(), -np.trace(P)
    return X


def null(x):                                                                    # the record of the null vector r (T + z) of the point x = r z
    r = np.linalg.norm(x)
    v = np.append(x, r)
    return np.outer(v, v.conj()) @ J

# ------------------------------------------------------------------------------------------------------------- A


def functions():
    print('A. Active space on the four-space')
    e1 = e2 = e3 = e4 = 0
    for _ in range(200):
        E, p, b, c = rng.normal(), rng.normal(size=3), cn(2), cn(2)
        X = element(E, p, b)
        P = X[:2, :2]
        hopf = np.array([(b.conj() @ s @ b).real for s in SIG])
        e1 = max(e1, np.abs(X.conj().T @ J - J @ X).max(), abs(np.trace(X)))
        e2 = max(e2, abs(np.linalg.det(X) - (-np.trace(P) * np.linalg.det(P) + E * np.vdot(b, b) + p @ hopf)))
        e3 = max(e3, abs(np.trace(element(0, 0 * p, b) @ element(0, 0 * p, c)) / 2 + np.vdot(b, c).real))
        e4 = max(e4, abs(np.linalg.norm(hopf) - np.vdot(b, b).real))
    ok('X(P, b) is in active space, and its cubic is -tr P det P + E |b|^2 + p.(b* sigma b)', e1 < 1e-13 and e2 < 1e-11)
    ok('the pairing of two columns is -Re b*c, a flat ruler, and the second part is the map of Hopf, |b* sigma b| = |b|^2', e3 < 1e-12 and e4 < 1e-12)
    T = np.array([0, 0, 1.0])
    ok('P keeps the line of T, and b moves it', np.abs((element(0.3, np.array([1., 2, 3]), 0 * b) @ T)[:2]).max() == 0 and np.abs((element(0, 0 * p, b) @ T)[:2] - b).max() == 0)

    def f(X, x):                                                                 # twice the pairing with the record of x
        return np.trace(X @ null(x)).real
    err = 0
    for _ in range(200):
        E, p, b, x = rng.normal(), rng.normal(size=3), cn(2), cn(2)
        r = np.linalg.norm(x)
        n = np.array([(x.conj() @ s @ x).real for s in SIG]) / r ** 2
        err = max(err, abs(f(element(E, p, b), x) - (r * r * (3 * E - p @ n) + 2 * r * np.vdot(b, x).real)))
    ok('as a function on the four-space the element is r^2 (3E - p.n) + 2r Re b*x', err < 1e-10)
    # one shell gives the eight numbers back: exact means over the 3-sphere by a product rule
    gx, gw = np.polynomial.legendre.leggauss(12)
    gx, gw = (gx + 1) / 2, gw / 2
    ph = 2 * np.pi * np.arange(12) / 12
    pts = [(w / 144, np.array([math.sqrt(s) * np.exp(1j * a), math.sqrt(1 - s) * np.exp(1j * d)])) for s, w in zip(gx, gw) for a in ph for d in ph]
    E, p, b = rng.normal(), rng.normal(size=3), cn(2)
    X = element(E, p, b)
    v = [(w, z, f(X, z)) for w, z in pts]
    E1 = sum(w * q for w, z, q in v) / 3
    p1 = -3 * sum(w * q * np.array([(z.conj() @ s @ z).real for s in SIG]) for w, z, q in v)
    b1 = 2 * sum(w * q * z for w, z, q in v)
    ok('the values on one shell give back all eight numbers', abs(E1 - E) < 1e-12 and np.abs(p1 - p).max() < 1e-12 and np.abs(b1 - b).max() < 1e-12)
    # brackets: the form d(r^2 eta) = 2 sum dx ^ dy; the flow of the function of X is that of the group on null vectors

    def grad(X, x, h=1e-5):
        g = np.zeros(2, complex)
        for k in range(2):
            for u in (1, 1j):
                d = np.zeros(2, complex)
                d[k] = u * h
                g[k] += u * (f(X, x + d) - f(X, x - d)) / (2 * h)
        return g                                                                 # df/dx + i df/dy
    bracket = lambda X, Y, x: 0.5 * np.vdot(grad(X, x), -1j * grad(Y, x)).real     # {f, g} for 2 sum dx ^ dy
    e5 = e6 = 0
    for _ in range(40):
        X, Y = (element(rng.normal(), rng.normal(size=3), cn(2)) for _ in range(2))
        x = cn(2)
        com = -1j * (X @ Y - Y @ X)                                                # again in active space
        e5 = max(e5, abs(abs(bracket(X, Y, x)) - abs(f(com, x))) / (1 + abs(f(com, x))))
        t = 1e-5                                                                   # the group moves the null vector; take the phase of its last entry off
        w = expm(1j * t * X) @ np.append(x, np.linalg.norm(x))
        flow = (w[:2] * np.exp(-1j * np.angle(w[2])) - x) / t
        ham = 0.5j * grad(X, x)                                                     # x' = i/2 (df/dx + i df/dy)
        e6 = max(e6, np.abs(flow - ham).max() / (1 + np.abs(flow).max()))
    ok('each function moves the four-space as its element moves the null vectors', e6 < 1e-3, 'largest error %.0e' % e6)
    ok('the bracket of two of the functions is the function of the commutator', e5 < 1e-6, 'largest error %.0e' % e5)
    x = cn(2)
    even = [element(1, np.zeros(3), 0 * b)] + [element(0, u, 0 * b) for u in np.eye(3)]
    odd = [element(0, np.zeros(3), u) for u in (np.array([1, 0j]), np.array([1j, 0]), np.array([0j, 1]), np.array([0, 1j]))]
    ok('the four that keep T are even and the four that move it are odd, so the events keep four of the eight', all(abs(f(q, x) - f(q, -x)) < 1e-12 for q in even) and all(abs(f(q, x) + f(q, -x)) < 1e-12 for q in odd))

# ------------------------------------------------------------------------------------------------------------- B


def centrades():
    print('B. The lines T + x, and one clock')
    e1 = e2 = e3 = 0
    for _ in range(200):
        x = cn(2) * rng.uniform(0.05, 2)
        v = np.append(x, 1)
        q = np.linalg.norm(x) ** 2
        C = np.outer(v, v.conj()) @ J - (q - 1) / 3 * np.eye(3)
        e1 = max(e1, abs(np.linalg.det(C) - 2 / 27 * (q - 1) ** 3) / (1 + q ** 3))
        if q < 1:
            e2 = max(e2, abs(math.acosh(abs(v[2]) / math.sqrt(1 - q)) - math.atanh(math.sqrt(q))))
        be, ep = rng.uniform(0, 6), rng.uniform(0, 2)
        for a, y in ((be, np.exp(1j * be) * x), (1j * ep, math.exp(-ep) * x)):
            w = expm(1j * a * np.diag([1 / 3, 1 / 3, -2 / 3])) @ v
            e3 = max(e3, np.abs(w[:2] / w[2] - y).max())
    ok('the centrade of the line of T + x has the cubic (2/27)(|x|^2 - 1)^3, zero on the leaf alone', e1 < 1e-12)
    ok('for |x| < 1 the line is a reference at the distance artanh |x|', e2 < 1e-7)
    ok('the clock of T takes x along its phase circle, and with an imaginary time along the radius', e3 < 1e-12)
    z = unit()
    far = lambda x: (lambda v: np.outer(v, v.conj()) / np.vdot(v, v).real)(np.append(x, 1))
    ok('infinitely far out the line is a spin ray at right angles to T, the same for a whole phase circle', np.abs(far(1e9 * z) - far(1e9 * np.exp(0.7j) * z)).max() < 1e-8 and np.abs(far(1e9 * z)[2]).max() < 1e-8)

# ------------------------------------------------------------------------------------------------------------- C


def boost(a, u):
    c, s = math.cosh(a), math.sinh(a)
    M = np.eye(3, dtype=complex)
    M[:2, :2] += (c - 1) * np.outer(u, u.conj())
    M[:2, 2], M[2, :2], M[2, 2] = s * u, s * u.conj(), c
    return M


def light():
    print('C. Light with a radius')

    def act(M, x):
        w = M @ np.append(x, np.linalg.norm(x))
        return w[:2] * np.exp(-1j * np.angle(w[2]))
    e1 = e2 = 0
    for _ in range(40):
        M = boost(rng.uniform(0.1, 1.2), unit()) @ expm(1j * element(rng.normal(), rng.normal(size=3), 0 * cn(2)))
        x, h = cn(2), 1e-5
        cols = []
        for d in (np.array([1, 0j]), np.array([1j, 0]), np.array([0j, 1]), np.array([0, 1j])):
            q = (act(M, x + h * d) - act(M, x - h * d)) / (2 * h)
            cols.append(np.r_[q.real, q.imag])
        A = np.array(cols).T
        # order (Re1, Im1, Re2, Im2) against (Re1, Re2, Im1, Im2): the determinant changes its sign only
        e1 = max(e1, abs(abs(np.linalg.det(A)) - 1))
        e2 = max(e2, np.abs(act(M, 1.7 * x) - 1.7 * act(M, x)).max())
    ok('active space keeps the volume d^4x of the four-space and commutes with a change of the scale', e1 < 1e-7 and e2 < 1e-11)
    # records on one ray: every reference gives them one place, and their radii one common factor; opposite lifts come apart
    e4 = e5 = 0
    apart = []
    for _ in range(40):
        z, M = unit(), boost(rng.uniform(0.3, 1.2), unit())
        P = [act(M, k * z) for k in (1, 2, 5)]
        e4 = max(e4, max(np.abs(q / np.linalg.norm(q) - P[0] / np.linalg.norm(P[0])).max() for q in P))
        e5 = max(e5, abs(np.linalg.norm(P[1]) / np.linalg.norm(P[0]) - 2), abs(np.linalg.norm(P[2]) / np.linalg.norm(P[0]) - 5), np.abs(null(5 * z) - 25 * null(z)).max())
        q, w = P[0] / np.linalg.norm(P[0]), act(M, -z)
        apart.append(abs(np.vdot(q, w / np.linalg.norm(w)).real))
    ok('z, 2z and 5z are one ray of light with 1, 4 and 25 times the energy: one place for every reference, and ratios that no reference changes', e4 < 1e-13 and e5 < 1e-12)
    ok('the lifts z and -z, one place for one reference, are two for another', min(apart) < 0.9 and np.median(apart) < 0.99)
    be, ep = 0.8, 0.4
    ok('two ways with one track and other energies on it differ by the phase that the energy makes, the integral of r^2 d phi', abs(quad(lambda t: ep * math.sin(math.pi * t) ** 2 * be, 0, 1)[0] - ep * be / 2) < 1e-12)
    e3 = 0
    for g in (lambda e: math.exp(-e), lambda e: e / math.expm1(e) if 1e-12 < e < 600 else float(e <= 1e-12), lambda e: 1 / (1 + e) ** 5):
        n0 = quad(lambda r: g(r * r) * r ** 3, 0, np.inf)[0]
        for _ in range(5):
            T1 = boost(rng.uniform(0.1, 1), unit()) @ np.array([0, 0, 1.0])
            z = unit()
            t = abs(form(T1, np.append(z, 1)))
            e3 = max(e3, abs(quad(lambda r: g((r * t) ** 2) * r ** 3, 0, np.inf)[0] / n0 * t ** 4 - 1))
    ok("any law in the energy that the source reads, summed over the radius, is the likelihood |<T', T + z>|^-4", e3 < 1e-6, 'three laws, largest error %.0e' % e3)

# ------------------------------------------------------------------------------------------------------------- D


def frame(z):
    q = np.array([[z[0], -z[1].conj()], [z[1], z[0].conj()]])
    return np.array([[0.5 * np.trace(SIG[i] @ q @ SIG[j] @ q.conj().T).real for j in range(3)] for i in range(3)])


def frames():
    print('D. The turn between two frames')
    e = np.zeros(4)
    for _ in range(300):
        u, z = unit(), unit()
        c = math.acos(np.vdot(u, z).real)
        R, S = frame(u), frame(z)
        C = np.trace(R.T @ S)
        n = np.array([(z.conj() @ s @ z).real for s in SIG])
        e = np.maximum(e, [abs(C - 1 - 2 * math.cos(2 * c)), abs((C - 1) / math.sqrt(3 - C) - F3(c)), np.abs(frame(-z) - S).max(), np.abs(S[:, 2] - n).max()])
    ok('the frame of an event has its ray as the third axis and is the same for both lifts', e[2] < 1e-14 and e[3] < 1e-14)
    ok('the frames of two events are turned against each other by twice their distance, trace 1 + 2 cos 2chi', e[0] < 1e-12)
    ok('F_3 is the cosine of the turn over the sine of its half, (C - 1)/sqrt(3 - C)', e[1] < 1e-9)
    u = unit()
    row = [(np.trace(frame(u).T @ frame(np.exp(1j * a) * u)), np.abs(frame(u)[:, 2] - frame(np.exp(1j * a) * u)[:, 2]).max()) for a in (math.pi / 4, math.pi / 2, math.pi)]
    ok('along the phase circle the ray stays and the turn is 90, 180 and 360 degrees at an eighth, a quarter and a half of the circle', np.allclose([q[0] for q in row], [1, -1, 3]) and max(q[1] for q in row) < 1e-14)
    ch = 0.5
    t = cn(2, 4000)
    t = t - u[:, None] * (u.conj() @ t).real
    t /= np.linalg.norm(t, axis=0)
    Z = math.cos(ch) * u[:, None] + math.sin(ch) * t
    cap = np.arccos(np.clip(2 * abs(u.conj() @ Z) ** 2 - 1, -1, 1))
    ok('the rays of a sphere of radius chi about an event fill the cap of radius 2 chi about its ray', cap.max() <= 2 * ch + 1e-9 and cap.max() > 2 * ch - 1e-3 and cap.min() < 0.05)

# ------------------------------------------------------------------------------------------------------------- E


def complexified():
    print('E. The four-space made complex')
    e1 = e2 = e3 = 0
    for _ in range(100):
        q = lambda z: np.array([[z[0], -z[1].conj()], [z[1], z[0].conj()]])
        l, be = rng.uniform(0.2, 3), rng.uniform(-1.5, 1.5)
        w, V = np.linalg.eigh((lambda a: a + a.conj().T)(cn(2, 2)))
        w = w - w.mean()
        H = V @ np.diag(np.exp(w / 2)) @ V.conj().T                                  # a boost: a viewpoint
        U = q(unit())                                                               # a place on the leaf
        M = l * np.exp(1j * be) * H @ U
        d = np.linalg.det(M)
        e1 = max(e1, abs(d - (l * np.exp(1j * be)) ** 2))
        # back: size, clock, viewpoint, place
        s = np.sqrt(d + 0j)
        A = M / s
        ww, VV = np.linalg.eigh(A @ A.conj().T)
        H1 = VV @ np.diag(np.sqrt(ww)) @ VV.conj().T
        U1 = np.linalg.inv(H1) @ A
        e2 = max(e2, min(np.abs(U1 - U).max(), np.abs(U1 + U).max()), np.abs(H1 - H).max())
        t, x = rng.uniform(2, 4), rng.normal(size=3) * 0.5
        X = t * np.eye(2) + np.tensordot(x, SIG, 1)
        e3 = max(e3, abs(np.sqrt(np.linalg.det(X)) - math.sqrt(t * t - x @ x)))
    ok('a matrix with a determinant is a size and a clock, a viewpoint and a place, up to the common sign', e1 < 1e-12 and e2 < 1e-10)
    ok('on the Hermitian matrices the root of the determinant is the proper time since the origin', e3 < 1e-12)
    # turns of R^4: the clock and one lane are four of the six; the other two tip the phase circles
    real = lambda M: np.block([[M.real, -M.imag], [M.imag, M.real]])
    K = [real(1j * np.eye(2))] + [real(1j * s) for s in SIG]
    so4 = []
    for i, j in itertools.combinations(range(4), 2):
        A = np.zeros((4, 4))
        A[i, j], A[j, i] = 1, -1
        so4.append(A)
    I = K[0]
    com = np.array([(A @ I - I @ A).ravel() for A in so4]).T
    ok('of the six turns of the four-space those that keep the phase circles are the clock and one lane, four', 6 - np.linalg.matrix_rank(com, tol=1e-9) == 4 and np.linalg.matrix_rank(np.array([k.ravel() for k in K])) == 4)

# ------------------------------------------------------------------------------------------------------------- F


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
    low = 0.5 * (np.einsum('bdc->dbc', D) + np.einsum('cdb->dbc', D) - D)              # lower index first
    Gam = np.einsum('ad,dbc->abc', Gi, low)
    dlow = 0.5 * (np.einsum('ebdc->edbc', DD) + np.einsum('ecdb->edbc', DD) - DD)
    dGi = -np.einsum('ab,ebc,cd->ead', Gi, D, Gi)
    dGam = np.einsum('ead,dbc->eabc', dGi, low) + np.einsum('ad,edbc->eabc', Gi, dlow)
    Ric = np.einsum('aabc->bc', dGam) - np.einsum('caba->bc', dGam) + np.einsum('aad,dbc->bc', Gam, Gam) - np.einsum('acd,dba->bc', Gam, Gam)
    return G, Gi, Gam, Ric


def scalar(f, x0, Gam, h=2e-3):
    """second covariant derivative of a function"""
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


def bent():
    print('F. The bent leaf and its fibers')
    err = np.zeros(4)
    for _ in range(12):
        l0 = rng.uniform(0.8, 1.6)
        A = rng.normal(size=(3, 3)) * 0.2
        H0 = np.eye(3) + A + A.T
        H1 = rng.normal(size=(3, 3, 3)) * 0.15
        H1 = H1 + H1.transpose(0, 2, 1)
        H2 = rng.normal(size=(3, 3, 3, 3)) * 0.15
        H2 = H2 + H2.transpose(0, 1, 3, 2)
        n0, n1, n2 = rng.uniform(0.7, 1.4), rng.normal(size=3) * 0.3, rng.normal(size=(3, 3)) * 0.3
        c0, c1 = rng.normal() * 0.3, rng.normal(size=3) * 0.3
        N0 = lambda x: n0 + n1 @ x + x @ n2 @ x
        cc = lambda x: c0 + c1 @ x
        h0 = lambda x: H0 + np.einsum('k,kij->ij', x, H1) + np.einsum('k,l,klij->ij', x, x, H2)
        # K_ij = h_ij / l on every leaf: h = h0 exp 2 phi with l dphi/dl = N; h0, N and its change with l are arbitrary
        lap = lambda y: N0(y[1:]) + cc(y[1:]) * math.log(y[0] / l0)

        def g4(y):
            L = math.log(y[0] / l0)
            M = np.zeros((4, 4))
            M[0, 0] = lap(y) ** 2
            M[1:, 1:] = h0(y[1:]) * math.exp(2 * (N0(y[1:]) * L + 0.5 * cc(y[1:]) * L * L))
            return M
        y0 = np.r_[l0, np.zeros(3)]
        _, G4i, _, R4 = geometry(g4, y0)
        h3, h3i, Gam3, R3 = geometry(h0, np.zeros(3))
        N = N0(np.zeros(3))
        DDN = scalar(N0, np.zeros(3), Gam3)
        Rnn, Rni, Rij = R4[0, 0] / N ** 2, R4[0, 1:] / N, R4[1:, 1:]
        S3, S4 = np.sum(h3i * R3), np.sum(G4i * R4)
        Gnn = Rnn - S4 / 2
        err = np.maximum(err, [abs(S3 - (6 / l0 ** 2 - 2 * Gnn)), abs(np.sum(h3i * DDN) - (-Rnn * N + 3 / l0 ** 2 * (1 - N))),
                               np.abs(R3 - DDN / N - Rij - (3 / l0 ** 2 - 1 / (l0 ** 2 * N)) * h3).max(), np.abs(Rni).max()])
    ok('leaves of any shape that bend evenly: R = 6/l^2 - 2 G_nn, Lap N = -R_nn N + 3(1 - N)/l^2 and the equation for R_ij hold, and no momentum crosses', err.max() < 1e-6, 'largest errors %.0e %.0e %.0e %.0e' % tuple(err))
    print('       with matter at rest on the leaf, -8 pi G rho = G_nn and -4 pi G rho = R_nn, R_ij = 4 pi G rho h_ij, these are the equations of the text')
    # one body, exactly: the four-space of Schwarzschild cut by r_s^2 = 1 - 2M/r - r^2/l^2
    M, l, worst = 0.02, 1.0, 0
    f = lambda r: 1 - 2 * M / r
    for r in np.linspace(0.06, 0.95, 40):
        rs2 = f(r) - r * r / l ** 2
        if rs2 < 1e-3:
            continue
        # unit tangent (tau_s, r_s), f tau_s^2 + r_s^2/f = 1; normal n_r-component f tau_s
        nr = lambda q: math.sqrt(f(q) - (f(q) - q * q / l ** 2))
        kth = nr(r) / r
        h = 1e-5
        kss = (nr(r + h) - nr(r - h)) / (2 * h)
        worst = max(worst, abs(kth - 1 / l), abs(kss - 1 / l))
    ok("Schwarzschild's four-space is cut by leaves r_s^2 = 1 - 2M/r - r^2/l^2, which bend by 1/l in every direction: one body, exactly", worst < 1e-8)
    # many lines through one point, first order
    m = np.array([0.5, 0.3, 0.2])
    U = rng.normal(size=(3, 4))
    U /= np.linalg.norm(U, axis=1)[:, None]

    def hh(x):
        s = np.zeros((4, 4))
        for a, u in zip(m, U):
            rho = math.sqrt(x @ x - (x @ u) ** 2)
            s += 2 * a * (np.eye(4) - 2 * np.outer(u, u)) / rho
        return s
    eps = 1e-4
    w = 0
    for _ in range(6):
        x = rng.normal(size=4)
        x /= np.linalg.norm(x)
        if min(math.sqrt(1 - (x @ u) ** 2) for u in U) < 0.35:
            continue
        a, b = (geometry(lambda y: np.eye(4) + s * eps * hh(y), x)[3] for s in (1, -1))
        w = max(w, np.abs(a - b).max() / (2 * eps))
    ok('the field 2m(1 - 2uu)/rho of lines through one point solves the linear equations without matter', w < 1e-4, 'largest entry %.0e' % w)

    def leaf(r, z, e):
        q = r * z
        for a, u in zip(m, U):
            p = z @ u
            q = q + e * 2 * a * (math.asin(p) * u - math.sqrt(1 - p * p) * z)
        return q
    phi = lambda r, z: -sum(a / r * F3(math.acos(z @ u)) for a, u in zip(m, U))
    w1 = w2 = 0
    for _ in range(20):
        r = rng.uniform(0.7, 1.5)
        z = rng.normal(size=4)
        z /= np.linalg.norm(z)
        if min(math.sqrt(1 - (z @ u) ** 2) for u in U) < 0.3:
            continue
        B = np.linalg.svd(z[None])[2][1:]                                            # three directions along the leaf
        h = 1e-4

        def pull(e):
            at = lambda t, v: leaf(r + t, math.cos(np.linalg.norm(v)) * z + (math.sin(np.linalg.norm(v)) / np.linalg.norm(v) * v if np.linalg.norm(v) else 0), e)
            d = [(at(h, 0 * z) - at(-h, 0 * z)) / (2 * h)] + [(at(0, h * v) - at(0, -h * v)) / (2 * h) for v in B]
            d = np.array(d)
            return d @ (np.eye(4) + e * hh(leaf(r, z, e))) @ d.T
        e = 1e-4
        first = (pull(e) - pull(-e)) / (2 * e)
        want = 2 * phi(r, z) * np.diag([1, -r * r, -r * r, -r * r])
        w1 = max(w1, np.abs(first - want).max())
    ok('the leaves r z + 2 sum m [arcsin(z.u) u - sqrt(1 - (z.u)^2) z] have the distance 1 + Phi, the lengths 1 - Phi and no mixed part, with Phi = -sum (m/r) F_3', w1 < 1e-4, 'largest error %.0e' % w1)
    # K_ij = h_ij / r to first order: h = r^2 (1 - 2 Phi), Phi ~ 1/r, N = 1 + Phi
    P = 1e-6
    hr = lambda r: r * r * (1 - 2 * P / r)
    ok('and they bend evenly, by 1/r', abs((hr(1.001) - hr(0.999)) / 0.002 / (2 * (1 + P)) / hr(1) - 1) < 1e-11)
    # matter at rest in a closed space of any size a(r): Phi = f/a, Lap and 3 on the unit sphere
    q1, q2, q3 = rng.normal(size=(4, 4)), rng.normal(size=4), 0.3
    f0 = lambda z: 0.2 * (z @ q1 @ z) + 0.3 * (z @ q2) ** 3
    size = lambda r: 1 + q3 * r + 0.4 * r * r
    ball = lambda y: np.r_[1 - y @ y, 2 * y] / (1 + y @ y)                                # stereographic coordinates of the three-sphere

    def closed(e):
        return lambda x: np.diag(np.r_[1 + 2 * e * f0(ball(x[1:])) / size(x[0]), np.ones(3) * size(x[0]) ** 2 * (1 - 2 * e * f0(ball(x[1:])) / size(x[0])) * 4 / (1 + x[1:] @ x[1:]) ** 2])
    v = 0
    for _ in range(4):
        x = np.r_[rng.uniform(0, 0.5), rng.normal(size=3) * 0.3]
        e, part = 1e-4, []
        for s in (1, -1):
            G4, Gi, _, R4 = geometry(closed(s * e), x)
            part.append((R4[0, 0] / G4[0, 0] - 0.5 * np.sum(Gi * R4), R4[0, 1:]))
        dG, dRn = (part[0][0] - part[1][0]) / (2 * e), (part[0][1] - part[1][1]) / (2 * e)
        S3 = lambda y: 4 * np.eye(3) / (1 + y @ y) ** 2
        g3, g3i, Gm, _ = geometry(S3, x[1:])
        lap = np.sum(g3i * scalar(lambda y: f0(ball(y)), x[1:], Gm))
        v = max(v, abs(dG + 2 * (lap + 3 * f0(ball(x[1:]))) / size(x[0]) ** 3), np.abs(dRn).max())
    ok('the same equation holds in a closed space of any size a(r), (Lap + 3) Phi = -a^2 dG_nn/2 with Phi = f/a, and no momentum crosses: that of cosmology for matter at rest', v < 1e-4, 'largest error %.0e' % v)
    # the leaf with shear: the general equations, any metric
    v = 0
    for _ in range(6):
        A0, A1, A2 = (rng.normal(size=s) * 0.12 for s in ((4, 4), (4, 4, 4), (4, 4, 4, 4)))
        n0, n1, n2 = rng.uniform(0.8, 1.3), rng.normal(size=4) * 0.3, rng.normal(size=(4, 4)) * 0.3
        hx = lambda y: (lambda q: np.eye(3) + (q + q.T)[1:, 1:])(A0 + np.einsum('k,kij->ij', y, A1) + np.einsum('k,l,klij->ij', y, y, A2))
        Nx = lambda y: n0 + n1 @ y + y @ n2 @ y

        def gx(y):
            q = np.zeros((4, 4))
            q[0, 0], q[1:, 1:] = Nx(y) ** 2, hx(y)
            return q
        _, gi, _, R4 = geometry(gx, np.zeros(4))
        h3, h3i, Gam3, R3 = geometry(lambda x: hx(np.r_[0, x]), np.zeros(3))
        d = 1e-3

        def KK(s):
            y = np.r_[s, 0, 0, 0]
            e0 = np.r_[d, 0, 0, 0]
            dh = (-hx(y + 2 * e0) + 8 * hx(y + e0) - 8 * hx(y - e0) + hx(y - 2 * e0)) / (12 * d)
            return np.linalg.inv(hx(y)) @ dh / (2 * Nx(y))
        K = KK(0)
        dK = (-np.trace(KK(2 * d)) + 8 * np.trace(KK(d)) - 8 * np.trace(KK(-d)) + np.trace(KK(-2 * d))) / (12 * d)
        N = n0
        lapN = np.sum(h3i * scalar(lambda x: Nx(np.r_[0, x]), np.zeros(3), Gam3))
        Rnn = R4[0, 0] / N ** 2
        Gnn = Rnn - np.sum(gi * R4) / 2
        v = max(v, abs(np.sum(h3i * R3) - (np.trace(K) ** 2 - np.trace(K @ K) - 2 * Gnn)), abs(dK + lapN + (np.trace(K @ K) + Rnn) * N))
    ok('for any leaves R = K^2 - K_ij K^ij - 2 G_nn and dK/dl = -Lap N - (K_ij K^ij + R_nn) N, so with K = 3/l and shear s: Lap N = 4 pi G rho N + 3(1 - N)/l^2 - s^2 N', v < 1e-6, 'largest error %.0e' % v)

# ------------------------------------------------------------------------------------------------------------- G

G, C, AU = 4.30091e-6, 299792.458, 206264.806                                          # kpc (km/s)^2/Msun, km/s, AU in a parsec


def ours():
    print('G. Our own galaxy')
    Mb, k, H0 = 6.03e10, 35, 0.07                                                      # km/s/kpc
    l = math.sqrt(k * G * Mb / (C * H0))
    close = 3 * math.pi / 8 * C ** 2 * l / G
    alone = 8 / (3 * math.pi) * G * Mb / C ** 2
    print('       l = %.2f kpc, the mass that would close the leaf %.2e suns, %.2f million times the visible mass, which closes a leaf of %.0f AU' % (l, close, close / Mb / 1e6, alone * 1e3 * AU))
    ok('l = 20.8 kpc, the visible mass would close a leaf of 505 AU, and the closing mass is 8.5 million times the visible one', abs(l - 20.8) < 0.01 and abs(alone * 1e3 * AU - 505) < 1 and abs(close / Mb / 1e6 - 8.5) < 0.05 and abs(close / Mb - l / alone) < 1)
    V3 = math.pi ** 2 * l ** 3                                                          # the leaf of events
    ok('it is the curvature 6/l^2 of the leaf in Einstein\'s units, 3 V/(8 pi G l^2) c^2, and times l the edge term (1/8 pi G) of the flat ball', abs(3 / l ** 2 * V3 / (8 * math.pi * G) * C ** 2 / close - 1) < 1e-12 and abs(3 / l * V3 / (8 * math.pi * G) * C ** 2 / (close * l) - 1) < 1e-12)
    turn = lambda V, R: (V / C) ** 2 * l / R
    print('       over the length l the fiber turns by l V^2/(c^2 R): %.1e at the Sun (229 km/s at 8.2 kpc), %.1e at R = l (200 km/s)' % (turn(229, 8.2), turn(200, l)))
    ok('at the Sun about a millionth of a radian', 1e-6 < turn(229, 8.2) < 2e-6)
    m = quad(lambda c: F3(c) * np.sin(c) ** 2, 0, math.pi / 2)[0] / quad(lambda c: np.sin(c) ** 2, 0, math.pi / 2)[0]
    ok('the mean of F_3 over the events is -4/(3 pi), so at a fixed bending the volume falls by the share 4m/(pi l)', abs(m + 4 / (3 * math.pi)) < 1e-10)
    # what bends the fiber is the pull: V^2 = R N'/N along the flat ruler, R = l tan chi
    c, h = 0.4, 1e-5
    pull = -(F3(c + h) - F3(c - h)) / (2 * h)                                           # d ln N/d chi in units of GM/(c^2 l), to first order
    t = math.tan(c)
    ok('the bending -grad ln N of the fiber is V^2/R with the flat ruler R = l tan chi', abs(pull - (1 + 3 * t * t) / (t * math.sqrt(1 + t * t)) / t) < 1e-8)

# ------------------------------------------------------------------------------------------------------------- H


def half():
    print('H. Half a line')
    e1 = e2 = 0
    for c in (0.3, 1.1, 2.0, 2.9):
        a = quad(lambda t: 1 / (1 - 2 * t * math.cos(c) + t * t), 0, np.inf)[0] / math.pi
        b = quad(lambda t: 1 / (1 + 2 * t * math.cos(c) + t * t), 0, np.inf)[0] / math.pi
        e1 = max(e1, abs(a - (1 - c / math.pi) / math.sin(c)), abs(a + b - 1 / math.sin(c)))
        g = lambda q: (1 - q / math.pi) * F3(q)
        h = 1e-4
        lap = (g(c + h) - 2 * g(c) + g(c - h)) / h ** 2 + 2 / math.tan(c) * (g(c + h) - g(c - h)) / (2 * h)
        e2 = max(e2, abs(lap + 3 * g(c) - 8 / math.pi * math.cos(c)))
    ok('half a line has the potential (1 - chi/pi)/sin chi, and the two halves add up to 1/sin chi', e1 < 1e-9)
    ok('(Lap + 3)[(1 - chi/pi) F_3] = (8/pi) cos chi, a linear function, which only other matter can take up', e2 < 1e-4)
    # div of the trace-reversed field of half lines from the origin: proportional to sum m u / |x|^2

    def field(x, lines):
        s = np.zeros((4, 4))
        for a, u in lines:
            r = np.linalg.norm(x)
            c = math.acos(np.clip(x @ u / r, -1, 1))
            s += a * np.outer(u, u) * (math.pi - c) / (math.pi * r * math.sin(c))
        return s

    def div(x, lines, h=1e-4):
        return sum((field(x + h * e, lines) - field(x - h * e, lines))[k] / (2 * h) for k, e in enumerate(np.eye(4)))
    m = np.array([0.5, 0.8, 0.4])
    U = rng.normal(size=(3, 4))
    U /= np.linalg.norm(U, axis=1)[:, None]
    rest = -(m[:, None] * U).sum(0)
    w1 = w2 = 0
    for _ in range(20):
        x = rng.normal(size=4)
        d = div(x, list(zip(m, U)))
        w1 = max(w1, np.abs(d - (m[:, None] * U).sum(0) / (math.pi * (x @ x))).max())
        w2 = max(w2, np.abs(div(x, list(zip(m, U)) + [(np.linalg.norm(rest), rest / np.linalg.norm(rest))])).max())
    ok('the divergence of the field of half lines from one point is sum m u/(pi |x|^2)', w1 < 1e-5)
    ok('it vanishes exactly if the momenta add up to zero at the point', w2 < 1e-5)

# ------------------------------------------------------------------------------------------------------------- I


def apart():
    print('I. How well records tell two references apart')
    gx, gw = np.polynomial.legendre.leggauss(60)
    gx, gw = (gx + 1) / 2, gw / 2
    n = 64
    ph = 2 * np.pi * np.arange(n) / n
    A, B, D = np.meshgrid(gx, ph, ph, indexing='ij')
    W = np.broadcast_to(gw[:, None, None] / n ** 2, A.shape)
    Z = np.array([np.sqrt(A) * np.exp(1j * B), np.sqrt(1 - A) * np.exp(1j * D), np.ones_like(A)])
    dens = lambda T: abs(np.einsum('i,iabc->abc', T.conj() @ J, Z)) ** -4.0
    e = np.zeros(3)
    T0 = np.array([0, 0, 1.0])
    for _ in range(12):
        S, T = (boost(rng.uniform(0.1, 0.8), unit()) @ T0 for _ in range(2))
        p, q = dens(S), dens(T)
        kl = (W * p * np.log(p / q)).sum()
        # the amplitude of T is (1 - |t|^2)/(1 - w* t)^2, and the overlap of two is theirs
        amp = lambda Q: (lambda t: (1 - np.vdot(t, t).real) / (1 - np.einsum('i,iabc->abc', t, Z[:2].conj())) ** 2)(Q[:2] / Q[2])
        ov = abs((W * amp(S).conj() * amp(T)).sum()) ** 2
        e = np.maximum(e, [abs((W * p).sum() - 1), abs(kl - 4 * math.log(abs(form(S, T)))), abs(ov - abs(form(S, T)) ** -4)])
    ok('the chance to find the state of one reference in that of another is |<S,T>|^-4', e[2] < 1e-9)
    ok('the relative entropy of their records is minus its logarithm, 4 ln|<S,T>|', e[0] < 1e-9 and e[1] < 1e-9, 'largest error %.0e' % e[1])
    worst = 0
    for _ in range(100):                                                         # a source A, a state S, a complete set of ends U
        A = cn(5, 5)
        A, S = A + A.conj().T, cn(5)
        S /= np.linalg.norm(S)
        U = np.linalg.qr(cn(5, 5))[0]
        a = U.conj().T @ S
        w, p = U.conj().T @ A @ S / a, abs(a) ** 2
        m = np.vdot(S, A @ S).real
        worst = max(worst, abs((p * w).sum() - m), abs((p * (w.real - m) ** 2).sum() + (p * w.imag ** 2).sum() - (np.vdot(S, A @ A @ S).real - m * m)))
    def mean():                                                                  # the mean of a group of null records
        q = np.array([np.append(unit(), np.exp(1j * rng.uniform(0, 6.3))) for _ in range(4)])
        return sum(a * np.outer(x, x.conj()) for a, x in zip(rng.uniform(0.2, 1, 4), q)) @ J
    im = {}
    for _ in range(40):
        Y = (mean(), mean())
        for L in range(2, 7):
            for w in itertools.product((0, 1), repeat=L):
                if w == min(w[i:] + w[:i] for i in range(L)):
                    P = np.eye(3)
                    for c in w:
                        P = P @ Y[c]
                    im[w] = max(im.get(w, 0), abs(np.trace(P).imag) / np.prod([np.linalg.norm(Y[c]) for c in w]))
    K = Y[0] @ Y[1] - Y[1] @ Y[0]
    w6 = np.trace(Y[0] @ Y[0] @ Y[1] @ Y[1] @ Y[0] @ Y[1])
    ok('of all traces of products of two groups the first with an imaginary part have six factors, and together they are tr [Y1, Y2]^3', sorted(w for w in im if im[w] > 1e-9) == [(0, 0, 1, 0, 1, 1), (0, 0, 1, 1, 0, 1)] and abs(np.trace(K @ K @ K) - 6j * w6.imag) < 1e-10 * max(1, abs(w6)))
    ok('with both ends held: the mean of the first half over the ends is the expectation value, that of the second is zero, and their variances add up to that of the source', worst < 1e-10)

# ------------------------------------------------------------------------------------------------------------- J


def lists():
    print('J. Small errors in lists of events, with the inverse maps')
    ref = lambda T: -np.eye(3) - 2 * np.outer(T, T.conj() @ J)
    act = lambda M, z: (lambda Z: Z[:2] / Z[2])(M @ np.vstack([z, np.ones(z.shape[1])]))
    lnh = lambda z, u: (lambda w: np.log(abs(1 + w) / abs(1 - w)))(u.conj() @ z)
    for r2, r3, al in ((0.95, 0.95, math.pi / 2), (0.6, 1.2, 1.1), (1.5, 0.4, 0.8)):
        T1 = np.array([0, 0, 1.0 + 0j])
        u2, u3 = np.array([1.0 + 0j, 0]), np.array([math.cos(al) + 0j, math.sin(al)])
        T = [math.cosh(r) * T1 + math.sinh(r) * np.append(u, 0) for r, u in ((r2, u2), (r3, u3))]
        x = math.atanh(math.cos(al / 2))
        n = [math.floor(x / r) + 1 for r in (r2, r3)]
        S = math.exp(4 * max(n[0] * r2, n[1] * r3))
        y = 0.5 * (x + min(n[0] * r2, n[1] * r3))
        M = [np.linalg.matrix_power(ref(t) @ ref(T1), q) for t, q in zip(T, n)]
        z = unit(40000)
        s2, s3 = (np.sign(np.median(lnh(act(m, z), u) - lnh(z, u))) for m, u in ((M[0], u2), (M[1], u3)))
        h = [lambda q: s2 * lnh(q, u2), lambda q: s3 * lnh(q, u3)]
        maps = {(0, 1): M[0], (0, -1): np.linalg.inv(M[0]), (1, 1): M[1], (1, -1): np.linalg.inv(M[1])}
        own = lambda k, q: k[1] * h[k[0]](q) > 2 * y                                     # the set of a map
        inv = lambda k: (k[0], -k[1])
        disjoint = (sum(own(k, z).astype(int) for k in maps) <= 1).all()
        pp = all(own(k, act(m, z[:, ~own(inv(k), z)])).all() for k, m in maps.items())
        inU = lambda q: ~own((0, -1), q) & ~own((1, -1), q)
        long = 3 if S ** 3 < 1e11 else 2                                                   # longer words lose their digits
        words = [[k] for k in ((0, 1), (1, 1))]                                            # the first move is A or B
        for _ in range(long - 1):
            W2, words = words, [w + [k] for w in words for k in maps if k != inv(w[-1])]
        zu = z[:, inU(z)][:, :150]
        alone = True
        for w in words:
            q = zu
            for k in w:
                q = act(maps[k], q)
            hit = np.zeros(q.shape[1], int)
            for v in words:
                p = q
                for k in reversed(v):
                    p = act(maps[inv(k)], p)
                hit += inU(p)
            alone &= (hit == 1).all()
        ok('distances %.2f and %.2f, angle %.2f: each of the four maps has a set of its own, and the images of the %d words of %d factors are disjoint' % (r2, r3, al, len(words), long), disjoint and pp and len(words) == 2 * 3 ** (long - 1) and alone and S > 3,
           'n = %d, %d, power ln 3/ln S = %.3f' % (n[0], n[1], math.log(3) / math.log(S)))
        # one factor more: the part that ends in the map k is the sum of the parts that do not end in its inverse, moved by k
        g = lambda q: np.maximum(0, np.minimum(1, 0.5 * np.minimum(h[0](q), h[1](q)) + y))      # vanishes off U
        q = z[:, :400]

        def total(ws, q):
            s = np.zeros(q.shape[1])
            for w in ws:
                p = q
                for k in reversed(w):
                    p = act(maps[inv(k)], p)
                s += g(p)
            return s
        same = all(np.allclose(total([w for w in words if w[-1] == k], q), total([w for w in W2 if w[-1] != inv(k)], act(maps[inv(k)], q)), atol=1e-7) for k in maps)
        ok('       the sum over words with one factor more, part by part, is three times the sum before, moved; no sum exceeds the largest value', 3 * len(W2) == len(words) and same and total(words, z).max() <= 1 + 1e-12)
    for rho, top in ((1.0, 0.8), (2.0, 0.4)):                                       # all words of up to n reflections, the sign turned at each step
        T = [np.array([0, 0, 1.0]), np.array([math.sinh(rho), 0, math.cosh(rho)]), np.array([0, math.sinh(rho), math.cosh(rho)])]
        R = [ref(t.astype(complex)) for t in T]
        sl = []
        for _ in range(5):
            z, e = unit(), unit()
            e = e - z * np.vdot(z, e).real
            level, m, data = [(-1, np.c_[z, math.cos(1e-5) * z + math.sin(1e-5) * e / np.linalg.norm(e)])], 1, []
            for n in range(1, 10):
                level = [(j, act(R[j], q)) for i, q in level for j in range(3) if j != i]
                m += len(level)
                s, last = np.array([np.linalg.norm(q[:, 0] - q[:, 1]) for _, q in level]), np.array([i for i, _ in level])
                data.append((max(s[last != j].sum() for j in range(3)) / m, 1 / m))
            d = np.log(np.array(data[3:]))
            sl.append(np.polyfit(d[:, 0], d[:, 1], 1)[0])
        ok('two close lines carried around by all words: at a right angle and the distance %.0f the power is at most about %.2f, where %.2f is proved' % (rho, np.median(sl), math.log(3) / 4 / rho), math.log(3) / 4 / rho < np.median(sl) < top)
    b = math.log(3) / (4 * math.log(1 + math.sqrt(2)))
    ok('at a right angle just beyond log(1 + sqrt 2) the power is 0.31', abs(b - 0.3116) < 5e-5, '%.4f' % b)

# ------------------------------------------------------------------------------------------------------------- K

Zs = np.array([0.295, 0.510, 0.706, 0.934, 1.321, 1.484, 2.330])                      # DESI DR2, Table IV of arXiv:2503.14738
OBS = np.array([7.942, 13.588, 21.863, 17.351, 19.455, 21.576, 17.641, 27.601, 14.176, 30.512, 12.817, 38.988, 8.632])
ERR = np.array([0.075, 0.167, 0.425, 0.177, 0.330, 0.152, 0.193, 0.318, 0.221, 0.760, 0.516, 0.531, 0.101])
CORR = (-0.459, -0.404, -0.416, -0.434, -0.500, -0.431)


def static(Om):
    def rhs(s, y):
        r, rp, N, D = y
        return [rp, (1 - rp * rp) / (2 * r) - 2 - 1.5 * Om * r, D, (1.5 * Om - 2 / r) * N - 2 * D * rp / r]
    h = 1e-5
    far, end = lambda s, y: y[2] - 1 / 3.6, lambda s, y: y[0] - 1e-6
    far.terminal, end.terminal, end.direction = True, True, -1
    sol = solve_ivp(rhs, [h, 1.6], [h - h * h / 2, 1 - h, 1 - h + Om * h * h / 4, -1 + Om * h / 2], events=(far, end), rtol=1e-9, atol=1e-11, method='DOP853', dense_output=True, max_step=0.01)
    S = np.linspace(h, sol.t[-1], 4000)
    s = np.array([brentq(lambda s: sol.sol(s)[2] - 1 / (1 + q), S[50], S[-1]) for q in Zs])
    r, _, N, D = sol.sol(s)
    return r / N, -N / D


def flat(Om):
    e = lambda y: (1 + Om * ((1 + y) ** 3 - 1)) ** -0.5
    return np.array([quad(e, 0, q)[0] for q in Zs]), e(Zs)


def shapes(out):
    print('K. The clustering distances with a ruler of its own at each of six depths')
    cov = [np.outer(ERR[i:i + 2], ERR[i:i + 2]) * np.array([[1, c], [c, 1]]) for i, c in zip(range(1, 13, 2), CORR)]

    def each(f, Om):
        m, d = f(Om)
        rows = []
        for j in range(6):
            x, o, W = np.array([m[j + 1], d[j + 1]]), OBS[1 + 2 * j:3 + 2 * j], np.linalg.inv(cov[j])
            a = x @ W @ o / (x @ W @ x)
            rows.append((Zs[j + 1], a, (x @ W @ x) ** -0.5, (o - a * x) @ W @ (o - a * x)))
        return rows
    tot = lambda f, Om: sum(r[3] for r in each(f, Om))
    a = each(static, 1.0)
    bs = minimize_scalar(lambda o: tot(static, o), bounds=(0.6, 1.6), method='bounded', options=dict(xatol=1e-5)).x
    bf = minimize_scalar(lambda o: tot(flat, o), bounds=(0.1, 0.6), method='bounded', options=dict(xatol=1e-5)).x
    print('       static sky: chi^2 %.2f at the critical density (chance %.2f), least %.2f at %.3f; flat model: %.2f at 0.297, least %.2f at %.3f' % (tot(static, 1), chi2.sf(tot(static, 1), 6), tot(static, bs), bs, tot(flat, 0.297), tot(flat, bf), bf))
    print('       rulers c/(H0 r_d) at the critical density: ' + ', '.join('%.2f +- %.2f at %.3f' % (r[1], r[2], r[0]) for r in a))
    w = np.array([r[2] ** -2 for r in a[:5]])
    mean = (w * [r[1] for r in a[:5]]).sum() / w.sum()
    ok('the shapes agree with the critical density, 8.6 for six pairs against 6.2', abs(tot(static, 1) - 8.59) < 0.02 and abs(tot(flat, bf) - 6.21) < 0.02)
    ok('one ruler serves the depths up to 1.5, and at 2.33 c/(H0 r_d) is 6 percent less, so the ruler is 6 percent longer there', max(abs(r[1] - mean) / r[2] for r in a[:5]) < 1.5 and abs(1 - a[5][1] / mean - 0.06) < 0.005, 'mean %.2f, at 2.33 %.2f' % (mean, a[5][1]))
    with open(os.path.join(out, 'clustering_shapes.csv'), 'w', newline='') as g:
        q = csv.writer(g)
        q.writerow(['model', 'density', 'redshift', 'ruler_c_over_H0_rd', 'its_error', 'chi2_of_the_pair'])
        for name, f, o in (('static sky', static, 1.0), ('static sky', static, bs), ('flat expanding model', flat, bf)):
            for r in each(f, o):
                q.writerow([name, '%.4f' % o, r[0], '%.3f' % r[1], '%.3f' % r[2], '%.3f' % r[3]])

# ------------------------------------------------------------------------------------------------------------- L


def together():
    print('L. Leaves whose volumes are held together')
    M = np.array([1.0, 2.0, 5.0, 9.0])
    for n, name in ((3, 'volumes'), (4, 'four-volumes')):
        r = minimize(lambda q: -(M * np.exp(q)).sum(), np.zeros(4), constraints=dict(type='eq', fun=lambda q: np.exp(n * q).sum() - 4), tol=1e-13)
        l = np.exp(r.x)
        s = M / l ** (n - 1)
        ok('the sum of M l at a fixed sum of the %s is stationary where M/l^%d is one number, V^%s ~ M' % (name, n - 1, '4' if n == 3 else '3'), np.ptp(s) / s.mean() < 1e-4)


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument('--out', default='.')
    a = p.parse_args(argv)
    functions()
    centrades()
    light()
    frames()
    complexified()
    bent()
    ours()
    half()
    apart()
    lists()
    shapes(a.out)
    together()
    print('\n%d of %d checks hold' % (good, all_))
    raise SystemExit(good != all_)


if __name__ == '__main__':
    main()
