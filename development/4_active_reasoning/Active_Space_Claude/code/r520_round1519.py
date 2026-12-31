#!/usr/bin/env python3
"""r520_round1519.py   (December 30, 2026)

Checks for R1519: what records hold a reference, and the points of ChatGPT's review of R1518.

A  The chance of a report as a function of the source: what holds a reference, added over the directions, is the square of
   the slope; lifts, events and rays; a share of the signs kept (event paper).
B  Six lifts without their signs (Paper I and the event paper; the example and its threshold are ChatGPT's).
C  Three reports on one complex line: the best power is a dimension, and it holds itself (event paper; the proof of the
   end point is ChatGPT's).
D  One choice of the charge and of the lepton that can be light (records paper; the short proof is ChatGPT's).
E  The charged leptons: the branch of Koide's relation, and the matrix with a partner (records paper).
F  One scale for the partners of all neutrinos (records paper).
G  Counted relations and a Gaussian field: the links of a body with itself (counting and network papers).
H  Nine readings of the pole on the clustering distances (Paper IV). Needs r520_static_sky.py and the two scripts that it
   loads, r520_hubble_law.py and r520_sparc_leaf_fits.py, beside this file.
I  The constant of the potential on a closed leaf (Paper III).
J  Five references in balance: which distances are kept (Paper II).
K  Four gluons in one order, two of either helicity: the residue as a product of two vertices (vertex paper).

Needs NumPy, SciPy and SymPy. Ends with an error if a check fails. About a minute.
"""
import itertools
import math
import os
import sys

import numpy as np
from scipy.optimize import brentq, minimize, minimize_scalar, nnls
from scipy.stats import chi2

good = all_ = 0


def ok(name, val, note=""):
    global good, all_
    all_ += 1
    good += bool(val)
    print(("  ok    " if val else "  FAILS ") + name + ("  [" + note + "]" if note else ""))


J = np.diag([1.0, 1, -1])
ip = lambda A, B: A.conj() @ J @ B                                              # negative on references, zero on null lines
T0 = np.array([0, 0, 1], complex)
null = lambda z: np.append(z, 1.0 + 0j)                                         # the null line of a lift at T0


def rand_lift(rng):
    v = rng.normal(size=2) + 1j * rng.normal(size=2)
    return v / np.linalg.norm(v)


def rand_ref(rng, size=1.2):
    t = rand_lift(rng) * math.tanh(size * rng.random())
    return np.append(t, 1.0) / math.sqrt(1 - np.linalg.norm(t) ** 2)


def directions(T, rng):
    """four orthonormal directions at T: u, iu, v, iv"""
    out = []
    for _ in range(2):
        v = rng.normal(size=3) + 1j * rng.normal(size=3)
        v = v + T * ip(T, v)
        for w in out:
            v = v - w * ip(w, v)
        out.append(v / math.sqrt(ip(v, v).real))
    return [out[0], 1j * out[0], out[1], 1j * out[1]]


def slopes(f, T, dirs, h=4e-3):
    """first and second derivatives of f along unit-speed geodesics from T"""
    d1, d2 = [], []
    for u in dirs:
        g = lambda s: f(math.cosh(s) * T + math.sinh(s) * u)
        a, b, c, d, e = g(-2 * h), g(-h), g(0.0), g(h), g(2 * h)
        d1.append((a - 8 * b + 8 * d - e) / (12 * h))
        d2.append((-a + 16 * b - 30 * c + 16 * d - e) / (12 * h * h))
    return np.array(d1), np.array(d2)


chance = lambda T, Z: abs(ip(T, Z)) ** -4                                       # of the null line Z = (z, 1), for a source at T


def holding():
    print("A. What records hold a reference")
    rng = np.random.default_rng(1519)
    worst, single = 0.0, 0.0
    for _ in range(40):
        T = rand_ref(rng)
        dirs = directions(T, rng)
        Zs = [null(rand_lift(rng)) for _ in range(int(rng.integers(1, 7)))]
        c = rng.random(len(Zs))
        P = lambda S: sum(a * chance(S, Z) for a, Z in zip(c, Zs))
        _, h2 = slopes(P, T, dirs)
        g1, g2 = slopes(lambda S: math.log(P(S)), T, dirs)
        worst = max(worst, abs(h2.sum()) / P(T), abs(g2.sum() + (g1 ** 2).sum()))
        g1, g2 = slopes(lambda S: math.log(chance(S, Zs[0])), T, dirs)
        single = max(single, abs((g1 ** 2).sum() - 16), abs(g2.sum() + 16))
    ok("however a report gathers null lines into classes, its chance is harmonic in the source T, and along four orthogonal geodesics the second derivatives of its logarithm add up to minus the square of the steepest slope; for one lift the square is 16 at every T", worst < 1e-6 and single < 1e-6, "largest misses %.0e and %.0e" % (worst, single))

    worst = 0.0
    for _ in range(30):
        z = rand_lift(rng)
        dirs = directions(T0, rng)
        for turns in ((1, -1), (1, 1j, -1, -1j), tuple(np.exp(2j * math.pi * np.arange(48) / 48))):
            P = lambda S: np.mean([chance(S, null(a * z)) for a in turns])
            g1, g2 = slopes(lambda S: math.log(P(S)), T0, dirs)
            worst = max(worst, np.abs(g1).max(), abs(g2.sum()))
        # the two lifts of an event with their amplitudes added; the state then has the norm (1 + 1/cosh^2 2d)/2 at the distance d
        A = lambda S: abs(ip(null(z), S) ** -2 + ip(null(-z), S) ** -2) ** 2 / (4 * 0.5 * (1 + 1 / (2 * abs(ip(T0, S)) ** 2 - 1) ** 2))
        g1, g2 = slopes(lambda S: math.log(A(S)), T0, dirs)
        worst = max(worst, np.abs(g1).max(), abs(g2.sum()))
    ok("reports of events of T0, of rays, or of anything that a turn about T0 leaves alone have the slope zero at T0, and there the second derivatives add up to zero, for chances added and for amplitudes added alike", worst < 1e-6, "largest miss %.0e" % worst)
    t = rand_lift(rng) * 0.4
    zs = rng.normal(size=(200000, 4)).view(complex)
    zs /= np.linalg.norm(zs, axis=1)[:, None]
    amp = lambda s, z: (1 - np.linalg.norm(t) ** 2) / (1 - z.conj() @ (s * t)) ** 2
    nrm = np.mean(np.abs((amp(1, zs) + amp(-1, zs)) / 2) ** 2)
    ok("the norm used there", abs(nrm - 0.5 * (1 + ((1 - 0.16) / (1 + 0.16)) ** 2)) < 5e-3, "%.4f and %.4f" % (nrm, 0.5 * (1 + ((1 - 0.16) / (1 + 0.16)) ** 2)))

    # a balanced list with a share p of the signs kept
    worst, sums, rule = 0.0, 0.0, True
    for _ in range(12):
        zl = np.array([rand_lift(rng) for _ in range(9)])
        M = np.vstack([zl.real.T, zl.imag.T, 50 * np.ones(9)])
        w, res = nnls(M, np.array([0, 0, 0, 0, 50.0]))
        if res > 1e-9:
            continue
        w /= w.sum()
        S = np.array([[(np.conj(zl) @ e).real for e in np.array([[1, 0], [1j, 0], [0, 1], [0, 1j]])]])[0].T   # Re<z,e> for the four real unit vectors e
        q = lambda u: float((w * (np.conj(zl) @ u).real ** 2).sum())
        for p in (0.0, 0.3, 0.8, 1.0):
            L = lambda S_: sum(a * (p * math.log(chance(S_, null(z))) + (1 - p) * math.log(0.5 * (chance(S_, null(z)) + chance(S_, null(-z))))) for a, z in zip(w, zl))
            dirs = directions(T0, rng)
            g1, g2 = slopes(L, T0, dirs)
            want = [4 * ((5 - 4 * p) * q(u[:2]) - q(1j * u[:2]) - 1) for u in dirs]
            worst = max(worst, np.abs(g1).max(), np.abs(g2 - want).max())
            sums = max(sums, abs(g2.sum() + 16 * p))
    ok("in a balanced list of lifts with a share p of the signs kept the second derivative along u is 4[(5 - 4p) q(u) - q(iu) - 1], q(u) the mean of (Re<u,z>)^2, and over four directions it adds up to -16p", worst < 1e-6 and sums < 1e-6, "largest misses %.0e, %.0e" % (worst, sums))
    e = np.array([[1, 0], [1j, 0], [0, 1], [0, 1j]])
    L8 = lambda S_: np.mean([math.log(0.5 * (chance(S_, null(z)) + chance(S_, null(-z)))) for z in e])
    g1, g2 = slopes(L8, T0, directions(T0, rng))
    small = [L8(np.append(0.15 * rand_lift(rng), 1) / math.sqrt(1 - 0.0225)) for _ in range(200)]
    ok("without signs the second derivatives all vanish exactly for lists with one mean square in every direction, as the eight lifts +-e1, +-ie1, +-e2, +-ie2 have, and T0 is then held at the fourth order", np.abs(g2).max() < 1e-7 and max(small) < L8(T0) - 1e-4, "ln p at the distance 0.15: %.5f to %.5f against 0" % (min(small), max(small)))
    # a saddle, or a maximum of the fourth order
    saddles, worst, top, worst2, top2 = 0, 0.0, -9.0, 0.0, -9.0
    for _ in range(60):
        zl = np.array([rand_lift(rng) for _ in range(int(rng.integers(1, 9)))])
        w = rng.dirichlet(np.ones(len(zl)))
        A_, B_ = np.column_stack([zl[:, 0].real, zl[:, 0].imag, zl[:, 1].real, zl[:, 1].imag]), np.column_stack([-zl[:, 0].imag, zl[:, 0].real, -zl[:, 1].imag, zl[:, 1].real])
        ev = np.linalg.eigvalsh(4 * ((A_.T * w) @ A_ * 5 - (B_.T * w) @ B_ - np.eye(4)))
        saddles += ev[0] < -1e-6 and ev[-1] > 1e-6
        fr = np.vstack([np.linalg.qr(rng.normal(size=(4, 4)))[0].T for _ in range(int(rng.integers(1, 4)))])           # four lifts at right angles, once or more
        k = np.repeat(rng.dirichlet(np.ones(len(fr) // 4)), 4) / 4
        zf, u, x = fr[:, [0, 2]] + 1j * fr[:, [1, 3]], rand_lift(rng), 0.02
        v = np.conj(zf) @ u
        a, b = v.real, v.imag
        S_ = np.append(x * u, 1) / math.sqrt(1 - x * x)
        val = sum(c * math.log(0.5 * (chance(S_, null(z)) + chance(S_, null(-z)))) for c, z in zip(k, zf))
        want = (k * (b ** 4 - 22 * a ** 2 * b ** 2 - 15 * a ** 4 - 1)).sum()
        worst, top = max(worst, abs(val / x ** 4 - want)), max(top, want)
        A = lambda S, z: abs(ip(null(z), S) ** -2 + ip(null(-z), S) ** -2) ** 2 / (4 * 0.5 * (1 + 1 / (2 * abs(ip(T0, S)) ** 2 - 1) ** 2))
        val = sum(c * math.log(A(S_, z)) for c, z in zip(k, zf))
        want = (k * (a ** 4 - 6 * a ** 2 * b ** 2 + b ** 4 - 3)).sum()
        worst2, top2 = max(worst2, abs(val / x ** 4 - want)), max(top2, want)
    ok("for a list of its events a reference is a saddle, or, if the lifts have one mean square in every direction, a maximum of the fourth order, with the term b^4 - 22 a^2 b^2 - 15 a^4 - 1 for each event; with the two lifts added as amplitudes the term is a^4 - 6 a^2 b^2 + b^4 - 3", saddles == 60 and worst < 0.02 and worst2 < 0.02 and top < -0.75 and top2 < -2, "random lists: %d saddles of 60; largest terms %.2f and %.2f, misses %.0e and %.0e" % (saddles, top, top2, worst, worst2))
    # telling a source from its mirror image
    x, wx = np.polynomial.legendre.leggauss(120)
    r, wr = 0.5 * (x + 1), 0.5 * wx
    f = 2 * math.pi * (np.arange(400) + 0.5) / 400
    R, F_ = np.meshgrid(r, f, indexing="ij")
    wt = (wr * r)[:, None] / 400 * 2                                            # one coordinate of a lift is spread evenly over the unit disk
    z1 = R * np.exp(1j * F_)
    fine = True
    for rho in (0.2, 0.6):
        th = math.tanh(rho)
        pt = (1 - th * th) ** 2 / np.abs(1 - th * z1) ** 4
        fine &= abs((wt * pt).sum() - 1) < 1e-9 and abs((wt * pt * 4 * np.log(np.abs(1 + th * z1) / np.abs(1 - th * z1))).sum() - 4 * math.log(math.cosh(2 * rho))) < 1e-8
    ok("records of lifts tell a source at the distance rho from its mirror image in T0 by 4 ln cosh 2 rho for each in the mean, records of events of T0 by nothing", fine)


def six():
    print("B. Six lifts without their signs")
    A = lambda w: 1 + 6 * w + w * w
    z6 = np.array([[1, 0], [1j, 0], [0, 1]])

    def logs(t):
        """three times the mean logarithm of the chance, with the signs and without"""
        n = np.linalg.norm(t) ** 2
        xs = z6.conj() @ t
        full = 6 * math.log(1 - n) - 2 * np.log(np.abs(1 - xs ** 2)).sum()
        pooled = np.log(0.5 * (np.abs(1 - xs) ** -4 + np.abs(1 + xs) ** -4) * (1 - n) ** 2).sum()
        return full, pooled
    rng = np.random.default_rng(77)
    fine, chain = True, True
    for _ in range(4000):
        t = rand_lift(rng) * math.sqrt(rng.random()) * 0.999
        u, v = abs(t[0]) ** 2, abs(t[1]) ** 2
        F, P = logs(t)
        fine &= F <= 1e-12 and F + P < 1e-12
        top = 6 * math.log(1 - u - v) + math.log(A(u) * A(v)) - 4 * math.log((1 - u) * (1 - v)) - 2 * math.log(1 + u)
        chain &= P <= top + 1e-9
    w = np.linspace(1e-6, 1 - 1e-6, 100001)
    ends = np.all(np.sqrt(A(w)) <= 1 + 3 * w) and np.all((1 - w) ** 3 * (1 + 3 * w) < 1)
    tr = np.array([0.3, 0.45])
    u, v = 0.09, 0.2025
    exact = abs(logs(tr)[1] - (6 * math.log(1 - u - v) + math.log(A(u) * A(v)) - 4 * math.log((1 - u) * (1 - v)) - 2 * math.log(1 + u))) < 1e-12
    ok("with the signs the chance of the six lifts is greatest at T0, without them it is at most the value at real coordinates, and the product of the two is at most one: from half of the signs on T0 is the one best source", fine and chain and ends and exact)

    def tops(p, n=250):
        best = []
        fun = lambda y: -(p * logs(np.array([y[0] + 1j * y[1], y[2] + 1j * y[3]]))[0] + (1 - p) * logs(np.array([y[0] + 1j * y[1], y[2] + 1j * y[3]]))[1]) if y @ y < 0.9999 else 1e3
        for _ in range(n):
            y0 = rng.normal(size=4)
            y0 *= 0.9 * rng.random() ** 0.25 / np.linalg.norm(y0)
            r = minimize(fun, y0, method="Nelder-Mead", options=dict(xatol=1e-10, fatol=1e-14, maxiter=4000))
            best.append((-r.fun, r.x))
        m = max(b[0] for b in best)
        pts = []
        for val, x in best:
            if val > m - 1e-9 and all(np.linalg.norm(x - q) > 1e-3 for q in pts):
                pts.append(x)
        return m, pts
    m0, p0 = tops(0.0)
    m4, p4 = tops(0.45, 120)
    m5, p5 = tops(0.5, 60)
    m6, p6 = tops(0.6, 60)
    a, b = abs(p0[0][0] + 1j * p0[0][1]), abs(p0[0][2] + 1j * p0[0][3])
    far = math.atanh(math.hypot(a, b))
    ok("without signs eight sources are best, none of them T0; with 0.45 of the signs T0 is not best, and with 0.5 and 0.6 it is", len(p0) == 8 and abs(math.exp(m0) - 1.443298409) < 1e-7 and abs(a - 0.07461185) < 1e-5 and abs(b - 0.47970277) < 1e-5 and m4 > 1e-6 and len(p4) > 1 and abs(m5) < 1e-9 and np.linalg.norm(p5[0]) < 2e-2 and np.linalg.norm(p6[0]) < 1e-4,
       "coordinates %.5f and %.5f, the distance %.4f from T0; three reports are %.4f times as likely as at T0; at 0.45: %d sources" % (a, b, far, math.exp(m0), len(p4)))
    g = [slopes(lambda S: (lambda t: p * logs(t)[0] / 3 + (1 - p) * logs(t)[1] / 3)(S[:2] / S[2]), T0, [np.append(d, 0) for d in np.array([[1, 0], [1j, 0], [0, 1], [0, 1j]])])[1] for p in (0.0, 0.5, 1.0)]
    ok("the second derivatives there along e1, ie1, e2, ie2 are 4/3, 4/3, 8/3, -16/3 without signs, and along e2 zero at one half", np.allclose(g[0], [4 / 3, 4 / 3, 8 / 3, -16 / 3], atol=1e-6) and abs(g[1][2]) < 1e-6 and np.allclose(g[2], [-4, -4, -8 / 3, -16 / 3], atol=1e-6), "; ".join(", ".join("%.3f" % x for x in v) for v in g))
    move = []
    for eps in (0.0, 7 / 45):
        wts = {1: 1 / 6 + eps, -1: 1 / 6 - eps}
        t = np.array([math.tanh(brentq(lambda s: math.tanh(2 * s) + math.tanh(s) - 6 * eps, -1, 2)), 0])
        move.append((t[0], wts[1] + wts[-1]))
    ok("moving 7/45 of the weight from -e1 to e1 moves the source to tanh = 1/3 and leaves the shares of the three events at 1/3", abs(move[1][0] - 1 / 3) < 1e-9 and abs(move[1][1] - 1 / 3) < 1e-12)


def power():
    print("C. Three reports on one complex line")
    C, S = math.cosh(4), math.sinh(4)
    phi = lambda t: 2 * np.arctan(math.exp(-4) * np.tan(t / 2))                 # a boost by two on the angle from its axis

    def lead(b, n):                                                             # the operator that adds one letter, on functions of the angle from the last axis
        k = np.arange(n)
        x = 0.04 * np.cos(math.pi * (k + 0.5) / n)
        Tm = np.cos(np.outer(np.arccos(np.clip(x / 0.04, -1, 1)), k))
        M = np.zeros((n, n))
        for sh in (0.0, math.pi / 2, -math.pi / 2):
            y = phi(x + sh)
            M += (1 / (C + S * np.cos(x + sh)))[:, None] ** b * np.cos(np.outer(np.arccos(np.clip(y / 0.04, -1, 1)), k))
        return max(np.linalg.eigvals(np.linalg.solve(Tm.T, M.T).T).real)
    dims = [brentq(lambda b: lead(b, n) - 1, 0.3, 0.33, xtol=1e-14) for n in (6, 8, 10, 12)]
    beta = dims[-1]
    ok("the dimension of the points on which the images pile up, for the distance one at a right angle", max(dims) - min(dims) < 1e-10 and 0.3119366125 < beta < 0.3120133495 and abs(beta - 0.31198259) < 1e-7, "%.10f" % beta)

    # all products of the two boosts and their inverses, by length: (alpha, beta) with the image z -> (alpha z + beta)/(conj beta z + conj alpha)
    c2, s2 = math.cosh(2), math.sinh(2)
    ax = np.array([1, 1j, -1, -1j])
    al, be, last, first = np.full(4, c2, complex), ax * s2, np.arange(4), np.arange(4)
    h = 2 * beta
    Zn, Dall, Fall, Aall, Ball = [], [np.zeros(1)], [np.full(1, -1)], [np.ones(1, complex)], [np.zeros(1, complex)]
    for n in range(1, 12):
        D = np.arccosh(np.abs(al))
        Zn.append(np.exp(-h * D).sum())
        Dall.append(D), Fall.append(first), Aall.append(al), Ball.append(be)
        if n == 11:
            break
        na, nb, nl, nf = [], [], [], []
        for u in range(4):
            keep = last != (u + 2) % 4
            a_, b_ = al[keep], be[keep]
            na.append(c2 * a_ + s2 * ax[u] * np.conj(b_)), nb.append(c2 * b_ + s2 * ax[u] * np.conj(a_))
            nl.append(np.full(keep.sum(), u)), nf.append(first[keep])
        al, be, last, first = map(np.concatenate, (na, nb, nl, nf))
    D, F, Aa, Bb = map(np.concatenate, (Dall, Fall, Aall, Ball))
    grid = np.arange(2.0, 17.01, 0.05)                                          # a product of twelve letters moves T1 by more than 17
    N = np.searchsorted(np.sort(D), grid, side="right")
    ratio = N * np.exp(-h * grid)
    ok("the sums of e^(-hD) over the products of n letters, h twice the dimension, stay between two constants, and so does N(R) e^(-hR)", max(Zn) / min(Zn) < 1.2 and ratio.min() > 0.5 and ratio.max() < 2.5, "sums %.3f to %.3f for n = 1 to 11; N(R) e^(-hR) from %.2f to %.2f for R from 2 to 17" % (min(Zn), max(Zn), ratio.min(), ratio.max()))

    # in a shell of unit width the images of what the first letter does not repel are disjoint
    rng = np.random.default_rng(5)
    y, most, seen = 0.95, 0, 0
    H = lambda u, z: np.abs(1 + np.conj(u) * z) / np.abs(1 - np.conj(u) * z)
    sel = (D < 9) & (F >= 0)
    a_, b_, d_, f_ = Aa[sel], Bb[sel], D[sel], F[sel]
    for _ in range(300):
        i = int(rng.integers(len(a_)))
        z = rand_lift(rng)
        if H(-ax[f_[i]], z[0]) >= math.exp(2 * y):
            continue
        den = np.conj(b_[i]) * z[0] + np.conj(a_[i])                            # the image of z in the whole sphere under the i-th product
        p = np.array([(a_[i] * z[0] + b_[i]) / den, z[1] / den])
        for v in range(4):
            m = f_ == v
            back = (np.conj(a_[m]) * p[0] - b_[m]) / (-np.conj(b_[m]) * p[0] + a_[m])   # the first coordinate of the preimage
            inside = H(-ax[v], back) < math.exp(2 * y)
            shell = np.floor(d_[m][inside]).astype(int)
            seen += len(shell)
            most = max(most, np.bincount(shell).max() if len(shell) else 0)
    ok("of the products with one first letter that move T1 by between k and k + 1, no two have a line in both of their images of what that letter does not repel", most == 1 and seen > 300, "%d images met, at most %d in a shell" % (seen, most))


def modes(n):
    a, z, e = np.array([[0, 1], [0, 0.0]]), np.diag([1, -1.0]), np.eye(2)
    out = []
    for i in range(n):
        m = np.array([[1.0]])
        for j in range(n):
            m = np.kron(m, z if j < i else (a if j == i else e))
        out.append(m)
    return out


def choice():
    print("D. One choice")
    ar, ac = modes(2)                                                           # the four leptons: neither, charge, radius, both
    cr, cc = ar.T, ac.T
    I = np.eye(4)
    nr, nc = cr @ ar, cc @ ac
    N = nr + nc
    step = cr + ar
    rows = []
    for T in (N, step):
        rows.append(np.kron(T, I) - np.kron(I, T.T))
    sv = np.linalg.svd(np.vstack(rows), compute_uv=True)
    null_ = sv[2][np.concatenate([sv[1], np.zeros(16 - len(sv[1]))]) < 1e-10] if len(sv[1]) < 16 else sv[2][sv[1] < 1e-10]
    Pn, Pe = I - nc, nc                                                         # the projections on the two neutrino states and on the two electron states
    span = np.linalg.matrix_rank(np.vstack([null_, Pn.ravel(), Pe.ravel()]), tol=1e-9)
    Q, mQo = -nc, -(I - nc)
    K = (cr - ar) @ (cc - ac)
    ok("every charge of the four leptons, with complex directions too, that keeps the number of lifts and the step that joins the hands is one value on both neutrino states and one on both electron states; with the values 0 and -1 on each hand these are Q and -Q_o, and the half turn K exchanges them", len(null_) == 2 and span == 2 and np.allclose(K @ Q @ K.T, mQo) and np.allclose(K @ mQo @ K.T, Q), "dimension %d" % len(null_))
    rng = np.random.default_rng(2)
    neither, both = np.eye(4)[0], (cr @ cc @ np.eye(4)[0])
    fine = np.allclose(ar @ neither, 0) and np.allclose(ac @ neither, 0)
    for q in (Q, mQo):
        kept = []
        for _ in range(200):
            c = rng.normal(size=2) + 1j * rng.normal(size=2)
            u = (c[0] * neither + c[1] * both) / np.linalg.norm(c)
            arrow = np.outer(u, u)                                              # the map from the state u to its conjugate, on which the charge is -Q
            kept.append(np.abs(q @ arrow + arrow @ q).max())
        zero = neither if abs(neither @ q @ neither) < 1e-12 else both
        fine &= min(kept) > 1e-3 and np.abs(q @ np.outer(zero, zero) + np.outer(zero, zero) @ q).max() < 1e-12
    ok("a mass of a right-handed state u by itself changes the charge by twice that of u, so a charge keeps it only for the state without charge, whatever complex direction u has", fine)
    ok("the half turn takes the product with radius to its removal and the other way round, and keeps their sum alone", np.allclose(K @ cr @ K.T, ar) and np.allclose(K @ ar @ K.T, cr) and np.allclose(K @ step @ K.T, step))


ME, MMU, MTAU, DTAU = 0.51099895069, 105.6583755, 1776.93, 0.09                 # MeV
TN = [2 / 9 + 2 * math.pi * n / 3 for n in (1, 2, 0)]                           # e, mu, tau


def koide():
    print("E. The charged leptons")
    c = np.cos(TN)
    ratio = lambda x: ((x + c) ** 2).sum() / np.abs(x + c).sum() ** 2
    xs = np.linspace(1e-6, 1, 200001)
    v = np.array([ratio(x) - 2 / 3 for x in xs])
    roots = [brentq(lambda x: ratio(x) - 2 / 3, xs[i], xs[i + 1], xtol=1e-15) for i in np.nonzero(np.sign(v[:-1]) != np.sign(v[1:]))[0]]
    angles = sorted(2 * math.degrees(math.acos(x)) for x in roots)
    muons = {round(2 * math.degrees(math.acos(x)), 3): ((x + c[1]) / (x + c[0])) ** 2 for x in roots}
    plus = -c.min()                                                             # above this cosine all three factors are positive
    fine = len(roots) == 2 and abs(angles[0] - 90) < 1e-8 and abs(angles[1] - 110.2971255) < 1e-6 and abs(muons[90.0] - 206.7703) < 1e-3 and abs(muons[110.297] - 6.571614) < 1e-5
    fine &= all(abs(ratio(x) - (1 / 3 + 1 / (6 * x * x))) < 1e-12 for x in np.linspace(plus, 1, 50)) and abs(ratio(0.5) - 0.65236172) < 1e-8 and math.cos(math.pi / 4) > plus > math.cos(math.radians(110.2971255 / 2))
    ok("where all cos t_n + cos alpha are positive the first term has the ratio 1/3 + 1/(6 cos^2 alpha), and there 2/3 means perpendicular directions; with one factor negative the ratio is 2/3 once more, at 110.3 degrees between them, where the muon has 6.57 electron masses", fine, "all positive up to %.2f degrees; the angles %.4f and %.4f, muon over electron %.4f and %.4f, measured %.4f" % (2 * math.degrees(math.acos(plus)), *angles, muons[90.0], muons[110.297], MMU / ME))
    a = np.array([1 + math.cos(t + math.pi / 4) for t in TN])
    b = np.array([1 + math.cos(t - math.pi / 4) for t in TN])

    def light(eps):                                                             # in units of the mass of the partner, eps = g^2/2M^2
        A_ = 1 + 2 * eps * (a * a + b * b)
        return 2 * eps * a * b / np.sqrt((A_ + np.sqrt(A_ * A_ - 16 * (eps * a * b) ** 2)) / 2)
    eps = brentq(lambda e: light(e)[1] / light(e)[0] - MMU / ME, 1e-8, 1e-4, xtol=1e-18)
    M = ME / light(eps)[0]
    g = M * math.sqrt(2 * eps)
    sv = np.array([np.linalg.svd([[0, g * x], [g * y, M]], compute_uv=False) for x, y in zip(a, b)])
    fine = np.allclose(sv[:, 0] * sv[:, 1], g * g * a * b, rtol=1e-7) and np.allclose((sv ** 2).sum(axis=1), M * M + g * g * (a * a + b * b), rtol=1e-12) and np.allclose(sv[:2, 1], [ME, MMU], rtol=1e-7) and np.allclose(M * light(eps)[:2], [ME, MMU], rtol=1e-12) and abs(sv[2, 1] - 1776.90927) < 1e-5
    ok("the matrix ((0, g a_n), (g b_n, M)) has two masses with the product g^2 a_n b_n and the squares M^2 + g^2 (a_n^2 + b_n^2) together; fitted to e and mu it gives the tau at 1776.9093 MeV", fine, "g = %.4f GeV, M = %.4f TeV, tau %.5f MeV, %.2f of the error below 1776.93" % (g / 1e3, M / 1e6, sv[2, 1], (MTAU - sv[2, 1]) / DTAU))
    return M


def scale(M):
    print("F. One scale for the partners of all neutrinos")
    d = np.array([ME, MMU, MTAU])
    gm = 1e6 * np.prod(d) ** (2 / 3) / M
    rng = np.random.default_rng(6)
    worst = 0.0
    dd = np.array([1.0, 2.0, 3.0])                                              # a test of the identity in convenient units
    for _ in range(20):
        U = np.linalg.qr(rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)))[0]
        W = np.linalg.qr(rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)))[0]
        D = U @ np.diag(dd) @ W
        B = 5 * np.eye(3)
        full = np.linalg.svd(np.block([[np.zeros((3, 3)), D], [D.T, B]]), compute_uv=False)
        worst = max(worst, abs(np.prod(full) / np.prod(dd) ** 2 - 1))
    al = (MMU ** 4 - ME ** 4) / (MTAU ** 4 - ME ** 4)
    ok("the masses of three neutrinos and three partners multiply to the square of the product of the steps, whatever the directions; with the steps of the charged leptons and partners of 34.46 TeV the geometric mean of the light masses is 61 eV", worst < 1e-9 and abs(gm - 60.813) < 1e-2, "%.2f eV; with real steps along the names the ratio of the two splittings is %.3e, where 0.0296 is measured" % (gm, al))
    bench = 74.9 / 2534

    def lights(x):
        V = np.array([[math.cos(x / 2), 0, 1j * math.sin(x / 2)], [0, 1, 0], [1j * math.sin(x / 2), 0, math.cos(x / 2)]])
        D = np.diag(d) @ V
        return np.sort(np.linalg.svd(D @ D.T, compute_uv=False)), np.linalg.svd(D, compute_uv=False)
    rat = lambda w: (w[1] ** 2 - w[0] ** 2) / (w[2] ** 2 - w[0] ** 2)
    x = brentq(lambda y: rat(lights(y)[0]) - bench, 1.4, 1.56, xtol=1e-14)
    w, st = lights(x)
    B0 = math.sqrt((w[2] ** 2 - w[0] ** 2) / 2.534e-3) * 1e3                     # GeV, with w in MeV^2 and the splitting in eV^2
    ok("another common scale is not excluded by the masses alone: steps with the same sizes and one complex angle give both splittings", abs(x - 1.55023387) < 1e-6 and np.allclose(np.sort(st), d, rtol=1e-9) and abs(B0 / 1.28993e9 - 1) < 1e-4, "angle %.5f, scale %.4g GeV, light masses %.2e, %.5f, %.5f eV" % (x, B0, *(w * 1e3 / B0)))
    ok("a chance of 0.029 belongs to a fixed form with chi^2 = 21.4 on 11 degrees of freedom", abs(chi2.sf(21.4155, 11) - 0.0293) < 1e-4)


def wick():
    print("G. Counted relations and a Gaussian field")
    import sympy as sp
    n = 3
    C = sp.Matrix(n, n, lambda i, j: sp.Symbol("c%d%d" % (i + 1, j + 1)))
    a, b = sp.symbols("a1:4"), sp.symbols("b1:4")
    quad_ = sum(a[i] * C[i, j] * b[j] for i in range(n) for j in range(n))
    own = sum(a[i] * C[i, i] * b[i] for i in range(n))

    def coefficient(e, kp, km):                                                  # the mean of prod a-field^kp b-field^km, from the generating function exp(e)
        L = sum(kp)
        t = sp.Poly(sp.expand(e ** L / sp.factorial(L)), *a, *b)
        return sp.expand(t.coeff_monomial(sp.prod([a[i] ** kp[i] for i in range(n)]) * sp.prod([b[i] ** km[i] for i in range(n)])) * sp.prod([sp.factorial(x) for x in list(kp) + list(km)]))
    plain, ordered = coefficient(quad_, (1, 1, 1), (1, 1, 1)), coefficient(quad_ - own, (1, 1, 1), (1, 1, 1))
    rings = C[0, 1] * C[1, 2] * C[2, 0] + C[0, 2] * C[2, 1] * C[1, 0]
    fine = len(plain.args) == 6 and sp.expand(ordered - rings) == 0
    kp, km = (2, 1, 1), (1, 1, 2)
    g_ = sp.Symbol("eps")
    tables = [t for t in itertools.product(range(3), repeat=6) if (t[0] + t[1], t[2] + t[3], t[4] + t[5]) == kp and (t[2] + t[4], t[0] + t[5], t[1] + t[3]) == km]
    off = [(0, 1), (0, 2), (1, 0), (1, 2), (2, 0), (2, 1)]
    G = sp.Matrix(n, n, lambda i, j: sp.Symbol("g%d%d" % (i + 1, j + 1)))
    Z = sum(sp.prod([(2 * G[i, j] / g_) ** m / sp.factorial(m) for (i, j), m in zip(off, t)]) for t in tables)
    field = coefficient(quad_ - own, kp, km).subs({C[i, j]: g_ * G[i, j] / 2 for i in range(n) for j in range(n)}, simultaneous=True)
    form = (4 / g_ ** 2) ** sum(kp) / sp.prod([sp.factorial(x) for x in list(kp) + list(km)]) * field
    ok("the plain mean of the fields at three bodies has six terms and with Wick's order at each body the two rings that a network allows; the weighted number of networks is (4/eps^2)^L over the factorials times the ordered mean, with the covariance eps G/2", fine and sp.simplify(Z - form) == 0)


def pole():
    print("H. Nine readings of the pole on the 13 distances of DESI (density times q^n, push times q^j, q = N by the observer's clock)")
    from scipy.integrate import solve_ivp
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import r520_static_sky as ST

    def sky(Om, n=0, j=0, zmax=2.8):                                            # the equations of r520_round1511.py
        def rhs(_, y):
            r, rp, N, D = y
            q = math.sqrt(max(1 - 2 * r, 1e-6)) / N
            return [rp, (1 - rp * rp) / (2 * r) - 2 * q ** n - 1.5 * Om * r, D, (1.5 * Om - 2 / r * q ** j) * N - 2 * D * rp / r]
        e = 1e-3
        far, end = lambda _, y: y[2] - 1 / (1 + zmax), lambda _, y: y[0] - 1e-3
        far.terminal, end.terminal, end.direction = True, True, -1
        s = solve_ivp(rhs, (e, 4), [e - e * e / 2 - Om * e ** 3 / 6, 1 - e - Om * e * e / 2, 1 - e + Om * e * e / 4, -1 + Om * e / 2], events=(far, end), rtol=1e-9, atol=1e-11, max_step=0.004, method="LSODA")
        r, rp, N, D = s.y
        return 1 / N - 1, r, r / N, -D / N, s.t, N
    low, pair = range(6), (6,)
    val = lambda c, use=range(7): ST.ruler(c, use=use) if c[0].max() >= (2.35 if 6 in use else 1.5) and np.all(np.diff(c[0]) > 0) else 1e4

    def least(f, lo, hi, m=25):
        g = np.linspace(lo, hi, m)
        i = int(np.argmin([f(o) for o in g]))
        r = minimize_scalar(f, bounds=(g[max(i - 1, 0)], g[min(i + 1, m - 1)]), method="bounded", options=dict(xatol=1e-6))
        return r.x, r.fun
    theirs = {(0, 0): (1.2956, 40.58, 11.37, 83.09), (1, 0): (1.2654, 27.53, 10.13, 65.94), (2, 0): (1.2546, 21.42, 9.76, 60.18), (3, 0): (1.2799, 22.53, 11.63, 71.44), (4, 0): (1.3691, 38.57, 18.13, 117.87),
              (2, 2): (1.0469, 41.31, 17.59, 43.55), (2, 1): (1.1398, 26.65, 11.43, 41.66), (0, 2): (0.9728, 41.57, 10.87, 42.28), (0, 1): (1.1260, 32.44, 11.15, 43.22)}
    fl13, fl11 = least(lambda o: ST.ruler(ST.flat(o)), 0.15, 0.55), least(lambda o: ST.ruler(ST.flat(o), use=low), 0.15, 0.55)
    print("       flat model: Omega_m %.4f, 13 distances %.2f, the 11 up to z = 1.5 %.2f" % (*fl13, fl11[1]))
    fine, mine = abs(fl13[1] - 10.54) < 0.1 and abs(fl11[1] - 10.45) < 0.1, {}
    for nj, t in theirs.items():
        o13, c13 = least(lambda o: val(sky(o, *nj)), 0.6, 1.8)
        o11, c11 = least(lambda o: val(sky(o, *nj), low), 0.6, 1.8)
        one = val(sky(1.0, *nj))
        mine[nj] = (o13, c13, c11, one)
        fine &= abs(o13 - t[0]) < 0.01 and abs(c13 - t[1]) < 0.15 and abs(c11 - t[2]) < 0.15 and abs(one - t[3]) < 0.3
        print("       n = %d, j = %d: Omega %.3f, 13 distances %.1f; the 11 alone %.1f; all 13 at Omega = 1: %.1f" % (*nj, *mine[nj]))
    order = sorted(mine, key=lambda k: mine[k][1])
    ok("the nine scores are those of ChatGPT's own integration, the clock of the observer has the least for the 13 distances, and at the critical density the form with the push read by that clock too has the least", fine and order[0] == (2, 0) and min(mine, key=lambda k: mine[k][3]) == (2, 1))
    for nj, t in {(0, 0): (11.373, 1.966, 69.749), (2, 0): (10.158, 3.121, 46.897)}.items():
        c = sky(1.0, *nj)
        a_, b_, all_13 = ST.ruler(c, use=low), ST.ruler(c, use=pair), ST.ruler(c)
        ra, rb = ST.ruler(c, detail=True, use=low)[1], ST.ruler(c, detail=True, use=pair)[1]
        ok("at the critical density the score is that of the 11 with their ruler, that of the pair with its own, and the price of one ruler for both", np.allclose([a_, b_, all_13 - a_ - b_], t, atol=0.12), "n = %d: %.1f + %.1f + %.1f = %.1f; c/(H0 r_d) is %.1f percent less for the pair, so its ruler is %.1f percent longer" % (nj[0], a_, b_, all_13 - a_ - b_, all_13, 100 * (1 - rb / ra), 100 * (ra / rb - 1)))


def constant():
    print("I. The constant of the potential on a closed leaf (G = c = 1, radius one)")
    x, w = np.polynomial.legendre.leggauss(200)
    ch, wc = 0.5 * math.pi * (x + 1), 0.5 * math.pi * w
    dV = 4 * math.pi * np.sin(ch) ** 2 * wc
    F3 = np.cos(2 * ch) / np.sin(ch)
    fine = abs((dV * F3).sum() / dV.sum() + 4 / (3 * math.pi)) < 1e-8
    rng = np.random.default_rng(3)
    for _ in range(5):
        co = rng.normal(size=4)
        lam = rng.normal()
        n = 2 * np.arange(4) + 1                                                # even functions on the sphere: sin(n chi)/sin(chi), n odd, with the Laplacian 1 - n^2
        P_ = sum(c * np.sin(k * ch) / np.sin(ch) for c, k in zip(co, n))
        lap = sum(c * (1 - k * k) * np.sin(k * ch) / np.sin(ch) for c, k in zip(co, n))
        rho = (lap + 3 * P_ - lam / 2) / (4 * math.pi)                           # (Delta + 3) Phi = 4 pi rho + dLambda/2
        fine &= abs(-4 * (-3 * (dV * P_).sum()) - 16 * math.pi * (dV * rho).sum() - 2 * dV.sum() * lam) < 1e-8
    ok("with lengths changed by 1 - Phi, a mass M and a change of the constant obey -(4/l^2) dV = 16 pi M + 2 V0 dLambda; F3 has the mean -4/3pi, so it keeps the constant and lets the volume fall by 4 pi M l^2, and F3 + 4/3pi keeps the volume, with the same force", fine)


def distances():
    print("J. Five references in balance")
    a, b = 0.002, 0.008
    d = lambda x, y: math.atanh(abs((x - y) / (1 - np.conj(x) * y)))
    rows = []
    for th in (0.0, math.pi / 2):
        z = np.array([3 * a, -a, -2 * a, b * np.exp(1j * th), -b * np.exp(1j * th)])
        rows.append(([d(0, x) for x in z], [d(z[0], z[3]), d(z[0], z[4])], ((1 - abs(z) ** 2) * z).mean()))
    ok("as the last two turn, the distances from the origin and the doublet stay, and the distances among the five change", np.allclose(rows[0][0], rows[1][0]) and abs(rows[0][2] - rows[1][2]) < 1e-18 and abs(rows[0][2] + 18 * a ** 3 / 5) < 1e-18 and abs(rows[0][1][0] - 0.0020001) < 1e-7 and abs(rows[1][1][0] - 0.0100003) < 1e-7, "from the first to the last two: %.5f and %.5f, then %.5f and %.5f" % (*rows[0][1], *rows[1][1]))


def four():
    print("K. Four gluons in one order of the colors, 1- 2- 3+ 4+")
    rng = np.random.default_rng(15194)
    br = lambda a, b: a[0] * b[1] - a[1] * b[0]
    c2 = lambda: rng.normal(size=2) + 1j * rng.normal(size=2)
    worst = 0
    for _ in range(200):
        l, m = [c2() for _ in range(4)], [c2(), c2()]
        rest = np.linalg.solve(np.column_stack([l[2], l[3]]), -(np.outer(l[0], m[0]) + np.outer(l[1], m[1])))     # the momenta l m^T add up to zero
        m += [rest[0], rest[1]]
        amp = br(l[0], l[1]) ** 4 / (br(l[0], l[1]) * br(l[1], l[2]) * br(l[2], l[3]) * br(l[3], l[0]))
        lim = br(l[0], l[1]) ** 3 * br(m[3], m[2]) / (br(l[1], l[2]) * br(l[3], l[0]))
        worst = max(worst, abs(br(l[0], l[1]) * br(m[1], m[0]) * amp / lim - 1))
    ok("the amplitude times <12>[21] is <12>^3 [43] / <23><41> for all momenta that add up to zero", worst < 1e-8, "%.0e" % worst)
    signs = []
    for _ in range(200):
        l1, l2, mu, m3 = c2(), c2(), c2(), c2()
        a, b = rng.normal(size=2) + 1j * rng.normal(size=2)
        lam, c = a * l1 + b * l2, complex(*rng.normal(size=2))                                                    # l3 = lam, l4 = c lam: <34> = 0
        m1, m2, m4 = -a * mu, -b * mu, (mu - m3) / c                                                              # then [12] = 0
        assert abs(np.outer(l1, m1) + np.outer(l2, m2) + np.outer(lam, m3) + np.outer(c * lam, m4)).max() < 1e-9 * (1 + abs(m4).max())
        lim = br(l1, l2) ** 3 * br(m4, m3) / (br(l2, lam) * br(c * lam, l1))
        left = br(l1, l2) ** 3 / (br(l2, lam) * br(lam, l1))                                                      # 1- 2- P+ with P = lam mu^T
        right = br(m3, m4) ** 3 / (br(m4, -mu) * br(-mu, m3))                                                     # (-P)- 3+ 4+
        signs.append(left * right / lim)
    ok("where <34> = [12] = 0 this is the product of the vertices 1- 2- P+ and (-P)- 3+ 4+, up to one sign", np.ptp(np.real(signs)) < 1e-6 and abs(abs(signs[0]) - 1) < 1e-6, "%.6f" % np.real(signs[0]))


if __name__ == "__main__":
    holding()
    six()
    power()
    choice()
    scale(koide())
    wick()
    pole()
    constant()
    distances()
    four()
    print("%d of %d checks hold" % (good, all_))
    sys.exit(good != all_)
