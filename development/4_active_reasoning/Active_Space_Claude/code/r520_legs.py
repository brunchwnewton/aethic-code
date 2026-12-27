#!/usr/bin/env python3
"""r520 -- a black hole as one event of active space: its horizons, spin, two legs, two ports, and the null line from which its metric is read
(paper "Charge as a Second Radius", active_ii, Proposition "A hole is an event"), and charge as a relation between two bodies, zero for each body
itself (Proposition "Charge between two bodies"). SymPy, NumPy, and Matplotlib for the figure. A few seconds.
Usage:  python r520_legs.py [FIGURE.png]
"""
import sys

import numpy as np
import sympy as sp

OK = []


def check(name, good):
    OK.append(bool(good))
    print('%-4s %s' % ('ok' if good else 'FAIL', name))


def identities():
    J = sp.Matrix([[0, 0, 1], [0, 1, 0], [1, 0, 0]])
    half = sp.Rational(1, 2)
    ip = lambda a, b: (a.H * J * b)[0]
    zero = lambda m: all(sp.simplify(sp.expand(z)) == 0 for z in m)
    v0, e8 = sp.Matrix([1, 0, half]), sp.Matrix([0, 0, 1])
    # (a) one event
    Q, xr = sp.symbols('Q x', real=True)
    d = sp.symbols('delta', positive=True)
    M = sp.sqrt(Q ** 2 + d ** 2)
    w = sp.Matrix([M, Q, -M / 2])
    np_, nm, T = w + d * v0, w - d * v0, xr * v0 + w
    reflect = lambda T, Z: -Z - 2 * T * ip(T, Z) / (-ip(T, T))
    check('(a) both horizons are null lines, and the lines between them are references', sp.simplify(ip(np_, np_)) == 0 and sp.simplify(ip(nm, nm)) == 0 and sp.simplify(ip(T, T) - (xr ** 2 - d ** 2)) == 0)
    check('(a) they are one event at every reference between them: its reflection carries one to the other', zero(reflect(T, np_).cross(nm)))
    check('(a) these references are the geodesic between the two', zero(2 * d * T - (d + xr) * np_ - (d - xr) * nm))
    # two holes and one event
    m1, m2 = sp.symbols('m1 m2', positive=True)
    u = sp.symbols('u', real=True)
    vec = lambda m, q: sp.Matrix([m, q, -m / 2])
    ends = lambda m, sign: vec(m * sp.cosh(u), m * sp.sinh(u)) + sign * m * v0
    check('(two holes) all static holes with one ratio of charge to mass have the same two null lines', all(zero(ends(m1, k).cross(ends(m2, k))) for k in (1, -1)))
    D12 = sp.symbols('Delta', real=True)
    both = vec(m1 * sp.cosh(u), m1 * sp.sinh(u)) + vec(m2 * sp.cosh(u + D12), m2 * sp.sinh(u + D12))
    check('(two holes) the weight of the whole: d^2 = d1^2 + d2^2 + 2 d1 d2 cosh Delta', sp.simplify((-ip(both, both) - (m1 ** 2 + m2 ** 2 + 2 * m1 * m2 * sp.cosh(D12))).rewrite(sp.exp)) == 0)
    # (b) spin, by numbers
    worst = 0
    for m, q, a, c in ((1, 0, .6, 1), (1, 0, .6, .5), (1, .4, .7, -.8), (1, .3, .9, .25), (1, -.6, .3, -1)):
        dl = np.sqrt(m * m - q * q)
        v = lambda R: np.array([R, q, (R - 2 * m) / 2], complex)
        P = lambda a_, b_: np.conj(a_) @ np.array([[0, 0, 1], [0, 1, 0], [1, 0, 0]]) @ b_
        xm = np.sqrt(dl ** 2 - (a * c) ** 2)
        Z1, Z2 = v(m + xm - 1j * a * c), v(m - xm - 1j * a * c)
        worst = max(worst, abs(P(Z1, Z1)), abs(P(Z2, Z2)))
        Z2 = Z2 * (-2 / P(Z1, Z2))
        for y in np.linspace(-.95, .95, 9) * xm:
            t_ = v(m + y - 1j * a * c)
            t_ = t_ / np.sqrt(-P(t_, t_).real)
            A, B = P(t_, Z1), P(t_, Z2)                                 # cosh of the distance to the point t of the geodesic: |e^t A + e^-t B|/2
            t0 = .5 * np.log(abs(B) / abs(A))
            D = np.arccosh(max(1, abs(np.exp(t0) * A + np.exp(-t0) * B) / 2))
            worst = max(worst, abs(np.tanh(2 * D) - a * abs(c) / dl))
    check('(b) with spin the references at one polar angle keep one distance D from the geodesic of their two null ends, tanh 2D = (a/delta)|cos theta|', worst < 1e-6)
    # (b) the null lines lie on the static limits, and each horizon has a clock of its own
    def square(m, q, a, r, th, om):                                    # of the clock d/dt + om d/dphi, for the metric of Kerr and Newman
        S, D, s2 = r * r + (a * np.cos(th)) ** 2, r * r - 2 * m * r + a * a + q * q, np.sin(th) ** 2
        return -(D - a * a * s2) / S - 2 * om * a * s2 * (r * r + a * a - D) / S + om * om * ((r * r + a * a) ** 2 - D * a * a * s2) * s2 / S
    worst, apart = 0, 9
    for m, q, a in ((1, 0, .6), (1, .4, .5), (1, 0, .99)):
        k = np.sqrt(m * m - a * a - q * q)
        rate = [a / (r * r + a * a) for r in (m + k, m - k)]
        for th in (.3, 1.0, np.pi / 2):
            z = np.sqrt(m * m - q * q - (a * np.cos(th)) ** 2)
            worst = max(worst, *(abs(square(m, q, a, r, th, 0)) for r in (m + z, m - z)), *(abs(square(m, q, a, r, th, o)) for r, o in zip((m + k, m - k), rate)))
            worst = max(worst, abs(square(m, q, a, m + k, th, .1) - np.sin(th) ** 2 * (a - .1 * ((m + k) ** 2 + a * a)) ** 2 / ((m + k) ** 2 + (a * np.cos(th)) ** 2)))
        apart = min(apart, rate[1] - rate[0])
    check('(b) for the clock at infinity the null lines are the static limits. Each horizon is null for the clock that turns with it and for no other, and the two rates differ', worst < 1e-10 and apart > .05)
    # (c) two legs and two ports
    mp, mm = sp.symbols('m_+ m_-', positive=True)
    s = sp.symbols('s', real=True)
    M2, Q2, D2 = mp + mm, mp - mm, 2 * sp.sqrt(mp * mm)
    rp, rm = (sp.sqrt(mp) + sp.sqrt(mm)) ** 2, (sp.sqrt(mp) - sp.sqrt(mm)) ** 2
    check('(c) the horizons are (sqrt m+ +- sqrt m-)^2', all(sp.simplify(r ** 2 - 2 * M2 * r + Q2 ** 2) == 0 for r in (rp, rm)))
    check('(c) the two ports add up to the mass, and the dark one is Q^2/2r+', sp.simplify((rp + rm) / 2 - M2) == 0 and sp.simplify(rm / 2 - Q2 ** 2 / (2 * rp)) == 0)
    rho = sp.symbols('rho', positive=True)
    R = rho * (1 + mp / rho) * (1 + mm / rho)
    check('(c) in the network the plus lines and the minus lines are these legs: the smallest sphere around a body has the radius (sqrt m+ + sqrt m-)^2',
          sp.simplify(sp.diff(R, rho).subs(rho, sp.sqrt(mp * mm))) == 0 and sp.simplify(R.subs(rho, sp.sqrt(mp * mm)) - rp) == 0)
    # (d) one class
    Np, Nm = sp.Matrix([1, 1, -half]), sp.Matrix([1, -1, -half])
    B = sp.Matrix.hstack(Np, Nm, v0)
    L = B * sp.diag(sp.exp(s), sp.exp(-s), 1) * B.inv()
    check('(d) the boosts of the two legs lie in U(2,1) and leave flat space in place', zero(L.T * J * L - J) and zero(L * v0 - v0))
    g = L * (d / 2 * (Np + Nm))
    check('(d) they carry the neutral body to the one with Q/M = tanh s and the same delta', zero(sp.Matrix([g[1] - sp.tanh(s).rewrite(sp.exp) * g[0], ip(g, g) + d ** 2])))
    # (e) a metric is a reading
    x, th, t, ph = sp.symbols('x theta t phi', real=True)
    a, b = sp.symbols('a b', positive=True)
    h, X = a * x + b, [t, x, th, ph]
    F = (x ** 2 - d ** 2) / h ** 2
    g = sp.diag(-F, 1 / F, h ** 2, h ** 2 * sp.sin(th) ** 2)
    gi, R4 = g.inv(), range(4)
    G = [[[sum(gi[i, l] * (sp.diff(g[l, j], X[k]) + sp.diff(g[l, k], X[j]) - sp.diff(g[j, k], X[l])) for l in R4) / 2 for k in R4] for j in R4] for i in R4]
    Ric = sp.Matrix(4, 4, lambda j, k: sp.simplify(sum(sp.diff(G[i][j][k], X[i]) - sp.diff(G[i][j][i], X[k]) + sum(G[i][i][l] * G[l][j][k] - G[i][k][l] * G[l][j][i] for l in R4) for i in R4)))
    Tm = (b ** 2 - a ** 2 * d ** 2) / h ** 4 * sp.diag(F, -1 / F, h ** 2, h ** 2 * sp.sin(th) ** 2)
    check('(e) the metric read from any null line solves the equations of Einstein and Maxwell, and its squared charge is the product of the radii of the two horizons', sp.simplify(Ric - Tm) == sp.zeros(4) and sp.expand(h.subs(x, d) * h.subs(x, -d) - (b ** 2 - a ** 2 * d ** 2)) == 0)
    check('(e) in flat space the pairing with (0, 0, 1) is the radius', sp.simplify(ip(e8, T) - (M + xr)) == 0)
    # (f) Schwarzschild's metric
    hh = sp.simplify(ip(nm, T))
    check("(f) read from an end of its own every hole is neutral, whatever its charge: Schwarzschild's metric with the mass delta^2",
          sp.simplify(hh + d * (xr + d)) == 0 and sp.simplify((xr ** 2 - d ** 2) / hh ** 2 - (1 - 2 * d ** 2 / (d * (xr + d))) / d ** 2) == 0)
    check('(f) in flat space the inner horizon is the line from which the metric is read only for Q = 0', sp.simplify(ip(e8, nm) - (M - d)) == 0 and zero(nm.subs(Q, 0).cross(e8)))
    eta, sg = sp.symbols('eta', complex=True), sp.symbols('sigma', real=True)
    e = sp.Matrix([-eta * sp.conjugate(eta) / 2 + sp.I * sg, eta, 1])
    n1, n2 = np_.subs(Q, 0), nm.subs(Q, 0)
    tri = -ip(e, n1) * ip(n1, n2) * ip(n2, e)
    check('(f) the angle of the cubic for the three lines tells the ways apart: tan = -2 sigma/|eta|^2', sp.simplify(sp.expand(ip(e, e))) == 0 and sp.simplify(sp.expand(tri - 2 * d ** 4 * (eta * sp.conjugate(eta) - 2 * sp.I * sg))) == 0)
    # (g) flat space
    lam = sp.symbols('lambda', positive=True)
    check('(g) when the weight goes to zero the line goes to that of flat space, and the centrade stays', zero((xr * v0 + lam * w).subs(lam, 0).cross(v0)) and zero((lam * w).cross(w)))


def relative():
    """Charge between two bodies: random bodies at rest on a closed unit three-sphere."""
    rng = np.random.default_rng(20261227)
    J = np.array([[0, 0, 1], [0, 1, 0], [1, 0, 0]], float)
    Np, Nm = np.array([1, 1, -.5]), np.array([1, -1, -.5])
    worst = dict.fromkeys('abcde', 0.0)
    top = 0.0
    for _ in range(300):
        n = int(rng.integers(3, 7))
        x = rng.normal(size=(n, 4))
        x /= np.linalg.norm(x, axis=1)[:, None]
        G = np.array([[0 if i == j else 1 / np.linalg.norm(x[i] - x[j]) for j in range(n)] for i in range(n)])
        a = rng.uniform(.1, 2, n)
        b = a * rng.uniform(-.98, .98, n)
        P, size = np.stack([a, b, -a / 2], 1), np.sqrt(a * a - b * b)
        T = P / size[:, None]
        for i in range(n):                                       # (a) the two signs are opposite lifts at every centrade
            up, um = (a[i] + b[i]) / size[i], (a[i] - b[i]) / size[i]
            lift = (up * Np - um * Nm) / 2
            worst['a'] = max(worst['a'], abs(T[i] + lift - up * Np).max(), abs(T[i] - lift - um * Nm).max(), abs(lift @ J @ T[i]), abs(lift @ J @ lift - 1))
        plus = lambda c: (a + b) * np.exp(c)
        minus = lambda c: (a - b) * np.exp(-c)
        sums = lambda c: (2 * plus(c) * (G @ minus(c)), 2 * minus(c) * (G @ plus(c)))
        mq, mm = sums(0)
        m, q = (mq + mm) / 2, (mq - mm) / 2
        for i in range(n):                                       # (b) any one body can be the neutral one, and no mass or charge changes
            c = -np.arctanh(b[i] / a[i])
            worst['b'] = max(worst['b'], abs(plus(c)[i] - minus(c)[i]), abs(sums(c)[0] - mq).max(), abs(sums(c)[1] - mm).max())
        r = np.arctanh(b / a)
        D = np.subtract.outer(r, r)
        t, part = np.tanh(D), 2 * G * np.outer(size, size) * np.cosh(D)
        worst['c'] = max(worst['c'], abs(t[0, 2] - (t[0, 1] + t[1, 2]) / (1 + t[0, 1] * t[1, 2])), abs(m - part.sum(1)).max(), abs(q / m - (part * t).sum(1) / part.sum(1)).max(), abs(q.sum()))
        top = max(top, abs(t).max(), abs(q / m).max())
        worst['e'] = max(worst['e'], abs((-(T @ J @ T.T)) ** -2.0 - (1 - t * t)).max())
        k = rng.uniform(.2, 3, n)                                # (d) the reference with the greatest product of kernels, over all references
        z = np.zeros(4)
        for _ in range(4000):
            u = np.array([z[0] + 1j * z[1], z[2] + 1j * z[3]])
            V = np.array([1, 0, -.5]) * np.sqrt(1 + (abs(u) ** 2).sum()) + u[0] * np.array([1, 0, .5]) + u[1] * np.array([0, 1, 0])
            w = np.array([-(np.conj(V) @ J @ s) for s in T])
            du = np.array([[1, 0, .5], [1j, 0, .5j], [0, 1, 0], [0, 1j, 0]]) + np.outer(z, np.array([1, 0, -.5])) / np.sqrt(1 + (z ** 2).sum())
            g = np.array([sum(kj * (np.conj(-(np.conj(d) @ J @ s)) * wj).real / abs(wj) ** 2 for kj, s, wj in zip(k, T, w)) for d in du])
            z -= .25 / k.sum() * g
            if abs(g).max() < 1e-13:
                break
        s0 = np.arcsinh(z[2])
        worst['d'] = max(worst['d'], abs(z[[0, 1, 3]]).max(), abs((k * np.tanh(r - s0)).sum()))
    check('(relative a) plus and minus are opposite lifts, one event, at the centrade of every body at rest', worst['a'] < 1e-10)
    check('(relative b) any one body can be taken as the neutral one: its ratio b/a becomes zero, and all masses and all fluxes stay', worst['b'] < 1e-9)
    check('(relative c) ratios add as velocities do, and charge over mass is the mean of the ratios to the others; the largest ratio met is %.3f' % top, worst['c'] < 1e-9 and top < 1)
    p = np.array([1.3, .8, -.65])                                      # a body that closes a leaf of events alone: the others are its own image at the antipode, G = 1/2
    S = p / 2
    check('(relative c) a body alone on its leaf has a mass and no flux', -2 * p @ J @ S > 0 and abs(2 * (p[1] * S[0] - p[0] * S[1])) < 1e-15)
    S = np.array([p[0], -p[1], p[2]]) / 2                              # if the step to the antipode exchanged the two signs
    check('(relative c) with the signs exchanged at the antipode it would have the flux 2ab/(a^2 + b^2) of its mass', abs(2 * (p[1] * S[0] - p[0] * S[1]) / (-2 * p @ J @ S) - 2 * 1.3 * .8 / (1.3 ** 2 + .8 ** 2)) < 1e-12)
    check('(relative d) the reference with the greatest product of kernels has the weighted sum of the ratios zero', worst['d'] < 1e-9)
    check('(relative e) the kernel of spin one half between two centrades is 1 - t^2', worst['e'] < 1e-9)
    miss = 0.0
    for t in (.09, .4, .8):
        n = np.arange(4000)
        miss = max(miss, abs(((n + 1) * t ** (2 * n) * (1 - t * t) ** 2).sum() - 1))
        for w in (.3, .5, .9):
            lo, hi = 0.0, t
            for _ in range(200):
                y = (lo + hi) / 2
                lo, hi = (y, hi) if w * y < (1 - w) * (t - y) / (1 - t * y) else (lo, y)
            s = np.linspace(0, np.arctanh(t), 400001)
            miss = max(miss, 1e-3 * abs(np.tanh(s[np.argmin(w * np.log(np.cosh(s)) + (1 - w) * np.log(np.cosh(np.arctanh(t) - s)))]) - y))
    check('(relative d, e) the share of the weight and the ratio against the background; the chances of the steps add up to one', miss < 1e-6)
    al, x = 7.2973525643e-3, 6.6743e-11 * 9.1093837139e-31 ** 2 / (1.054571817e-34 * 299792458.)
    print('     electron: for its partner on a leaf closed on two quanta %.4f, amplitude 1 - t^2 = %.4f; mixed with our constant %.2e, N/kappa = %.1e, G m^2/hbar c = %.2e' % ((32 * al / 9 / np.pi) ** .5, 1 - 32 * al / 9 / np.pi, (al / x) ** .5, np.pi / 2 / x, x))


def figure(name, plt):
    INK, BLUE, RED, GREEN, GREY = '#222222', '#0072B2', '#C04F15', '#1B7F5C', '#8A8A8A'

    def at(v, k=-.3):
        """Place of the line of v = (v1, v2, v3) in the plane in which the null lines are the unit circle; k moves flat space nearer."""
        X, Y = (v[0] + v[2]) / (v[2] - v[0]), -np.sqrt(2) * v[1] / (v[2] - v[0])
        return np.array([X + k, Y * np.sqrt(1 - k * k)]) / (1 + k * X)
    W, H, u0 = 8.75, 2.75, .93                                          # inches, and inches for one unit of the circles
    fig = plt.figure(figsize=(W, H))
    a, b, c = (fig.add_axes([l / W, bt / H, w_ / W, h_ / H]) for l, bt, w_, h_ in ((.05, 0, 4.32 * u0, 2.5 * u0), (4.2, 0, 2.24 * u0, 2.5 * u0), (6.92, .52, 1.75, 1.72)))
    t = np.linspace(0, 2 * np.pi, 400)
    a.plot(np.cos(t), np.sin(t), color=INK, lw=1.2)
    flat = at((1, 0, .5))
    for s in (1, -1):
        N = at((1, s, -.5))
        a.plot([flat[0], N[0] + .45 * (N[0] - flat[0])], [flat[1], N[1] + .45 * (N[1] - flat[1])], color=BLUE, lw=1.3, ls=(0, (4, 2)))
        a.plot(*N, 'o', color=BLUE, ms=5.5, zorder=5)
    a.plot([at((1, 1, -.5))[0]] * 2, [at((1, 1, -.5))[1], at((1, -1, -.5))[1]], color=GREY, lw=1.0, zorder=1)
    for q, col in ((.6, RED), (0.0, GREEN)):
        d = np.sqrt(1 - q * q)
        w = np.array([1, q, -.5])
        o, i, m = (at(w + s * d * np.array([1, 0, .5])) for s in (1, -1, 0))
        a.plot([flat[0], o[0]], [flat[1], o[1]], color=col, lw=.9, alpha=.55)
        a.plot([o[0], i[0]], [o[1], i[1]], color=col, lw=2.4)
        a.plot(*o, 'o', color=col, ms=5.5, zorder=5); a.plot(*i, 'o', color=col, ms=5.5, zorder=5)
        a.plot(*m, 'o', color='white', mec=col, mew=1.3, ms=5, zorder=6)
    a.plot(*flat, 's', color=INK, ms=5.5)
    a.plot(1, 0, 'o', color='none', mec=INK, mew=1.2, ms=11, zorder=7)
    a.text(flat[0] - .1, 0, 'flat\nspace', ha='right', va='center', color=INK)
    a.annotate('the line from which\nthe metric is read', xy=(1.05, -.08), xytext=(1.0, -1.02), ha='left', va='center', color=INK, arrowprops=dict(arrowstyle='-', color=INK, lw=.8, shrinkA=2, shrinkB=2))
    a.text(-1.68, .88, 'cold holes,\ntangents', ha='center', va='center', color=BLUE)
    a.text(.56, 1.0, 'charged hole', ha='left', va='center', color=RED)
    a.text(.2, -.1, 'neutral hole', ha='center', va='top', color=GREEN)
    a.set_xlim(-2.27, 2.05); a.set_ylim(-1.28, 1.22); a.axis('off')
    # spin
    k = .7
    xs = np.linspace(-1, 1, 201)
    rim = np.sqrt(1 - xs ** 2)
    b.fill_between(xs, -np.minimum(rim, k), np.minimum(rim, k), color='#E9E9E4', lw=0, zorder=0)
    b.plot(np.cos(t), np.sin(t), color=INK, lw=1.2)
    b.plot([-1, 1], [0, 0], color=GREEN, lw=2.4); b.plot([-1, 1], [0, 0], 'o', color=GREEN, ms=5.5, zorder=5, clip_on=False)
    u = np.sqrt(1 - k * k)
    b.plot([-u, u], [k, k], color=RED, lw=2.4); b.plot([-u, u], [k, k], 'o', color=RED, ms=5.5, zorder=5)
    r = np.sqrt(1 / k ** 2 - 1)
    f = np.arctan2(k - 1 / k, u)
    ph = np.linspace(f, -np.pi - f, 100)
    b.plot(r * np.cos(ph), 1 / k + r * np.sin(ph), color=RED, lw=1.2, ls=(0, (4, 2)))
    b.annotate('', xy=(0, k - .02), xytext=(0, 1 / k - r + .01), arrowprops=dict(arrowstyle='<->', color=INK, lw=.9, shrinkA=0, shrinkB=0, mutation_scale=7))
    b.text(.07, (k + 1 / k - r) / 2, '$D$', ha='left', va='center', color=INK)
    b.text(0, .82, 'pole', ha='center', va='center', color=RED)
    b.text(0, -.1, 'equator:\none event', ha='center', va='top', color=GREEN)
    b.set_xlim(-1.12, 1.12); b.set_ylim(-1.28, 1.22); b.axis('off')
    # legs and ports
    q = np.linspace(-1, 1, 401)
    p, m = np.sqrt((1 + q) / 2), np.sqrt((1 - q) / 2)
    c.plot(q, (p + m) ** 2 / 2, color=BLUE, lw=1.8); c.plot(q, (p - m) ** 2 / 2, color=INK, lw=1.8)
    c.set_xlim(-1.08, 1.08); c.set_ylim(-.04, 1.06); c.set_xticks([-1, 0, 1]); c.set_yticks([0, .5, 1])
    c.set_xlabel('charge over mass'); c.set_ylabel('part of the mass')
    c.text(0, .8, 'outer horizon,\nbright port', ha='center', va='center', color=BLUE)
    c.text(0, .2, 'inner horizon,\ndark port', ha='center', va='center', color=INK)
    c.spines[['top', 'right']].set_visible(False)
    size = plt.rcParams['axes.titlesize']
    for l, x_, name_ in (('a', .05, 'a hole is one event'), ('b', 4.2, 'spin opens the event'), ('c', 6.42, 'two legs add and cancel')):
        fig.text(x_ / W, 2.52 / H, l, fontweight='bold', fontsize=11.5, va='baseline', color=INK)
        fig.text((x_ + .2) / W, 2.52 / H, name_, fontsize=size, va='baseline', color=INK)
    fig.savefig(name, dpi=400, bbox_inches='tight')
    return fig


if __name__ == '__main__':
    identities()
    relative()
    if len(sys.argv) > 1:
        import matplotlib
        matplotlib.use('Agg')
        import matplotlib.pyplot as plt
        figure(sys.argv[1], plt)
    print('%d of %d checks hold' % (sum(OK), len(OK)))
