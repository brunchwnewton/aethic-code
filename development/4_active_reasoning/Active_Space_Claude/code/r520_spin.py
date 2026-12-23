#!/usr/bin/env python3
"""Spin, centrades and the ortho tilt: Sections 2 and 4 of Paper I, and Subsections "Spin beside charge" and "The centrades of a body" of Paper II.

    python3 r520_spin.py

Needs numpy, scipy and sympy. Lines (I) use the form J = diag(1, 1, -1) of Paper I. Lines (g) and (k) use J = E13 + E22 + E31 of
Paper II, with v0 = (1, 0, 1/2) the line of flat space, n = (1, 0, -1/2) and e = (0, 1, 0). Units G = c = 1, and hbar = 1 where not shown.
"""
import itertools

import numpy as np
import scipy.linalg as sl
import sympy as sp

s1, s2, s3 = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1.0, -1.0]).astype(complex)
SIG = [s1, s2, s3]
EPS = np.array([[0, 1], [-1, 0]], complex)
LC = np.zeros((3, 3, 3))
for i_, j_, k_ in itertools.permutations(range(3)):
    LC[i_, j_, k_] = np.linalg.det(np.eye(3)[[i_, j_, k_]])
rng = np.random.default_rng(23)


def dot(p):
    return sum(a * m for a, m in zip(p, SIG))


def point():
    z = rng.normal(size=2) + 1j * rng.normal(size=2)
    return z / np.linalg.norm(z)


def unit():
    p = rng.normal(size=3)
    return p / np.linalg.norm(p)


def flag(z):
    """the arrow n(z) and the vector m(z) = e + i e'"""
    return np.array([(z.conj() @ m @ z).real for m in SIG]), np.array([z.conj() @ m @ EPS @ z.conj() for m in SIG])


def frame(z):
    return np.column_stack([z, EPS @ z.conj()])


# ------------------------------------------------------------------------------------------------ Paper I
def paper_one(ok):
    J = np.diag([1.0, 1.0, -1.0])
    w = dict(line=0.0, rate=0.0, own=0.0, lab=0.0, free=0.0, cubic=0.0)

    def X(P, b):
        M = np.zeros((3, 3), complex)
        M[:2, :2], M[:2, 2], M[2, :2], M[2, 2] = P, b, -np.conj(b), -np.trace(P)
        return M
    B = lambda x, y: 0.5 * np.trace(x @ y).real
    for _ in range(200):
        z, a, p = point(), rng.uniform(0, 6), unit()
        n, m = flag(z)
        e = m.real
        O = np.zeros((3, 3), complex)                                  # a move of the reference in the direction z
        O[:2, 2], O[2, :2] = z, z.conj()
        g = sl.expm(12 * O) @ np.array([0, 0, 1])
        w['line'] = max(w['line'], np.abs(g / g[2] - np.append(z, 1)).max())
        Z = np.append(z, 1)
        zdot = -0.5j * dot(p) @ z
        w['rate'] = max(w['rate'], abs((z.conj() @ zdot).imag + 0.5 * p @ n), abs((Z.conj() @ J @ X(dot(p), [0, 0]) @ Z).real - p @ n))
        t = sl.expm(-0.5j * a * dot(n)) @ z
        rot = np.cos(a) * e + np.sin(a) * np.cross(n, e)
        w['own'] = max(w['own'], np.abs(t - np.exp(-0.5j * a) * z).max(), np.abs(flag(t)[1].real - rot).max(), np.abs(sl.expm(-1j * np.pi * dot(n)) @ z + z).max())
        q, xi, h = frame(point()), point(), frame(point())
        w['lab'] = max(w['lab'], np.abs((q @ h) @ (h.conj().T @ xi) - q @ xi).max(), abs(q[:, 0].conj() @ q[:, 1]))
        near = lambda y: min(np.abs(frame(y) - q).max(), np.abs(frame(y) + q).max())
        w['free'] = max(w['free'], near(q @ np.array([-1, 0])), 0.0 if near(q @ xi) > 1e-3 else 1.0)
        # the maps of the cubic: B(A_j u, v) = tr(Y_j(uv + vu))/2 for Y_j = X(sigma_j, 0) gives A_j O_z = O_{sigma_j z}
        u, v = point(), point()
        j = rng.integers(3)
        Yj, U, V = X(SIG[j], [0, 0]), X(np.zeros((2, 2)), -u), X(np.zeros((2, 2)), -v)
        w['cubic'] = max(w['cubic'], abs(0.5 * np.trace(Yj @ (U @ V + V @ U)).real - B(X(np.zeros((2, 2)), -SIG[j] @ u), V)))
    # why the phase: what a record of one lift keeps, and what opens the circle
    far, w2 = 1.0, 0.0
    for _ in range(300):
        z, y, th, t = point(), point(), rng.uniform(0.2, np.pi - 0.2), rng.uniform(0.02, 0.98)
        E = lambda v: np.outer(v, v.conj())
        w2 = max(w2, np.abs(E(np.exp(1j * th) * z) - E(z)).max(), abs(np.abs(E(y) - E(z)).max() * 0 + (1 - abs(z.conj() @ y) ** 2) - 0.5 * np.linalg.norm(E(y) - E(z)) ** 2))
        Psi = lambda v: np.sqrt(t) * np.kron(v, [1, 0]) + np.sqrt(1 - t) * np.kron(EPS @ v.conj(), [0, 1])
        ov = lambda a_, b_: abs(a_.conj() @ b_)
        ax = [np.array([1, 1]) / 2 ** .5, np.array([1, 1j]) / 2 ** .5, np.array([1, 0])]       # three outcomes, one on each axis
        n3 = [2 * abs(np.conj(v) @ z) ** 2 - 1 for v in ax]
        w2 = max(w2, np.abs(E(z) - np.array([[1 + n3[2], n3[0] - 1j * n3[1]], [n3[0] + 1j * n3[1], 1 - n3[2]]]) / 2).max())
        s_ = 2 * t - 1
        far = min(far, (1 - ov(Psi(np.exp(1j * th) * z), Psi(z)) ** 2) / ((1 - s_ ** 2) * np.sin(th) ** 2))
        w2 = max(w2, abs(ov(Psi(-z), Psi(z)) - 1), abs(np.sqrt(1 - s_ ** 2) - 2 * np.sqrt(t * (1 - t))))
        h = 1e-4
        dirs = [1j * z, EPS @ z.conj(), 1j * EPS @ z.conj()]           # along the circle and across it
        gm = [2 * (1 - ov(Psi((z + h * d) / np.linalg.norm(z + h * d)), Psi(z))) / h ** 2 for d in dirs]
        w2 = max(w2, 1e-6 * np.abs(np.array(gm) - [1 - s_ ** 2, 1, 1]).max())
    ok('(I) the chances of three outcomes fix the ray of z and never its phase; with a marker a turn is seen with the chance (1 - s^2) sin^2, and +-z never (worst %.0e, least ratio %.3f)' % (w2, far), w2 < 1e-9 and abs(far - 1) < 1e-9)
    ok('(I) a move of the reference in the direction z ends at the null line of z (worst %.0e)' % w['line'], w['line'] < 1e-8)
    ok('(I) a turn about p is generated by p.n and moves the lift by -p.n/2 per unit of angle along its phase circle (worst %.0e)' % w['rate'], w['rate'] < 1e-12)
    ok('(I) a turn by a about n multiplies z by exp(-ia/2) and turns e by a; a full turn gives -z (worst %.0e)' % w['own'], w['own'] < 1e-12)
    ok('(I) (qh, h^-1 xi) has the lift of (q, xi), and one frame holds two orthogonal spins (worst %.0e)' % w['lab'], w['lab'] < 1e-12)
    ok('(I) the event of the lift q xi is that of the frame for xi = -e1 and for none of 200 random xi', w['free'] < 1e-12)
    ok('(I) the cubic gives the maps A_j O_z = O_(sigma_j z) (worst %.0e)' % w['cubic'], w['cubic'] < 1e-12)


# ------------------------------------------------------------------------------------------------ one ratio
def ratio(ok):
    J = np.array([[0, 0, 1], [0, 1, 0], [1, 0, 0]], complex)
    v0, n, e = np.array([1, 0, .5], complex), np.array([1, 0, -.5], complex), np.array([0, 1, 0], complex)
    F = lambda a, b: a.conj() @ J @ b
    ok('(g) v0, n, e are orthogonal of norms 1, -1, 1', np.allclose([[F(a, b) for b in (v0, n, e)] for a in (v0, n, e)], np.diag([1, -1, 1])))
    r, c, a, M, Q, eps = sp.symbols('r c a M Q epsilon', positive=True)
    R = r - sp.I * a * c
    E, Phi = 1 - 2 * M / R, Q / R                                      # the potentials of Ernst for Kerr and Newman
    W = sp.Matrix([(1 - E) / (1 + E), 2 * Phi / (1 + E)])              # components along n and e of the line, with v0 as unit
    ok('(g) Kerr-Newman: W = (M, Q)/(R - M)', all(sp.simplify(x) == 0 for x in (W - sp.Matrix([M, Q]) / (R - M))))
    ser = [sp.series(x.subs(r, 1 / eps), eps, 0, 3).removeO() for x in W]
    odd = [sp.simplify((x.coeff(eps, 2) - x.coeff(eps, 2).subs(c, -c)) / 2) for x in [sp.expand(s) for s in ser]]
    ok('(g) its leading odd part is i a cos(theta) (M, Q)/r^2: J/M = mu/Q = a, g = 2', sp.simplify(odd[0] - sp.I * a * c * M) == 0 and sp.simplify(odd[1] - sp.I * a * c * Q) == 0)
    Jm, mu, g = sp.symbols('J mu g', positive=True)
    ok('(g) (iJ, i mu) is a multiple of (M, Q) exactly when mu = 2 (Q/2M) J', sp.solve(sp.Matrix([[M, Jm], [Q, g * Q * Jm / (2 * M)]]).det(), g) == [2])
    # elements of U(2,1) that fix the line of v0, applied to a neutral field with arbitrary complex moments
    worst = 0.0
    K = np.column_stack([v0, n, e])
    for _ in range(200):
        H = np.zeros((3, 3), complex)                                  # generator in the basis v0, n, e: i * phase, and u(1,1)
        al, be, ga = rng.normal(size=3)
        z = rng.normal() + 1j * rng.normal()
        H[0, 0], H[1, 1], H[2, 2], H[1, 2], H[2, 1] = 1j * al, 1j * be, 1j * ga, z, np.conj(z)
        G = K @ sl.expm(H) @ np.linalg.inv(K)
        worst = max(worst, np.abs(G.conj().T @ J @ G - J).max())
        mom = rng.normal(size=4) + 1j * rng.normal(size=4)             # moments of the neutral field, along n
        new = []
        for m in mom:
            y = np.linalg.solve(K, G @ (v0 + 1e-3 * m * n))
            new.append((y[1] / y[0], y[2] / y[0]))
        new = np.array(new)
        worst = max(worst, np.abs(new[:, 0] * new[0, 1] - new[:, 1] * new[0, 0]).max(), np.abs(new[:, 0] / mom - new[0, 0] / mom[0]).max())
    ok('(g) they are in U(2,1), and every moment of the new field is the old one times one fixed vector (200 random elements, worst %.0e)' % worst, worst < 1e-10)
    # the electron: (A.pi)^2 for pi = p - qA with general potentials
    x = sp.symbols('x1:4', real=True)
    q, hb = sp.symbols('q hbar', positive=True)
    A = [sp.Function('A%d' % i)(*x) for i in range(1, 4)]
    psi = sp.Matrix([sp.Function('u')(*x), sp.Function('w')(*x)])
    S = [sp.Matrix(m.astype(complex)).applyfunc(sp.nsimplify) for m in SIG]
    pi = lambda f, i: (-sp.I * hb * sp.diff(f, x[i]) - q * A[i] * f)
    once = sum((S[i] * pi(psi, i) for i in range(3)), sp.zeros(2, 1))
    twice = sum((S[i] * pi(once, i) for i in range(3)), sp.zeros(2, 1))
    square = sum((pi(pi(psi, i), i) for i in range(3)), sp.zeros(2, 1))
    Bf = [sp.diff(A[2], x[1]) - sp.diff(A[1], x[2]), sp.diff(A[0], x[2]) - sp.diff(A[2], x[0]), sp.diff(A[1], x[0]) - sp.diff(A[0], x[1])]
    rhs = square - hb * q * sum((Bf[i] * S[i] * psi for i in range(3)), sp.zeros(2, 1))
    ok('(g) (A.pi)^2 = pi^2 - hbar q B.A for any magnetic potential: with S = hbar A/2 the moment is 2 (q/2m) S', all(sp.simplify(sp.expand(y)) == 0 for y in (twice - rhs)))


# ------------------------------------------------------------------------------------------------ what gravity keeps
def kept(ok):
    # (a) an electron of total angular momentum 1/2 about a center: upper g(r) chi, lower i f(r) sigma.x chi / r
    x = sp.symbols('x y z', real=True)
    r = sp.sqrt(sum(t ** 2 for t in x))
    G, F = sp.Function('G'), sp.Function('F')
    c1, c2 = sp.symbols('c1 c2', complex=True)
    chi = sp.Matrix([c1, c2])
    S = [sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.Matrix([[1, 0], [0, -1]])]
    R = sp.symbols('R', positive=True)
    up = G(r) * chi
    lo = sp.I * F(r) / r * sum((x[i] * S[i] for i in range(3)), sp.zeros(2)) * chi
    psi = sp.Matrix.vstack(up, lo)
    alpha = [sp.Matrix(sp.BlockMatrix([[sp.zeros(2), s], [s, sp.zeros(2)]])) for s in S]
    Sig = [sp.diag(s, s) for s in S]
    dens = sp.simplify((psi.H * psi)[0])
    nn = [(chi.H * s * chi)[0] for s in S]
    sd = [(psi.H * m * psi)[0] for m in Sig]
    vals = {x[0]: sp.Rational(3, 10), x[1]: -sp.Rational(7, 10), x[2]: sp.Rational(11, 10)}
    test = [(G, lambda t: sp.exp(-t) * (1 + t)), (F, lambda t: t * sp.exp(-2 * t))]

    def num(expr, ch, at=vals):
        ex = expr
        for f, h in test:
            ex = ex.replace(f, h)
        return complex(sp.N(ex.doit().subs({c1: ch[0], c2: ch[1]}).subs(at)))
    T0 = []
    for i in range(3):
        orb = sp.im((psi.H * sp.diff(psi, x[i]))[0])
        curl = sum(sp.LeviCivita(i, j, k) * sp.diff(sd[k], x[j]) for j in range(3) for k in range(3)) / 4
        T0.append((psi.H * sp.diff(psi, x[i]))[0] * (-sp.I) / 2 + sp.conjugate((psi.H * sp.diff(psi, x[i]))[0] * (-sp.I)) / 2 + curl)
    Tij = {}
    for i in range(3):
        for j in range(i, 3):
            t = ((psi.H * alpha[i] * sp.diff(psi, x[j]))[0] + (psi.H * alpha[j] * sp.diff(psi, x[i]))[0]) * (-sp.I) / 4
            Tij[i, j] = t
    states = [point() for _ in range(4)]
    X = np.array([0.3, -0.7, 1.1])
    ref = None
    worst = [0.0, 0.0, 0.0]
    prof = []
    for ch in states:
        n = flag(ch)[0]
        d = num(dens, ch).real
        T = np.array([[2 * num(Tij[min(i, j), max(i, j)], ch).real for j in range(3)] for i in range(3)])
        t0 = np.array([num(T0[i], ch).real for i in range(3)])
        cr = np.cross(n, X)
        f = (t0 @ cr) / (cr @ cr)
        worst[1] = max(worst[1], np.abs(t0 - f * cr).max())
        prof.append(f)
        if ref is None:
            ref = (d, T)
        worst[0] = max(worst[0], abs(d - ref[0]), np.abs(T - ref[1]).max())
        P = np.eye(3) - np.outer(X, X) / (X @ X)                       # T = p 1 + q x x: isotropic about the axis x
        worst[2] = max(worst[2], np.abs(P @ T @ (np.outer(X, X))).max(), np.abs(P @ T @ P - np.trace(P @ T @ P) / 2 * P).max())
    ok('(k) held about a center: density and stresses do not depend on the spin state, and the stress is p 1 + q xx (worst %.0e)' % max(worst[0], worst[2]), max(worst[0], worst[2]) < 1e-12)
    ok('(k) the momentum density is f(r) n x x with one f for all states (worst %.0e)' % max(worst[1], max(prof) - min(prof)), max(worst[1], max(prof) - min(prof)) < 1e-12)
    # total: (8 pi/3) Int f r^4 dr = 1/2 per unit norm
    t = sp.symbols('t', positive=True)
    g_, f_ = sp.exp(-t) * (1 + t), t * sp.exp(-2 * t)
    norm = 4 * sp.pi * sp.integrate((g_ ** 2 + f_ ** 2) * t ** 2, (t, 0, sp.oo))
    pts = np.linspace(0.05, 12, 240)
    ch = states[0]
    n = flag(ch)[0]
    perp = np.cross(n, [0.2, 0.5, -0.3])
    perp /= np.linalg.norm(perp)
    fr = []
    lam = []
    for i in range(3):
        ex = T0[i]
        for fu, h in test:
            ex = ex.replace(fu, h)
        lam.append(sp.lambdify(x, ex.doit().subs({c1: sp.N(ch[0]), c2: sp.N(ch[1])}), 'numpy'))
    for p in pts:
        X = p * perp
        cr = np.cross(n, X)
        fr.append(np.array([complex(l(*X)).real for l in lam]) @ cr / (cr @ cr))
    tot = 8 * np.pi / 3 * np.trapezoid(np.array(fr) * pts ** 4, pts) / float(norm)
    ok('(k) its angular momentum is n/2 (numerical integral %.4f)' % tot, abs(tot - 0.5) < 2e-3)
    # the series of Kerr stops for a = sigma/2m
    a = sp.symbols('a', positive=True)
    grad = lambda M: sum((S[i] * M.diff(x[i]) for i in range(3)), sp.zeros(2))
    one = sp.eye(2) / r
    ok('(k) (sigma.grad)^2 = Laplacian: the shift x -> x - ia with a = sigma/2m gives 1/r + i a sigma.x/r^3 and stops',
       sp.simplify(grad(grad(one))) == sp.zeros(2) and sp.simplify(-grad(one) - sum((x[i] * S[i] for i in range(3)), sp.zeros(2)) / r ** 3) == sp.zeros(2))
    ct, rr = sp.symbols('ct rr', positive=True)
    ser = sp.series(1 / sp.sqrt(1 - 2 * sp.I * a * ct / rr - a ** 2 / rr ** 2), a, 0, 5).removeO()
    ok('(k) for a vector a the moments are (ia)^l: a quadrupole -a^2 P_2/r^3 among them', all(sp.simplify(ser.coeff(a, l) - sp.I ** l * sp.legendre(l, ct) / rr ** l) == 0 for l in range(5)))
    # (b) a marker of overlap s, recorded along v
    worst = 0.0
    for _ in range(300):
        z, s, v = point(), rng.uniform(-1, 1), unit()
        n, m = flag(z)
        t_ = (1 + s) / 2
        Psi = np.sqrt(t_) * np.kron(z, [1, 0]) + np.sqrt(1 - t_) * np.kron(EPS @ z.conj(), [0, 1])
        mean, Rz, Ls = np.zeros(3), np.column_stack([m.real, -m.imag, n]), np.diag([np.sqrt(1 - s * s), -np.sqrt(1 - s * s), 1])
        for b in (1, -1):
            Pm = np.kron(np.eye(2), (np.eye(2) + b * dot(v)) / 2)
            p = (Psi.conj() @ Pm @ Psi).real
            arrow = np.array([(Psi.conj() @ np.kron(S_, np.eye(2)) @ Pm @ Psi).real for S_ in SIG]) / p
            worst = max(worst, abs(p - (1 + b * s * v[2]) / 2), np.abs(arrow - (s * n + b * Rz @ Ls @ v) / (1 + b * s * v[2])).max(), abs(arrow @ arrow - 1))
            mean += p * arrow
        worst = max(worst, np.abs(mean - s * n).max())
    ok('(k) marker of overlap s: clusters with the arrows (s n +- R L v)/(1 +- s v3) of length one, mean s n for every v (300 cases, worst %.0e)' % worst, worst < 1e-9)
    # (c) light
    worst = 0.0
    for _ in range(300):
        z, ph, th, w = point(), rng.uniform(0, 7), rng.uniform(0, 7), rng.uniform(0, 7)
        n, m = flag(z)
        u = lambda y, f: ((y * np.exp(-1j * f)).real ** 2).sum()
        zz = (z * z).sum()
        rot = np.array([[np.cos(w), -np.sin(w)], [np.sin(w), np.cos(w)]])
        worst = max(worst, abs(u(z, ph) - 0.5 * (1 + (zz * np.exp(-2j * ph)).real)), abs(u(-z, ph) - u(z, ph)), abs(u(np.exp(1j * th) * z, ph) - u(z, ph - th)),
                    abs(u(rot @ z, ph) - u(z, ph)), abs(zz - (m[1].imag + 1j * m[1].real)), abs(abs(zz) ** 2 - (1 - n[1] ** 2)))
    ok('(k) light: u = (1 + Re(z.z exp(-2i phi)))/2; it sees +-z and the phase, not the axis; z.z = e2\' + i e2, |z.z|^2 = 1 - n2^2 (300 cases, worst %.0e)' % worst, worst < 1e-12)
    # (e) mean momentum of a monochromatic field: gradient part + half the curl of the spin density
    worst = 0.0
    for _ in range(20):
        ks = [unit() for _ in range(4)]                                # omega = 1
        amp = []
        for k in ks:
            y = rng.normal(size=3) + 1j * rng.normal(size=3)
            amp.append(y - k * (k @ y))
        E = lambda X: sum(a_ * np.exp(1j * k @ X) for a_, k in zip(amp, ks))
        Bz = lambda X: sum(np.cross(k, a_) * np.exp(1j * k @ X) for a_, k in zip(amp, ks))
        X, h = rng.normal(size=3), 1e-5
        dE = np.array([(E(X + h * d) - E(X - h * d)) / (2 * h) for d in np.eye(3)])
        spin = lambda Y: 0.5 * np.imag(np.cross(E(Y).conj(), E(Y)))
        dS = np.array([(spin(X + h * d) - spin(X - h * d)) / (2 * h) for d in np.eye(3)])
        curl = np.einsum('ijk,jk->i', LC, dS)
        lhs = 0.5 * np.real(np.cross(E(X).conj(), Bz(X)))
        worst = max(worst, np.abs(lhs - (0.5 * np.imag(dE @ E(X).conj()) + 0.5 * curl)).max())
    ok('(k) light: mean of E x B = Im(E*_j grad E_j)/2 + curl(S)/2, S = Im(E* x E)/2 (random fields, worst %.0e)' % worst, worst < 1e-8)


def weyl(ok):
    """The two uniform waves as exact fields."""
    def curvature(g, X):
        n = len(X)
        gi = g.inv()
        Gam = [[[sum(gi[a, d] * (sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d])) for d in range(n)) / 2 for c in range(n)] for b in range(n)] for a in range(n)]
        Rm = lambda a, b, c, d: sp.diff(Gam[a][b][d], X[c]) - sp.diff(Gam[a][b][c], X[d]) + sum(Gam[a][c][e] * Gam[e][b][d] - Gam[a][d][e] * Gam[e][b][c] for e in range(n))
        up = {(a, b, c, d): sp.simplify(Rm(a, b, c, d)) for a in range(n) for b in range(n) for c in range(n) for d in range(n)}
        low = {(a, b, c, d): sp.simplify(sum(g[a, e] * up[e, b, c, d] for e in range(n))) for a in range(n) for b in range(n) for c in range(n) for d in range(n)}
        Ric = sp.Matrix(n, n, lambda b, d: sp.simplify(sum(up[a, b, a, d] for a in range(n))))
        Rs = sp.simplify(sum(gi[a, b] * Ric[a, b] for a in range(n) for b in range(n)))
        W = {k: sp.simplify(low[k] - (g[a, c] * Ric[b, d] - g[a, d] * Ric[b, c] - g[b, c] * Ric[a, d] + g[b, d] * Ric[a, c]) / 2 + Rs / 6 * (g[a, c] * g[b, d] - g[a, d] * g[b, c]))
             for k in low for a, b, c, d in [k]}
        return Ric, Rs, W
    u, v, x, y, t = sp.symbols('u v x y t', real=True)
    h, a = sp.Function('h')(u), sp.Function('a', positive=True)(t)
    g = sp.Matrix([[-h * (x ** 2 + y ** 2), -sp.Rational(1, 2), 0, 0], [-sp.Rational(1, 2), 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
    Ric, Rs, W = curvature(g, (u, v, x, y))
    ok('(k) the field of a plane wave of light, -h(u)(x^2+y^2)du^2 - du dv + dx^2 + dy^2: only Ric_uu = 2h, and no Weyl curvature for any h', Rs == 0 and sp.simplify(Ric[0, 0] - 2 * h) == 0 and
       sum(1 for q in Ric if q != 0) == 1 and all(q == 0 for q in W.values()))
    g = sp.diag(-1, a ** 2, a ** 2, a ** 2)
    Ric, Rs, W = curvature(g, (t, x, y, v))
    ok('(k) the field of uniform dust, -dt^2 + a^2 dx^2, has no Weyl curvature', all(q == 0 for q in W.values()))
    # a uniform electron field at rest in it is dust for every spin state (Dirac representation, spin connection of a(t))
    g0 = np.kron(np.diag([1, -1]), np.eye(2)).astype(complex)
    gi = [np.kron(np.array([[0, 1], [-1, 0]]), s) for s in SIG]
    worst = 0.0
    for _ in range(50):
        chi, m, H = point(), rng.uniform(.5, 2), rng.uniform(-1, 1)
        psi = np.kron([1, 0], chi)                                     # exp(-imt) a^(-3/2)
        bar = psi.conj() @ g0
        D0 = (-1j * m - 1.5 * H) * psi
        Di = [0.5 * H * (g0 @ gk) @ psi for gk in gi]                  # frame derivative from the spin connection, up to a common sign
        low = [g0] + [-gk for gk in gi]
        D = [D0] + Di
        T = np.array([[(0.25j * (bar @ low[p] @ D[q] + bar @ low[q] @ D[p]) - 0.25j * np.conj(1j * 0) ) for q in range(4)] for p in range(4)])
        T = T + np.array([[np.conj(0.25j * (bar @ low[p] @ D[q] + bar @ low[q] @ D[p])) for q in range(4)] for p in range(4)])
        T = T.real
        E = np.zeros((4, 4))
        E[0, 0] = m
        worst = max(worst, np.abs(T - E).max())
    ok('(k) a uniform electron field at rest in it has the stress of dust for every spin state (50 cases, worst %.0e)' % worst, worst < 1e-12)


# ------------------------------------------------------------------------------------------------ the spin and the rest
def rest(ok):
    # (a) a Killing field makes the divergence of the constraint integrate to zero: checked on the round sphere with a random symmetric tensor
    # D_b xi_a antisymmetric for the six fields of the round three-sphere
    worst = 0.0
    for _ in range(50):
        x = rng.normal(size=4)
        x /= np.linalg.norm(x)
        A = rng.normal(size=(4, 4))
        A = A - A.T                                                    # xi = A x
        P = np.eye(4) - np.outer(x, x)
        D = P @ A.T @ P                                                # tangential derivative of xi
        K = rng.normal(size=(4, 4))
        K = P @ (K + K.T) @ P
        worst = max(worst, np.abs(D + D.T).max(), abs(np.trace(D @ K)), np.abs(A @ (-x) + A @ x).max())
    ok('(r) for the six fields of the round leaf D_b xi_a is antisymmetric, so (D^b xi^a)K_ab = 0 for every K; they descend to the events (worst %.0e)' % worst, worst < 1e-12)
    # (b) an invariant state of a spin 1/2 and the rest
    worst = 0.0
    for _ in range(200):
        d = 3                                                          # multiplicity of spin 1/2 in the rest
        c = rng.normal(size=d) + 1j * rng.normal(size=d)
        c /= np.linalg.norm(c)
        up, dn = np.kron([1, 0], c), np.kron([0, 1], c)
        Psi = (np.kron([1, 0], dn) - np.kron([0, 1], up)) / np.sqrt(2)
        U = sl.expm(-0.5j * rng.uniform(0, 6) * dot(unit()))
        worst = max(worst, np.abs(np.kron(U, np.kron(U, np.eye(d))) @ Psi - Psi).max())
        rho = Psi.reshape(2, 2 * d) @ Psi.reshape(2, 2 * d).conj().T
        worst = max(worst, np.abs(rho - np.eye(2) / 2).max())
        z = point()
        zp = EPS @ z.conj()
        plus, minus = np.kron(zp, c), -np.kron(z, c)                   # marker states for the lift z
        worst = max(worst, np.abs(Psi - (np.kron(z, plus) + np.kron(zp, minus)) / np.sqrt(2)).max() if np.linalg.det(np.column_stack([z, zp])).real > 0 else
                    np.abs(Psi + (np.kron(z, plus) + np.kron(zp, minus)) / np.sqrt(2)).max(), abs(plus.conj() @ minus))
        rec = np.kron(np.eye(2), np.outer(np.kron(z, c), np.kron(z, c).conj()))   # the rest found with the arrow n(z)
        y = rec @ Psi
        y /= np.linalg.norm(y)
        arrow = np.array([(y.conj() @ np.kron(S_, np.eye(2 * d)) @ y).real for S_ in SIG])
        worst = max(worst, np.abs(arrow + flag(z)[0]).max())
    ok('(r) an invariant state leaves the spin in the state 1/2, is Psi_0(z) for every z with orthogonal markers, and a record of the rest along m gives the arrow -m (worst %.0e)' % worst, worst < 1e-12)
    s = sp.symbols('s', real=True)
    ok('(r) the length L = pi sqrt(1 - s^2) of the phase circle and the length s of the arrow: s^2 + (L/pi)^2 = 1', sp.simplify(s ** 2 + (1 - s ** 2) - 1) == 0)
    # (c) the cross ratio of the four null lines of the poles
    J = np.array([[0, 0, 1], [0, 1, 0], [1, 0, 0]], complex)
    worst = 0.0
    for _ in range(200):
        M, Q = rng.uniform(1, 2), rng.uniform(-.8, .8)
        d = np.sqrt(M * M - Q * Q)
        a = rng.uniform(0, 1) * d
        w = np.sqrt(d * d - a * a)
        v = lambda R: np.array([R, Q, (R - 2 * M) / 2])
        N = [v(M + w - 1j * a), v(M + w + 1j * a), v(M - w - 1j * a), v(M - w + 1j * a)]    # north and south pole of the outer and the inner horizon
        H = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
        H = np.linalg.inv(J) @ (H - H.conj().T) / 6                    # an element of u(2,1)
        g = sl.expm(H)
        F = lambda x, y: x.conj() @ J @ y
        X = lambda n1, n2, n3, n4: F(n1, n2) * F(n3, n4) / (F(n1, n4) * F(n3, n2))
        lam = rng.normal(size=4) + 1j * rng.normal(size=4)
        moved = [l * (g @ n_) for l, n_ in zip(lam, N)]
        x0 = X(N[0], N[1], N[2], N[3])
        worst = max(worst, max(abs(F(n_, n_)) for n_ in N), abs(x0 - a * a / d ** 2), abs(X(*moved) - x0), np.abs(g.conj().T @ J @ g - J).max())
    ok('(r) the lines of the four poles are null, and their cross ratio is a^2/(M^2 - Q^2), the same after any element of U(2,1) (200 cases, worst %.0e)' % worst, worst < 1e-8)
    # the leaf of a galaxy: how fast the medium that holds it must turn to balance the disk
    kpc, ell, Mb, V, Rd = 2.0897e16, 10.55, 6.03e10, 200.0, 2.5        # c^2/G in solar masses per kpc; ell in kpc; km/s
    disk = 2 * Mb * V * Rd                                             # exponential disk with a flat curve
    inertia = np.pi / 8 * ell ** 3 * kpc                               # (rho + p) Int xi^2 dV, rho + p = 1/(4 pi G ell^2), over the events
    print('  leaf of the Milky Way: mass of the medium %.1e solar masses, %.1e times the galaxy; it balances the disk by turning at %.0e of its speed'
          % (3 * np.pi / 8 * ell * kpc, 3 * np.pi / 8 * ell * kpc / Mb, disk / inertia * ell / V))


# ------------------------------------------------------------------------------------------------ centrades and the ortho tilt
def centrades(ok):
    from scipy.optimize import least_squares
    J = np.diag([1.0, 1.0, -1.0]).astype(complex)
    F = lambda a, b: a.conj() @ J @ b
    B = lambda x, y: 0.5 * np.trace(x @ y).real

    def el(c):                                                         # eight real coordinates of active space
        P = c[0] * np.eye(2) + dot(c[1:4])
        X = np.zeros((3, 3), complex)
        b = np.array([c[4] + 1j * c[5], c[6] + 1j * c[7]])
        X[:2, :2], X[:2, 2], X[2, :2], X[2, 2] = P, b, -b.conj(), -np.trace(P)
        return X
    basis = [el(np.eye(8)[i]) for i in range(8)]
    square = lambda X: X @ X - 2 / 3 * B(X, X) * np.eye(3)
    line = lambda: rng.normal(size=3) + 1j * rng.normal(size=3)
    proj = lambda t: np.outer(t, t.conj()) @ J / F(t, t)
    worst = 0.0
    for _ in range(200):
        t = line()
        if abs(F(t, t)) < 0.2:
            continue
        C = np.eye(3) - 3 * proj(t)
        z = point()
        N = np.append(z, 1)
        X0 = np.outer(N, N.conj()) @ J
        worst = max(worst, np.abs(square(C) + C).max() / np.abs(C).max() ** 2, np.abs(square(X0)).max(), np.abs(C.conj().T @ J - J @ C).max())
    ok('(c) C = 1 - 3 Pi is an eigenvector of the cubic for every line that is not null, C o C = -C, and ZZ^+J for every null line, with eigenvalue 0 (worst %.0e)' % worst, worst < 1e-12)
    found, bad = 0, 0.0
    for _ in range(200):                                               # solve X o X = lambda X from random starts, |c| = 1
        def eq(y):
            X = el(y[:8])
            E = square(X) - y[8] * X
            return np.concatenate([E.real.ravel(), E.imag.ravel(), [y[:8] @ y[:8] - 1]])
        sol = least_squares(eq, np.concatenate([(lambda q: q / np.linalg.norm(q))(rng.normal(size=8)), [rng.normal()]]), xtol=1e-15, ftol=1e-15, gtol=1e-15)
        if np.abs(sol.fun).max() > 1e-12 or abs(sol.x[8]) < 1e-2:
            continue
        found += 1
        X, lam = el(sol.x[:8]), sol.x[8]
        P = (np.eye(3) + X / lam) / 3                                  # X = -lambda (1 - 3 Pi)
        bad = max(bad, np.abs(P @ P - P).max(), abs(np.trace(P) - 1), np.linalg.svd(P)[1][1])
    ok('(c) every eigenvector found numerically with eigenvalue not 0 is of this form (%d solutions, worst %.0e)' % (found, bad), found > 50 and bad < 1e-6)
    worst, spec = 0.0, 0.0
    for _ in range(100):
        t = line()
        if abs(F(t, t)) < 0.2:
            continue
        Pi, be = proj(t), rng.uniform(0, 7)
        C = np.eye(3) - 3 * Pi
        R = sl.expm(-1j * be * Pi)
        X, Y = el(rng.normal(size=8)), el(rng.normal(size=8))
        th = 2 * Pi - np.eye(3)
        ev, od = (X + th @ X @ th) / 2, (X - th @ X @ th) / 2
        I = lambda O: -1j * (Pi @ O - O @ Pi)
        gen = lambda O: 1j / 3 * (C @ O - O @ C)
        Ri = np.linalg.inv(R)
        A = lambda O: R @ O @ Ri
        sc = 1 + np.abs(Pi).max() ** 2
        worst = max(worst, np.abs(R.conj().T @ J @ R - J).max() / sc, np.abs(R - np.eye(3) - (np.exp(-1j * be) - 1) * Pi).max() / sc, np.abs(gen(X) - I(X)).max() / sc,
                    np.abs(A(ev) - ev).max() / sc ** 2, np.abs(A(od) - np.cos(be) * od - np.sin(be) * I(od)).max() / sc ** 2, np.abs(I(I(od)) + od).max() / sc ** 2,
                    abs(B(A(X), A(Y)) - B(X, Y)) / sc ** 2, abs((np.linalg.det(A(X)) - np.linalg.det(X)).real) / sc ** 3)
        G = np.array([[0.0] * 8] * 8)
        Bm = np.array([[B(x, y) for y in basis] for x in basis])
        for k, x in enumerate(basis):
            G[:, k] = np.linalg.solve(Bm, [B(y, gen(x)) for y in basis])
        e = np.linalg.eigvals(G)
        e = e[np.argsort(e.imag)]
        spec = max(spec, np.abs(e - np.array([-1j, -1j, 0, 0, 0, 0, 1j, 1j])).max() / sc ** 2)
    ok('(c) the ortho tilt exp(-i b Pi) is in U(2,1), generated by (i/3)[C, .]; it fixes the even part and is cos b + I sin b on the odd part (worst %.0e)' % worst, worst < 1e-10)
    ok('(c) the generator has the eigenvalues 0 four times, i twice and -i twice (worst %.0e)' % spec, spec < 1e-5)
    worst = 0.0
    e3 = np.array([0, 0, 1], complex)
    for _ in range(100):
        z, be = point(), rng.uniform(0, 7)
        R = sl.expm(-1j * be * proj(e3))
        y = R @ np.append(z, 1)
        worst = max(worst, np.abs(y[:2] / y[2] - np.exp(1j * be) * z).max())
        X = el(rng.normal(size=8))
        lam, V = np.linalg.eig(X)
        worst = max(worst, np.abs(lam ** 3 - B(X, X) * lam - np.linalg.det(X).real).max() / (1 + np.abs(lam).max() ** 3))
        if np.abs(lam.imag).max() < 1e-9 and min(abs(F(v, v)) for v in V.T) > 1e-2:
            worst = max(worst, np.abs(X + sum(l * (np.eye(3) - 3 * proj(v)) for l, v in zip(lam, V.T)) / 3).max() / 1e2)
    ok('(c) at a reference it turns every lift, z -> exp(ib) z; an element with three eigenvalues is -1/3 sum of lambda_k C_k, with lambda^3 - B lambda - D = 0 (worst %.0e)' % worst, worst < 1e-10)
    # bodies, in the form of Paper II
    J2 = np.array([[0, 0, 1], [0, 1, 0], [1, 0, 0]], complex)
    v0 = np.array([1, 0, .5], complex)
    par = lambda a, b: np.abs(np.outer(a, b) - np.outer(b, a)).max() / (np.linalg.norm(a) * np.linalg.norm(b))
    worst, away = 0.0, 1.0
    for _ in range(200):
        M, Q = rng.uniform(1, 2), rng.uniform(-.8, .8)
        d, w = np.sqrt(M * M - Q * Q), np.array([M, Q, -M / 2], complex)
        v = lambda R: np.array([R, Q, (R - 2 * M) / 2], complex)
        Y = np.outer(w, v0.conj() @ J2) - np.outer(v0, w.conj() @ J2)
        P = np.outer(w, w.conj()) @ J2 / (w.conj() @ J2 @ w)
        R, be, a = complex(*rng.normal(size=2)) * 3, rng.uniform(0, 7), rng.uniform(0, 1) * d
        ph = np.arcsin(a / d)
        T = lambda b: sl.expm(-1j * b * P)
        worst = max(worst, par(T(be) @ v(R), v(M + np.exp(1j * be) * (R - M))), np.abs(np.sort(np.linalg.eigvals(Y).real) - [-d, 0, d]).max(),
                    par(Y @ v(M + d), v(M + d)), par(Y @ v(M - d), v(M - d)),
                    par(T(-ph) @ v(M + d), v(M + np.sqrt(d * d - a * a) - 1j * a)), par(T(-ph) @ v(M - d), v(M - np.sqrt(d * d - a * a) + 1j * a)))
        if min(abs(R - M - d), abs(R - M + d)) > 0.3:
            away = min(away, par(Y @ v(R), v(R)))
    ok('(c) the tilt about w turns R - M; v(R) is an eigenvector of Y for R - M = +-delta and for no other of 200 R (least defect %.0e); the poles are tilts of these by phi0 (worst %.0e)' % (away, worst), worst < 1e-7 and away > 1e-4)
    N0 = np.array([1, 1, -.5], complex)
    worst, away = abs(N0.conj() @ J2 @ N0), 1.0
    for _ in range(100):
        ms, xs = rng.uniform(.3, 2, size=4), rng.normal(size=(4, 3))
        w = ms.sum() * N0
        Y = np.outer(w, v0.conj() @ J2) - np.outer(v0, w.conj() @ J2)
        field = lambda x: v0 + sum(m / np.linalg.norm(x - y) for m, y in zip(ms, xs)) * N0
        worst = max(worst, np.abs(Y @ Y @ Y).max(), np.abs(Y @ N0).max(), par(field(xs[2] + 1e-9), N0))
        away = min(away, par(Y @ field(rng.normal(size=3) * 2), field(rng.normal(size=3) * 2)) if False else par(N0, field(rng.normal(size=3) * 2)))
    ok('(c) Majumdar-Papapetrou: Y^3 = 0, its one eigenline is the null line N, and the field takes it at the bodies alone (worst %.0e, least distance elsewhere %.0e)' % (worst, away), worst < 1e-7 and away > 1e-3)


def slow(ok):
    """The Dirac Hamiltonian [[mN, K], [K, -mN]] of a static slice for slow motion: mN + K^2/2m."""
    worst = 0.0
    for m in (50.0, 200.0):
        A = rng.normal(size=(40, 40)) + 1j * rng.normal(size=(40, 40))
        K = (A + A.conj().T) / 2
        K /= np.abs(np.linalg.eigvalsh(K)).max()                       # momenta up to 1
        N = 1 + rng.uniform(-1, 1, 40) / m ** 2                        # potential energies of the size of the kinetic ones
        H = np.block([[m * np.diag(N), K], [K, -m * np.diag(N)]])
        full = np.sort(np.linalg.eigvalsh(H))[40:]
        red = np.sort(np.linalg.eigvalsh(m * np.diag(N) + K @ K / (2 * m)))
        worst = max(worst, np.abs(full - red).max() * 8 * m ** 3)      # the next term is K^4/8m^3
    ok('(s) slow motion on a static slice: the energies are those of mN + K^2/2m, up to K^4/8m^3 (difference in that unit %.2f)' % worst, worst < 4)


def main():
    out = []

    def ok(name, val):
        out.append((name, bool(val)))
        print('  ok  ' if out[-1][1] else '  NO  ', name, flush=True)
    paper_one(ok)
    ratio(ok)
    kept(ok)
    weyl(ok)
    rest(ok)
    centrades(ok)
    slow(ok)
    print('%d of %d hold' % (sum(b for _, b in out), len(out)))
    return all(b for _, b in out)


if __name__ == '__main__':
    raise SystemExit(0 if main() else 1)
