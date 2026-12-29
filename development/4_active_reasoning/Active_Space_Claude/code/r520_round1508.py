#!/usr/bin/env python3
"""r520_round1508.py -- checks for round R1508 (December 29, 2026); two of them made strict in R1509.

Paper I, Subsection 6.3: the uniqueness of the comparison of three events, the journey it does not see,
and the proper time from the turns of one step over all axes of the common phase.  Paper II: which
unitary changes of three records keep them null, the counts of Weinberg's angle, the first response to a
move of the reference.  The held paper, Section 9: the product of three comparisons.  Paper IV, Subsection
1.1: the pressure, and what sizes and parallaxes would be if rods and light kept to gravity's ruler.

The journey out and back, the four-angle argument, the tangent identity, the null-norm example, the
first response and the parallax comparison are ChatGPT's (its review of R1507); they are checked anew here.
Needs Python with NumPy and SymPy.
"""
import math
from fractions import Fraction as Fr
from math import comb
import numpy as np, sympy as sp
rng = np.random.default_rng(1508); n_ok = n_all = 0
def check(name, ok, note=''):
    global n_ok, n_all
    n_all += 1; n_ok += bool(ok); print(('PASS  ' if ok else 'FAIL  ') + name + (('  [' + note + ']') if note else ''))
sig = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)
dot = lambda v: np.tensordot(v, sig, 1)
def sph(): v = rng.normal(size=3); return v / np.linalg.norm(v)
def su2(): v = rng.normal(size=4); v /= np.linalg.norm(v); return v[0] * np.eye(2) + 1j * dot(v[1:])
def turn(e, a): return math.cos(a) * np.eye(2) + 1j * math.sin(a) * dot(e)
def pair(A, B, n):                 # <Z_A, Z_B> of the active space whose common phase turns q about the axis n on the right
    v = np.linalg.eigh(dot(n))[1][:, 1]; return np.vdot(A[0] @ v, B[0] @ v) - np.exp(1j * (A[1] - B[1]))
Th = lambda A, B, n: np.angle(-1j * pair(A, B, n))
def bend(A, B, C, n): P = pair(A, B, n) * pair(B, C, n) * pair(C, A, n); return math.atan2(max(-P.real, 0.), P.imag)

print('A. Three events and the journey that they do not see')
def b3(x, y, z): J = np.diag([1, 1, -1]); f = lambda a, c: a.conj() @ J @ c; P = f(x, y) * f(y, z) * f(z, x); return math.atan2(max(-P.real, 0.), P.imag)
e = 0
for _ in range(200):
    x, y = rng.dirichlet([2, 2, 2])[:2] * math.pi; Z = lambda t: np.array([np.exp(1j * t), 0, 1]); o = np.array([0, 1., 1.])
    e = max(e, *np.abs(np.array([b3(Z(0), Z(2*x), Z(2*x+2*y)), b3(Z(0), Z(2*x), o), b3(Z(2*x), Z(2*x+2*y), o), b3(Z(0), Z(2*x+2*y), o)]) - [0, x, y, x + y]))
check('three events in order on a chain and one off it have the four angles 0, x, y, x+y, so H(0)+H(x+y)=H(x)+H(y)', e < 1e-12, '%.0e' % e)
q = su2(); ax = sph(); E = [(q, 0.), (q @ turn(ax, .3), .5), (q, 1.)]; per = np.cross(ax, sph()); per /= np.linalg.norm(per)
check('out and back at 0.6 c along the circle of the common phase: the angle is zero, as for a wait', bend(*E, ax) < 1e-12 and bend(*E, -ax) < 1e-12)
check('about an axis across the journey the angle is not zero', bend(*E, per) > .1, '%.4f' % bend(*E, per))
A = (q, 0.); B = (q @ turn(ax, .4), .4)
check('two events of a ray of light along the common phase are one null line: their pairing vanishes for this axis; for the opposite axis and for one across it does not', abs(pair(A, B, -ax)) < 1e-12 and abs(pair(A, B, ax)) > .1 and abs(pair(A, B, per)) > .1, '%.0e, %.2f, %.2f' % (abs(pair(A, B, -ax)), abs(pair(A, B, ax)), abs(pair(A, B, per))))

print('B. The proper time from the turns of one step')
e = np.zeros(5)
for _ in range(3000):
    chi = rng.uniform(.01, 1.5); be = rng.uniform(chi + 1e-3, math.pi - chi - 1e-3); d = sph(); q = su2(); t0 = rng.uniform(0, 6)
    A, B = (q, t0), (q @ turn(d, chi), t0 + be); n = sph(); t = Th(A, B, n); tp, tm = Th(A, B, d), Th(A, B, -d); l = math.sqrt(be**2 - chi**2)
    e[0] = max(e[0], abs(math.cos(t) * (math.cos(chi) - math.cos(be)) + math.sin(t) * (math.sin(be) + math.sin(chi) * (n @ d))))
    e[1] = max(e[1], abs(-2 * tp - (be - chi)), abs(-2 * tm - (be + chi)))
    e[2] = max(e[2], tm - t, t - tp)
    e[3] = max(e[3], abs(4 * tp * tm - l * l))
    m = rng.uniform(.2, 3); k = .5 * m * math.sqrt(tm / tp); S = lambda k: 2 * k * tp + m * m * tm / (2 * k)
    e[4] = max(e[4], abs(S(k) + m * l), S(k * 1.01) - S(k), S(k * .99) - S(k))
check('-cot Theta_n = (sin b + sin c n.e)/(cos c - cos b): linear in the axis', e[0] < 1e-12, '%.0e' % e[0])
check('-2 Theta is b - c for the axis along the step and b + c against it, and lies between for all others', e[1] < 1e-12 and e[2] < 1e-12, '%.0e' % max(e[1:3]))
check('the square of the proper time is the product of the smallest and the largest: l^2 = 4 Theta_e Theta_{-e}', e[3] < 1e-12, '%.0e, for every step with c < b < pi - c' % e[3])
check('the largest value over k of 2k Theta_e + m^2 Theta_{-e}/2k is -m l', e[4] < 1e-12, '%.0e' % e[4])
ax = sph(); q = su2(); E = [(q, 0.), (q @ turn(ax, .3), .5), (q, 1.)]
L = lambda A, B, d: 2 * math.sqrt(Th(A, B, d) * Th(A, B, -d))
check('the journey out and back: 0.4 + 0.4 against 1 for the wait', abs(L(E[0], E[1], ax) - .4) < 1e-12 and abs(L(E[1], E[2], ax) - .4) < 1e-12 and abs(L(E[0], E[2], ax) - 1) < 1e-12)
c, t, w = sp.symbols('c t w'); check('the mean of z^dagger w over the axes is cos c, what the marker of Section 7 leaves at s = 0', sp.simplify(sp.integrate((sp.cos(c) + sp.I * sp.sin(c) * w) / 2, (w, -1, 1)) - sp.cos(c)) == 0)
e = [0, 0]
for _ in range(500):
    p = rng.normal(size=(2, 3)); tau = rng.uniform(.2, 2, 2); tt = np.sqrt(tau**2 + (p * p).sum(1)); n = sph(); u = tt + p @ n; y = (p - np.outer(p @ n, n)) / u[:, None]; h = tau / u
    D2 = tt.sum()**2 - (p.sum(0)**2).sum(); bt = u.prod() / (2 * u.sum()) * ((y[0] - y[1])**2).sum()
    e[0] = max(e[0], abs(D2 - tau.sum()**2 - 2 * u.sum() * bt - u.prod() * (h[0] - h[1])**2))
    e[1] = max(e[1], abs((tt.prod() - p[0] @ p[1]) / tau.prod() - 1 - (((y[0] - y[1])**2).sum() + (h[0] - h[1])**2) / (2 * h.prod())))
check('flat steps: tau_T^2 - (tau_1+tau_2)^2 = 2 u_T b + u_1 u_2 (h_1-h_2)^2, with (y,h) the half space of velocities', max(e) < 1e-10, '%.0e' % max(e))

print('C. Three names')
th = 2 * math.pi * np.arange(3) / 3; W = np.vstack((np.cos(th), np.sin(th), np.ones(3))) / math.sqrt(3); J = np.diag([1., 1, -1])
V = np.array([[1, 1, 0], [-1, 1, 0], [0, 0, math.sqrt(2)]]) / math.sqrt(2); W2 = W @ V.T
check('a change that mixes the names keeps the mean and not each record null', np.allclose(W @ W.T, W2 @ W2.T) and np.allclose(np.diag(W.T @ J @ W), 0) and np.allclose(np.diag(W2.T @ J @ W2), [-.5, .5, 0]))
def cnt(lv, r=lambda k: Fr(1)): return sum(r(k) * comb(3, k) * Fr(1, 2) for k in lv) / sum(r(k) * comb(3, k) * 2 * (Fr(k, 3)**2 + (Fr(k, 3) - 1)**2) for k in lv)
check('the count of Weinberg\'s angle: 1/4 over the states without a name (levels 0 and 3), 3/8 over all levels', (cnt([0, 3]), cnt(range(4))) == (Fr(1, 4), Fr(3, 8)))
check('quarks counted with the weight r: (1+3r)/(4+20r/3), which grows with r', all(cnt([0, 2], lambda k: Fr(1) if k == 0 else r) == (1 + 3 * r) / (4 + Fr(20, 3) * r) for r in (Fr(0), Fr(1, 7), Fr(1), Fr(5))))
a = rng.normal(size=(200000, 4)); a /= np.linalg.norm(a, axis=1)[:, None]; u = a[:, :2] + 1j * a[:, 2:]; m = np.array([.3 - .2j, .5 + .7j]); s = 2 * (u.conj() @ m).real
check('the first response of <p,Xp> to a move of the reference has the mean square |m|^2 over the moves', abs((s**2).mean() / np.vdot(m, m).real - 1) < 1e-2, '%.4f' % ((s**2).mean() / np.vdot(m, m).real))

print('D. The order of three groups')
def rec(): v = rng.normal(size=(5, 4)); z = v[:, :2] + 1j * v[:, 2:]; z /= np.linalg.norm(z, axis=1)[:, None]; w = rng.dirichlet(np.ones(5)); Z = np.c_[z, np.ones(5)]; return np.einsum('i,ij,ik->jk', w, Z, Z.conj()) @ J
def tri(Ys, order):
    lam, Q = np.linalg.eig(sum(Ys)); Qi = np.linalg.inv(Q); o = np.argsort(lam.real); P = [np.outer(Q[:, i], Qi[i]) for i in o]
    K = lambda i, j: sum(np.trace(P[i] @ Ys[a] @ P[j] @ Ys[b]) for a, b in order); return K(0, 1) * K(1, 2) * K(2, 0)
e2 = 0; r3 = []; e3 = 0
for _ in range(60):
    Y = [rec(), rec()]; p = tri(Y, [(0, 1)]); e2 = max(e2, abs(p.imag) / abs(p)); Y = [rec() for _ in range(3)]
    f, g = tri(Y, [(0, 1), (1, 2), (2, 0)]), tri(Y, [(1, 0), (2, 1), (0, 2)]); e3 = max(e3, abs(f - g.conjugate()) / abs(f)); r3.append(abs(f.imag) / abs(f))
check('the product K12 K23 K31, which no phase of a slot changes: real for two groups, conjugate under the reverse order for three', e2 < 1e-9 and e3 < 1e-9 and max(r3) > .1, 'imaginary share for three up to %.2f' % max(r3))

print('E. Gravity\'s ruler and rods')
K_, La, G_ = sp.symbols('K Lambda G', positive=True); p_ = (La - K_) / (8 * sp.pi * G_); r_ = (3 * K_ - La) / (8 * sp.pi * G_)
check('the space at rest: no matter gives Lambda = 3K, and the other equations the pressure Lambda/12 pi G', sp.solve(r_, La) == [3 * K_] and sp.simplify(r_.subs(La, 3 * K_)) == 0 and sp.simplify(p_.subs(K_, La / 3) - La / (12 * sp.pi * G_)) == 0)
rhoL = La / (8 * sp.pi * G_); check('the constant and this pressure together: rho + 3p = 0', sp.simplify(rhoL + 3 * (-rhoL) + 3 * La / (12 * sp.pi * G_)) == 0)
kpc = 3.0857e19; Lam = 1.2e-41 * kpc**2; cap = math.sqrt(3 / Lam); K = Lam / 3
par = lambda D, K: 1000 * math.sqrt(1 / D**2 - K)
print('      Lambda = %.4f per kpc^2 (Paper IV): largest distance by size %.1f kpc; leaf with K = 0.0023: %.1f kpc' % (Lam, cap, 1 / math.sqrt(.0023)))
check('the Large Magellanic Cloud at 49.59 kpc by the size of its stars is beyond that', 49.59 - 5 * .55 > 2 * 1 / math.sqrt(.0023))
print('      the center at 8.275 kpc by an orbit: parallax flat %.1f, on the leaf %.1f (K = 0.0023) and %.1f (Lambda above) microarcseconds; measured 117 +- 17' % (par(8.275, 0), par(8.275, .0023), par(8.275, K)))
check('the measured parallax of the center allows both', all(abs(par(8.275, k) - 117) < 17 for k in (0, .0023, K)))
print('%d of %d checks passed' % (n_ok, n_all))
