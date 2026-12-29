#!/usr/bin/env python3
"""r520_round1507.py -- checks for round R1507 (December 29, 2026).

Paper I, Subsection 6.3: what a stop can cost, the comparison of three events of active space,
and a small bend in a curved world.  Paper II: the common and the relative variation
(Subsection 2.4) and the paragraph "Three names" (the levels of Lambda(E + pC), the group
S(U(2) x U(3)), B - L, the two counts of Weinberg's angle).  The held paper, Section 9: mixing as a
comparison of groups of records.

Needs Python with NumPy, SciPy and SymPy.  Prints named checks and ends with their number.
"""
import itertools, math
from math import comb
import numpy as np, sympy as sp
from scipy.linalg import expm

rng = np.random.default_rng(1507)
n_ok = n_all = 0
def check(name, ok, note=''):
    global n_ok, n_all
    n_all += 1; n_ok += bool(ok)
    print(('PASS  ' if ok else 'FAIL  ') + name + (('  [' + note + ']') if note else ''))

# ---------------------------------------------------------------- A. stops in a homogeneous world
print('A. What a stop can cost in a homogeneous world')
eta = np.diag([-1., 1, 1, 1])
ell = lambda a: math.sqrt(-a @ eta @ a)
def fut():                                   # a future timelike step
    v = rng.normal(size=3); return np.r_[np.linalg.norm(v) + rng.uniform(.2, 2), v]
def lorentz():
    K = np.zeros((4, 4)); b = rng.normal(size=3) * .6; K[0, 1:] = b; K[1:, 0] = b
    w = rng.normal(size=3) * .7; K[1:, 1:] = np.array([[0, -w[2], w[1]], [w[2], 0, -w[0]], [-w[1], w[0], 0]])
    return expm(K)
rule = lambda F, a, b, c: F(a, b) + F(a + b, c) - F(b, c) - F(a, b + c)
Fl = lambda a, b: ell(a + b) - ell(a) - ell(b)
L = lorentz()
e = max(max(abs(rule(Fl, fut(), fut(), fut())) for _ in range(300)),
        max(abs(Fl(L @ a, L @ b) - Fl(a, b)) for a, b in ((fut(), fut()) for _ in range(300))),
        max(abs(Fl(s * a, t * a)) for a, s, t in ((fut(), rng.uniform(.1, 3), rng.uniform(.1, 3)) for _ in range(100))))
check('the length law l(a+b)-l(a)-l(b) obeys the rule, is Lorentz invariant and is zero without a bend', e < 1e-10, '%.0e' % e)
Wm = rng.normal(size=(4, 4)); beta = Wm - Wm.T; q4 = rng.normal(size=4); Sg = rng.normal(size=(4, 4)); Sg = Sg @ Sg.T
g = lambda a: math.sqrt(a @ Sg @ a) + q4 @ a + .3 * math.sin(a[0]) * a[1]          # any function of one step
Fg = lambda a, b: g(a + b) - g(a) - g(b) + .5 * a @ beta @ b
e = max(max(abs(rule(Fg, fut(), fut(), fut())) for _ in range(300)),
        max(abs(Fg(a, b) - Fg(b, a) - a @ beta @ b) for a, b in ((fut(), fut()) for _ in range(300))))
check('g(a+b)-g(a)-g(b)+beta(a,b)/2 obeys the rule for any g and any antisymmetric beta, and the exchange of the steps shows beta alone', e < 1e-9, '%.0e' % e)
a, b, c = sp.symbols('a b c'); Fs = sp.Function('F')
R = lambda x, y, z: Fs(x, y) + Fs(x + y, z) - Fs(y, z) - Fs(x, y + z)
Ax = lambda x, y: Fs(x, y) - Fs(y, x)
check('three uses of the rule make the exchange F(a,b)-F(b,a) additive in each step',
      sp.simplify(R(a, b, c) - R(a, c, b) + R(c, a, b) - (Ax(a + b, c) - Ax(a, c) - Ax(b, c))) == 0)
def n_invariant(dim):                        # antisymmetric forms that the Lorentz group of that dimension keeps
    gens = []
    for i in range(dim):
        for j in range(i + 1, dim):
            K = np.zeros((dim, dim)); K[i, j] = 1; K[j, i] = 1 if i == 0 else -1; gens.append(K)
    idx = [(i, j) for i in range(dim) for j in range(i + 1, dim)]; rows = []
    for K in gens:
        M = np.zeros((dim * dim, len(idx)))
        for n, (i, j) in enumerate(idx):
            Bm = np.zeros((dim, dim)); Bm[i, j] = 1; Bm[j, i] = -1; M[:, n] = (K.T @ Bm + Bm @ K).ravel()
        rows.append(M)
    return len(idx) - np.linalg.matrix_rank(np.vstack(rows))
check('a Lorentz invariant exchange term: none in 3+1 dimensions, the area in 1+1', (n_invariant(4), n_invariant(2)) == (0, 1))
k, m, l, t = sp.symbols('k m l t', positive=True)
Sk = -k * l**2 / (2 * t) - m**2 * t / (2 * k); ks = sp.solve(sp.diff(Sk, k), k)[0]
check('the largest value over the weight k of k*Theta - m^2 t/2k, with Theta = -l^2/2t, is -m l', sp.simplify(Sk.subs(k, ks) + m * l) == 0 and sp.diff(Sk, k, 2).subs(k, ks) < 0, 'at k = ' + str(ks))

# ---------------------------------------------------------------- B. a small bend in a curved world
print('B. A small bend in a curved world (exact proper times)')
def ds_bend(r, qv, H=1.):                    # de Sitter space as a hyperboloid of radius 1/H in five flat dimensions
    Rr = 1 / H; x = np.array([0., Rr, 0, 0, 0]); et5 = np.diag([-1., 1, 1, 1, 1])
    def ex(w):
        lw = math.sqrt(w[0]**2 - w[1:] @ w[1:]); wh = np.r_[w[0], 0, w[1:]] / lw
        return x * math.cosh(lw / Rr) + Rr * wh * math.sinh(lw / Rr)
    y, z = ex(r * np.array([1., 0, 0, 0])), ex(r * np.array([2., qv, 0, 0]))
    return -(Rr * math.acosh(y @ et5 @ z / Rr**2) - r * math.sqrt(1 - qv**2))        # F_curved - F_flat for kappa = 1
pred = lambda r, qv, K: -qv**2 * r**3 * K / (6 * math.sqrt(1 - qv**2))               # u = rB, v = r(2B+qE); K = R(B,E,B,E), whose mean over E is Ric(B,B)/3
rat = [ds_bend(r, .5) / pred(r, .5, -1.) for r in (.04, .02, .01)]
check('de Sitter space: the third order of the bend is -q^2 r^3 K/(6 sqrt(1-q^2)), K = R(B,E,B,E), here -H^2 = Ric(B,B)/3 for every direction E',
      abs(rat[-1] - 1) < 1e-3 and abs(rat[-1] - 1) < abs(rat[0] - 1), 'ratios %.5f %.5f %.5f' % tuple(rat))
def wave(h=1.):                              # the plane wave ds^2 = 2 du dv + h (x1^2 - x2^2) du^2 + dx1^2 + dx2^2, a vacuum
    w0 = math.sqrt(h)
    def ex(w):                               # the end of the geodesic from the origin with the tangent w = (wu, wv, w1, w2)
        s = w0 * w[0]; ww = 2 * w[0] * w[1] + w[2]**2 + w[3]**2
        return np.array([w[0], (ww - w[2]**2 * math.sinh(2 * s) / (2 * s) - w[3]**2 * math.sin(2 * s) / (2 * s)) / (2 * w[0]),
                         w[2] * math.sinh(s) / s, w[3] * math.sin(s) / s])
    def tau(P, Q):                           # exact proper time between two events
        T = Q[0] - P[0]; s = w0 * T
        S1 = w0 * ((P[2]**2 + Q[2]**2) * math.cosh(s) - 2 * P[2] * Q[2]) / (2 * math.sinh(s))
        S2 = w0 * ((P[3]**2 + Q[3]**2) * math.cos(s) - 2 * P[3] * Q[3]) / (2 * math.sin(s))
        return math.sqrt(-2 * T * (Q[1] - P[1] + S1 + S2))
    return ex, tau
ex, tau = wave(); Bv = np.array([1, -1, 0, 0]) / math.sqrt(2)
E3 = [np.array([0, 0, 1., 0]), np.array([0, 0, 0, 1.]), np.array([1, 1, 0, 0]) / math.sqrt(2)]
w = .3 * (2 * Bv + .4 * E3[0] - .3 * E3[1] + .2 * E3[2])
check('the wave: the exact proper time from the origin is the length of the tangent', abs(tau(np.zeros(4), ex(w)) - math.sqrt(-(2 * w[0] * w[1] + w[2]**2 + w[3]**2))) < 1e-12)
def pw_bend(r, qv, E): return -(tau(ex(r * Bv), ex(r * (2 * Bv + qv * E))) - r * math.sqrt(1 - qv**2))
r, qv = .02, .5; d = [pw_bend(r, qv, s * E) for E in E3 for s in (1, -1)]; p0 = abs(pred(r, qv, .5))
check('the wave, a vacuum: the bend changes by -+ q^2 r^3 (h/2)/(6 sqrt(1-q^2)) across the wave and not along it',
      abs(abs(d[0]) / p0 - 1) < 2e-3 and abs(abs(d[2]) / p0 - 1) < 2e-3 and d[0] * d[2] < 0 and abs(d[4]) / p0 < 2e-3,
      'ratios to the prediction %.4f %.4f %.4f' % (d[0] / p0, d[2] / p0, d[4] / p0))
check('the wave: on the mean over the directions of the bend nothing changes', abs(sum(d)) / (6 * p0) < 1e-3, 'mean over six directions / size %.1e' % (sum(d) / (6 * p0)))

# ---------------------------------------------------------------- C. three events of active space
print('C. Three events of active space')
J = np.diag([1., 1, -1]).astype(complex); ip = lambda x, y: np.vdot(x, J @ y)
crand = lambda *n: rng.normal(size=n) + 1j * rng.normal(size=n)
def unit2(): z = crand(2); return z / np.linalg.norm(z)
def null(): return np.r_[unit2(), 1.] * np.exp(rng.normal() + 1j * rng.uniform(0, 6.28))
def U21(): Am = crand(3, 3); return expm(.4 * (Am - J @ Am.conj().T @ J))
X = lambda Z: np.outer(Z, Z.conj()) @ J                                              # the record of a null vector
tr3 = lambda Z1, Z2, Z3: np.trace(X(Z1) @ X(Z2) @ X(Z3))
D3 = lambda A_, B_, C_: (np.trace(A_ @ B_ @ C_) + np.trace(A_ @ C_ @ B_)).real / 6   # the cubic det, polarized
br = lambda A_, B_, C_: (np.trace(A_ @ (B_ @ C_ - C_ @ B_)) / 2j).real               # the bracket
Th = lambda Z, W_: np.angle(-1j * ip(Z, W_))
def bend(Z1, Z2, Z3): p = tr3(Z1, Z2, Z3); return math.atan2(max(-p.real, 0.), p.imag)   # arg(bracket - 3i cubic), in [0, pi]
wrap = lambda x: (x + np.pi) % (2 * np.pi) - np.pi
e = [0.] * 5
for _ in range(400):
    Z = [null() for _ in range(4)]; gg = U21(); p = tr3(*Z[:3]); Xs = [X(z) for z in Z[:3]]
    e[0] = max(e[0], abs(p - ip(Z[0], Z[1]) * ip(Z[1], Z[2]) * ip(Z[2], Z[0])), abs(p.real - 3 * D3(*Xs)),
               abs(p.real + abs(np.linalg.det(np.array(Z[:3]).T))**2 / 2), abs(p.imag - br(*Xs)))
    e[1] = max(e[1], abs(wrap(bend(*Z[:3]) - (Th(Z[0], Z[1]) + Th(Z[1], Z[2]) - Th(Z[0], Z[2])))))
    e[2] = max(e[2], abs(bend(Z[0], Z[1], Z[2]) + bend(Z[0], Z[2], Z[3]) - bend(Z[1], Z[2], Z[3]) - bend(Z[0], Z[1], Z[3])))
    ph = np.exp(rng.normal(size=3) + 1j * rng.uniform(0, 6.28, 3))
    e[3] = max(e[3], abs(bend(*[f * z for f, z in zip(ph, Z)]) - bend(*Z[:3])), abs(bend(*[gg @ z for z in Z[:3]]) - bend(*Z[:3])))
    e[4] = max(e[4], abs(bend(Z[0], Z[1], Z[2])**2 + bend(Z[0], Z[2], Z[3])**2 - bend(Z[1], Z[2], Z[3])**2 - bend(Z[0], Z[1], Z[3])**2))
check('tr(X1 X2 X3) = <12><23><31>; its real part is three times the cubic, -|det(Z1,Z2,Z3)|^2/2, its imaginary part the bracket', e[0] < 1e-9, '%.0e' % e[0])
check('the bend arg(bracket - 3i cubic) is Theta12 + Theta23 - Theta13 with Theta = arg(-i<Z,W>)', e[1] < 1e-9, '%.0e' % e[1])
check('the rule holds for every four events, exactly and with all values in [0, pi]', e[2] < 1e-9, '%.0e' % e[2])
check('the bend sees the three lines alone and is invariant under U(2,1)', e[3] < 1e-9, '%.0e' % e[3])
check('a function of the bend that is not a + b*bend breaks the rule (the square does)', e[4] > 1, 'by up to %.2f' % e[4])
def jac_rank():                              # can three of the four bends of four events be chosen freely?
    x0 = rng.normal(size=16)
    def f(x):
        Z = [np.r_[(x[4 * i:4 * i + 2] + 1j * x[4 * i + 2:4 * i + 4]) / np.linalg.norm(x[4 * i:4 * i + 4]), 1.] for i in range(4)]
        return np.array([bend(Z[0], Z[1], Z[2]), bend(Z[0], Z[1], Z[3]), bend(Z[0], Z[2], Z[3])])
    Jm = np.array([(f(x0 + 1e-6 * v) - f(x0 - 1e-6 * v)) / 2e-6 for v in np.eye(16)]).T
    return np.linalg.matrix_rank(Jm, tol=1e-5)
check('three of the four bends of four events can be varied freely, so the rule leaves only a + b*bend', all(jac_rank() == 3 for _ in range(5)))
z0 = unit2(); al = np.sort(rng.uniform(0, 2, 3))
rest = [np.r_[z0, np.exp(-1j * x)] for x in al]                                       # one place of the leaf at three times
v = crand(2); v -= z0 * np.vdot(z0, v).real; v /= np.linalg.norm(v)
ray = [np.r_[math.cos(x) * z0 + math.sin(x) * v, np.exp(-1j * x)] for x in al * .7]     # a ray of light of the closed static universe
rc = [np.r_[math.cos(x), math.sin(x), 1.] for x in (0., .7, 1.9)]
gg = U21()
check('no bend: a wait at one place, a ray of light in any direction, and what U(2,1) makes of them; the reverse order gives pi',
      max(bend(*rest), bend(*ray), bend(*[gg @ z for z in ray])) < 1e-7 and abs(bend(*rest[::-1]) - np.pi) < 1e-7 and abs(bend(*ray[::-1]) - np.pi) < 1e-7,
      'rank of the three events of the ray %d' % np.linalg.matrix_rank(np.array(ray), tol=1e-9))
check('three lines of a totally real circle: the bend is pi/2', abs(bend(*rc) - np.pi / 2) < 1e-12)
def small(eps):
    z = unit2(); n1 = z + crand(2) * eps; n1 /= np.linalg.norm(n1); n2 = n1 + crand(2) * eps; n2 /= np.linalg.norm(n2)
    ta, tb, tc = np.imag(np.vdot(z, n1)), np.imag(np.vdot(n1, n2)), np.imag(np.vdot(z, n2))
    if min(ta, tb) <= .3 * eps: return None
    Z1, Z2, Z3 = np.r_[z, 1], np.r_[n1, 1], np.r_[n2, 1]
    return bend(Z1, Z2, Z3) / (abs(np.linalg.det(np.array([Z1, Z2 - Z1, Z3 - Z2]).T))**2 / (2 * ta * tb * tc))
rr = [[x for x in (small(eps) for _ in range(300)) if x] for eps in (1e-2, 1e-3)]
check('a small triangle: the bend is |t_a x_b - t_b x_a|^2/(2 t_a t_b t_c), that of free motion with the mass one',
      max(abs(np.array(rr[1]) - 1)) < 0.05 and np.median(abs(np.array(rr[1]) - 1)) < np.median(abs(np.array(rr[0]) - 1)),
      'median departure of the ratio from 1: %.1e at size 0.01, %.1e at 0.001' % (np.median(abs(np.array(rr[0]) - 1)), np.median(abs(np.array(rr[1]) - 1))))
def flat(eps):                               # two nearby events (z, e^{-i beta}) of the closed static universe
    z = unit2(); dz = crand(2) * eps; z2 = z + dz; z2 /= np.linalg.norm(z2); db = eps * rng.normal()
    xp = db + np.imag(np.vdot(z, z2 - z)); s2 = np.vdot(z2 - z, z2 - z).real - db**2
    return (Th(np.r_[z, 1.], np.r_[z2, np.exp(-1j * db)]) / eps, s2 / (2 * xp) / eps) if xp > .3 * eps else None
ff = [x for x in (flat(1e-4) for _ in range(300)) if x]
check('near an event Theta is sigma^2/(2 x+): the interval over twice the step of time plus the step along the common phase',
      max(abs(a_ - b_) for a_, b_ in ff) < 1e-2, 'largest departure, in units of the step, %.1e' % max(abs(a_ - b_) for a_, b_ in ff))
Z = null(); Zp = null(); grad = (Z.conj() @ J) / ip(Z, Zp)                           # d log(-<Z,Z'>) = grad . dZ'
check("arg(-<Z,Z'>) has a null gradient in Z' (the equation of the rays of light)", abs(grad @ J @ grad.conj()) < 1e-12)
Zs = [null() for _ in range(6)]; ws = rng.dirichlet(np.ones(6)); Lm = sum(wi * X(Zi) for wi, Zi in zip(ws, Zs))
check('the cubic of a population is twice the sum over its triples of the real parts of their comparisons',
      abs(np.linalg.det(Lm).real - sum(2 * ws[i] * ws[j] * ws[k_] * tr3(Zs[i], Zs[j], Zs[k_]).real for i, j, k_ in itertools.combinations(range(6), 3))) < 1e-9)
G, u, fd, ee, mm, P = sp.symbols('G u phidot e m P', positive=True); Lg = (G + u**2 + 2 * u * fd) / (2 * ee) - ee * mm**2 / 2
check('a ray of light with the amount P of the common phase, seen without that phase: the law P(G/2u + u/2) - m^2 u/2P',
      sp.simplify((Lg - P * fd).subs(ee, u / P) - (P * (G / (2 * u) + u / 2) - mm**2 * u / (2 * P))) == 0 and sp.simplify(sp.diff(Lg, fd) - u / ee) == 0)

# ---------------------------------------------------------------- D. common and relative variation (Paper II, 2.4)
gs, hs = sp.symbols('g h'); Sp, Sq = sp.Function('S_p'), sp.Function('S_q')
rel = Sp(gs + hs / 2) - Sq(gs - hs / 2)
dS = lambda fn: sp.Derivative(fn(gs), gs)
check('two metric arguments g +- h/2: the common variation is S_p\' - S_q\', the relative one (S_p\' + S_q\')/2',
      sp.simplify(sp.diff(rel, gs).subs(hs, 0).doit() - (dS(Sp) - dS(Sq))) == 0 and sp.simplify(sp.diff(rel, hs).subs(hs, 0).doit() - (dS(Sp) + dS(Sq)) / 2) == 0)

# ---------------------------------------------------------------- E. the levels of Lambda(E + pC)
print('E. The levels of Lambda(E + pC)')
ys = sp.Symbol('y')
def odd(N, y): return [(a_, k_, sp.Rational(-a_, 2) + k_ * y) for a_ in range(3) for k_ in range(N + 1) if (a_ + k_) % 2]
fam = sorted((2 if a_ == 1 else 1, comb(3, k_), Y) for a_, k_, Y in odd(3, sp.Rational(1, 3)))
sm = sorted([(2, 1, sp.Rational(-1, 2)), (1, 3, sp.Rational(1, 3)), (1, 3, sp.Rational(-2, 3)), (2, 3, sp.Rational(1, 6)), (1, 1, sp.Integer(1)), (1, 1, sp.Integer(0))])
check('the odd half of Lambda(E + pC), three names and p with the charge 1/3: the sixteen left-handed states of one family', fam == sm,
      '(weak, color, hypercharge) ' + str(fam))
def anomalies(N):
    o = odd(N, ys)
    return [sp.factor(sum(comb(2, a_) * comb(N, k_) * Y for a_, k_, Y in o)), sp.factor(sum(comb(2, a_) * comb(N, k_) * Y**3 for a_, k_, Y in o)),
            sp.factor(sum(comb(N, k_) * Y for a_, k_, Y in o if a_ == 1)), sp.factor(sum(comb(2, a_) * comb(N - 2, k_ - 1) * Y for a_, k_, Y in o if 1 <= k_ <= N - 1))]
ok = all(all(sp.simplify(t_.subs(ys, sp.Rational(1, N))) == 0 for t_ in anomalies(N)) and sp.solve(anomalies(N)[0], ys) == [sp.Rational(1, N)] for N in range(2, 7))
check('with N names the four sums of the charge (alone, cubed, over the doublets, over the names) vanish exactly for the charge 1/N of p', ok, 'N = 3: ' + str(anomalies(3)))
check('so p with the charge 1/3, as determinant one gives it, needs three names: the charge on E + pC adds up to -1 + N/3', -1 + 3 * sp.Rational(1, 3) == 0)
bl = [(comb(2, a_) * comb(3, k_), sp.Rational(2 * k_ - 3, 3)) for a_, k_, Y in odd(3, sp.Rational(1, 3))]
check('B - L is (2k-3)/3 on the level k of C, and it adds up to zero, as do its cubes', sum(n_ * x for n_, x in bl) == 0 and sum(n_ * x**3 for n_, x in bl) == 0,
      'levels 0..3: ' + str([sp.Rational(2 * k_ - 3, 3) for k_ in range(4)]))
def weinberg(levels):
    t3 = sum(comb(3, k_) * sp.Rational(1, 2) for k_ in levels)
    q2 = sum(comb(3, k_) * (2 * sp.Rational(k_, 3)**2 + 2 * (sp.Rational(k_, 3) - 1)**2) for k_ in levels)
    return t3 / q2
check("the count of Weinberg's angle: 1/4 over the four leptons, 3/8 over a whole family", (weinberg([0]), weinberg([0, 2]), weinberg(range(4))) == (sp.Rational(1, 4), sp.Rational(3, 8), sp.Rational(3, 8)))
Zs6 = [np.r_[unit2(), 1.] for _ in range(6)]; w6 = rng.dirichlet(np.ones(6)); Mm = sum(wi * np.outer(z, z.conj()) for wi, z in zip(w6, Zs6))
lamM, VM = np.linalg.eigh(Mm); rootM = VM @ np.diag(np.sqrt(lamM)) @ VM.conj().T
lamH, VH = np.linalg.eigh(rootM @ J @ rootM); F3 = np.exp(2j * np.pi * np.outer(range(3), range(3)) / 3) / math.sqrt(3)
W3 = rootM @ VH @ F3
check('every mean record is made of three null records: W = sqrt(M) V F has null columns and W W^dagger = M',
      np.abs(W3 @ W3.conj().T - Mm).max() < 1e-12 and max(abs(ip(W3[:, j], W3[:, j])) for j in range(3)) < 1e-12)
# the group: pairs (g, V) that keep the reference e3 and det W, up to the common phase
def basis_u(n):
    out = []
    for i in range(n):
        Mx = np.zeros((n, n), complex); Mx[i, i] = 1j; out.append(Mx)
        for j in range(i + 1, n):
            Mx = np.zeros((n, n), complex); Mx[i, j] = 1; Mx[j, i] = -1; out.append(Mx)
            Mx = np.zeros((n, n), complex); Mx[i, j] = 1j; Mx[j, i] = 1j; out.append(Mx)
    return out
gen = [(uu, 0., np.zeros((3, 3), complex)) for uu in basis_u(2)] + [(np.zeros((2, 2), complex), 1., np.zeros((3, 3), complex))] + [(np.zeros((2, 2), complex), 0., V) for V in basis_u(3)]
def image(uu, tt, V):                        # the action on E = Hom(p, p-perp) and on the reference's component of three records
    M5 = np.zeros((5, 5), complex); M5[:2, :2] = uu - 1j * tt * np.eye(2); M5[2:, 2:] = 1j * tt * np.eye(3) + V.conj(); return M5
cond = np.array([(np.trace(uu) + 1j * tt - np.trace(V)).imag for uu, tt, V in gen])   # det g = det V
ns = np.linalg.svd(cond[None, :])[2][1:]                                               # the 13 combinations that keep det W
img = np.array([np.r_[sum(c_ * image(*g_) for c_, g_ in zip(row, gen)).ravel().real, sum(c_ * image(*g_) for c_, g_ in zip(row, gen)).ravel().imag] for row in ns])
trs = max(abs(np.trace(sum(c_ * image(*g_) for c_, g_ in zip(row, gen)))) for row in ns)
check('the changes of three records that keep a reference and det W act on E + pC without trace, with twelve dimensions: S(U(2) x U(3))',
      np.linalg.matrix_rank(img, tol=1e-9) == 12 and trs < 1e-12 and len(ns) == 13, 'rank %d of %d, the one lost is the common phase' % (np.linalg.matrix_rank(img, tol=1e-9), len(ns)))

# ---------------------------------------------------------------- F. mixing as a comparison of groups of records (the held paper, Section 9)
print('F. Mixing as a comparison of groups of records')
def group(n=5): return sum(wi * X(np.r_[unit2(), 1.]) for wi in rng.dirichlet(np.ones(n)))      # Y = sum w Z Z^dagger J
def comparison(Ys, ws):
    lam, V = np.linalg.eig(sum(w_ * Y for w_, Y in zip(ws, Ys))); Vi = np.linalg.inv(V)
    Pj = [np.outer(V[:, i], Vi[i, :]) for i in range(3)]                                         # the three lines of the mean of all
    return lambda a_, b_: np.array([[np.trace(Pj[i] @ Ys[a_] @ Pj[j] @ Ys[b_]) for j in range(3)] for i in range(3)])
e = [0., 0., 0.]; im3 = []
for _ in range(40):
    w2 = rng.dirichlet(np.ones(2)); K2 = comparison([group(), group()], w2)
    e[0] = max(e[0], np.abs(K2(0, 1) - K2(0, 1).conj().T).max(), np.abs(K2(1, 0) - K2(0, 1).conj()).max()); e[1] = max(e[1], np.abs(K2(0, 1).imag).max())
    K3 = comparison([group(), group(), group()], np.ones(3) / 3)
    fw = (K3(0, 1) + K3(1, 2) + K3(2, 0)) / 3; bw = (K3(1, 0) + K3(2, 1) + K3(0, 2)) / 3
    e[2] = max(e[2], np.abs(bw - fw.conj()).max()); im3.append(np.abs(fw.imag).max() / np.abs(fw).max())
check('the comparison tr(P_i Y_a P_j Y_b) is Hermitian in the slots, and the reverse order of the groups is its conjugate', e[0] < 1e-9, '%.0e' % e[0])
check('for two groups it is real', e[1] < 1e-9, '%.0e' % e[1])
check('three groups in a cycle: an imaginary part that changes sign with the sense of the cycle', e[2] < 1e-9 and min(im3) > 1e-4, 'imaginary part over size, 40 trials: %.3f to %.3f' % (min(im3), max(im3)))

print('%d of %d checks passed' % (n_ok, n_all))
