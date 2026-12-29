"""Checks for the statements added in round R1506 (December 28, 2026), paper by paper.
Run: python r520_round1506.py      (needs numpy, scipy, sympy and mpmath; under a minute)

  1  the event paper: the constant for three references, the disjoint halves at the endpoint, what one, two and three references leave open
  2  the count and network papers: when a most likely network exists, how stiff it is, and the exact probe at one half
  3  Paper I: the cost of a frame for a body at rest, two populations with one cost for every frame, one dated record
  4  Paper II: mass ratios for a frame and for a second reference, the clock of determinant one, thirds and anomalies
  5  Paper III: Gauss's law, the term at infinity and the exact action in the celestial space; many bodies and the dimple of each
  6  Paper IV: distances to the center of our galaxy, for a flat ruler and for rods and light on the leaf
The numbers of Subsection 1.1 of Paper IV are in r520_galaxies.py and those of its static sky in r520_static_sky.py.
"""
import math
from fractions import Fraction as Fr
from functools import lru_cache

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.optimize import minimize, minimize_scalar

rng = np.random.default_rng(1506)
RES = []
J = np.diag([1., 1., -1.]).astype(complex)
E3 = np.array([0, 0, 1], complex)


def ok(text, cond):
    RES.append(bool(cond)); print('  %s %s' % ('ok  ' if cond else 'FAIL', text))


def ip(x, y):
    return np.vdot(x, J @ y)


def unit(v):
    return v / np.linalg.norm(v)


def crand(*n):
    return rng.normal(size=n) + 1j * rng.normal(size=n)


def nulls(n):
    """n null lines, as the vectors (lift, 1) in the frame of e3."""
    w = crand(n, 2); return np.column_stack((w / np.linalg.norm(w, axis=1)[:, None], np.ones(n)))


def swap(T):
    """The map that exchanges the two lifts of every event at the reference T."""
    return -np.eye(3) - 2 * np.outer(T, T.conj()) @ J


def ref(r, u):
    return np.r_[math.sinh(r) * u, math.cosh(r)]


# ---------------------------------------------------------------------------------------------------------------- 1
def bound(u2, u3, r2, r3):
    """1/(n2 + n3) of the event paper, with n_j the least whole number above x/rho_j and tanh x = cos(alpha/2)."""
    x = math.atanh(math.sqrt((1 + abs(np.vdot(u2, u3).real)) / 2)); n = [math.floor(x / r) + 1 for r in (r2, r3)]
    return 1 / (n[0] + n[1]), x


def event():
    print('1. the event paper')
    key = lambda v: tuple(np.round(np.r_[(v[:2] / v[2]).real, (v[:2] / v[2]).imag], 7) + 0.)
    least, shift, cover = 9., 0., True
    for _ in range(60):
        u2, u3 = unit(crand(2)), unit(crand(2)); r2, r3 = rng.uniform(.3, 1.8, 2)
        R = [swap(T) for T in (E3, ref(r2, u2), ref(r3, u3))]; c, x = bound(u2, u3, r2, r3)
        Z = nulls(4000); h = lambda Z, u: np.log(np.abs((1 + Z[:, :2] @ u.conj() / Z[:, 2]) / (1 - Z[:, :2] @ u.conj() / Z[:, 2])))
        shift = max(shift, abs(h((R[1] @ R[0] @ Z.T).T, u2) - h(Z, u2) - 4 * r2).max(), abs(h((R[2] @ R[0] @ Z.T).T, u3) - h(Z, u3) - 4 * r3).max())
        cover &= bool(np.all(np.minimum(abs(h(Z, u2)), abs(h(Z, u3))) <= 2 * x + 1e-9))
        pts = [Z[0]]
        for _ in range(4): pts += [M @ v for v in pts for M in R]
        uniq = {}
        for v in pts: uniq.setdefault(key(v), v)
        partner = [{k: key(M @ v) for k, v in uniq.items()} for M in R]
        for _ in range(10):
            nu = {k: rng.normal() for k in uniq}; rep = 0.
            for part in partner:
                d = {}
                for k in uniq: q = min(k, part[k]); d[q] = d.get(q, 0.) + nu[k]
                rep += sum(map(abs, d.values()))
            least = min(least, rep / sum(map(abs, nu.values())) / c)
    ok('G_j moves the height ln h along its geodesic by 4 rho_j (error %.0e), and the two bands |ln h| <= 2x hold every line' % shift, shift < 1e-6 and cover)
    ok('600 measures on parts of orbits: the three reports differ by at least %.1f times c |nu|, never by less than c |nu|' % least, least >= 1)
    c1, x1 = bound(np.array([1, 0.]), np.array([0, 1.]), .8815, .8815); c0, _ = bound(np.array([1, 0.]), np.array([0, 1.]), .8813, 2.)
    ok('at a right angle x = %.4f = log(1 + sqrt 2), and c = 1/2 beyond it (1/3 just below)' % x1, abs(x1 - math.log(1 + math.sqrt(2))) < 1e-12 and c1 == .5 and abs(c0 - 1 / 3) < 1e-12)

    def corners(b):                                                                     # an even triangle with real coordinates, corners at tanh(distance from the center) = b
        us = [np.array([math.cos(a), math.sin(a)]) for a in (0, 2 * math.pi / 3, 4 * math.pi / 3)]; return us, [ref(math.atanh(b), u).astype(complex) for u in us]

    def away(b, Z):                                                                     # Re<v, lift> with v the unit direction at a corner that points away from the center
        us, _ = corners(b); w = np.array([Z[:, 0] * u[0] + Z[:, 1] * u[1] for u in us]) / Z[:, 2]; return ((w - b) / (1 - b * w)).real

    us, Ts = corners(.5); side = math.acosh(-ip(Ts[0], Ts[1]).real); touch = [np.array([*(us[i] + us[j]), 1.], complex) for i, j in ((0, 1), (1, 2), (2, 0))]
    res = {}
    for b in (.49, .5, .51):
        near = np.vstack([np.column_stack(((lambda y: y / np.linalg.norm(y, axis=1)[:, None])(z[:2] + 10. ** rng.uniform(-4, -.5, (20000, 1)) * crand(20000, 2)), np.ones(20000))) for z in touch])
        res[b] = int((away(b, np.vstack((nulls(200000), near))) > 1e-12).sum(0).max())
    same = lambda a, b: abs(abs(np.vdot(a, b)) - np.linalg.norm(a) * np.linalg.norm(b)) < 1e-9
    ex = [same(swap(Ts[0]) @ touch[0], touch[2]), same(swap(Ts[1]) @ touch[0], touch[1]), same(swap(Ts[2]) @ touch[1], touch[2])]
    ok('even triangle of the side arccosh(3/2) = %.4f: the lifts that point away from the center are disjoint there and beyond, and overlap on a shorter side (most corners that claim one line: %s for tanh = 0.49, 0.50, 0.51)'
       % (side, [res[b] for b in (.49, .5, .51)]), abs(side - math.acosh(1.5)) < 1e-12 and res[.49] == 2 and res[.5] == 1 and res[.51] == 1)
    h = np.array([away(.5, z[None])[:, 0] for z in touch])
    ok('at that side they touch in three null lines, each on the border of two corners, and every corner exchanges its two', np.allclose(np.sort(np.abs(h), axis=1)[:, :2], 0, atol=1e-12) and all(ex))

    B = []                                                                              # u(2,1)
    for i in range(3):
        for j in range(i, 3):
            for c in ((1,) if i == j else (1, 1j)): E = np.zeros((3, 3), complex); E[i, j] = c; E[j, i] = np.conj(c); B.append(1j * E @ J)

    def keep(lines):
        A = np.array([np.concatenate([b @ L - L * (np.vdot(L, b @ L) / np.vdot(L, L)) for L in lines]) for b in B]).T; A = np.vstack((A.real, A.imag)); _, s, vt = np.linalg.svd(A)
        return vt[int((s > 1e-9).sum()):]
    u = unit(crand(2)); R1, R2, R3, R4 = E3, ref(.7, u), ref(.9, unit(crand(2))), ref(.5, u * np.exp(.8j))
    dims = [len(keep(L)) - 1 for L in ([R1], [R1, R2], [R1, R2, R3], [R1, R2, R4])]
    ok('up to a phase of all vectors, one reference leaves turns of dimension %d, two of %d, a third off their plane %d and one in it %d' % tuple(dims), dims == [4, 1, 0, 1])
    f = np.array([-u[1].conj(), u[0].conj()]); worst = 0.; rate = []
    for k in keep([R1, R2]):
        g = sum(c * b for c, b in zip(k, B)); A = (g[:2, :2] - g[2, 2] * np.eye(2)) / 1j; worst = max(worst, abs(u.conj() @ A @ u), abs(f.conj() @ A @ u)); rate.append(abs(f.conj() @ A @ f))
    ok('the one turn that two references leave has the rate zero on the lift toward the second and mixes nothing (%.0e): it is the turn of the photon, A_e' % worst, worst < 1e-12 and max(rate) > .1)


# ---------------------------------------------------------------------------------------------------------------- 2
def ways(kp, km, C):
    """Sum over the tables N with the sums kp, km of prod C^N/N!, exactly."""
    n = len(kp)

    @lru_cache(None)
    def go(i, left):
        if i == n: return Fr(int(not any(left)))
        tot = Fr(0); stack = [(0, kp[i], (), Fr(1))]
        while stack:
            j, rem, cur, w = stack.pop()
            if j == n:
                if rem == 0: tot += w * go(i + 1, tuple(a - b for a, b in zip(left, cur)))
                continue
            for x in range((min(rem, left[j]) if j != i else 0) + 1): stack.append((j + 1, rem - x, cur + (x,), w * C[i][j] ** x / math.factorial(x)))
        return tot
    return go(0, tuple(km))


def count():
    print('2. the count and network papers')
    sph = lambda n: (lambda x: x / np.linalg.norm(x, axis=1)[:, None])(rng.normal(size=(n, 4)))
    G = lambda a, b: 1 / np.linalg.norm(a - b); eps = .37; worst = 0.
    for kp, km in (((2, 1, 1), (2, 1, 1)), ((3, 1, 2), (3, 2, 1)), ((3, 1, 1, 1), (3, 1, 1, 1)), ((4, 2, 1, 1), (4, 1, 1, 2)), ((5, 2, 2, 1), (5, 2, 1, 2))):
        n = len(kp); assert kp[0] + km[0] == sum(kp) == sum(km)
        x = sph(n + 1); C = [[Fr(0) if i == j else Fr(2 * G(x[i], x[j]) / eps).limit_denominator(10 ** 10) for j in range(n + 1)] for i in range(n + 1)]
        exact = float(ways(kp + (1,), km + (1,), C) / ways(kp, km, [r[:n] for r in C[:n]]))
        r = lambda i, j: 2 * G(x[i], x[0]) * G(x[j], x[0]) / G(x[i], x[j]); r0 = lambda i: 2 * G(x[i], x[0]) * G(x[n], x[0]) / G(x[i], x[n])
        flat = 4 / eps * G(x[n], x[0]) ** 2 * (sum(kp[i] * km[j] / r(i, j) for i in range(1, n) for j in range(1, n) if i != j) + sum((kp[i] + km[i]) / r0(i) for i in range(1, n)))
        worst = max(worst, abs(flat / exact - 1))
    ok('one body holds just half of the ends: the probe\'s factor from all networks is that of flat space with the potential of the others, at five small counts (error %.0e)' % worst, worst < 1e-7)
    x = sph(3); C = np.array([[0 if i == j else 2 * G(x[i], x[j]) for j in range(3)] for i in range(3)])
    nll = lambda v, k: (C * np.exp(v[:3])[:, None] * np.exp(v[3:])[None]).sum() - (k * (v[:3] + v[3:])).sum()

    def least(k): return minimize(nll, np.zeros(6), args=(k,), method='BFGS', options=dict(maxiter=20000, gtol=1e-11)).x
    k = np.array([5., 4, 3]); v = least(k); M = C * np.exp(v[:3])[:, None] * np.exp(v[3:])[None]; f = np.array([1, -1, -1, 1, -1, -1.]); d = 1e-3
    stiff = (nll(v + d * f, k) - 2 * nll(v, k) + nll(v - d * f, k)) / d ** 2; free = np.array([1, 1, 1, -1, -1, -1.])
    ok('three bodies below half: the sums of the most likely strengths are the counts (error %.0e), one factor of all plus strengths is free, and the stiffness is %.4f = 4 delta with delta = 2 relations that miss the first body'
       % (max(abs(M.sum(1) - k).max(), abs(M.sum(0) - k).max()), stiff), max(abs(M.sum(1) - k).max(), abs(M.sum(0) - k).max()) < 1e-5 and abs(stiff - 8) < 1e-3 and abs(nll(v + free, k) - nll(v, k)) < 1e-9)
    inf = least(np.array([2., 1, 1])); M = C * np.exp(inf[:3])[:, None] * np.exp(inf[3:])[None]
    ok('three bodies with one at half: the search ends with a relation of %.0e between the two others, so the least value is approached and not reached' % M[1, 2], M[1, 2] < 1e-3)


# ---------------------------------------------------------------------------------------------------------------- 3
def part2(Z, p, d):
    """Squared length of the part of Z (rows) in the plane of p + d and i(p - d), equation (departure) of Paper I."""
    return np.abs(Z @ (J @ p.conj()) + Z.conj() @ (J @ d)) ** 2 / (1 - ip(d, d).real)


def frames():
    print('3. Paper I')

    def plane():                                                                        # a reference p and a departure d
        p = ref(rng.uniform(0, 1.2), unit(crand(2))) * np.exp(1j * rng.uniform(0, 6.28)); d = np.r_[crand(2), 0]; d = d + p * ip(p, d); return p, d / math.sqrt(ip(d, d).real) * rng.uniform(0, .6)
    p, d = plane(); T, U, Z = p + d, 1j * (p - d), nulls(1)[0] * np.exp(1.1j); re = lambda x, y: ip(x, y).real
    g = np.array([[re(T, T), re(T, U)], [re(U, T), re(U, U)]]); b = np.array([re(T, Z), re(U, Z)]); proj = abs(part2(Z[None], p, d)[0] + b @ np.linalg.solve(g, b))
    n = 256; a = 2 * np.pi * (np.arange(n) + .5) / n; de, ta = [q.ravel() for q in np.meshgrid(a, a)]; eps = .2
    F = lambda Z, p, d: np.log(part2(Z, p, d)).mean()
    rest = lambda u: np.column_stack((u * np.exp(1j * de), u * np.exp(-1j * de), math.sqrt(2) * np.exp(-1j * ta))) / math.sqrt(2)
    light = np.column_stack((0 * a, np.exp(1j * a), np.exp(-1j * a)))
    e1 = e2 = e3 = 0.
    for _ in range(40):
        p, d = plane(); base = 2 * math.log(abs(p[2])) - math.log(1 - ip(d, d).real)
        one = np.column_stack((np.tile(unit(crand(2)), (n, 1)), np.exp(-1j * a))); c = [(1 - eps) * F(rest(np.exp(1j * q)), p, d) + eps * F(light, p, d) for q in (0, .4, 1.3)]
        e1 = max(e1, abs(F(one, p, d) - base)); e2 = max(e2, abs(F(rest(1.), p, d) - base)); e3 = max(e3, max(c) - min(c))
    ok('a body at rest anywhere, recorded evenly in time, has the cost log|<p,T0>|^2 - log(1 - |d|^2) on 40 frames (error %.0e; formula for the length against a projection %.0e)' % (e1, proj), e1 < 1e-9 and proj < 1e-12)
    ok('the circle of places and the torus, each with the share %.1f of light: one cost on every frame (difference %.0e)' % (eps, max(e2, e3)), max(e2, e3) < 1e-9)
    cost = lambda p, d: (1 - eps) * (2 * math.log(abs(p[2])) - math.log(1 - ip(d, d).real)) + eps * F(light, p, d)
    p, d = frame(minimize(lambda v: cost(*frame(v)), rng.normal(size=8) * .05, method='BFGS', options=dict(gtol=1e-9)).x); dep = abs(ip(np.array([0, 1, 0], complex), d))
    ok('the best frame has the reference T0 (off by %.0e) and |d| = %.6f along e2, eps/(1 - eps) = %.6f' % (np.linalg.norm(p[:2]), dep, eps / (1 - eps)), np.linalg.norm(p[:2]) < 1e-4 and abs(dep - eps / (1 - eps)) < 1e-5)
    mom = lambda parts: sum(w * Z.T @ Z / len(Z) for w, Z in parts); torus = np.vstack([rest(np.exp(1j * q)) for q in np.arange(8) * np.pi / 4])
    M1, M2 = mom([(1 - eps, rest(1.)), (eps, light)]), mom([(1 - eps, torus), (eps, light)])
    ok('their second moments differ: q = <Z1 Z2> is %.3f and %.3f, beside xi = <Z2 Z3> = %.3f and %.3f' % (M1[0, 1].real, abs(M2[0, 1]), M1[1, 2].real, M2[1, 2].real), abs(M1[0, 1] - (1 - eps) / 2) < 1e-12 and abs(M2[0, 1]) < 1e-12 and abs(M1[1, 2] - eps) < 1e-12 and abs(M2[1, 2] - eps) < 1e-12)
    al = 2 * np.pi * np.arange(12) / 12; d0 = np.array([0, .3, 0], complex); p1 = ref(.4, np.array([1, 0])).astype(complex); cov = {}
    for name, pop in (('circle', [(1 - eps, rest(1.)), (eps, light)]), ('torus', [(1 - eps, torus), (eps, light)])):
        r = [np.array([sum(w * part2(np.exp(1j * q) * Z, p, d0).mean() for w, Z in pop) for q in al]) for p in (E3, p1)]; cov[name] = [((x - x.mean()) * (r[0] - r[0].mean())).mean() for x in r]
    rc, rt = [cov[k][1] / cov[k][0] for k in ('circle', 'torus')]
    ok('two probes whose common start is unknown tell them apart: ratio of the common changes %.4f = cosh t - (q/xi) sinh t for the circle and %.4f = cosh t for the torus, at t = 0.4' % (rc, rt),
       abs(rc - (math.cosh(.4) - (1 - eps) / 2 / eps * math.sinh(.4))) < 1e-9 and abs(rt - math.cosh(.4)) < 1e-9)
    q, xi = crand(2)
    T = np.array([[0, q, 0], [q, 0, xi], [0, xi, 0]]); M = T @ J @ T.conj() @ J; X = M - np.trace(M) / 3 * np.eye(3); v = np.array([xi.conjugate(), 0, q.conjugate()]); w = X @ v; lam = w[0] / v[0]
    err = max(abs(X @ X - np.trace(X @ X) / 3 * np.eye(3) + (abs(q) ** 2 - abs(xi) ** 2) / 3 * X).max(), abs(w - lam * v).max(), abs(ip(v, v).real - (abs(xi) ** 2 - abs(q) ** 2)))
    ok('the element X of that matrix is a centrade for any q and xi: X o X = -(|q|^2 - |xi|^2) X/3, with the line of (conj xi, 0, conj q), a reference for |xi| < |q| (error %.0e)' % err, err < 1e-12)
    mx = 0.
    for e in (.05, .2, .35, .45): r = minimize_scalar(lambda y: -math.log(1 - y * y) + 2 * e * math.log(1 - y), bounds=(0, .999999), method='bounded', options=dict(xatol=1e-12)); mx = max(mx, abs(r.x - e / (1 - e)))
    ok('one dated record: -log(1 - |d|^2) + 2 eps log(1 - |d|) is least at eps/(1 - eps) for shares below one half (error %.0e)' % mx, mx < 1e-6)


def frame(v):
    """Eight numbers to a reference p and a departure d, d orthogonal to p and shorter than one, with <p, T0> real."""
    u = v[:2] + 1j * v[2:4]; r = np.linalg.norm(u); p = ref(r, u / r if r > 0 else np.array([1, 0])).astype(complex); d = np.r_[v[4:6] + 1j * v[6:8], 0]; d = d + p * ip(p, d); s = math.sqrt(max(ip(d, d).real, 1e-300)); return p, d / s * math.tanh(s)


# ---------------------------------------------------------------------------------------------------------------- 4
def charges():
    print('4. Paper II')
    nrm = lambda p, dp: (lambda w: ip(w, w).real)(dp + p * ip(p, dp)); rho = .8; p2 = ref(rho, np.array([1, 0])).astype(complex); mv = lambda A: 1j * np.r_[A @ p2[:2], 0]
    ratio = nrm(p2, mv(np.array([[0, 1.], [1, 0]]))) / nrm(p2, mv(np.diag([1., 0])))
    ok('a second reference at the distance %.1f: the stiffness against the charged turn over that against the neutral one is %.6f = 1/cosh^2, and the turn left costs %.0e' % (rho, ratio, nrm(p2, mv(np.diag([0, 1.])))), abs(ratio - 1 / math.cosh(rho) ** 2) < 1e-12 and nrm(p2, mv(np.diag([0, 1.]))) < 1e-14)
    lim = math.sqrt(1 - .9999)
    ok('a ratio within a part in ten thousand of one leaves |d| <= %.3f and rho <= %.3f' % (lim, math.acosh(1 / math.sqrt(.9999))), lim < .0101 and math.acosh(1 / math.sqrt(.9999)) < .0101)
    a1, a2, a3 = sp.symbols('a1 a2 a3'); s = sp.solve([a1 + a2 + a3, a2 + a3, a1 - a3 - 1], [a1, a2, a3], dict=True)[0]
    ok('with determinant one a frame whose d lies along e2 has the charge a2 + a3 there and keeps the turn with the rates %s and %s on the lifts' % ((a1 - a3).subs(s), (a2 - a3).subs(s)), ((a1 - a3).subs(s), (a2 - a3).subs(s)) == (1, 2))
    A1, A2 = sp.symbols('A1 A2'); a = (A1 + A2) / 2
    ok('with the tilt of (e) the charge of d along e2 is A2 - tr A = -A1, so the turn with A1 = 0 is kept', sp.simplify((A2 - a) + (-a) + A1) == 0)
    s = sp.solve([a1 + a2 + a3, a1 - a3, a2 - a3 + 1], [a1, a2, a3], dict=True)[0]; third = [sp.nsimplify((x + a3).subs(s)) for x in (a1, a2)]
    ok('determinant one and the rates 0 and -1 on the lifts: the charges on d are %s and %s' % tuple(third), third == [sp.Rational(2, 3), -sp.Rational(1, 3)])
    good = []
    for n in range(1, 40):
        for k in range(0, 12):
            Y = lambda c: ([sp.Rational(-1, 2) + c] * 2, [-1 + c, c]); q = Y(sp.Rational(k, 3)); l = Y(0); tot = lambda f: n * (sum(map(f, q[0])) - sum(map(f, q[1]))) + sum(map(f, l[0])) - sum(map(f, l[1]))
            weak = n * q[0][0] + l[0][0]
            if weak == 0: good.append((n, k, tot(lambda y: y ** 3) == 0 and tot(lambda y: y) == 0))
    ok('n copies of the four leptons times p^k cancel the weak anomaly for %s, and the cubic one and that of gravity with it' % ', '.join('n = %d, k = %d' % g[:2] for g in good), [g[:2] for g in good] == [(1, 3), (3, 2)] and all(g[2] for g in good))
    turn = {'charged': np.array([[0, 1.], [1, 0]]), 'neutral': np.diag([1., 0])}; rows = {'pairing': [], 'norm': [], 'column': [], 'whole': []}; bad = 0.; X_of = lambda T: (lambda M: M - np.trace(M) / 3 * np.eye(3))(T @ J @ T.conj() @ J)
    for _ in range(300):
        q, xi = crand(2); r, wd, wT = np.exp(rng.normal(size=3)); T = np.array([[0, q, 0], [q, 0, xi], [0, xi, 0]]); X = X_of(T); d = np.array([0, r, 0], complex); h2 = abs(xi / q) ** 2; cost = {}
        for name, A in turn.items():
            A3 = np.zeros((3, 3), complex); A3[:2, :2] = A; dX = 1j * (A3 @ X - X @ A3); vec = lambda dT, dd: np.r_[math.sqrt(wd) * dd, math.sqrt(wT) * dT.ravel()]; Y, D = vec(T, d), vec(1j * (A3 @ T + T @ A3.T), 1j * A3 @ d)
            cost[name] = (-np.trace(dX @ dX).real / 2, (abs(dX) ** 2).sum() / 2, (abs(A @ X[:2, 2]) ** 2).sum(), (np.vdot(D, D) - np.vdot(Y, D).imag ** 2 / np.vdot(Y, Y)).real)
        ra = [c / n for c, n in zip(cost['charged'], cost['neutral'])]; rows['whole'].append(ra[3]); bad = max(bad, abs(ra[0] - (1 - h2)) / (1 + h2), abs(ra[1] - (1 + h2)) / (1 + h2), abs(ra[2] - 1))
    ok('the record on the weak sector: charged over neutral stiffness is 1 - |xi/q|^2 for X in the pairing, 1 + |xi/q|^2 in the positive norm, 1 for its odd column (error %.0e), and at least %.3f for the departure and the matrix of dates together' % (bad, min(rows['whole'])), bad < 1e-9 and min(rows['whole']) >= 9)
    mw, mz = 80.3692, 91.1880; ok('sin^2 of Weinberg\'s angle by the masses, 1 - (%.4f/%.4f)^2 = %.4f, is below 1/4' % (mw, mz, 1 - (mw / mz) ** 2), abs(1 - (mw / mz) ** 2 - .2232) < 1e-4)
    worst = 0.
    for _ in range(4000):
        k = rng.integers(2, 5); w = rng.dirichlet(np.ones(k)); v = crand(k, 2); v /= np.linalg.norm(v, axis=1)[:, None]; ph = np.exp(1j * rng.uniform(0, 6.28, k)); q, xi = (w * v[:, 0] * v[:, 1]).sum(), (w * v[:, 1] * ph).sum(); a = (w * abs(v[:, 0]) ** 2).sum(); z1 = (w * v[:, 0] / ph).sum()
        worst = max(worst, (np.array([q, xi]).conj() @ np.linalg.solve(np.array([[a, z1], [z1.conjugate(), 1]]), np.array([q, xi]))).real / (1 - a))
    x = np.linspace(1e-6, 1 - 1e-6, 100001); s2 = lambda y: (1 - 2 * y) ** 2
    ok('the record on the weak sector: q and xi obey |q|^2/a + |xi|^2 <= 1 - a for balanced records with the share a in the first component (4,000 populations, at most %.3f of it), so 16 |q xi|^2 <= 1 - s^2 with s = 1 - 2a (at most %.4f of it)'
       % (worst, (16 * x * (1 - x) ** 2 / 4 / (1 - s2(x))).max()), worst <= 1 + 1e-9 and (16 * x * (1 - x) ** 2 / 4 / (1 - s2(x))).max() <= 1)


# ---------------------------------------------------------------------------------------------------------------- 5
def celestial():
    print('5. Paper III')
    l, R, ch = sp.symbols('l R chi', positive=True); x = sp.symbols('x1:4', real=True); r2 = sum(a * a for a in x); s2 = 1 + r2 / l ** 2; s = sp.sqrt(s2); rg = range(3)
    P = sp.Matrix(3, 3, lambda i, j: (1 if i == j else 0) + x[i] * x[j] / l ** 2); hi = s2 * P; sq = s2 ** -2
    ok('the coefficient s^-4 (delta + xx/l^2) has no divergence, and it is N0^2 sqrt(h) h^ij with N0 = 1/s', all(sp.simplify(sum(sp.diff(P[i, j] / s2 ** 2, x[i]) for i in rg)) == 0 for j in rg)
       and sp.simplify(sp.simplify(hi.inv()).det() - sq ** 2) == 0 and sp.simplify(sq * hi / s2 - P / s2 ** 2) == sp.zeros(3))
    f = (1 + x[0] / 3 + x[1] * x[2] / 5) / s2; ph = s * f; D = lambda g: [sp.diff(g, a) for a in x]; dot = lambda a, b: sum(hi[i, j] * a[i] * b[j] for i in rg for j in rg); w = 1 / s
    vec = [w * ph ** 2 * sum(hi[i, j] * sp.diff(w, x[j]) for j in rg) for i in rg]; pt = {x[0]: sp.Rational(3, 7), x[1]: sp.Rational(-2, 5), x[2]: sp.Rational(5, 4), l: sp.Rational(9, 8)}
    diff = dot(D(f), D(f)) - 3 * f ** 2 / l ** 2 - dot(D(ph), D(ph)) / s2 - sum(sp.diff(sq * vec[i], x[i]) for i in rg) / sq
    flux = sp.simplify((sq * w * s2 * sum(hi[0, j] * sp.diff(w, x[j]) for j in rg)).subs({x[1]: 0, x[2]: 0, x[0]: R}) * R ** 2)
    ok('|D Phi|^2 - 3 Phi^2/l^2 is the weighted square of the change of s Phi plus a divergence (at one point, for a function without symmetry: %.0e), whose flux through a sphere is %s times Phi^2 for each solid angle, -R at large R'
       % (abs(sp.N(diff.subs(pt), 20)), sp.factor(flux)), abs(sp.N(diff.subs(pt), 20)) < 1e-15 and sp.simplify(flux + R ** 3 / (l ** 2 + R ** 2)) == 0)

    def phi(X, a, L): q = np.sqrt(1 + (X ** 2).sum(-1) / L ** 2); q0 = math.sqrt(1 + a @ a / L ** 2); c = (1 + X @ a / L ** 2) / (q * q0); return -q / L * (2 * c ** 2 - 1) / np.sqrt(1 - c ** 2)
    L, a = 1.3, np.array([.5, -.3, .6]); mu, wm = np.polynomial.legendre.leggauss(160); az = 2 * np.pi * np.arange(160) / 160; m, z = np.meshgrid(mu, az, indexing='ij'); nn = np.stack((np.sqrt(1 - m ** 2) * np.cos(z), np.sqrt(1 - m ** 2) * np.sin(z), m), -1); out = []
    for r in (.4, 2., 6.):
        X = r * nn; e = 1e-5; g = np.stack([(phi(X + e * np.eye(3)[i], a, L) - phi(X - e * np.eye(3)[i], a, L)) / (2 * e) for i in rg], -1); g = g + X * (X * g).sum(-1)[..., None] / L ** 2
        out.append(((g * nn).sum(-1) / (1 + r * r / L ** 2) ** 2 * wm[:, None]).sum() * 2 * np.pi / 160 * r * r / (4 * np.pi))
    c0 = 1 / math.sqrt(1 + a @ a / L ** 2)
    ok('Gauss\'s law for a mass off the center: the flux over 4 pi G m is %.6f outside, %.6f and %.6f around it, cos chi = %.6f' % (out[0], out[1], out[2], c0), abs(out[0]) < 1e-6 and max(abs(out[1] - c0), abs(out[2] - c0)) < 1e-6)
    N0, lam, src, mu0 = 1 + x[0] ** 2 / 5 + x[1] * x[2] / 7, sp.symbols('lam'), 1 + x[1] / 3, sp.Rational(2, 9); y = 1 + x[0] * x[1] / 4 + x[2] ** 2 / 3
    h = sp.Matrix([[1 + x[1] ** 2, x[0] / 5, 0], [x[0] / 5, 2 + x[2] ** 2, x[1] / 7], [0, x[1] / 7, 1 + x[0] ** 2 / 3]]); hinv = h.inv(); rt = sp.sqrt(h.det()); W = N0 ** 2 * rt
    lap = sum(sp.diff(rt * hinv[i, j] * sp.diff(y, x[j]), x[i]) for i in rg for j in rg) / rt + 2 * sum(hinv[i, j] * sp.diff(sp.log(N0), x[i]) * sp.diff(y, x[j]) for i in rg for j in rg) + mu0 * y - src * y - 3 * lam / N0
    eul = -sum(sp.diff(W * hinv[i, j] * sp.diff(y, x[j]), x[i]) for i in rg for j in rg) + W * (src - mu0) * y + 3 * lam * W / N0; at = {x[0]: sp.Rational(1, 3), x[1]: sp.Rational(2, 5), x[2]: sp.Rational(-1, 2), lam: sp.Rational(3, 8)}
    ok('the exact law is the stationary point of its action, for a ruler and a clock without symmetry (%.0e)' % abs(sp.N((eul / W + lap).subs(at), 25)), abs(sp.N((eul / W + lap).subs(at), 25)) < 1e-18)
    e1 = e2 = 0.
    for _ in range(400):
        X, a = rng.normal(size=(2, 3)) * 1.2; m = rng.uniform(.2, 2); f0 = lambda X: m * phi(X, a, 1.) / math.sqrt(1 + X @ X); s_, sa = math.sqrt(1 + X @ X), math.sqrt(1 + a @ a); B = 1 + X @ a; d = math.sqrt((X - a) @ (X - a) + np.cross(X, a) @ np.cross(X, a))
        e1 = max(e1, abs(f0(X) + m / (s_ * sa) * (B * B / d - d)) / (m / d)); e = 1e-5; g = np.array([(f0(X + e * q) - f0(X - e * q)) / (2 * e) for q in np.eye(3)]); acc = -(g + X * (X @ g)) / s_ ** 2; c = B / (s_ * sa); want = m * sa ** 2 * c * (1 + 2 * (1 - c * c)) / d ** 3 * (a - X); e2 = max(e2, abs(acc - want).max() / abs(want).max())
    ok('many bodies: the energy of a pair is -G m m\'/(s s\') (B^2/D - D/l^2) (error %.0e), and in the time tau each body is pulled along the straight line to the other (%.0e), at 400 pairs' % (e1, e2), e1 < 1e-9 and e2 < 1e-6)
    z = sp.symbols('z'); t = sp.sqrt(1 - z ** 2); F = 1 / t - 2 * t
    b = (1 + t ** 2 - 2 * t ** 4 - 2 / sp.pi * (z ** 2 * t + z * (1 + 2 * t ** 2) * sp.asin(z))) / t ** 3; k = 3 * z + (2 / sp.pi * ((1 + 2 * t ** 2 - 4 * t ** 4) * sp.asin(z) + z * t) - z * (1 + 2 * t ** 2)) / t ** 3
    q1 = t ** 2 * sp.diff(b, z, 2) - 5 * z * sp.diff(b, z) - (-6 * F + z * sp.diff(F, z) - 16 / sp.pi); q2 = t ** 2 * sp.diff(k, z, 2) - 3 * z * sp.diff(k, z) + 3 * k - (-sp.diff(F, z) - 2 * sp.diff(b, z) + 32 * z / sp.pi)
    mp.mp.dps = 40; g1, g2, kf = (sp.lambdify(z, q, 'mpmath') for q in (q1, q2, k)); r1, r2 = (max(abs(g(mp.mpf(i) / 50)) for i in range(-48, 49)) for g in (g1, g2))
    near = float(kf(mp.sqrt(1 - mp.mpf(10) ** -8)) * mp.mpf(10) ** -4)
    ok('the dimple: X = x + sum of eps_a (s/s_a) k(z_a)(a - x) with eps = Gm/c^2 l solves the two equations of first order for the four functions (%.0e, %.0e), and close to a body k -> %.5f/chi, a shift of G m/2c^2' % (r1, r2, near), max(r1, r2) < 1e-30 and abs(near - .5) < 1e-3)
    n = np.arange(0, 4001, 2); fn = np.array([(1 / np.pi) * ((1 - np.cos((m + 3) * np.pi)) / (m + 3) + (1 - np.cos((m - 1) * np.pi)) / (m - 1)) for m in n]); la = n * (n + 2.); w = np.where(n >= 4, (la + 12) / np.where(n >= 4, la * (la - 8), 1), 0); zs = np.linspace(-.93, .93, 41); th = np.arccos(zs)
    dC = lambda m: -((m + 1) * np.cos((m + 1) * th) * np.sin(th) - np.sin((m + 1) * th) * np.cos(th)) / np.sin(th) ** 3
    S = sum(w[i] * fn[i] * dC(n[i]) * (1 - (n[i] / 4002) ** 2) ** 2 for i in range(len(n))); K = np.array([float(kf(mp.mpf(float(q)))) for q in zs]); c = np.linalg.lstsq(np.c_[zs], K - S, rcond=None)[0]
    ok('and it is the sum over the harmonics of the leaf, up to one term that is a projective map (%.0e)' % abs(K - S - c[0] * zs).max(), abs(K - S - c[0] * zs).max() < 1e-5)
    ok('for the Sun the shift is %.2f km' % (1.32712440018e11 / 299792.458 ** 2 / 2), abs(1.32712440018e11 / 299792.458 ** 2 / 2 - .738) < 1e-3)


# ---------------------------------------------------------------------------------------------------------------- 6
def distances():
    print('6. Paper IV: rods and light in our galaxy')
    l = 20.8; DP, eP = 8.15, .15; DA, eA = 8.275, math.hypot(.009, .033); f = lambda q: q / math.sqrt(1 + (q / l) ** 2); df = (1 + (DP / l) ** 2) ** -1.5
    print('  the center: %.3f +- %.3f kpc by the size of the orbit of a star, %.2f +- %.2f by the parallaxes of star-forming regions; the radius of the leaf is %.1f kpc' % (DA, eA, DP, eP, l))
    leaf, flat = (DA - f(DP)) / math.hypot(df * eP, eA), (DA - DP) / math.hypot(eP, eA)
    ok('if rods and light kept to gravity\'s ruler, the first would be %.2f +- %.2f, which is %.1f errors off; for the flat ruler it is %.1f' % (f(DP), df * eP, leaf, flat), leaf > 5 and flat < 1)
    k, ek = 1 / DA ** 2 - 1 / DP ** 2, math.hypot(2 * eA / DA ** 3, 2 * eP / DP ** 3)
    ok('1/D_A^2 - 1/D_P^2 = %.5f +- %.5f per kpc^2 against %.5f from the orbits, %.1f errors apart; a radius below %.0f kpc is excluded at two errors' % (k, ek, 1 / l ** 2, (1 / l ** 2 - k) / ek, (k + 2 * ek) ** -.5), (1 / l ** 2 - k) / ek > 4)
    ok('the center would stand %.0f%% nearer by the size than by the parallax' % (100 * (1 - f(DP) / DP)), 100 * (1 - f(DP) / DP) > 6.5)
    ok('a maser region beyond the center has the parallax distance 20.4 (+2.8, -2.2) kpc and 20 +- 2 kpc from its motion; by gravity\'s ruler the second would be %.1f (+%.1f, -%.1f)' % (f(20.4), f(23.2) - f(20.4), f(20.4) - f(18.2)), 20 - 2 * 2 > f(23.2))
    ok('and a star at 100 kpc could look no farther than %.1f, which is %.1f magnitudes too bright' % (l, 5 * math.log10(100 / l)), 3.3 < 5 * math.log10(100 / l) < 3.5)


for part in (event, count, frames, charges, celestial, distances): part()
print('\n%d of %d checks passed' % (sum(RES), len(RES)))
raise SystemExit(0 if all(RES) else 1)
