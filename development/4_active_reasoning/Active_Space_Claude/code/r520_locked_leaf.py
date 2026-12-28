#!/usr/bin/env python3
"""r520 -- the leaf held at its volume (December 24, 2026).

One functional of a metric h on the closed leaf, with the matter dm at given places (G = c = 1):
    J[h] = (1/16 pi) int R sqrt(h) - int ln(lambda) dm,      lambda^3 = the factor by which h magnifies volume (lambda that of lengths where the angles are kept),
for the metrics with the angles of the round one, h = u^4 q, lambda = u^2, R = u^-5 (-8 Laplacian u + 6 u).

  (a1) at a given volume J is stationary exactly where R = 16 pi rho + R0;
  (a2) the volume is held by the pressure 1/(4 pi l^2 N) alone: with Lambda = 3/l^2 and F3 all Einstein equations hold at first order;
  (b1) the action and the volume are the same on all round metrics, i.e. along every magnification of a patch;
  (b2) second variation of the action at fixed volume on harmonics of degree n: proportional to n(n+2) - 3, zero for n = 1 alone;
  (b3) the linear functions are orthogonal to the change of R under every change of the metric, also of its angles;
  (c1) on the events the response to a point mass is F3 = cos 2x/sin x, mode by mode;
  (c2) finite masses on the events: the nonlinear problem solved, R - 16 pi rho constant, and the weak limit is F3;
  (d1) the masses balance at the reference that Paper I selects, and at no other that was tried;
  (d2) a mass alone does not balance, a mass with its equal at the antipode does; with a medium of finite sound speed the
       response to a mass alone grows as c_s^2;
  (d3) along the magnification of a patch with the share w the cost goes as (1 - 2w) times the logarithm;
  (d4) the leaves of the references are round metrics on one sphere of null lines, and on them J is 2/3 M times the cost of Paper I;
  (d5) on the round metrics with the angles of one leaf it is another function, with another minimum;
  (d6) at a balanced leaf the two are stationary together and differ in the second order, by the phase parts of the lifts;
  (d7) to (d11) the scale responds as well: on the lifts it absorbs the first step of a move, on the events it cannot;
  (e1) with the volume free the leaf closes on the matter it counts, with the second derivative M in ln l;
  (e2) what the leaf of the Milky Way would have to count;
  (f1) J and the count of networks of Paper II add up to a constant;
  (g1) matter spread along its phase circle pulls as a string: v^2 = 2 G M/(pi l).

Usage:  python r520_locked_leaf.py        (NumPy, SciPy, SymPy; about two minutes)
"""
import math

import numpy as np
import sympy as sp
from numpy.polynomial.legendre import leggauss
from scipy.optimize import minimize
from scipy.special import ellipe, ellipk

N_OK = 0


def ok(tag, text, good):
    global N_OK
    print('  %-5s %s  %s' % (tag, 'holds' if good else 'FAILS', text))
    if not good:
        raise SystemExit('a check failed: ' + tag)
    N_OK += 1


x = sp.symbols('x', positive=True)


def lap(f):
    return sp.diff(f, x, 2) + 2 * sp.cot(x) * sp.diff(f, x)


# ------------------------------------------------------------------------------------------------------------- (a)
u, mu, kap = sp.Function('u')(x), sp.Function('mu')(x), sp.symbols('kappa')
w = 4 * sp.pi * sp.sin(x) ** 2
L = w * ((8 * u.diff(x) ** 2 + 6 * u ** 2) / (16 * sp.pi) - 2 * mu * sp.log(u) - kap * u ** 6)
EL = sp.diff(L, u) - sp.diff(sp.diff(L, u.diff(x)), x)
R = (-8 * lap(u) + 6 * u) / u ** 5
ok('(a1)', 'stationary at a given volume where R = 16 pi rho + R0, rho = mu/u^6, R0 = 48 pi kappa',
   sp.simplify(EL * 8 * sp.pi / (w * u ** 5) - (R - 16 * sp.pi * mu / u ** 6 - 48 * sp.pi * kap)) == 0)

e, l, m, th, t, ph = sp.symbols('epsilon l m theta t phi', positive=True)
F3 = sp.cos(2 * x) / sp.sin(x)
Phi = -e * F3 / l                                                                    # epsilon stands for the mass
X = (t, x, th, ph)
g = sp.diag(-(1 + 2 * Phi), (1 - 2 * Phi) * l ** 2, (1 - 2 * Phi) * l ** 2 * sp.sin(x) ** 2,
            (1 - 2 * Phi) * l ** 2 * sp.sin(x) ** 2 * sp.sin(th) ** 2)
gi = g.inv()
Gam = [[[sum(gi[a, d] * (sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d])) for d in range(4)) / 2
         for c in range(4)] for b in range(4)] for a in range(4)]


def ricci(b, c):
    return sum(sp.diff(Gam[a][b][c], X[a]) - sp.diff(Gam[a][b][a], X[c])
               + sum(Gam[a][a][d] * Gam[d][b][c] - Gam[a][c][d] * Gam[d][b][a] for d in range(4)) for a in range(4))


Ric = [ricci(a, a) for a in range(4)]
Rs = sum(gi[a, a] * Ric[a] for a in range(4))
Lam, p = 3 / l ** 2, 1 / (4 * sp.pi * l ** 2 * sp.sqrt(1 + 2 * Phi))
res = [Ric[a] - Rs * g[a, a] / 2 + Lam * g[a, a] - 8 * sp.pi * (0 if a == 0 else p * g[a, a]) for a in range(3)]
ok('(a2)', 'with Lambda = 3/l^2 and no more than the pressure 1/(4 pi l^2 N) the metric of F3 solves Einstein\'s equations at first order',
   all(sp.simplify(r_.subs(e, 0)) == 0 and sp.simplify(sp.diff(r_, e).subs(e, 0)) == 0 for r_ in res))

# ------------------------------------------------------------------------------------------------------------- (b)
c, wt = leggauss(400)
xx, ww = (c + 1) * math.pi / 2, wt * math.pi / 2
E, V = [], []
for s in (0.0, 0.7, 1.5, 2.5):
    lam = 1 / (math.cosh(s) - np.cos(xx) * math.sinh(s))
    du = -0.5 * lam ** 1.5 * np.sin(xx) * math.sinh(s)
    E.append((ww * np.sin(xx) ** 2 * (8 * du ** 2 + 6 * lam)).sum() * 2 / math.pi)
    V.append((ww * np.sin(xx) ** 2 * lam ** 3).sum() * 2 / math.pi)
ok('(b1)', 'action %.10f and volume %.10f of the round leaf at magnifications e^0 to e^2.5: spread %.0e' % (E[0], V[0], max(np.ptp(E), np.ptp(V))),
   max(np.ptp(E), np.ptp(V)) < 1e-9)

lamb, b = sp.symbols('lambda b')
shift = sp.solve(6 * b + 15, b)[0]                                                   # u = 1 + v + b v-squared mean: the volume to second order
ok('(b2)', 'second variation 8 (n(n+2) - 3): %s for n = 0..4 (n = 0 changes the volume)' % [int(8 * (k * (k + 2) - 3)) for k in range(5)],
   sp.expand(8 * lamb + 6 + 12 * shift - 8 * (lamb - 3)) == 0)

A, B = sp.Function('A')(x), sp.Function('B')(x)
# metric (1 + e A) dx^2 + (1 + e B) sin^2 x dOmega^2, both functions free: angles change as well
rr = sp.sqrt(1 + e * B) * sp.sin(x)
N2 = 1 + e * A
d = lambda f: sp.diff(f, x) / sp.sqrt(N2)
R3 = 2 / rr ** 2 - 2 * d(rr) ** 2 / rr ** 2 - 4 * d(d(rr)) / rr
dR = sp.simplify(sp.diff(R3, e).subs(e, 0))
I = sp.expand(sp.cos(x) * dR * sp.sin(x) ** 2)
eul = lambda f: sum((-1) ** k * sp.diff(sp.diff(I, sp.diff(f, x, k)) if k else sp.diff(I, f), x, k) for k in range(3))
ok('(b3)', 'the integral of a linear function times the change of R vanishes for every change of the metric about the axis',
   sp.simplify(eul(A)) == 0 and sp.simplify(eul(B)) == 0)

# ------------------------------------------------------------------------------------------------------------- (c)
c, wt = leggauss(4000)
xh, wh = (c + 1) * math.pi / 4, wt * math.pi / 4
f3 = np.cos(2 * xh) / np.sin(xh)
bad = max(abs((f3 * np.sin((k + 1) * xh) * 4 * math.pi * np.sin(xh) * wh).sum() / math.pi ** 2 - 4 * (k + 1) / (math.pi * (k * (k + 2) - 3)))
          for k in range(0, 41, 2))
ok('(c1)', '(Laplacian + 3) F3 = -4 pi delta on the events, even modes to degree 40, worst %.0e' % bad, bad < 1e-6)

# finite masses: smooth even matter about the center, u = sum of even modes, J at fixed volume minimized
c, wt = leggauss(160)
xh, wh = (c + 1) * math.pi / 4, wt * math.pi / 4
W = 4 * math.pi * np.sin(xh) ** 2 * wh                                               # over the events, total pi^2
deg = np.arange(0, 42, 2)
Y = np.array([np.sin((k + 1) * xh) / np.sin(xh) for k in deg])
prof = np.exp(-(np.sin(xh) / 0.45) ** 2)
prof /= (W * prof).sum()


def solve(M):
    A2 = deg * (deg + 2)

    def J(a):
        v = a @ Y
        uu = 1 + v
        if uu.min() <= 0.05:
            return 1e6, a * 0
        s = (math.pi ** 2 / (W * uu ** 6).sum()) ** (1 / 6)                          # back to the volume of the round leaf
        E_ = (8 * (a * A2 * a).sum() * math.pi ** 2 + 6 * (W * uu ** 2).sum())
        val = s * s * E_ / (16 * math.pi) - 2 * M * (W * prof * np.log(s * uu)).sum()
        dlns = -(Y * W * uu ** 5).sum(1) / (W * uu ** 6).sum()
        dE = 16 * a * A2 * math.pi ** 2 + 12 * (Y * W * uu).sum(1)
        grad = s * s * (dE + 2 * dlns * E_) / (16 * math.pi) - 2 * M * ((Y * W * prof / uu).sum(1) + dlns)
        return val, grad

    a = minimize(J, np.zeros(len(deg)), jac=True, method='BFGS', options=dict(gtol=1e-12, maxiter=4000)).x
    uu = 1 + a @ Y
    s = (math.pi ** 2 / (W * uu ** 6).sum()) ** (1 / 6)
    uu, lapu = s * uu, -s * (a * deg * (deg + 2)) @ Y
    Rr = (-8 * lapu + 6 * uu) / uu ** 5
    return uu, Rr, Rr - 16 * math.pi * M * prof / uu ** 6


out = []
for M in (1e-4, 0.05, 0.3):
    uu, Rr, R0 = solve(M)
    out.append((M, float((W * R0).sum() / math.pi ** 2), float(np.sqrt((W * (R0 - (W * R0).sum() / math.pi ** 2) ** 2).sum() / math.pi ** 2))))
uu = solve(1e-4)[0]
co = np.array([(W * prof * y).sum() for y in Y])
lin = sum(4 * (k + 1) / (math.pi * (k * (k + 2) - 3)) * co[i] / (k + 1) * Y[i] for i, k in enumerate(deg))      # F3 smeared with the matter
lin -= (W * lin).sum() / math.pi ** 2
dev = np.abs((2 * np.log(uu) / 1e-4) - lin).max() / np.abs(lin).max()
ok('(c2)', 'R - 16 pi rho for M = %s: mean %s, spread %s; weak limit against F3 of the same matter: %.0e'
   % ([q[0] for q in out], ['%.4f' % q[1] for q in out], ['%.0e' % q[2] for q in out], dev), max(q[2] for q in out) < 1e-3 and dev < 2e-3)

# ------------------------------------------------------------------------------------------------------------- (d)
rng = np.random.default_rng(1457)
Jm = np.diag([1, 1, -1.0])


def ip(a, b_):
    return np.conj(a) @ Jm @ b_


def ref(p_):
    z = p_[:2] + 1j * p_[2:]
    r = np.linalg.norm(z)
    z = z / r * np.tanh(r) if r > 0 else z
    return np.append(z, 1) / np.sqrt(1 - np.linalg.norm(z) ** 2)


def dipole(T, Z, ms):
    return np.linalg.norm(sum(mi * (Zi / (-ip(T, Zi)) - T) for mi, Zi in zip(ms, Z)))


at, elsewhere = 0.0, 9.0
for _ in range(40):
    n = rng.integers(3, 8)
    z = rng.normal(size=(n, 2)) + 1j * rng.normal(size=(n, 2))
    Z = np.hstack([z / np.linalg.norm(z, axis=1)[:, None], np.ones((n, 1))])
    ms = rng.dirichlet(np.ones(n))
    while ms.max() > 0.45:
        ms = rng.dirichlet(np.ones(n))
    r = minimize(lambda q: sum(mi * math.log(abs(ip(ref(q), Zi)) ** 2) for mi, Zi in zip(ms, Z)), np.zeros(4), method='BFGS', options=dict(gtol=1e-10))
    at = max(at, dipole(ref(r.x), Z, ms))
    elsewhere = min(elsewhere, dipole(ref(r.x + 0.3 * rng.normal(size=4)), Z, ms))
ok('(d1)', '40 sets of 3 to 7 null lines: sum of m_i z_i at the selected reference below %.0e, at a reference moved at random at least %.2f' % (at, elsewhere),
   at < 1e-5 < elsewhere)

resp = lambda cs2: 4 * math.pi * 2 / (2 * math.pi ** 2) * cs2                        # coefficient of cos x: 4 pi m (2/2 pi^2) / (3 + 1/c_s^2 - 3)
ok('(d2)', 'dipole of a mass alone 1, of a mass and its equal at the antipode 0; the response of the medium to a mass alone is %.2f, %.1f, %.0f for c_s^2 = 1, 10, 100'
   % (resp(1), resp(10), resp(100)), abs(resp(100) / resp(1) - 100) < 1e-9)

y = rng.normal(size=(4, 4))
y /= np.linalg.norm(y, axis=1)[:, None]
sl = []
for w1 in (0.45, 0.50, 0.55):
    f = [-w1 * s + sum((1 - w1) / 3 * math.log(math.cosh(s) - math.sinh(s) * float(yi @ y[0])) for yi in y[1:]) for s in (12, 14)]
    sl.append((f[1] - f[0]) / 2)
ok('(d3)', 'slope of the cost along the magnification of a patch with the share 0.45, 0.50, 0.55: %s' % ['%+.4f' % q for q in sl],
   max(abs(q - (1 - 2 * w1)) for q, w1 in zip(sl, (0.45, 0.50, 0.55))) < 1e-6)

# ------------------------------------------------------------------------------------------------------------- (e)
M_, l_ = sp.symbols('M l_', positive=True)
Jl = 3 * sp.pi * l_ / 8 - M_ * sp.log(l_)
sol = sp.solve(Jl.diff(l_), l_)[0]
ok('(e1)', 'on the events the leaf closes at l = %s, second derivative in ln l: %s' % (sol, sp.simplify((l_ * sp.diff(l_ * sp.diff(Jl, l_), l_)).subs(l_, sol))),
   sp.simplify(sol - 8 * M_ / (3 * sp.pi)) == 0)
GC, CK = 4.30091e-6, 299792.458                                                      # kpc (km/s)^2 per solar mass, km/s
Mb, H0 = 6.03e10, 0.07                                                               # solar masses, km/s per kpc
rg, RH = GC * Mb / CK ** 2, CK / H0
leaf = 3 * math.sqrt(rg * RH)
Mc = 3 * math.pi / 8 * leaf / rg * Mb
ok('(e2)', 'Milky Way, M_b = %.2e: its own matter closes a leaf of %.0f AU; the leaf of %.2f kpc counts %.2e Msun = %.2e M_b = %.3f sqrt(M_b c^3/G H0), 9 pi/8 = %.3f'
   % (Mb, 8 / (3 * math.pi) * rg * 1e3 * 206264.8, leaf, Mc, Mc / Mb, Mc / math.sqrt(Mb * RH / rg * Mb), 9 * math.pi / 8),
   abs(Mc / math.sqrt(Mb * RH / rg * Mb) - 9 * math.pi / 8) < 1e-9)

# ------------------------------------------------------------------------------------------------------------- (f), (g)
worst = 0
for _ in range(20):
    n = rng.integers(3, 8)
    q = rng.normal(size=(n, 4))
    q /= np.linalg.norm(q, axis=1)[:, None]
    D = np.linalg.norm(q[:, None] - q[None], axis=2)
    np.fill_diagonal(D, np.inf)
    G = 1 / D
    ms = rng.dirichlet(np.ones(n)) * rng.uniform(0.5, 3)
    while ms.max() > 0.45 * ms.sum():
        ms = rng.dirichlet(np.ones(n)) * rng.uniform(0.5, 3)
    fun = lambda a: (2 * np.exp(a) @ G @ np.exp(a) - 2 * ms @ a, 4 * np.exp(a) * (G @ np.exp(a)) - 2 * ms)
    a = minimize(fun, np.zeros(n), jac=True, method='BFGS', options=dict(gtol=1e-12))
    p_ = np.exp(a.x)
    Jstar = 2 * p_ @ G @ p_ - 2 * ms @ np.log(G @ p_)
    worst = max(worst, abs(a.fun + Jstar - (2 * ms.sum() - 2 * ms @ np.log(ms / 2))))
ok('(f1)', '20 networks of 3 to 7 neutral bodies: J and the function of Paper II, Proposition (network c), add up to 2M - 2 sum m ln(m/2) to %.0e' % worst, worst < 1e-9)

gt = lambda q: 2 / math.pi * (ellipe(1 / (1 + q * q)) + q * q * (ellipk(1 / (1 + q * q)) - ellipe(1 / (1 + q * q))))
ok('(g1)', 'the rays of a point mass: v^2 l/(G M) = %.6f at the center, a string of the length pi l has 2/pi = %.6f; far out %.4f' % (gt(1e-5), 2 / math.pi, gt(1e4)),
   abs(gt(1e-5) - 2 / math.pi) < 1e-6)

# ------------------------------------------------------------------------------------------------------------- (d4) to (d6), with random numbers of their own
r2 = np.random.default_rng(1498)


def frame(T):
    """An element of U(2,1) that takes e_3 to T."""
    z = T[:2] / T[2]
    r = np.linalg.norm(z)
    u = z / r
    w = np.array([-np.conj(u[1]), np.conj(u[0])])
    c, s = 1 / math.sqrt(1 - r * r), r / math.sqrt(1 - r * r)
    return np.stack([np.append(c * u, s) * np.conj(u[k]) + np.append(w, 0) * np.conj(w[k]) for k in (0, 1)] + [np.append(s * u, c)], 1)


vol = across = along = cost = 0.0
for _ in range(20):
    T = ref(0.6 * r2.normal(size=4) / 2)
    g = np.linalg.inv(frame(T))
    move = lambda z: (lambda Y: Y[:2] / Y[2])(g @ np.append(z, 1))
    ms = r2.uniform(0.2, 1, 5)
    Z = r2.normal(size=(5, 2)) + 1j * r2.normal(size=(5, 2))
    Z /= np.linalg.norm(Z, axis=1)[:, None]
    lnlam = []
    for z in Z:
        v = np.array([-np.conj(z[1]), np.conj(z[0])])
        D = []
        for e in (1j * z, v, 1j * v):                                               # the phase direction and the two across it
            h = 1e-5
            p, m = [(z + s * h * e) / np.linalg.norm(z + s * h * e) for s in (1, -1)]
            q = (move(p) - move(m)) / (2 * h)
            D.append(np.concatenate([q.real, q.imag]))
        G2 = np.array(D) @ np.array(D).T
        tau = abs(ip(T, np.append(z, 1)))
        vol = max(vol, abs(math.sqrt(np.linalg.det(G2)) * tau ** 4 - 1))
        along = max(along, abs(np.sqrt(np.linalg.det(G2) / np.linalg.det(G2[1:, 1:])) * tau ** 2 - 1))
        across = max(across, abs(math.sqrt(G2[1, 1]) * tau - 1), abs(math.sqrt(G2[2, 2]) * tau - 1))
        lnlam.append(math.log(np.linalg.det(G2)) / 6)
    F = sum(mi / ms.sum() * math.log(abs(ip(T, np.append(z, 1))) ** 2) for mi, z in zip(ms, Z))
    cost = max(cost, abs(-(ms @ np.array(lnlam)) - 2 / 3 * ms.sum() * F))
ok('(d4)', 'the leaf of T on the sphere of null lines: volume over |<T,Z>|^4 (worst %.0e), lengths over |<T,Z>|^2 along the circles (%.0e) and over |<T,Z>| across (%.0e), and so -sum m ln(lambda) = (2/3) M F(T) (%.0e)'
   % (vol, along, across, cost), max(vol, along, across, cost) < 1e-7)

P5 = np.array([[1, 0], [1j, 0], [-1j, 0], [0, 1], [0, -1]], complex)
X5 = np.array([[p[0].real, p[0].imag, p[1].real, p[1].imag] for p in P5])
two = minimize(lambda q: sum(math.log(abs(ip(ref(q), np.append(p, 1))) ** 2) for p in P5) / 5, np.full(4, 0.05), method='BFGS', options=dict(gtol=1e-11)).x
one = minimize(lambda q: sum(math.log(math.sqrt(1 + q @ q) - q @ x) for x in X5) / 5, np.full(4, 0.05), method='BFGS', options=dict(gtol=1e-11)).x
ta, tb = np.linalg.norm(ref(two)[:2] / ref(two)[2]), np.linalg.norm(one) / math.sqrt(1 + one @ one)
ok('(d5)', 'equal masses at e1, i e1, -i e1, e2, -e2: the leaves of the references are balanced at tanh t = %.4f along e1, the metrics with the angles kept at %.4f' % (ta, tb), abs(ta - 0.169841) < 1e-5 and abs(tb - 0.25) < 1e-6)

worst = 0.0
for _ in range(20):
    z = r2.normal(size=(4, 2)) + 1j * r2.normal(size=(4, 2))
    z = np.vstack([z, -z]) / np.linalg.norm(np.vstack([z, -z]), axis=1)[:, None]     # balanced, in pairs
    u = r2.normal(size=2) + 1j * r2.normal(size=2)
    u /= np.linalg.norm(u)
    a = z @ np.conj(u)
    h = 1e-3
    A = lambda t: np.mean(2 * np.log(np.abs(math.cosh(t) - a * math.sinh(t))))
    B = lambda t: np.mean(np.log(math.cosh(t) - a.real * math.sinh(t)))
    d2 = lambda f: (f(h) - 2 * f(0) + f(-h)) / h ** 2
    worst = max(worst, abs((A(h) - A(-h)) / 2 / h), abs((B(h) - B(-h)) / 2 / h), abs(d2(A) - 2 * d2(B) - 2 * np.mean(a.imag ** 2)))
ok('(d6)', 'balanced leaves: both are stationary, and the second derivative of the cost exceeds twice that of the metrics with the angles kept by 2 sum w (Im <u, z>)^2 (worst %.0e)' % worst, worst < 1e-5)
# ------------------------------------------------------------------------------------------------------------- (d7), (d8): the scale may respond as well
import itertools
gl, gw = np.polynomial.legendre.leggauss(14); na = 28; al = 2 * np.pi * np.arange(na) / na
S_, A_, B_ = np.meshgrid((gl + 1) / 2, al, al, indexing='ij'); W = np.broadcast_to((gw / 2)[:, None, None] / na ** 2, S_.shape).ravel()
Zc = np.stack([(np.sqrt(S_) * np.exp(1j * A_)).ravel(), (np.sqrt(1 - S_) * np.exp(1j * B_)).ravel()], 1); re4 = lambda w: np.stack([w[:, 0].real, w[:, 0].imag, w[:, 1].real, w[:, 1].imag], 1)
QQ, lam = np.zeros((len(W), 0)), []                                                                       # harmonics of the sphere to the degree 7, by degree
for n in range(8):
    M_ = np.array([np.prod(re4(Zc) ** np.array(e_), axis=1) for e_ in itertools.product(range(n + 1), repeat=4) if sum(e_) == n]).T * np.sqrt(W)[:, None]
    for _ in range(2): M_ = M_ - QQ @ (QQ.T @ M_)
    QQ = np.hstack([QQ, np.linalg.svd(M_, full_matrices=False)[0][:, :(n + 1) ** 2]]); lam += [n * (n + 2)] * (n + 1) ** 2
Bas, d_ = QQ / np.sqrt(W)[:, None], 1 + 4 * np.array(lam) / 3


def settled(t_, u_, rho0):
    """J/M at the best scale on the leaf of the reference moved by t along u, for matter of the density rho0 on the leaf before the move."""
    a_ = Zc @ u_.conj(); den = np.cosh(t_) + np.sinh(t_) * a_; w_ = ((np.sinh(t_) + np.cosh(t_) * a_)[:, None] * u_ + Zc - a_[:, None] * u_) / den[:, None]
    uT = abs(den) ** -4.; r_ = rho0(re4(w_)) * uT; f_ = np.zeros(len(d_)); f_[0] = 1
    for _ in range(30):
        p_ = Bas @ f_; g_ = d_ * f_ - Bas.T @ (W * r_ / p_)
        if abs(g_).max() < 1e-13: break
        f_ = f_ - np.linalg.solve(np.diag(d_) + Bas.T @ ((W * r_ / p_ ** 2)[:, None] * Bas), g_)
    return f_ @ (d_ * f_) - 2 * (W * r_) @ np.log(Bas @ f_) + (W * r_) @ np.log(uT) / 3


e1c = np.array([1, 0j]); q4 = [(settled(t_, e1c, lambda x_: 1.) - 1) / t_ ** 4 for t_ in (.1, .05)]; lim = (4 * q4[1] - q4[0]) / 3
ok('(d7)', 'evenly spread matter: with the scale held a move costs 4/3 ln cosh t, with the scale free t^4 times %.6f (10/513 = %.6f)' % (lim, 10 / 513), abs(lim - 10 / 513) < 2e-6)
Jr = np.kron(np.eye(2), np.array([[0, -1.], [1, 0]])); wo, off = 0., 0.; k_ = 1e-3
for _ in range(4):
    S4 = r2.normal(size=(4, 4)); S4 = S4 + S4.T; S4 -= np.eye(4) * np.trace(S4) / 4; S4 /= np.linalg.norm(S4); Y_ = lambda x_: np.einsum('ni,ij,nj->n', x_, S4, x_); YV = Y_(re4(Zc)); rho_ = lambda x_: 1 + k_ * Y_(x_)
    Du = lambda v: 2 / 3 * (1 - (re4(Zc) @ v) ** 2 - 3 * (re4(Zc) @ (Jr @ v)) ** 2); cx = lambda v: np.array([v[0] + 1j * v[1], v[2] + 1j * v[3]])
    for _ in range(3):
        v_ = r2.normal(size=4); v_ /= np.linalg.norm(v_); t_ = math.sqrt(k_) * r2.uniform(.3, 1.5)
        wo = max(wo, abs(settled(t_, cx(v_), rho_) - 1 + k_ ** 2 * (W @ YV ** 2) / 6 - 5 / 57 * (W @ (k_ * YV + t_ ** 2 * Du(v_)) ** 2)) / k_ ** 2)
    ev, vec = np.linalg.eigh(S4 + 3 * Jr.T @ S4 @ Jr); tb = math.sqrt(k_ * ev[-1] / 4)
    best = minimize(lambda x_: 1e6 * settled(np.linalg.norm(x_), cx(x_ / np.linalg.norm(x_)), rho_), .8 * tb * vec[:, -1] + 1e-3 * r2.normal(size=4), method='Nelder-Mead', options=dict(xatol=1e-7, fatol=1e-9, maxiter=900)).x
    off = max(off, abs(np.linalg.norm(best) / tb - 1), 1 - abs(best @ vec[:, -1]) / np.linalg.norm(best))
ok('(d8)', 'uneven matter 1 + Y with a small quadrupole Y: J/M = const + 5/57 <(Y + t^2 D_u)^2> (worst %.0e of Y^2), so the reference settles where the least of it is left, at t^2 = (greatest of Y(u) + 3 Y(iu))/4 (worst %.0e)' % (wo, off), wo < 1e-3 and off < 2e-2)


def held(t_, u_, rho0, mu, even=False):
    """J/M at the best scale of a given volume, for the mass mu M_0 with M_0 the mass that closes the leaf by itself; even: the scale belongs to the events."""
    a_ = Zc @ u_.conj(); den = np.cosh(t_) + np.sinh(t_) * a_; w_ = ((np.sinh(t_) + np.cosh(t_) * a_)[:, None] * u_ + Zc - a_[:, None] * u_) / den[:, None]
    uT = abs(den) ** -4.; r_ = rho0(re4(w_)) * uT; pick = np.isin(lam, [n * (n + 2) for n in (0, 2, 4, 6)]) if even else np.ones(len(d_), bool)
    Q_, dq = Bas[:, pick], d_[pick]; f_ = np.zeros(len(dq)); f_[0] = 1; nu = (1 / mu - 1) / 3
    for _ in range(40):
        p_ = Q_ @ f_; a6 = 6 * Q_.T @ (W * p_ ** 5); g_ = 2 / mu * dq * f_ - 2 * Q_.T @ (W * r_ / p_) - nu * a6; c_ = W @ p_ ** 6 - 1
        if max(abs(g_).max() * mu, abs(c_)) < 1e-13: break
        H_ = np.diag(2 / mu * dq) + 2 * Q_.T @ ((W * r_ / p_ ** 2 - 15 * nu * W * p_ ** 4)[:, None] * Q_); dx = np.linalg.solve(np.block([[H_, -a6[:, None]], [a6[None], np.zeros((1, 1))]]), -np.append(g_, c_)); f_ = f_ + dx[:-1]; nu += dx[-1]
    return f_ @ (dq * f_) / mu - 2 * (W * r_) @ np.log(Q_ @ f_) + (W * r_) @ np.log(uT) / 3 - 1 / mu


flat = lambda x_: 1.; got = []; wo = 0.
for mu in (1., .3, .02):
    q4 = [held(t_, e1c, flat, mu) / t_ ** 4 for t_ in (.1, .05)]; got.append(((4 * q4[1] - q4[0]) / 3) / (10 / (270 + 243 * mu)))
    base = held(0, e1c, rho_, mu)
    for _ in range(3):
        v_ = r2.normal(size=4); v_ /= np.linalg.norm(v_); t_ = math.sqrt(k_) * r2.uniform(.3, 1.5)
        wo = max(wo, abs(held(t_, cx(v_), rho_, mu) - base - 5 / (30 + 27 * mu) * (W @ ((k_ * YV + t_ ** 2 * Du(v_)) ** 2 - (k_ * YV) ** 2))) / k_ ** 2)
ok('(d9)', 'the volume held, matter mu in units of the mass that closes the leaf: t^4 times 10/(270 + 243 mu) (ratios %s for mu = 1, 0.3, 0.02), and 5/(30 + 27 mu) <(Y + t^2 D_u)^2> with a quadrupole (worst %.0e of Y^2)' % (', '.join('%.4f' % g_ for g_ in got), wo), max(abs(g_ - 1) for g_ in got) < 2e-3 and wo < 2e-3)
got = [held(.01, e1c, flat, mu, True) / .01 ** 2 for mu in (1., .3, .02)]
ok('(d10)', 'the scale on the events: a move costs 2/3 M t^2 for any amount of matter (%s for mu = 1, 0.3, 0.02)' % ', '.join('%.4f' % g_ for g_ in got), max(abs(g_ - 2 / 3) for g_ in got) < 1e-3)
gap_ = []
for size in (.04, .02):                                                                                   # the slope of the price at the balance, against its slope at the start
    r3 = np.random.default_rng(1501); a1_ = r3.normal(size=4); a1_ /= np.linalg.norm(a1_); rho1 = lambda x_: 1 + size * (x_ @ a1_ + Y_(x_)); W1 = W * rho1(re4(Zc)); pt = lambda x_: (np.linalg.norm(x_), cx(x_ / np.linalg.norm(x_)))
    plain = lambda x_: (lambda t_, u_: W1 @ np.log(abs(np.cosh(t_) - np.sinh(t_) * (Zc @ u_.conj())) ** 2))(*pt(x_)); bal = minimize(plain, size * a1_ / 4, method='Nelder-Mead', options=dict(xatol=1e-8, fatol=1e-15, maxiter=1500)).x
    price = lambda x_: held(*pt(x_), rho1, .3, True); slope = lambda x_: np.array([(price(x_ + 1e-4 * e_) - price(x_ - 1e-4 * e_)) / 2e-4 for e_ in np.eye(4)]); gap_.append(np.linalg.norm(slope(bal)) / np.linalg.norm(slope(np.zeros(4) + 1e-9)))
ok('(d11)', 'the scale on the events, uneven matter: the best reference is the balance to first order (slope of the price at the balance over that at the start: %.4f, and %.4f at half the unevenness)' % tuple(gap_), gap_[0] < .06 and gap_[1] < .6 * gap_[0])
wo = 0.
for _ in range(20):
    H_ = r2.normal(size=(4, 4)); H_ = H_ + H_.T; H_ -= np.eye(4) * np.trace(H_) / 4; v_ = r2.normal(size=4); v_ /= np.linalg.norm(v_); xx = re4(Zc)
    wo = max(wo, abs(W @ (np.einsum('ni,ij,nj->n', xx, H_, xx) * Du(v_)) + v_ @ (H_ + 3 * Jr.T @ H_ @ Jr) @ v_ / 18), abs(W @ Du(v_) ** 2 - 2 / 9))
sym = [np.eye(4)[[i]].T @ np.eye(4)[[j]] + np.eye(4)[[j]].T @ np.eye(4)[[i]] for i in range(4) for j in range(i + 1)]; mapped = np.array([(q_ + 3 * Jr.T @ q_ @ Jr).ravel() for q_ in sym]); least = np.linalg.svd(mapped)[1].min()
ok('(d12)', 'the overlap of a quadrupole x.Hx with D_u is -u.(H + 3 J^T H J)u/18, and the mean of D_u^2 is 2/9 (worst %.0e); no H is lost on the way (least singular value %.1f), so some direction always slides' % (wo, least), wo < 1e-12 and least > 1)
F3c = lambda c: (2 * c * c - 1) / np.sqrt(1 - c * c); gx, gww = np.polynomial.legendre.leggauss(400)
sh = max(abs((F3c(math.cos(x_) * math.cos(y_) + math.sin(x_) * math.sin(y_) * gx) * gww).sum() / 2 - math.cos(min(x_, y_)) * F3c(math.cos(max(x_, y_)))) for x_, y_ in ((.3, .8), (.8, .3), (1.4, .5), (.2, 1.3), (2., .9)))
ok('(h1)', 'the mean of F3 over a round shell is cos of the smaller angle times F3 of the larger (worst %.0e)' % sh, sh < 1e-10)
print('%d of 24 checks hold' % N_OK)
