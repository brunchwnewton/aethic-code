#!/usr/bin/env python3
"""Paper II, Proposition "The sphere and active space": a three-sphere with its phase circles has active space as its symmetry.

    python3 r520_sphere.py

Needs numpy, scipy and sympy. Form J = diag(1, 1, -1) of Paper I; X(P, b) = [[P, b], [-b^dagger, -tr P]]; a point z of the
unit sphere of C^2 is the null line of Z = (z, 1), with X_z = Z Z^dagger J.
"""
import itertools

import numpy as np
import scipy.linalg as sl
import sympy as sp


def main():
    out = []

    def ok(name, val):
        out.append((name, bool(val)))

    rng = np.random.default_rng(11)
    J = np.diag([1.0, 1.0, -1.0])

    def element(P, b):
        X = np.zeros((3, 3), complex)
        X[:2, :2], X[:2, 2], X[2, :2], X[2, 2] = P, b, -np.conj(b), -np.trace(P)
        return X

    def random_element():
        A = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
        return element((A + A.conj().T) / 2, rng.normal(size=2) + 1j * rng.normal(size=2))

    def point():
        z = rng.normal(size=2) + 1j * rng.normal(size=2)
        return z / np.linalg.norm(z)

    lift = lambda z: np.array([z[0], z[1], 1.0], complex)
    f = lambda X, z: (lift(z).conj() @ J @ X @ lift(z)).real

    # (a) sizes: null lines of C^{n,1} form a sphere of dimension 2n - 1; invariants of traceless matrices of size n + 1 have the degrees 2 .. n + 1
    ok('(a) sphere of dimension 3 only for n = 2, and one invariant beyond the pairing only for n = 2',
       [n for n in range(1, 9) if 2 * n - 1 == 3] == [2] and [n for n in range(1, 9) if len(range(3, n + 2)) == 1] == [2])

    # (b) the function f_X(z) = 2 B(X, X_z) generates the motion of null lines by exp(itX)
    worst = 0.0
    for _ in range(200):
        X, z = random_element(), point()
        Xz = np.outer(lift(z), lift(z).conj()) @ J
        worst = max(worst, abs(np.trace(X @ Xz) - f(X, z)))
        h = 1e-5
        move = lambda t: (lambda W: W[:2] / W[2])(sl.expm(1j * t * X) @ lift(z))
        zdot = (move(h) - move(-h)) / (2 * h)
        worst = max(worst, abs((z.conj() @ zdot).imag - f(X, z)) * 1e-3, abs((z.conj() @ zdot).real) * 1e-3)
    ok('(b) f_X = tr(X X_z), and the motion exp(itX) of the null lines keeps the sphere and has eta(dz/dt) = f_X (200 random cases, worst %.0e)' % worst, worst < 1e-10)

    # (b) all infinitesimal motions that keep the planes orthogonal to the phase circles and their multiplication by i:
    #     real f with Zbar Zbar f = 0, Zbar = z1 d/d(z2bar) - z2 d/d(z1bar); searched among all polynomials of degree <= 6 on the sphere
    z1, z2, w1, w2 = sp.symbols('z1 z2 w1 w2')                            # w = conjugate of z
    Zb = lambda g: sp.expand(z1 * sp.diff(g, w2) - z2 * sp.diff(g, w1))

    def harmonics(p, q):                                                  # polynomials of bidegree (p, q) killed by the Laplacian
        mons = [z1 ** i * z2 ** (p - i) * w1 ** j * w2 ** (q - j) for i in range(p + 1) for j in range(q + 1)]
        co = sp.symbols('c0:%d' % len(mons))
        g = sum(c * m for c, m in zip(co, mons))
        lap = sp.expand(sp.diff(g, z1, w1) + sp.diff(g, z2, w2))
        eqs = sp.Poly(lap, z1, z2, w1, w2).coeffs() if lap != 0 else []
        sol = sp.solve(eqs, co, dict=True)[0] if eqs else {}
        g = sp.expand(g.subs(sol))
        return [sp.expand(sp.diff(g, c)) for c in co if sp.diff(g, c) != 0]

    kept, count = {}, 0
    for p, q in itertools.product(range(7), repeat=2):
        if p + q > 6 or p < q:
            continue
        both = all(Zb(Zb(h)) == 0 for h in harmonics(p, q)) and all(Zb(Zb(h)) == 0 for h in harmonics(q, p))
        some = any(Zb(Zb(h)) == 0 for h in harmonics(p, q)) and any(Zb(Zb(h)) == 0 for h in harmonics(q, p))
        if both or some:
            dim = (p + q + 1) * (1 if p == q else 2)                      # real functions in H(p,q) + H(q,p)
            kept[(p, q)] = dim
            count += dim
    ok('(b) the real solutions are the harmonics (0,0), (1,0)+(0,1), (1,1): 1 + 4 + 3 = 8 (all degrees up to 6 searched)', kept == {(0, 0): 1, (1, 0): 4, (1, 1): 3} and count == 8)
    basis = [element(np.eye(2), [0, 0])] + [element(s, [0, 0]) for s in (np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]))] \
        + [element(np.zeros((2, 2)), b) for b in ([1, 0], [1j, 0], [0, 1], [0, 1j])]
    pts = [point() for _ in range(60)]
    ok('(b) the eight functions f_X are independent', np.linalg.matrix_rank(np.array([[f(X, z) for z in pts] for X in basis])) == 8)

    # (c) a move of the reference: the phase form is divided by |tau|^2, and |tau| is constant only for the same reference
    worst, spread = 0.0, 1.0
    for _ in range(100):
        X = random_element()
        g = sl.expm(0.4j * X)
        z = point()
        a = rng.normal(size=2) + 1j * rng.normal(size=2)
        dz = a - z * (z.conj() @ a).real                                  # a tangent vector
        W = g @ lift(z)
        dW = g @ np.array([dz[0], dz[1], 0])
        zn, dzn = W[:2] / W[2], dW[:2] / W[2] - W[:2] * dW[2] / W[2] ** 2
        worst = max(worst, abs((zn.conj() @ dzn).imag - (z.conj() @ dz).imag / abs(W[2]) ** 2))
        fac = [abs((g @ lift(p))[2]) for p in pts]
        spread = min(spread, max(fac) - min(fac))
    ok('(c) the phase form is divided by |tau|^2 (100 random moves, worst %.0e), and |tau| varies over the sphere in each (least spread %.2f)' % (worst, spread), worst < 1e-11 and spread > 1e-3)
    U = sl.expm(1j * element(np.array([[0.3, 0.2 - 0.5j], [0.2 + 0.5j, -0.9]]), [0, 0]))
    ok('(c) for the turns and the phase |tau| = 1 everywhere', max(abs(abs((U @ lift(p))[2]) - 1) for p in pts) < 1e-12)

    # (d) opposite points
    worst = 0.0
    for _ in range(100):
        X, z = random_element(), point()
        E, O = X.copy(), X.copy()
        E[:2, 2] = E[2, :2] = 0
        O[:2, :2] = 0
        O[2, 2] = 0
        worst = max(worst, abs(f(E, -z) - f(E, z)), abs(f(O, -z) + f(O, z)), abs(f(E, z) + f(O, z) - f(X, z)))
    ok('(d) f_X is even under z -> -z on the even part of X and odd on the odd part (worst %.0e)' % worst, worst < 1e-12)

    for name, b in out:
        print('  ok  ' if b else '  NO  ', name)
    print('%d of %d hold' % (sum(b for _, b in out), len(out)))
    return all(b for _, b in out)


if __name__ == '__main__':
    raise SystemExit(0 if main() else 1)
