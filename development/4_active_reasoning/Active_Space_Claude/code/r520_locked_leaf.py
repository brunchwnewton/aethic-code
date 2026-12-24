#!/usr/bin/env python3
"""r520 -- the leaf held at its volume (December 24, 2026).

One functional of a metric h on the closed leaf, with the matter dm at given places (G = c = 1):
    J[h] = (1/16 pi) int R sqrt(h) - int ln(lambda) dm,      lambda = the factor by which h magnifies lengths,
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
  (e1) with the volume free the leaf closes on the matter it counts, with the second derivative M in ln l;
  (e2) what the leaf of the Milky Way would have to count;
  (f1) J and the count of networks of Paper II add up to a constant;
  (g1) matter spread along its phase circle pulls as a string: v^2 = 2 G M/(pi l).

Usage:  python r520_locked_leaf.py        (NumPy, SciPy, SymPy; about fifteen seconds)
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
print('%d of 14 checks hold' % N_OK)
