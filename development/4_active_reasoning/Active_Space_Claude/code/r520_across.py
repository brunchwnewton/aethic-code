#!/usr/bin/env python3
"""r520 -- the relations that cross a sphere, counted pair by pair on a leaf at rest
(paper "Einstein's Equations from Counted Relations", active_count, Proposition 9).
NumPy, SciPy and SymPy, Matplotlib for the figure. Half a minute.  Units G = c = 1, and hbar where it is written.
A relation of the place x (plus end) to y (minus end) has the mass 2 p+(x) p-(y)/chord. The leaf is the closed three-sphere itself, unless it is said otherwise.
Usage:  python r520_across.py [FIGURE.png]
"""
import math
import sys

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq, root

OK = []
PI = math.pi


def check(name, value, bound, text=''):
    OK.append(bool(value < bound))                                   # False for a value that is not a number
    print('%-4s %-165s %8.1e  (bound %.0e) %s' % ('ok' if OK[-1] else 'FAIL', name, value, bound, text))


def shells(n):
    """Places in the angle chi from the center, with weights for the volume of the unit three-sphere, and the kernel 1/chord averaged over directions."""
    u, w = np.polynomial.legendre.leggauss(n)
    chi = (u + 1) * PI / 2
    lo, hi = np.minimum(chi[:, None], chi[None]), np.maximum(chi[:, None], chi[None])
    return chi, w * PI / 2 * 4 * PI * np.sin(chi) ** 2, 1 / (2 * np.cos(lo / 2) * np.sin(hi / 2))


def a_quarter_of_the_area():
    """(a), (b) for any round leaf, by adding up pairs."""
    rng = np.random.default_rng(9)
    u, w = np.polynomial.legendre.leggauss(4000)
    miss = 0.0
    for a, b in ((.4, 1.1), (1.0, 2.6), (.05, 3.0)):                  # 1/chord averaged over the directions of one place, against the kernel
        cos = math.cos(a) * math.cos(b) + math.sin(a) * math.sin(b) * u
        miss = max(miss, abs((w / 2 / np.sqrt(2 - 2 * cos)).sum() * 2 * math.cos(a / 2) * math.sin(b / 2) - 1))
    check('Newton\'s theorem on the leaf: seen from inside, a round shell counts the same at every place, up to a factor of the place', miss, 1e-6)
    chi, vol, K = shells(600)
    top, edge, law = 0.0, 0.0, 0.0
    for trial in range(120):
        sign = 0 if trial % 3 == 0 else 1                             # every third leaf is neutral
        p = np.array([np.exp(sum(rng.normal() * 1.6 * np.cos(k * chi + rng.uniform(0, 6)) for k in range(1, 6))) for _ in (0, 1)])
        if not sign: p[1] = p[0]
        psi = (K * vol) @ p.T
        r = psi[:, 0] * psi[:, 1] * np.sin(chi)
        m = 2 * K * np.outer(p[0] * vol, p[1] * vol)                  # relation of each shell to each other one
        inside = np.cumsum(np.cumsum(m, 0), 1); total = inside[-1, -1]
        out = np.cumsum(m.sum(1)) - np.diag(inside); back = np.cumsum(m.sum(0)) - np.diag(inside)
        # the sphere lies between two shells of the sum; r there is taken as the mean of the neighbors
        R = (r[:-1] + r[1:]) / 2; E = np.stack([out[:-1], back[:-1]])
        share = (np.sqrt(np.maximum(E[0], 0)) + np.sqrt(np.maximum(E[1], 0))) ** 2 / (2 * R)   # ((sqrt N+ + sqrt N-)/2)^2 over A/4 hbar
        top = max(top, share.max())
        s = np.diff(r)
        for i in np.nonzero(s[:-1] * s[1:] < 0)[0]:                   # where r is stationary
            edge = max(edge, abs(share[i:i + 2].max() - 1))
        if not sign:
            lo, hi = np.minimum(chi[:, None], chi[None]), np.maximum(chi[:, None], chi[None])
            slope = np.where(chi[:, None] < chi[None], np.tan(lo / 2) / 2, -1 / np.tan(hi / 2) / 2) * K
            slope[np.diag_indices(600)] = 0                           # the mean of both sides, up to a small term
            psi1 = (slope * vol) @ p[0] + .25 * np.diag(K) * (np.tan(chi / 2) - 1 / np.tan(chi / 2)) * vol * p[0]
            grad = np.cos(chi) + 2 * np.sin(chi) * psi1 / psi[:, 0]   # |grad r| on the metric psi^4 ds^2, with its sign
            mid = slice(60, 540)
            ms = (r / 2 * (1 - grad ** 2))[mid]; cut = ((out + np.r_[0, out[:-1]]) / 2)[mid]
            law = max(law, (np.abs(cut - ms) / (r / 2)[mid]).max())
    check('(a) 120 round leaves of any matter, charged and neutral: no sphere is crossed by more than a quarter of its area in the time 2 pi r', top - 1, 2e-4, 'most: %.5f of it' % top)
    check('(a) and at every sphere where r is stationary the number is a quarter of the area', edge, 2e-3)
    check('(b) the cut is the mass r(1 - |grad r|^2)/2 of Misner and Sharp', law, 2e-2)
    q, c, x, qm, cm = sp.symbols('q c rho q_m c_m', positive=True)
    r = x * (q / x + c) * (qm / x + cm); a, b = q * cm, qm * c        # in the flat picture; the relations across have the masses 2a and 2b
    ok = sp.simplify(sp.expand(r - (sp.sqrt(a) + sp.sqrt(b)) ** 2) - (sp.sqrt(q * qm / x) - sp.sqrt(c * cm * x)) ** 2) == 0
    s = (q / x + c) ** 2 * x; grad = sp.diff(s, x) / (q / x + c) ** 2
    ok &= sp.simplify(s / 2 * (1 - grad ** 2) - 2 * q * c) == 0
    check('(a), (b) exactly: r is (sqrt a + sqrt b)^2 and a square that vanishes at an edge, and for equal ends the cut 2qc is r(1 - |grad r|^2)/2', 0 if ok else 1, .5)


def omega(k):
    """Area of the unit sphere of k dimensions."""
    return 2 * PI ** ((k + 1) / 2) / math.gamma((k + 1) / 2)


def closed_leaf():
    """(c), (e) An empty closed leaf, in spacetimes of D dimensions."""
    out, miss, share = [], 0.0, 0.0
    for D in (4, 5, 6, 7):
        n = D - 1                                                     # the leaf is the unit sphere of n dimensions; the weight is chord^(2-n), averaged over directions by Newton's theorem
        K = lambda a, b: 1 / (2 * math.cos(a / 2) * math.sin(b / 2)) ** (n - 2)
        p = n / (4 * omega(n - 1))                                    # evenly spread ends that make psi = 1
        c = (D - 2) * omega(D - 2) / (4 * PI)                         # mass of a relation: c p p'/chord^(D-3), so that a far end has the usual mass
        half = quad(lambda a: math.sin(a) ** (n - 1) / (2 * math.cos(a / 2)) ** (n - 2), 0, PI / 2)[0]
        rest = quad(lambda b: math.sin(b) ** (n - 1) / math.sin(b / 2) ** (n - 2), PI / 2, PI)[0]
        E = c * p * p * omega(n - 1) ** 2 * half * rest
        N, quarter = E * 2 * PI, omega(D - 2) / 4                     # times 1/hbar
        out.append('%.4f' % (N / quarter)); miss = max(miss, abs(N / quarter - (D - 2) / 2))
        if D == 4:
            psi = p * omega(n - 1) * (quad(lambda b: math.sin(b) ** 2 / (2 * math.sin(b / 2)), 0, PI)[0])
            whole = quad(lambda b: math.sin(b) ** 2, 0, PI)[0] * omega(2) * c * p * psi
            share = max(abs(psi - 1), abs(whole - 3 * PI / 4), abs(2 * E / whole - 4 / (3 * PI)))
    check('(c) empty closed leaf, D = 4: the relations across a great sphere, added up, are A/4 hbar in one turn 2 pi l. Of all relations 4/(3 pi) cross it', max(share, abs(float(out[0]) - 1)), 1e-6)
    check('(e) in D = 4, 5, 6, 7 dimensions the number is (D-2)/2 times A/4 hbar: ' + ', '.join(out), miss, 1e-6)
    q, c, x, D = sp.symbols('q c rho D', positive=True)
    s = x ** (D - 3) * (q / x ** (D - 3) + c) ** 2
    check('(e) and for any round leaf r^(D-3) is 4qc and a square, so E is at most (D-2) Omega r^(D-3)/16 pi', 0 if sp.simplify(sp.expand(s - 4 * q * c - (q * x ** ((3 - D) / 2) - c * x ** ((D - 3) / 2)) ** 2)) == 0 else 1, .5)
    rows = []
    for D in (4, 5, 6):                                               # a neutral hole: mass (D-2) Omega r^(D-3)/16 pi, surface gravity (D-3)/2r
        rows.append((((D - 2) * omega(D - 2) / (16 * PI)) * (2 * PI / (D - 3)) / (omega(D - 2) / 4), 2 * PI / (D - 3)))   # r = 1: number over A/4 hbar, and half a turn
    check('a neutral hole in half a turn: 1 times A/4 hbar in four dimensions, where half a turn is 2 pi r, and %.3f and %.3f times in five and six' % (rows[1][0], rows[2][0]), abs(rows[0][0] - 1) + abs(rows[0][1] - 2 * PI) + abs(rows[1][0] - .75) + abs(rows[2][0] - 2 / 3), 1e-12)
    chi, vol, K = shells(1200)
    out = max(abs(((np.ones(1200) * vol)[chi < X][:, None] * K[chi < X][:, chi > X] * vol[chi > X]).sum() * 2 * (3 / (16 * PI)) ** 2 / (math.sin(X) ** 3 / 2) - 1) for X in (chi[300:302].mean(), chi[599:601].mean(), chi[900:902].mean()))
    check('(c) across the sphere at the angle X from the center relations with the mass l sin^3(X)/2 go each way', out, 1e-3)


def a_body_on_it():
    """(d) in every number of dimensions, and what the volume does."""
    x, y, nu, w = sp.symbols('x y nu w', positive=True)
    good = True
    for D in range(4, 9):
        k = sp.Rational(1, D - 2)
        # leaf dr^2/W + r^2 dOmega^2 with W = 1 - r^2 - 2m/r^(D-3): edge at x, 2m = x^(D-3) - x^(D-1); body (D-2) Omega m/8 pi, turn 2 pi, N0 = Omega/4 hbar, N = N0 x^(D-2)
        good &= sp.simplify((D - 2) * (x ** (D - 3) - x ** (D - 1)) / 2 + x ** (D - 2) * (x - 1 / x) / (2 * k)) == 0
    good &= sp.simplify((1 - y) * sp.sqrt(y) + y * (sp.sqrt(y) - 1 / sp.sqrt(y))) == 0
    check('(d) a body on a closed leaf with the same constant: M t/hbar = -N ln_nu(N/N0), in four dimensions (N0 - N) sqrt(N/N0)', 0 if good else 1, .5)
    lost = sp.series(-(1 - w) * ((1 - w) ** nu - (1 - w) ** (-nu)) / (2 * nu), w, 0, 3).removeO()
    check('the energy E on the observer\'s side, with the energy of the whole fixed: N0 - N = E/eps + (E/eps)^2/2 N0, in every dimension', 0 if sp.simplify(lost - w + w ** 2 / 2) == 0 else 1, .5)

    def leaf(m, L):
        z = np.sort(np.roots([-1 / L ** 2, 0, 1, -2 * m]).real); a, b = z[1], z[2]
        f = lambda t: (a + (b - a) * math.sin(t) ** 2)                # W r L^2 = (r-a)(b-r)(r+a+b)
        v = quad(lambda t: f(t) ** 2.5 * 2 * L / math.sqrt(f(t) + a + b), 0, PI / 2, epsabs=1e-13, epsrel=1e-12)[0]
        return b, 4 * PI * v
    m = 1e-4
    check('the volume of half a leaf without a body is pi^2 l^3', abs(leaf(0, 1.3)[1] / (PI ** 2 * 1.3 ** 3) - 1), 1e-9)
    L = brentq(lambda z: leaf(m, z)[1] - PI ** 2, 1, 1 + 3 * m, xtol=1e-15)
    a, b = (1 - leaf(m, 1.0)[0] ** 2) / (2 * m), (1 - leaf(m, L)[0] ** 2) / (2 * m)
    check('with the constant held the great sphere loses E/eps relations, with the volume held 1 - 4/(3 pi) of that', max(abs(a - 1), abs(b - 1 + 4 / (3 * PI))), 3e-4, '%.4f and %.4f' % (a, b))


def light_around():
    """At an edge light can go around, and is back after 2 pi r, where the clocks run alike."""
    def run(r, dr, at):
        f = solve_ivp(lambda t, z: [z[1], dr(z[0]) * r(z[0]) * z[2] ** 2, -2 * dr(z[0]) / r(z[0]) * z[1] * z[2], z[2]], (0, 2 * PI * r(at)), [at, 0, 1 / r(at), 0], rtol=1e-11, atol=1e-13)
        return abs(f.y[0, -1] - at) + abs(f.y[3, -1] - 2 * PI)
    leaf = run(math.sin, math.cos, PI / 2)
    R = lambda s: brentq(lambda z: math.sqrt(z * (z - 2)) + 2 * math.asinh(math.sqrt(z / 2 - 1)) - abs(s), 2, 60)   # a neutral hole, M = 1, by the distance from its neck
    dR = lambda s: math.copysign(math.sqrt(max(1 - 2 / R(s), 0)), s)
    hole = run(R, dR, 0.0)
    off = run(math.sin, math.cos, 1.2)
    check('a great circle of an edge is a geodesic of the leaf, so light stays on it and is back after 2 pi r (closed leaf and neutral hole)', max(leaf, hole), 1e-6, 'on a sphere next to it light leaves: %.2f' % off)


def the_time():
    """Light on the events sets the time and the sense. One rule of light for edges with two sides and with one. Half a turn of a hole with a charge."""
    def back(w):                                                      # the first time after which waves with these frequencies are back, up to one phase for all
        d = np.diff(np.asarray(w, float)); n = np.rint(d).astype(int)
        return 2 * PI / np.gcd.reduce(np.abs(n)) if np.abs(d - n).max() < 1e-12 else math.inf
    n = np.arange(0, 80)
    light, scalar = np.arange(2, 80), n + 1                           # frequencies on the leaf of lifts, l = 1. The parity under the step to the opposite place is (-1)^k with k the frequency of light, and k the frequency less one of a scalar wave
    spinor = (-1.0) ** n * (n + 1.5)                                  # what one spin structure of the events keeps (active_ii, Proposition "Spectrum, the two spin structures and the return")
    events, lifts = [back(light[light % 2 == 0]), back(scalar[scalar % 2 == 1]), back(spinor)], [back(light), back(scalar)]
    check('on the events light, and every other wave of this kind, is back after pi l and not before; without the identification of opposite places after 2 pi l', max(abs(x - PI) for x in events) + max(abs(x - 2 * PI) for x in lifts), 1e-12)
    chi = np.linspace(.05, PI - .05, 400)                             # the same with a wave: a pulse of the scalar kind from the center and from the opposite place
    pulse = lambda t: sum(math.exp(-(k / 14.) ** 2) * np.sin(k * chi) / np.sin(chi) * math.cos(k * t) for k in range(1, 80, 2))
    check('a pulse on the events is back at its place after pi l with one phase, and far from it before', np.abs(pulse(PI) + pulse(0)).max(), 1e-9, 'at half of the time %.2f of its height is left there' % (abs(pulse(PI / 2)[0]) / pulse(0)[0]))
    E = 2 * (3 / (16 * PI)) ** 2 * (4 * PI) ** 2 * quad(lambda a: math.sin(a) ** 2 / (2 * math.cos(a / 2)), 0, PI / 2)[0] * quad(lambda b: math.sin(b) ** 2 / math.sin(b / 2), PI / 2, PI)[0]
    leaf = {'events, all': (2 * E / 2 * PI, 2 * PI / 4), 'lifts, each sense': (E * 2 * PI, 4 * PI / 4)}               # number and a quarter of the area, l = 1
    r = 1.7                                                           # an edge of neutral matter: E = r/2 in each sense
    hole = {'two sides, each sense': (r / 2 * 2 * PI * r, PI * r * r), 'one side, all': (r / 2 * PI * r, 2 * PI * r * r / 4)}
    miss = max(abs(a / b - 1) for a, b in list(leaf.values()) + list(hole.values()))
    beta = 4 * PI * r                                                 # the sum over geometries: action beta^2/16 pi, entropy the same number, and half of it when the two sides are one
    miss = max(miss, abs(hole['two sides, each sense'][0] / (beta ** 2 / (16 * PI)) - 1), abs(hole['one side, all'][0] / (beta ** 2 / (32 * PI)) - 1))
    check('in the time after which light on it is back a neutral edge is crossed by a quarter of its area: in each sense if it has two sides, in all if it has one (leaf and hole)', miss, 1e-9)
    check('all relations across a great sphere of the leaf of lifts in one round of light: half of the area', abs(2 * E * 2 * PI / (4 * PI) - .5), 1e-9)
    qp, qm, cp, cm, x = sp.symbols('q_p q_m c_p c_m rho', positive=True)
    r = x * (qp / x + cp) * (qm / x + cm); at = sp.sqrt(qp * qm / (cp * cm))                                    # the edge of a hole with any charge
    clock = x * sp.diff(r, x) / r; kappa = (sp.diff(clock, x) * x / r).subs(x, at)                              # the clock that stops there, and its rate by the distance
    N2 = (2 * qp * cm) * (2 * qm * cp) * (sp.pi / kappa) ** 2                                                   # N+ N- in half a turn, times hbar^2
    check('a hole with any charge, in half a turn of its clock: the geometric mean of N+ and N- is A/4 hbar', 0 if sp.simplify(N2 - (sp.pi * r.subs(x, at) ** 2) ** 2) == 0 else 1, .5)


def growth():
    """(e) What falls through a neutral edge in one turn, and what it adds to the relations that cross: necks, great spheres and holes in empty space."""
    miss = 0.0
    y, D = sp.symbols('y D', positive=True)
    for con in (0, 1):                                                # without and with a constant 1/l^2 = 1
        m = (y ** (D - 3) - con * y ** (D - 1)) / 2                   # leaf dr^2/W + r^2 dOmega^2 with W = 1 - con r^2 - 2m/r^(D-3), edge at y
        turn = 2 * sp.pi / ((D - 3) * m / y ** (D - 2) - con * y)     # the rate of the clock that stops there is W'/2
        fall = (D - 2) * sp.diff(m, y) / (8 * sp.pi) * turn           # energy (D-2) Omega m/8 pi. Ends of either kind over one turn, with Omega = hbar = 1
        cross = sp.diff(2 * sp.pi * y * (D - 2) * y ** (D - 3) / (16 * sp.pi), y)
        for d in range(4, 10):
            for at in (.05, .31, .97) if con else (.7,):
                miss = max(miss, abs(float((cross / fall).subs({D: d, y: at})) / ((d - 2) / 2) - 1))
    check('(e) each end of either kind that falls through an edge in one turn of its clock adds (D-2)/2 to the relations of either kind that cross it, D = 4 to 9', miss, 1e-9)


def not_round():
    """Penrose's inequality for the neck around a body that has another beside it."""
    def neck(a1, a2, d):
        psi = lambda x, z: 1 + a1 / math.hypot(x, z) + a2 / math.hypot(x, z - d)
        def step(s, y):                                               # a curve of stationary area 2 pi psi^4 x ds, in the half plane beside the axis, by its arc length in the flat picture
            x, z, t, _ = y
            u, v, f = math.hypot(x, z) ** 3, math.hypot(x, z - d) ** 3, psi(x, z)
            px, pz = -a1 * x / u - a2 * x / v, -a1 * z / u - a2 * (z - d) / v
            turn = 2 * pz / f if x < 1e-6 else 4 * (-math.sin(t) * px + math.cos(t) * pz) / f - math.sin(t) / x
            return [math.cos(t), math.sin(t), turn, 2 * PI * f ** 4 * x]
        def half(z0):                                                 # from the axis to the plane of the body
            hit = lambda s, y: y[1]
            hit.terminal = True
            return solve_ivp(step, (0, 30), [0.0, z0, 0.0, 0.0], events=hit, rtol=1e-11, atol=1e-13).y[:, -1]
        def miss(v):
            a, b = half(v[0]), half(-v[1])
            return [a[0] - b[0], a[2] + PI - b[2]]
        r0 = a1 / (1 + a2 / d)
        s = root(miss, [r0, r0], tol=1e-12)
        area = half(s.x[0])[3] + half(-s.x[1])[3]
        return 2 * a1 * (1 + a2 / d) / math.sqrt(area / 16 / PI) - 1 if max(np.abs(miss(s.x))) < 1e-9 else float('nan')
    ex = [neck(*z) for z in ((1, 1, 4), (1, 1, 2.6), (1, 3, 4))]
    check('an edge that is not round has more than a quarter of its area in the time 2 pi r, as Penrose\'s inequality says: ' + ', '.join('+%.1e' % e for e in ex), 0 if min(ex) > 0 and max(ex) < 1e-3 else 1, .5)


def two_scatters():
    N0 = 4000.0
    N = np.arange(1, 9000) * 1.0
    f = N - N * (np.sqrt(N / N0) - np.sqrt(N0 / N)); w = np.exp(f - f.max()); w /= w.sum()
    mean = (N * w).sum(); area = ((N - mean) ** 2 * w).sum()
    both = area + mean                                                # the variance of a Poisson number whose mean scatters
    check('the area scatters by N0, the number on a given leaf by N0, and the number together with the area by 2 N0', max(abs(area / N0 - 1), abs(both / N0 - 2)), 1e-3)


def galaxies():
    pc, c, G, hb, sun, yr, mp = 3.0856775814913673e16, 2.99792458e8, 6.6743e-11, 1.054571817e-34, 1.98841e30, 3.15576e7, 1.67262192e-27
    H = 70e3 / (1e6 * pc); lp2 = hb * G / c ** 3
    M = 6.0e10 * sun; S = 139 * sun / pc ** 2; l = math.sqrt(M / S)
    k = l * l * c * H / (G * M)
    N = PI * l * l / 2 / lp2
    print('     the leaf of the Milky Way: l = %.1f kpc, once around the events %.3g years, relations across a great sphere in this time %.3g' % (l / pc / 1e3, PI * l / c / yr, N))
    print('     for each nucleon of the visible matter %.3g, in every galaxy with %d suns for each square parsec of l^2; k = %.1f, so (pi k/2) M c^2/(hbar H0) with pi k/2 = %.1f' % (N * mp / M, 139, k, PI * k / 2))
    print('     its constant 3/l^2 is %.3g per square meter, %.2g times 1.1e-52' % (3 / l ** 2, 3 / l ** 2 / 1.1e-52))
    R, v = 8.2e3 * pc, 233e3
    print('     read as a bare constant it would push the Sun outward with %.2g m/s^2, %.2g times the pull that holds it' % (c * c * R / l ** 2, c * c * R / l ** 2 / (v * v / R)))
    check('the number across a great sphere is pi k/2 times the line ends of the visible matter in the time 1/H0', abs(N / (PI * k / 2 * M * c * c / (hb * H)) - 1), 1e-12)


def figure(name, plt):
    """Left: a hundred relations on the closed leaf, drawn by their weight. Right: the relations across a sphere, as a share of a quarter of its area."""
    INK, BLUE, RED, GREY = '#222222', '#0072B2', '#C04F15', '#8A8A8A'
    fig = plt.figure(figsize=(7.4, 3.0))
    a, b = fig.add_axes([.01, .02, .345, .84]), fig.add_axes([.49, .185, .5, .655])
    rng = np.random.default_rng(42)
    lines = []
    while len(lines) < 100:                                           # pairs of places drawn evenly, kept with a chance that goes with 1/chord
        x, y = rng.normal(size=(2, 4)); x /= np.linalg.norm(x); y /= np.linalg.norm(y)
        if rng.uniform() < .12 / np.linalg.norm(x - y): lines.append((x, y))
    crossed = 0
    t = np.linspace(0, 2 * PI, 400)
    a.fill(np.cos(t), np.sin(t), color='#F3F3F1', lw=0); a.plot(np.cos(t), np.sin(t), color=INK, lw=1.2)
    for x, y in lines:                                                # two of the four coordinates are drawn; the first is the height over the great sphere
        c = x[0] * y[0] < 0; crossed += c
        a.plot([x[1], y[1]], [x[0], y[0]], color=RED if c else GREY, lw=1.1 if c else .6, alpha=.85 if c else .55, zorder=3 if c else 2, solid_capstyle='round')
        for q in (x, y): a.plot(q[1], q[0], 'o', ms=1.9, color=RED if c else GREY, zorder=4 if c else 2.5)
    a.plot([-1, 1], [0, 0], color=INK, lw=1.8, zorder=5)
    a.text(0, -1.1, '%d of 100 relations cross' % crossed, color=RED, ha='center', va='top')
    a.set_xlim(-1.06, 1.06); a.set_ylim(-1.24, 1.04); a.set_aspect('equal'); a.axis('off')
    chi = np.linspace(0, PI, 400)
    b.plot(np.degrees(chi) - 90, np.sin(chi) ** 2, color=GREY, lw=2.0, ls=(0, (5, 2)))
    m = .06                                                           # a body and its equal at the opposite place: from its neck to the great sphere and on to the other neck
    z = np.sort(np.roots([-1, 0, 1, -2 * m]).real); lo, hi = z[1], z[2]
    s = np.linspace(0, PI / 2, 4000)
    r = lo + (hi - lo) * np.sin(s) ** 2
    way = np.r_[0, np.cumsum(np.diff(s) * ((2 * np.sqrt(r / (r + lo + hi)))[1:] + (2 * np.sqrt(r / (r + lo + hi)))[:-1]) / 2)]
    share = r ** 2 + 2 * m / r
    total = 2 * way[-1]
    d = np.r_[way, total - way[::-1][1:]] - total / 2
    b.plot(np.degrees(d), np.r_[share, share[::-1][1:]], color=BLUE, lw=2.2)
    b.axhline(1, color=INK, lw=.8, zorder=0)
    e = np.degrees([d[0], 0, d[-1]])
    b.plot(e, [1, 1, 1], 'o', color=BLUE, ms=6, zorder=5, clip_on=False)
    b.set_xlim(-108, 108); b.set_ylim(0, 1.16); b.set_xticks([-90, -45, 0, 45, 90]); b.set_xticklabels(['$-$90°', '$-$45°', '0°', '45°', '90°']); b.set_yticks([0, .5, 1])
    b.set_xlabel('distance from the great sphere on the leaf'); b.set_ylabel('relations over $A/4\\hbar$')
    b.text(0, .30, 'empty leaf', color='#6B6B6B', ha='center', va='center')
    b.annotate('', xy=(-57, .295), xytext=(-21, .30), arrowprops=dict(arrowstyle='-', color='#6B6B6B', lw=.8))
    b.text(0, .52, 'with a body', color=BLUE, ha='center', va='center')
    b.annotate('', xy=(-52, .565), xytext=(-23, .525), arrowprops=dict(arrowstyle='-', color=BLUE, lw=.8))
    b.text(0, 1.045, 'great sphere', color=INK, ha='center', va='bottom'); b.text(e[0], 1.045, 'neck', color=INK, ha='center', va='bottom'); b.text(e[2], 1.045, 'neck', color=INK, ha='center', va='bottom')
    b.spines[['top', 'right']].set_visible(False)
    for x, l, t in ((.0, 'a', 'an empty closed leaf, cut in half'), (.41, 'b', 'at an edge a quarter of the area')):
        fig.text(x, .94, l, fontweight='bold', fontsize=11.5, color=INK); fig.text(x + .028, .94, t, fontsize=plt.rcParams['axes.titlesize'], color=INK)
    fig.savefig(name, dpi=400, bbox_inches='tight')
    return fig, crossed


if __name__ == '__main__':
    a_quarter_of_the_area()
    closed_leaf()
    a_body_on_it()
    light_around()
    the_time()
    growth()
    not_round()
    two_scatters()
    galaxies()
    if len(sys.argv) > 1:
        import matplotlib
        matplotlib.use('Agg')
        import matplotlib.pyplot as plt
        figure(sys.argv[1], plt)
    print('%d of %d checks hold' % (sum(OK), len(OK)))
