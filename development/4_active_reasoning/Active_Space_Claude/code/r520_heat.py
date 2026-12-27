#!/usr/bin/env python3
"""r520 -- what heat sees of the count of relations, and what it leaves open
(paper "Einstein's Equations from Counted Relations", active_count, section "What heat leaves open").
NumPy, SciPy and SymPy, Matplotlib for the figure. A few seconds.  Units G = c = 1, and hbar where it is written.
Usage:  python r520_heat.py [FIGURE.png]
"""
import math
import sys

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

OK = []


def check(name, value, bound, text=''):
    OK.append(bool(value < bound))                                   # False for a value that is not a number
    print('%-4s %-165s %8.1e  (bound %.0e) %s' % ('ok' if OK[-1] else 'FAIL', name, value, bound, text))


def heat_is_the_count():
    """(a) Clausius's relation is the count, read at an edge over one turn of the clock."""
    miss = 0.0
    for center, width in ((2.0, .4), (5.0, 1.5), (9.0, .7)):          # energy that falls through, along the affine parameter of the light rays on the edge
        size = 1e-7
        T = lambda z: size * math.exp(-((z - center) / width) ** 2)
        end = center + 12 * width                                     # the edge has come to rest when all has fallen in; Raychaudhuri's equation is followed back from there
        s = solve_ivp(lambda z, y: [-y[0] ** 2 / 2 - 8 * math.pi * T(z), y[0], z * T(z)], (end, 0), [0.0, 0.0, 0.0], rtol=1e-11, atol=1e-18, max_step=.05)
        growth, heat = -s.y[1, -1], -s.y[2, -1]                       # of the area, per unit of area, and of the energy over the surface gravity
        miss = max(miss, abs(growth / (8 * math.pi * heat) - 1))
    check('7(a) an edge grows by 8 pi/kappa times the energy that falls through, whenever it falls: 4 hbar for each pair of ends over one turn, 2 pi/kappa', miss, 1e-5)
    miss = 0.0
    for M, Q in ((1.0, 0.0), (1.0, .6), (2.0, 1.9)):
        area = lambda m: 4 * math.pi * (m + math.sqrt(m * m - Q * Q)) ** 2
        d = math.sqrt(M * M - Q * Q)
        turn = 2 * math.pi * (M + d) ** 2 / d
        miss = max(miss, abs((area(M + 1e-6) - area(M - 1e-6)) / 2e-6 / 4 / turn - 1))
    check('7(a) the same for holes, neutral and charged: a quarter of the area grows by the energy times one turn', miss, 1e-8)
    miss = max(abs(math.log(math.fsum(math.exp(n * math.log(N) - math.lgamma(n + 1) - N) for n in range(400))) + N - N) for N in (1.0, 20.0, 100.0))
    check('7(a) the logarithm of the number of sets of independent relations is their mean number', miss, 1e-12)


def what_heat_fixes():
    """(b) The relation at all edges of an event fixes a symmetric tensor up to a multiple of the metric."""
    rng = np.random.default_rng(1995)
    g = np.diag([-1.0, 1, 1, 1])
    pair = [(i, j) for i in range(4) for j in range(i, 4)]
    row = lambda v: [v[i] * v[j] * (1 if i == j else 2) for i, j in pair]
    n = rng.normal(size=(60, 3)); n /= np.linalg.norm(n, axis=1)[:, None]
    light = np.array([row(np.r_[1, a]) for a in n])
    speed = n * rng.uniform(.1, .95, 60)[:, None]
    slow = np.array([row(np.r_[1, a] / math.sqrt(1 - a @ a)) for a in speed])
    null = lambda A: np.linalg.svd(A)[2][np.sum(np.linalg.svd(A)[1] > 1e-10):]
    a, b, c = null(light), null(slow[1:] - slow[:1]), null(slow)
    metric = np.array([g[i, j] for i, j in pair]); metric /= np.linalg.norm(metric)
    same = abs(abs(a[0] @ metric) - 1) + abs(abs(b[0] @ metric) - 1)
    check('7(b) equal for all light rays, or for all pairs of observers: nine of ten numbers fixed, the tenth goes with the metric. For all observers: ten', same + abs(len(a) - 1) + abs(len(b) - 1) + len(c), 1e-10)


def views():
    """7(c) With the weight one over the chord, only the fourth power of psi gives a metric that is the same in every view of the leaf."""
    rng = np.random.default_rng(1905)
    x = rng.normal(size=(9, 4)); x /= np.linalg.norm(x, axis=1)[:, None]
    b = np.array([.3, -.5, .2, .4]); g = 1 / math.sqrt(1 - b @ b)
    # a boost of the light cone over the sphere: (1, x) goes to E (1, y), and the round metric at x gets the factor 1/E^2
    E = g * (1 + x @ b)
    y = (x + np.outer((g - 1) * (x @ b) / (b @ b) + g, b)) / E[:, None]
    chord = lambda u: np.linalg.norm(u[:, None] - u[None], axis=2)
    off = ~np.eye(9, dtype=bool)
    miss = abs(chord(y)[off] / (chord(x) / np.sqrt(np.outer(E, E)))[off] - 1).max()
    p = rng.uniform(.3, 2, 5)                                          # five bodies, seen from the four other places
    psi, new = (p / chord(x)[5:, :5]).sum(1), (p / np.sqrt(E[:5]) / chord(y)[5:, :5]).sum(1)
    change = lambda a: np.ptp(np.log(new ** a / E[5:] ** 2 / psi ** a))
    check('7(c) a change of view multiplies the chord by a factor for each end, and psi^4 ds^2 is then the same metric in every view', max(miss, change(4)), 1e-12, 'psi^3 ds^2 changes by up to %.2f in its logarithm, psi^5 ds^2 by %.2f' % (change(3), change(5)))


def two_ends():
    """7(c) A number that depends on the metric alone and is a sum over pairs is the total curvature, up to a factor."""
    n, w, l = sp.symbols('n w l')
    X = sp.symbols('X')
    good = True
    for d in (3, 4, 5, 6):                                             # zonal harmonics of the sphere of d dimensions; the boost along the axis of X = cos(chi)
        a = sp.Rational(d - 1, 2)
        for k in range(0, 5):
            Y = sp.gegenbauer(k, a, X)
            up = (k + 1) / (2 * (k + a)) * sp.gegenbauer(k + 1, a, X)
            down = (k + 2 * a - 1) / (2 * (k + a)) * (sp.gegenbauer(k - 1, a, X) if k else 0)
            moved = (1 - X ** 2) * sp.diff(Y, X) - w * X * Y
            good &= sp.expand(up + down - X * Y) == 0 and sp.expand(moved + (k + w) * up - (k + d - 1 - w) * down) == 0
    check('7(c) a boost takes a harmonic of the degree l to l + 1 with the factor -(l+w) and to l - 1 with l+n-1-w, for ends of the weight w', 0 if good else 1, .5)
    lam = (l + (n - 2) / 2) * (l + n / 2)
    same = sp.simplify(lam.subs(l, l + 1) / lam - ((l + n - w) / (l + w)).subs(w, (n - 2) / 2)) == 0
    lap = sp.simplify(lam - (l * (l + n - 1) + n * (n - 2) / 4)) == 0
    check('7(c) so one bilinear form is left. For w = (n-2)/2 it is the Laplacian with the curvature term, -Laplacian + n(n-2)/4', 0 if same and lap else 1, .5)

    # on the closed leaf, for spaces with an axis: psi = sum c_l sin((l+1)chi)/sin(chi)
    c, a = sp.symbols('chi a')
    f = sp.Function('f')(c)
    A = f ** (a / 2); B = A * sp.sin(c)
    Bs = sp.diff(B, c) / A; Bss = sp.diff(Bs, c) / A
    rad, tan = -2 * Bss / B, -Bss / B + (1 - Bs ** 2) / B ** 2
    f0, f1, f2 = sp.symbols('f0 f1 f2')
    plain = lambda e: e.subs(sp.diff(f, c, 2), f2).subs(sp.diff(f, c), f1).subs(f, f0)
    num = {k: sp.lambdify((c, a, f0, f1, f2), plain(e), 'numpy') for k, e in (('rad', rad), ('tan', tan), ('vol', A * B ** 2))}
    u, wt = np.polynomial.legendre.leggauss(400)
    chi = (u + 1) * math.pi / 2; wt = wt * math.pi / 2
    har = [sp.lambdify(c, [sp.diff(sp.sin((k + 1) * c) / sp.sin(c), c, m) for m in range(3)], 'numpy') for k in range(5)]
    Y = np.array([[np.broadcast_to(z, chi.shape) for z in h(chi)] for h in har])   # degree, derivative, place
    def total(what, power, co):
        v = np.tensordot(co, Y, 1)
        r, s, vol = (num[k](chi, power, *v) for k in ('rad', 'tan', 'vol'))
        R, square = r + 2 * s, r ** 2 + 2 * s ** 2
        return 4 * math.pi * (wt * vol * {'R': R, 'size': np.sqrt(square), 'Q': 23 / 32 * R ** 2 - 2 * square}[what]).sum()
    co, step = np.array([2.0, .3, -.1, .05, .02]), np.array([.4, -.25, .12, .06, -.05])
    deg = np.arange(5)
    pairs = lambda la, v: 2 * math.pi ** 2 * (la * v ** 2).sum()
    one = abs(total('R', 4, co) / pairs(8 * (deg + .5) * (deg + 1.5), co) - 1)
    two = abs(total('Q', -4, co) / pairs(-2 * (deg - .5) * (deg + .5) * (deg + 1.5) * (deg + 2.5), co) - 1)
    check('7(c) on a closed leaf the total curvature of psi^4 ds^2 is 8 (l+1/2)(l+3/2) for each harmonic', one, 1e-9)
    bent = lambda what, power: abs(np.diff([total(what, power, co + k * step) for k in range(4)], 3)[0]) / abs(total(what, power, co))
    twice = abs(total('size', 4, 1.7 * co) / total('size', 4, co) / 1.7 ** 2 - 1)
    check('7(c) the length of the Ricci tensor also goes with the square of the ends, but it is no sum over pairs: third difference %.1e, against %.1e for the curvature' % (bent('size', 4), bent('R', 4)), max(twice, bent('R', 4)) if bent('size', 4) > 1e-3 else 1, 1e-8)
    check('without the weight of light: for psi^(-4) ds^2 the density 23/32 R^2 - 2 Ric^2 is a sum over pairs, with a weight that goes with the distance itself', max(two, bent('Q', -4)), 1e-8)


def turn(d, lam, x):
    """T and S of a hole with hyperbolic spheres in D = d + 1 dimensions, up to constant factors, at the radius x. The added term of Gauss and Bonnet has the strength lam, and the length of the cosmological constant is 1."""
    a = 2 * lam * (d - 1) / (d - 3) if lam else 0.0
    return 2 / x + d * x * (1 - x ** -2 + lam * x ** -4) / (1 - 2 * lam * x ** -2), x ** (d - 1) * (1 - a * x ** -2)


def quotient(d, z):
    """Variance over mean of the number of relations across the edge of an accelerated observer in empty space, which is the heat capacity over the entropy, T S'/(S T'). z is the strength of the added term at the curvature of empty space."""
    lam, x = z * (1 - z), math.sqrt(1 - z)                             # empty space: 1 - f + lam f^2 = 0 with z = lam f, and the edge at x = f^(-1/2)
    e = 1e-5 * x
    (T1, S1), (T0, S0), (T2, S2) = turn(d, lam, x - e), turn(d, lam, x), turn(d, lam, x + e)
    return T0 * (S2 - S1) / (T2 - T1) / S0


def cubic(z, x=None):
    """The same in four dimensions with the cubic term - mu P/8 of Bueno and Cano. q is the slope of the metric function at the edge, 4 pi T; returned are q, S and the energy."""
    mu = z * (1 - z) ** 2                                              # empty space: 1 - f + mu f^3 = 0 with z = mu f^2
    x = math.sqrt(1 - z) if x is None else x
    A, B, C = .75 * mu / x ** 2, x, 1 - 3 * x * x                      # A q^2 - B q - C = 0, from the field equation at the edge
    q = (3 * x * x - 1) / x if A == 0 else (B - math.sqrt(B * B + 4 * A * C)) / (2 * A)
    return q, x * x * (1 - 3 * mu * (q * q / (4 * x * x) - q / x ** 3)), (x ** 3 - x - mu * (q ** 3 / 4 - .75 * q * q / x)) / 2


def quotient_cubic(z):
    x = math.sqrt(1 - z)
    e = 1e-5 * x
    (T1, S1, _), (T0, S0, _), (T2, S2, _) = cubic(z, x - e), cubic(z), cubic(z, x + e)
    return T0 * (S2 - S1) / (T2 - T1) / S0


def field_equation():
    """The action R + 6 - mu P/8 on ds^2 = N^2 V dt^2 + dr^2/V + r^2 dSigma_k^2: its equation for N, and the edge."""
    r, k, mu, x = sp.symbols('r k mu x')
    a, b, c, e = sp.symbols('a b c e')                                 # curvatures of the planes tr, t-sphere, r-sphere, sphere
    plane = {(0, 1): a, (0, 2): b, (0, 3): b, (1, 2): c, (1, 3): c, (2, 3): e}
    K = lambda i, j: plane[(min(i, j), max(i, j))]
    Rm = {}
    for i in range(4):
        for j in range(4):
            if i != j:
                Rm[(i, j, i, j)], Rm[(i, j, j, i)] = K(i, j), -K(i, j)
    G = lambda *s: Rm.get(s, 0)
    q4 = range(4)
    Ric = [[sum(G(s, i, s, j) for s in q4) for j in q4] for i in q4]
    P = sum(12 * v * sum(G(C, E, D, F) * G(E, A, F, B) for E in q4 for F in q4) for (A, C, B, D), v in Rm.items())
    P += sum(v * sum(G(C, D, E, F) * G(E, F, A, B) for E in q4 for F in q4) for (A, B, C, D), v in Rm.items())
    P += -12 * sum(v * Ric[A][C] * Ric[B][D] for (A, B, C, D), v in Rm.items()) + 8 * sum(Ric[i][j] * Ric[j][l] * Ric[l][i] for i in q4 for j in q4 for l in q4)
    N0, N1, N2, V0, V1, V2 = s6 = sp.symbols('N0 N1 N2 V0 V1 V2')
    at = {a: -(N2 * V0 + sp.Rational(3, 2) * N1 * V1 + N0 * V2 / 2) / N0, b: -(2 * N1 * V0 / N0 + V1) / (2 * r), c: -V1 / (2 * r), e: (k - V0) / r ** 2}
    L = (N0 * r ** 2 * (2 * (a + 2 * b + 2 * c + e) + 6 - mu * sp.expand(P) / 8)).subs(at, simultaneous=True)
    V = sp.Function('V')(r)
    back = lambda y: y.subs({N0: 1, N1: 0, N2: 0}).subs({V2: sp.diff(V, r, 2), V1: sp.diff(V, r), V0: V}, simultaneous=True)
    eq = back(sp.diff(L, N0)) - sp.diff(back(sp.diff(L, N1)), r) + sp.diff(back(sp.diff(L, N2)), r, 2)
    p, w = sp.diff(V, r), sp.diff(V, r, 2)
    first = r ** 3 + k * r - r * V - mu * (p ** 3 / 4 + sp.Rational(3, 4) * k * p ** 2 / r + sp.Rational(3, 2) * k * V * p / r ** 2 - sp.Rational(3, 2) * k * V * w / r - sp.Rational(3, 4) * V * p * w + sp.Rational(3, 2) * V ** 2 * w / r - sp.Rational(3, 2) * V ** 2 * p / r ** 2)
    good = sp.simplify(sp.expand(eq - 2 * sp.diff(first, r))) == 0
    q, s, u = sp.symbols('q s u')
    near = first.subs(V, q * (r - x) + s * (r - x) ** 2 / 2 + u * (r - x) ** 3 / 6).doit()
    energy, rule = sp.expand(near.subs(r, x)), sp.expand(sp.diff(near, r).subs(r, x))
    entropy = x ** 2 * (sp.diff(sp.expand(2 * (a + 2 * b + 2 * c + e) - mu * P / 8), a) / 2).subs({b: -q / (2 * x), c: -q / (2 * x), e: k / x ** 2})
    slope = -sp.diff(rule, x) / sp.diff(rule, q)
    along = lambda y: sp.diff(y, x) + sp.diff(y, q) * slope
    law = sp.numer(sp.together(along(energy) / 2 - q / 4 * along(entropy)))   # dE = T dS with T = q/4 pi and the area 4 pi x^2, divided by 4 pi
    law = sp.rem(sp.expand(law), sp.numer(sp.together(rule)), q)
    miss = 0.0
    for z in (-.1, .05, .12):                                          # the closed forms used in cubic()
        for y in (.95, 1.0, 1.3):
            Q, S, E = cubic(z, y)
            v = {k: -1, mu: z * (1 - z) ** 2, x: y, q: Q}
            miss = max(miss, abs(rule.subs(v)), abs(entropy.subs(v) - S), abs(energy.subs(v) / 2 - E))
    return good, sp.simplify(law) == 0, float(miss)


def ln_kappa(y, D):
    k = 1 / (D - 2)
    return (y ** k - y ** -k) / (2 * k)


def chances(mean, top, D=4, turns=1.0):
    """Chance of the area 4 hbar N of the edge, from the law at rest, to leading order: exp[N - N ln_kappa(N/mean)]."""
    N = np.arange(1, top)
    w = N - N * ln_kappa(N / mean, D)
    w = np.exp(turns * (w - w.max()))
    return N, w / w.sum()


def law_at_rest():
    """8(a), (b) The chances of the area from the constraint alone, at a held volume."""
    r, m, x, y, j = sp.symbols('r m x y j', positive=True)
    good = True
    for D in range(4, 10):
        n = D - 1                                                     # the leaf dr^2/W + r^2 dH^2, with hyperbolic spheres of n - 1 dimensions
        W = r ** 2 - 1 - 2 * m / r ** (n - 2)
        R = (n - 1) * (n - 2) * (-1 - W) / r ** 2 - (n - 1) * sp.diff(W, r) / r
        k = sp.Rational(1, D - 2)
        # energy (D-2) sigma m/(8 pi) for the area sigma of the unit hyperbolic sphere, times one turn 2 pi, over hbar, with N0 = sigma/(4 hbar) and N = N0 x^(D-2)
        cost = (D - 2) * (x ** n - x ** (n - 2)) / 2
        good &= sp.simplify(R + n * (n - 1)) == 0 and sp.simplify(W.subs(m, (x ** n - x ** (n - 2)) / 2).subs(r, x)) == 0
        good &= sp.simplify(cost - x ** (D - 2) * (x - 1 / x) / (2 * k)) == 0
    check('8(a) the law at rest at a held volume, R = -(D-1)(D-2), gives the leaf with an edge at x, and its energy over one turn is N ln_kappa(N/N0), for D = 4 to 9', 0 if good else 1, .5)
    miss = 0.0
    for D in (4, 5, 7):
        for z in (.7, 1.0, 1.9):
            e = 1e-5
            cost = lambda s: s * ln_kappa(s, D)
            s = z ** (D - 2)
            T = turn(D - 1, 0.0, z)[0] / turn(D - 1, 0.0, 1.0)[0]
            miss = max(miss, abs((cost(s * (1 + e)) - cost(s * (1 - e))) / (2 * e * s) - T))
    check('8(a) these are the chances e^(S - E/T) of the known holes with hyperbolic spheres: the same energy for each area', miss, 1e-8)
    lost = 0.0
    for D in (4, 5, 8):                                               # matter of the energy E on the observer's side at the total energy zero: the edge is that of a hole with the energy -E
        E = 1e-7; m = -8 * math.pi * E / (D - 2)                      # per unit of dH^2, which has N0 = 1/(4 hbar); hbar = 1
        z = 1 + m / 2                                                 # 2m = x^(D-1) - x^(D-3) to first order
        z -= (z ** (D - 1) - z ** (D - 3) - 2 * m) / ((D - 1) * z ** (D - 2) - (D - 3) * z ** (D - 4))
        z -= (z ** (D - 1) - z ** (D - 3) - 2 * m) / ((D - 1) * z ** (D - 2) - (D - 3) * z ** (D - 4))
        lost = max(lost, abs((1 - z ** (D - 2)) / 4 / (2 * math.pi * E) - 1))
    check("7(a) an energy E that stays on the observer's side leaves the edge with E/epsilon relations less, so its chance is e^(-E/epsilon)", lost, 1e-5)
    q = sp.symbols('q', positive=True)
    N = ((q * (1 + j) + sp.sqrt(1 + q ** 2 * (2 * j + j ** 2))) / (1 + q)) ** (1 / q)   # the mean, over N0, when every relation counts e^j more
    stat = sp.simplify((1 + j) - ((1 + q) * N ** q - (1 - q) * N ** -q) / (2 * q))
    cum = [sp.simplify(sp.diff(N, j, i).subs(j, 0)) for i in range(4)]
    want = [1, 1, 1 - q ** 2, (1 - q ** 2) * (1 - 3 * q ** 2)]
    check('8(b) mean 1, variance 1, third cumulant 1 - kappa^2 and fourth (1 - kappa^2)(1 - 3 kappa^2), times N0; 3/4 and 3/16 in four dimensions', 0 if sp.simplify(stat) == 0 and all(sp.simplify(a - b) == 0 for a, b in zip(cum, want)) else 1, .5)
    many = sp.simplify(sp.limit((y ** q - y ** -q) / (2 * q), q, 0) - sp.log(y))
    check('8(b) in many dimensions ln_kappa is the logarithm, and the chances are those of independent relations', 0 if many == 0 else 1, .5)
    miss, out = 0.0, []
    for D in (4, 5, 8):
        P, w = chances(20000.0, 30000, D)
        a = (P * w).sum(); v = ((P - a) ** 2 * w).sum(); c = ((P - a) ** 3 * w).sum()
        out.append('%.3f' % (c / a)); miss = max(miss, abs(v / a - 1), abs(c / a - 1 + 1 / (D - 2) ** 2))
    check('8(b) the same from the chances themselves, for 20000 relations in 4, 5 and 8 dimensions: third cumulants ' + ', '.join(out), miss, 3e-3)
    miss = 0.0
    for th in (.5, 1.0, 2.0):
        P, w = chances(20000.0, 30000, 4, th)
        a = (P * w).sum(); miss = max(miss, abs(((P - a) ** 2 * w).sum() / a * th - 1))
    check('counted over theta turns the area has the variance 4 hbar A/theta', miss, 1e-3)
    miss = 0.0
    for D in (4, 5, 8):
        for z in (.8, 1.0, 1.6, 40.0):
            e = 1e-5 * z
            (T1, S1), (T0, S0), (T2, S2) = turn(D - 1, 0.0, z - e), turn(D - 1, 0.0, z), turn(D - 1, 0.0, z + e)
            miss = max(miss, abs(T0 * (S2 - S1) / (T2 - T1) / S0 - (D - 2) * ((D - 1) * z * z - (D - 3)) / ((D - 1) * z * z + (D - 3))))
    check('at the edge of a hole of the radius x the variance is (D-2)((D-1)x^2-(D-3))/((D-1)x^2+(D-3)) times the mean, up to D - 2', miss, 1e-6)


def scatter():
    """8(c) The scatter for the edge of an accelerated observer in empty space, in Einstein's theory and in others."""
    check('8(c) Einstein: the area of an edge has the variance 4 hbar times its mean, in 4 to 11 dimensions', max(abs(quotient(d, 0.0) - 1) for d in range(3, 11)), 1e-8)
    miss, law = 0.0, 0.0
    for d in (4, 5, 6, 9):
        for z in (-.15, -.05, .03, .08):
            miss = max(miss, abs(quotient(d, z) / ((1 - 2 * z) / (1 - 2 * z * (d - 1) / (d - 3))) - 1))
            lam = z * (1 - z)
            mass = lambda x: x ** d * (1 - x ** -2 + lam * x ** -4)
            r = []
            for x in (.8, 1.0, 1.7):
                e = 1e-5
                r.append((mass(x + e) - mass(x - e)) / (turn(d, lam, x)[0] * (turn(d, lam, x + e)[1] - turn(d, lam, x - e)[1])))
            law = max(law, max(r) / min(r) - 1)
    check('8(c) with a term of Gauss and Bonnet the heat relation holds as well, with the entropy of that theory (5, 6, 7 and 10 dimensions)', law, 1e-7)
    check('8(c) but variance over mean is (1 - 2z)/(1 - 2z (D-2)/(D-4)), one for z = 0 alone', miss, 1e-7, 'in five dimensions %.3f at z = -0.1 and %.3f at 0.1' % (quotient(4, -.1), quotient(4, .1)))
    good, law, miss = field_equation()
    check('8(c) the cubic term in four dimensions: field equation from the action, energy, entropy and slope at the edge', miss if good else 1, 1e-12)
    check('8(c) the heat relation dE = T dS holds for all its holes, by algebra', 0 if law else 1, .5)
    check('8(c) but variance over mean is (1 - 3z)/(1 + 3z), one for z = 0 alone', max(abs(quotient_cubic(z) / ((1 - 3 * z) / (1 + 3 * z)) - 1) for z in (-.1, -.02, .01, .05, .1)), 1e-7, '%.3f at z = -0.1 and %.3f at 0.1' % (quotient_cubic(-.1), quotient_cubic(.1)))


def far_end():
    """The fourth power: near a body psi goes as 1/r, and psi^a ds^2 has a flat far end there only for one a."""
    a, n = sp.symbols('a n', positive=True)
    # rho = r^(1 - a(n-2)/2) is the size of the spheres; the end is flat when rho is also the distance, up to its sign
    check('the metric psi^a ds^2 has a flat far end at a body only for a = 4/(n-2), which is 4 in space of three dimensions', 0 if sp.solve(sp.Eq(1 - a * (n - 2) / 2, -1), a) == [4 / (n - 2)] else 1, .5)


def no_parts():
    """Relations are no parts: their number does not add up."""
    S = lambda M: 4 * math.pi * M * M
    check('the entropy of a neutral hole goes with pairs: two in one have 8 pi M1 M2/hbar more than the two apart', abs(S(3.7) - S(1.2) - S(2.5) - 8 * math.pi * 1.2 * 2.5), 1e-12)
    m = np.full(7, 3.7 / 7)
    check('and seven equal holes far apart have one seventh of the entropy of the one hole', abs(sum(S(z) for z in m) / S(3.7) - 1 / 7), 1e-12)
    r = 7.3
    check('a sphere of any size that is an edge: the variance 4 hbar A of its area is a scatter of %.2f Planck lengths in its radius' % (1 / math.sqrt(4 * math.pi)), abs(math.sqrt(4 * 4 * math.pi * r * r) / (8 * math.pi * r) - 1 / math.sqrt(4 * math.pi)), 1e-12)
    M = 1.7
    e = 1e-5
    T = lambda z: 1 / (8 * math.pi * z)
    check('a neutral hole has the heat capacity -2S: the number goes with M^2 and the unit of one turn with 1/M', abs(T(M) * (S(M + e) - S(M - e)) / (T(M + e) - T(M - e)) / S(M) + 2), 1e-6)


def figure(name, plt):
    INK, BLUE, GREEN, RED = '#222222', '#0072B2', '#00755E', '#C04F15'
    fig = plt.figure(figsize=(7.4, 2.85))
    a, b = fig.add_axes([.075, .18, .37, .66]), fig.add_axes([.665, .18, .33, .66])
    z = np.linspace(-.1, .1, 201)
    a.axhline(1, color=RED, lw=1.3, ls=(0, (4, 2)))
    a.plot(z, [quotient_cubic(q) for q in z], color=BLUE, lw=2.2)
    a.plot(z, [quotient(4, q) for q in z], color=GREEN, lw=2.2, ls=(0, (6, 1.5)))
    a.plot([0], [1], 'o', color=INK, ms=7, zorder=5)
    a.set_xlim(-.104, .104); a.set_ylim(.3, 2.1); a.set_yticks([.5, 1, 1.5, 2]); a.set_xticks([-.1, -.05, 0, .05, .1]); a.set_xticklabels(['$-$0.1', '$-$0.05', '0', '0.05', '0.1'])
    a.set_xlabel('strength $z$ of the added curvature term'); a.set_ylabel('variance over mean')
    a.text(-.074, 1.7, 'cubic term,\nfour dimensions', color=BLUE, ha='left', va='bottom')
    a.text(-.1, .665, 'Gauss and Bonnet,\nfive dimensions', color=GREEN, ha='left', va='top')
    a.text(.108, 1, 'independent\nrelations', color=RED, ha='left', va='center')
    a.annotate("Einstein's\ntheory", xy=(0, 1), xytext=(0, 1.46), ha='center', va='center', color=INK, arrowprops=dict(arrowstyle='-', color=INK, lw=.8, shrinkB=5))
    mean = 60.0
    N, w = chances(mean, 140)
    n = np.arange(32, 92)
    b.bar(n, [math.exp(k * math.log(mean) - mean - math.lgamma(k + 1)) for k in n], width=.72, color='#E9B79C', lw=0)
    b.plot(N[31:91], w[31:91], color=BLUE, lw=2.0)
    b.set_xlim(32, 91); b.set_ylim(0, .062); b.set_yticks([0, .02, .04, .06]); b.set_xticks([40, 50, 60, 70, 80, 90])
    b.set_xlabel('relations across the edge'); b.set_ylabel('chance')
    b.text(68.5, .047, 'the law at rest', color=BLUE, ha='left', va='center')
    b.text(74, .027, 'independent\nrelations', color=RED, ha='left', va='center')
    for q in (a, b): q.spines[['top', 'right']].set_visible(False)
    for x, l, t in ((.0, 'a', 'heat fits both curves, the count one point'), (.59, 'b', 'four dimensions, 60 on average')):
        fig.text(x, .94, l, fontweight='bold', fontsize=11.5, color=INK); fig.text(x + .028, .94, t, fontsize=plt.rcParams['axes.titlesize'], color=INK)
    fig.savefig(name, dpi=400, bbox_inches='tight')
    return fig


if __name__ == '__main__':
    heat_is_the_count()
    what_heat_fixes()
    views()
    two_ends()
    far_end()
    law_at_rest()
    scatter()
    no_parts()
    if len(sys.argv) > 1:
        import matplotlib
        matplotlib.use('Agg')
        import matplotlib.pyplot as plt
        figure(sys.argv[1], plt)
    print('%d of %d checks hold' % (sum(OK), len(OK)))
