#!/usr/bin/env python3
"""r520 -- two meanings of one phase, and the angle of 30 degrees between them
(paper "Charge as a Second Radius", active_ii, Proposition "Two meanings of one phase" and the two paragraphs after it).
A = a 1 + b.sigma is the Hermitian matrix by which a field turns the lifts at a reference, dz = i A z; q = z*Az is the rate of the phase
that the null line of z shows; X(A,0) = diag(A, -tr A) is the element of active space with this block.
NumPy, SciPy, SymPy, and Matplotlib for the figure. A few seconds.
Usage:  python r520_angle.py [FIGURE.png]
"""
import sys

import numpy as np
import sympy as sp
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
    for n, s in (('at the mass of the Z', .23122), ('at low energy', .23863)):
        print('     %s: sin^2 %.5f, angle %.2f degrees, 1 - 4 sin^2 = %.4f' % (n, s, np.degrees(np.arcsin(np.sqrt(s))), 1 - 4 * s))
    out = []
    for N in (100, 1000, 10000):
        v = []
        for _ in range(400):
            z = rng.normal(size=(N, 2)) + 1j * rng.normal(size=(N, 2))
            z /= np.linalg.norm(z, axis=1)[:, None]
            f = lambda A: np.mean(np.einsum('ni,ij,nj->n', z.conj(), A, z).real ** 2)
            v.append((f(T[0]) + f(T[1])) / 2 / f(np.diag([1., 0])))
        out.append(np.std(v) * np.sqrt(N))
    check('with N null lines at random sin^2 scatters about 1/4 by c/sqrt(N), c = %s' % np.round(out, 3), np.ptp(out) < .15 * out[-1])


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
    weak()
    if len(sys.argv) > 1:
        figure(sys.argv[1])
    print('%d of %d hold' % (sum(OK), len(OK)))
    sys.exit(0 if all(OK) else 1)
