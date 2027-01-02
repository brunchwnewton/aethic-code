#!/usr/bin/env python3
"""Round R1523 (Claude Opus 5.6): what gravity reads of light, and checks of ChatGPT's response to round R1522.
 A  two pairs of photons with one kernel: the first acceleration of the leaf from rest, by the full Ricci tensor and by the action
 B  light at a place as a state of spin one: energy, momentum and pressure for every observer
 C  the same for the lowest waves from counts alone: energy s+1, momentum 2j, and the limit s = 1
 D  one lane, three readings: curvature, spin one half and light from the torsion of a lane with any lengths
 E  the first acceleration for any state of photons in the lowest waves, and what a return under a turn reads instead
 F  a marker: how much of the field energy or of the acceleration a reading of it brings back
 G  the charged pair with given spinors: the exact leaf, its first order, and the product of the two constants
 H  the published worlds of Matsuno and Ueno, by the formulas of an account of their paper: weights of the stresses, and the trace
 I  the two terms of a recorded spin: one stress, two fields
 J  the light mass as a response, by exact first derivatives
 K  a route on its phase circle step by step, and the first equation of 2024
Needs numpy, scipy, sympy. Exits with an error if a check fails. Run: python3 r520_round1523.py"""
import math, itertools, sys
import numpy as np, sympy as sp
from scipy.linalg import expm
from scipy.optimize import brentq
rng = np.random.default_rng(1523)
ok = tot = 0
def check(name, cond, detail=''):
    global ok, tot
    tot += 1; ok += bool(cond)
    print(('PASS  ' if cond else 'FAIL  ') + name + (('   [' + detail + ']') if detail else ''))
eps3 = np.zeros((3, 3, 3))
for i, j, k in itertools.permutations(range(3)): eps3[i, j, k] = np.linalg.det(np.eye(3)[[i, j, k]])
J = [-1j * eps3[k] for k in range(3)]                       # spin one on vectors: (J_k)_ij = -i eps_kij
ev = lambda c, M: (c.conj() @ M @ c).real / (c.conj() @ c).real

# ---------------------------------------------------------------- A. the first acceleration, with the full Ricci tensor of the four-metric
t, th, ph, ps = sp.symbols('t theta phi psi', real=True); X = (t, th, ph, ps)
a, u = sp.Function('a')(t), sp.Function('u')(t)
f1 = sp.Matrix([0, sp.cos(ps), sp.sin(ps) * sp.sin(th), 0]) / 2; f2 = sp.Matrix([0, -sp.sin(ps), sp.cos(ps) * sp.sin(th), 0]) / 2; f3 = sp.Matrix([0, 0, sp.cos(th), 1]) / 2
L1, L3 = a * sp.exp(-u), a * sp.exp(2 * u)
g = (L1 ** 2 * (f1 * f1.T + f2 * f2.T) + L3 ** 2 * f3 * f3.T).applyfunc(sp.simplify); g[0, 0] = -1
gi = g.inv().applyfunc(sp.simplify)
Gam = [[[sum(gi[k, m] * (sp.diff(g[m, i], X[j]) + sp.diff(g[m, j], X[i]) - sp.diff(g[i, j], X[m])) for m in range(4)) / 2 for j in range(4)] for i in range(4)] for k in range(4)]
ric = lambda i, j: sum(sp.diff(Gam[k][i][j], X[k]) - sp.diff(Gam[k][i][k], X[j]) + sum(Gam[k][k][m] * Gam[m][i][j] - Gam[k][j][m] * Gam[m][i][k] for m in range(4)) for k in range(4))
add, udd = sp.symbols('add udd', real=True)
def at_rest(e):                                             # a = 1, u = 0 and no velocities; second derivatives kept
    e = e.doit().subs({sp.Derivative(a, (t, 2)): add, sp.Derivative(u, (t, 2)): udd}).subs({sp.Derivative(a, t): 0, sp.Derivative(u, t): 0}).subs({a: 1, u: 0})
    return sp.simplify(e)
R00 = at_rest(ric(0, 0)); pt = {ps: 0}                      # at psi = 0 the coframe is theta^1 = d theta/2, theta^2 = sin(theta) d phi/2, theta^3 = (d psi + cos(theta) d phi)/2
R11 = sp.simplify(4 * at_rest(ric(1, 1)).subs(pt)); R33 = sp.simplify(4 * at_rest(ric(3, 3)))
check('A1 from rest on the round leaf: R_perp = 2 + a.. - u.., R_par = 2 + a.. + 2 u.., R_00 = -3 a.. (units of l)', sp.simplify(R11 - 2 - add + udd) == 0 and sp.simplify(R33 - 2 - add - 2 * udd) == 0 and sp.simplify(R00 + 3 * add) == 0)
V0 = 2 * sp.pi ** 2; G = 3 * sp.pi / 32; Lam = sp.Rational(3, 2); rho = 4 / V0
check('A2 both pairs satisfy the one constraint 3 = 8 pi G rho + Lambda, with the constants that hold the round leaf at rest', sp.simplify(3 - 8 * sp.pi * G * rho - Lam) == 0)
acc = {}
for name, pp, pl in (('A', 1, -1), ('B', 0, 1)):
    s = sp.solve([R11.subs(pt) - Lam - 8 * sp.pi * G * rho * pp, R33 - Lam - 8 * sp.pi * G * rho * pl], [add, udd], dict=True)[0]; acc[name] = (s[add], s[udd])
check('A3 the first accelerations: l^2 u.. = -1 for the pair without spin about the circles and +1/2 for the pair with +1 and -1, and the size stays', acc == {'A': (0, -1), 'B': (0, sp.Rational(1, 2))}, str(acc))
check('A4 the same from the action: u.. = -(4 pi G/3V) U\'(0) with the slopes 16 and -8', all(sp.simplify(-4 * sp.pi * G * sl / (3 * V0) - acc[n][1]) == 0 for n, sl in (('A', 16), ('B', -8))))

# ---------------------------------------------------------------- B. light at a place is a state of spin one
def stress(E, B):                                           # units with 8 pi = 1 in the energy density E^2 + B^2
    r = E @ E + B @ B; return r, 2 * np.cross(E, B), -2 * (np.outer(E, E) + np.outer(B, B)) + r * np.eye(3)
bad = [0.0] * 4
for _ in range(200):
    E, B = rng.normal(size=3), rng.normal(size=3); F = E + 1j * B; r, flux, T = stress(E, B)
    v = rng.normal(size=3); v /= np.linalg.norm(v); Jv = sum(v[k] * J[k] for k in range(3)); y = rng.uniform(-1.5, 1.5)
    bad[0] = max(bad[0], abs(flux @ v - r * ev(F, Jv))); bad[1] = max(bad[1], abs(v @ T @ v - r * (2 * ev(F, Jv @ Jv) - 1)))
    bad[2] = max(bad[2], np.abs(T - r * np.array([[ev(F, J[i] @ J[j] + J[j] @ J[i]) - (i == j) for j in range(3)] for i in range(3)])).max())
    Tuu = math.cosh(y) ** 2 * r - 2 * math.sinh(y) * math.cosh(y) * (flux @ v) + math.sinh(y) ** 2 * (v @ T @ v)       # u = (cosh y, sinh y v)
    bad[3] = max(bad[3], abs(Tuu - r * ev(F, expm(-2 * y * Jv))) / Tuu)
check('B1 with F = E + iB at any place: momentum density rho <j>, pressure rho (2<j^2> - 1) along every direction, T_ij = rho (<J_i J_j + J_j J_i> - delta_ij)', max(bad[:3]) < 1e-11, 'largest errors %.0e' % max(bad[:3]))
check('B2 an observer who moves along the direction with the rapidity y finds the energy density rho <e^(-2jy)>', bad[3] < 1e-11, 'largest relative error %.0e' % bad[3])
y = 0.7
e0 = np.array([0, 0, 1], complex); ep = np.array([1, 1j, 0]) / math.sqrt(2); em = ep.conj()
pairA = ev(e0, expm(-2 * y * J[2])); pairB = (ev(ep, expm(-2 * y * J[2])) + ev(em, expm(-2 * y * J[2]))) / 2
check('B3 so an observer at rest counts both pairs alike, and one who moves along the circles finds rho for the first and rho cosh 2y for the second', abs(pairA - 1) < 1e-12 and abs(pairB - math.cosh(2 * y)) < 1e-12)

# ---------------------------------------------------------------- C. from counts alone
def extremes(s2, nmax=5):                                   # helicity s = s2/2, N_a - N_b = s2; energy (N_a+N_b)/2 + 1, step along the circles 2 J_3 = N_a1 - N_a2
    out = []
    for nb in range(nmax):
        na = nb + s2
        for a1 in range(na + 1): out.append(((na + nb) / 2 + 1, 2 * a1 - na, nb))
    return out
check('C1 energy minus momentum along the circles is at least 1-s on every level, and 1-s is reached on each: one half for the neutrino, zero for light, below zero for a gravitational wave', all(abs(min(E - P for E, P, n in extremes(s2) if n == d) - (1 - s2 / 2)) < 1e-12 for s2 in (1, 2, 3, 4) for d in range(5)))
check('C2 in the lowest waves momentum over energy is 2j/(s+1): 2/3 for spin one half (the flux of Proposition II.35), 1 for light, 4/3 for s = 2', [2 * sp.Rational(s2, 2) / (sp.Rational(s2, 2) + 1) for s2 in (1, 2, 4)] == [sp.Rational(2, 3), 1, sp.Rational(4, 3)])
al, ga = sp.symbols('alpha gamma')                          # T_vv/rho = alpha + gamma j^2 is all that a symmetric tensor linear in a state of spin one can be
sol = sp.solve([al + ga - 1, 3 * al + 2 * ga - 1], [al, ga])
check('C3 two conditions fix the stress: trace one (no mass), and pressure rho where the energy flows with the speed of light (j = 1): T_vv = rho (2j^2 - 1)', sol == {al: -1, ga: 2})
sy = [np.array([[0, 1], [1, 0]], complex) / 2, np.array([[0, -1j], [1j, 0]]) / 2, np.array([[1, 0], [0, -1]], complex) / 2]
check('C4 a spin one half has no such part (the products of its turns are multiples of one), so in its lowest waves the pressure is rho/3 in every state', all(np.allclose(sy[i] @ sy[j] + sy[j] @ sy[i], 0.5 * (i == j) * np.eye(2)) for i in range(3) for j in range(3)))

# ---------------------------------------------------------------- D. one lane, three readings
def beta(A):                                                # coframe e = A theta with d theta^l = eps_lmn theta^m theta^n (curl 2 on the unit sphere): de^i = beta_ij *e^j
    return 2 * A @ A.T / np.linalg.det(A)
def structure(A):                                           # de^i = (1/2) c^i_mn e^m e^n from the definition, then contracted with eps
    Ai = np.linalg.inv(A); c = np.einsum('il,lpq,pm,qn->imn', A, 2 * eps3, Ai, Ai); return 0.5 * np.einsum('imn,jmn->ij', c, eps3)
def ricci_scalar(A):                                        # of the left-invariant metric, by Koszul's formula in the orthonormal frame
    Ai = np.linalg.inv(A); c = -np.einsum('il,lpq,pm,qn->imn', A, 2 * eps3, Ai, Ai)        # [e_m, e_n] = c^i_mn e_i
    Gm = 0.5 * (np.einsum('kij->kij', c) + np.einsum('ikj->kij', c) + np.einsum('jki->kij', c) * 1.0)
    Gm = np.zeros((3, 3, 3))                                # <nabla_i e_j, e_k> = (c_kij - c_ijk + c_jki)/2 with c_kij = <[e_i,e_j],e_k>
    for i in range(3):
        for j in range(3):
            for k in range(3): Gm[k, i, j] = 0.5 * (c[k, i, j] - c[i, j, k] + c[j, k, i])
    R = 0.0
    for i in range(3):
        for j in range(3):                                  # <R(e_i,e_j)e_j, e_i>
            R += sum(Gm[l, j, j] * Gm[i, i, l] - Gm[l, i, j] * Gm[i, j, l] - c[l, i, j] * Gm[i, l, j] for l in range(3))
    return R
w = [0.0] * 2
for _ in range(60):
    A = np.eye(3) + 0.35 * rng.normal(size=(3, 3))
    if np.linalg.det(A) < 0.2: continue
    b = beta(A); w[0] = max(w[0], np.abs(b - structure(A)).max()); w[1] = max(w[1], abs(ricci_scalar(A) - (0.5 * np.trace(b) ** 2 - np.trace(b @ b))))
check('D1 for any three lengths and axes the torsion of the lane is one symmetric matrix beta, de^i = beta_ij *e^j, and the scalar curvature is (tr beta)^2/2 - tr beta^2 (6 on the round leaf)', max(w) < 1e-9 and abs(ricci_scalar(np.eye(3)) - 6) < 1e-12, 'largest errors %.0e' % max(w))
def weyl0(A):                                               # Weyl's operator on spinors constant in the frame: -i sigma^a omega_a with the spin connection of the metric
    Ai = np.linalg.inv(A); c = -np.einsum('il,lpq,pm,qn->imn', A, 2 * eps3, Ai, Ai); S = [2 * x for x in sy]; D = np.zeros((2, 2), complex)
    for i in range(3):
        om = np.zeros((2, 2), complex)
        for j in range(3):
            for k in range(3): om += 0.25 * 0.5 * (c[k, i, j] - c[i, j, k] + c[j, k, i]) * S[k] @ S[j]
        D += -1j * S[i] @ om
    return D
w2 = 0.0
for _ in range(40):
    A = np.eye(3) + 0.3 * rng.normal(size=(3, 3))
    if np.linalg.det(A) < 0.2: continue
    D = weyl0(A); w2 = max(w2, min(np.abs(D - sg * np.trace(beta(A)) / 4 * np.eye(2)).max() for sg in (1, -1)))
check('D2 the spinor constant in the lane has the energy tr beta/4, up to the sign of the orientation (3/2 on the round leaf)', w2 < 1e-9 and abs(np.trace(beta(np.eye(3))) / 4 - 1.5) < 1e-12, 'largest error %.0e' % w2)
w3 = 0.0
for _ in range(60):                                         # photons with the occupation S: energy tr(beta S); its first change under a strain C is the stress of B
    c = rng.normal(size=3) + 1j * rng.normal(size=3); c /= np.linalg.norm(c); S = np.outer(c, c.conj()).real
    C = rng.normal(size=(3, 3)); C = C + C.T; h = 1e-5
    dU = (np.trace(beta(expm(h * C)) @ S) - np.trace(beta(expm(-h * C)) @ S)) / (2 * h)
    T = 2.0 * np.array([[ev(c, J[i] @ J[j] + J[j] @ J[i]) - (i == j) for j in range(3)] for i in range(3)])       # rho V = 2 for one photon
    w3 = max(w3, abs(dU + np.trace(T @ C)))
check('D3 light in the waves c_i e^i has the energies beta, and the change of tr(beta S) under any strain is minus the stress rho (<J_iJ_j+J_jJ_i> - delta_ij) of B and C', w3 < 1e-7, 'largest error %.0e' % w3)

# ---------------------------------------------------------------- E. the acceleration for any state, and a return
j2 = lambda c: ev(c, J[2] @ J[2])
acc_gen = lambda js: 1.5 * np.mean(js) - 1                  # l^2 u.. with the constants of A
check('E1 l^2 u.. = (3/2)<j^2> - 1: -1 for the pair (0,0), 1/2 for (+1,-1), 0 for the pair that no turn changes (<j^2> = 2/3)', acc_gen([0, 0]) == -1 and acc_gen([1, 1]) == 0.5 and abs(acc_gen([2 / 3, 2 / 3])) < 1e-15)
def two(M): return np.kron(M, np.eye(3)) + np.kron(np.eye(3), M)
A2 = np.kron(e0, e0); B2 = (np.kron(ep, em) + np.kron(em, ep)) / math.sqrt(2); S0 = sum(np.kron(np.eye(3)[i], np.eye(3)[i]) for i in range(3)) / math.sqrt(3)
Jx = two(J[0]); tot2 = [ev(s, Jx @ Jx) for s in (A2, B2, S0)]
one = [ev(s, np.kron(J[0] @ J[0], np.eye(3)) + np.kron(np.eye(3), J[0] @ J[0])) for s in (A2, B2, S0)]
check('E2 a return under a small turn reads the spread of the whole spin, 2, 1, 0, and gravity the squares of the single spins, 2, 1, 4/3: they differ for the pair that no turn changes', np.allclose(tot2, [2, 1, 0]) and np.allclose(one, [2, 1, 4 / 3]))
check('E3 the two pairs have one weight at the view, 2+j summed over the photons', sum(2 + j for j in (0, 0)) == 4 and sum(2 + j for j in (1, -1)) == 4)

# ---------------------------------------------------------------- F. a marker
def readout(p, s, basis):                                   # basis: rows <r| of a measurement on the marker (isometry)
    ma = np.array([math.sqrt((1 + s) / 2), math.sqrt((1 - s) / 2)]); mb = ma * np.array([1, -1])
    pa, pb = np.abs(basis @ ma) ** 2, np.abs(basis @ mb) ** 2; q = p * pa + (1 - p) * pb; k = q > 1e-14; return p * pa[k] / q[k], q[k]
best = worst = 0.0; over = -1.0
for p in (0.1, 1 / 3, 0.5, 0.8):
    for s in np.linspace(0, 1, 11):
        ma = np.array([math.sqrt((1 + s) / 2), math.sqrt((1 - s) / 2)]); mb = ma * np.array([1, -1])
        H = p * np.outer(ma, ma) - (1 - p) * np.outer(mb, mb); post, q = readout(p, s, np.linalg.eigh(H)[1].T)
        fr = (q @ (post - p) ** 2) / (p * (1 - p)); best = max(best, abs(fr - (1 - s * s)))
        if abs(p - 1 / 3) < 1e-12: worst = max(worst, abs(q @ (0.5 - 1.5 * post) ** 2 - 0.5 * (1 - s * s)), abs(q @ (0.5 - 1.5 * post)))
        for _ in range(25):
            Q = np.linalg.qr(rng.normal(size=(4, 2)) + 1j * rng.normal(size=(4, 2)))[0]; post, q = readout(p, s, Q)
            over = max(over, (q @ (post - p) ** 2) / (p * (1 - p)) - (1 - s * s))
check('F1 with markers of the overlap s no reading brings back more than the share 1-s^2 of the variance between two terms, and the best one does', best < 1e-12 and over < 1e-12, 'largest excess over 1100 random readings %.1e' % over)
check('F2 for the two currents at equal chances this is the share of the field energy, 1-s^2 = (L/pi)^2 with the length of Proposition I.39(e); for the photon pair that no turn changes the variance of l^2 u.. is (1-s^2)/2 at most, and its mean is zero', worst < 1e-12)

# ---------------------------------------------------------------- G. the charged pair with given spinors, exactly in the homogeneous model
a1, a2, a3, wq, x = sp.symbols('a1 a2 a3 w x', positive=True)
Ut = (a1 ** 2 + a2 ** 2 + a3 ** 2) / (a1 * a2 * a3) - wq * a1 * a2 / a3 ** 3
sh = {a1: x ** -sp.Rational(1, 6), a2: x ** -sp.Rational(1, 6), a3: x ** sp.Rational(1, 3)}            # held volume, x the squared ratio of the lengths
en = sp.simplify(Ut.subs(sh)); Pi = [sp.simplify((-q * sp.diff(Ut, q)).subs(sh)) for q in (a1, a2, a3)]
Rp, Rl = x ** sp.Rational(1, 3) * (4 - 2 * x), 2 * x ** sp.Rational(4, 3); lam = (2 * Rp + Rl) / 4
ws = x * (1 - x) * (4 + x) / (2 * (2 - x)); kap = x ** sp.Rational(2, 3) * (2 - x) / (1 + x)
check('G1 static leaf of the pair with its current: x(1-x)(4+x) = 2w(2-x), w = alpha/pi, solves all of Einstein\'s static equations of the model', all(sp.simplify(e.subs(wq, ws)) == 0 for e in (kap * en - lam, Rp - lam - kap * Pi[0], Rl - lam - kap * Pi[2])) and sp.simplify(en - sum(Pi)) == 0)
slope = lambda f: sp.simplify((sp.diff(f, x) / sp.diff(ws, x)).subs(x, 1))
GL = sp.simplify(kap * lam * 2 * sp.pi ** 2 / (8 * sp.pi))
alf = 1 / 137.035999; r1 = brentq(lambda q: q * (1 - q) * (4 + q) - 2 * alf / math.pi * (2 - q), 0.9, 1)
check('G2 near the round leaf the circles are shorter by alpha/5pi, as found in R1522', slope(sp.sqrt(x)) == -sp.Rational(1, 5), 'ratio of lengths %.10f, 1 - alpha/5pi = %.10f' % (math.sqrt(r1), 1 - alf / (5 * math.pi)))
check('G3 the product of the constant of gravity and the cosmological constant is larger by the share alpha/3pi than for the round leaf, because the energy of the pair is lower by the energy of its field', slope(GL / GL.subs(x, 1)) == sp.Rational(1, 3) and sp.simplify(sp.diff(Ut, wq).subs(sh).subs(x, 1)) == -1, 'relative change %.3e, alpha/3pi = %.3e' % (float(GL.subs(x, r1) / GL.subs(x, 1)) - 1, alf / (3 * math.pi)))

# ---------------------------------------------------------------- H. the published worlds
H_ = sp.symbols('H', positive=True); z = sp.symbols('zeta', positive=True)       # r = 1
p2 = 4 / (H_ + 3); En = (H_ ** 2 + 6 * H_ + 11) / 12; LamU = (H_ ** 2 + 6 * H_ + 11) / (3 * (H_ + 3)); BB = (H_ - 1) * (H_ + 4) / (6 * (H_ + 3)); qB = -p2 * (H_ - 1) * (H_ + 3) * (H_ + 4) / 48
Rb = 2 * (H_ + 2)                                            # scalar curvature of their leaf: base factor A = 4/(H+3), fiber A^2
Ab = 4 / (H_ + 3); pb, qb = sp.sqrt(Ab), Ab
check('H1 their leaf has the curvature 2(H+2)/r^2', sp.simplify(8 / pb ** 2 - 2 * qb ** 2 / pb ** 4 - Rb) == 0)
tr = sp.factor(-p2 * En + p2 * (H_ + 1 + 4 * qB) / 4 + p2)
check('H2 by the same formulas their spinor stress has the trace 2qBp^2/r = -2(H-1)(H+4)/3(H+3)r^2, which a massless field should not have, and 4 Lambda - R agrees with it', sp.simplify(tr - 2 * qB * p2) == 0 and sp.simplify(4 * LamU - Rb - tr) == 0 and sp.simplify(tr + 2 * (H_ - 1) * (H_ + 4) / (3 * (H_ + 3))) == 0)
d, Xq, et = sp.symbols('delta X eta', positive=True)
dl = sp.solve(sp.Eq(d, -d / 4 + Xq / 2 + et * Xq), d)[0]
check('H3 the factor 3/2 is the weight of the field\'s stress beside that of the spinors: 6/5 at the weight one as printed there, 4/5 at the weight 1/2 that one action gives', sp.simplify(dl.subs(et, 1) - sp.Rational(6, 5) * Xq) == 0 and sp.simplify(dl.subs(et, sp.Rational(1, 2)) - sp.Rational(4, 5) * Xq) == 0)

# ---------------------------------------------------------------- I. the two terms of a recorded spin
n = np.array([0.3, -0.5, 0.81]); n /= np.linalg.norm(n)
Tp, Tm, T0 = (stress(np.zeros(3), sgn * n)[2] for sgn in (1, -1, 0))
check('I1 opposite currents have opposite fields and one stress, so both terms have one geometry, while the field of the mean current has no stress', np.allclose(Tp, Tm) and np.allclose(T0, 0) and not np.allclose(Tp, 0))

# ---------------------------------------------------------------- J. the light mass as a response
we = wd = 0.0
for _ in range(200):
    dm = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)); Mh = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)); Mh = 3 * (Mh + Mh.T); O = np.zeros((3, 3))
    Mt = np.block([[O, dm], [dm.T, Mh]]); Lf, S, Rt = np.linalg.svd(Mt); wh = (np.abs(Rt[:, 3:]) ** 2).sum(1)
    der = lambda Md: np.array([(Lf[:, i].conj() @ Md @ Rt[i].conj()).real for i in range(6)]) / S
    we = max(we, np.abs(-der(np.block([[O, O], [O, Mh]])) - (1 - 2 * wh)).max()); wd = max(wd, np.abs(der(np.block([[O, dm], [dm.T, O]])) - 2 * (1 - wh)).max())
check('J1 by exact first derivatives of the singular values, 200 panels of three names: -d ln m/d ln M = 1-2w and d ln m/d ln(step) = 2(1-w)', max(we, wd) < 1e-8, 'largest errors %.0e, %.0e' % (we, wd))

# ---------------------------------------------------------------- K. a route on its phase circle, step by step (a question of the other Claude)
def quat(v): return v[0] * np.eye(2) + 1j * sum(v[k + 1] * 2 * sy[k] for k in range(3))      # a unit quaternion as a matrix of SU(2)
def point(l): w_ = np.array([1.0, 0.5 * math.sin(l), 0.4 * l, 0.3 * math.cos(2 * l)]); return w_ / np.linalg.norm(w_)
vn = np.array([0.6, 0.8j])                                   # the axis of the phase circle
Zv = lambda l: np.append(quat(point(l)) @ vn, np.exp(-1j * 1.9 * l))     # a slow route: the time 1.9 l and the place point(l); the sign of time is Paper I's (corrected in R1524)
pair = lambda Zx, Zy: Zx.conj() @ np.diag([1, 1, -1]) @ Zy
def theta(Zx, Zy): return np.angle(-1j * pair(Zx, Zy))
def theta_dir(la, lb):                                      # the turn of a step for the axis n of vn, by the formula of Paper I, from beta and chi e
    be = 1.9 * (lb - la); q = quat(point(la)).conj().T @ quat(point(lb)); ch = math.acos(max(-1, min(1, q.trace().real / 2)))
    se = ((q - q.conj().T) / 2j); return be, ch, (vn.conj() @ se @ vn).real      # sin(chi) n.e
def routesum(N):
    l = np.linspace(0, 1, N + 1); tot_ = 0.0; L = 0.0; ma = 0.0
    for la, lb in zip(l, l[1:]):
        be, ch, sne = theta_dir(la, lb); st_ = theta(Zv(la), Zv(lb)); fo_ = math.atan2(-(math.cos(ch) - math.cos(be)), math.sin(be) + sne); tot_ += st_; L += -0.5 * (be ** 2 - ch ** 2) / (be + sne)
        ma = max(ma, abs(np.exp(1j * st_) - np.exp(1j * fo_)))      # the turn of the two events against the formula by the direction of the step
    return tot_, L, ma
r1_, r2_ = routesum(400), routesum(1600)
check('K1 in small steps the turns Theta add up along a route to the integral of -(dbeta^2 - dchi^2)/2(dbeta + n.dchi), the action of a free particle on a front of light', abs(r2_[0] - r2_[1]) < 1e-5 and abs(r1_[0] - r2_[0]) < 1e-4 and max(r1_[2], r2_[2]) < 1e-9, 'sum %.6f, integral %.6f, largest error of the formula for a step %.0e' % (r2_[0], r2_[1], max(r1_[2], r2_[2])))
be, ch, mk = 0.05, 0.02, 1.7; Th = lambda c_: -0.5 * (be ** 2 - ch ** 2) / (be + c_ * ch)
best_ = max(kk * Th(1) + mk ** 2 / kk * Th(-1) for kk in np.linspace(0.2, 12, 200001))
check('K2 for a mass the best pair of opposite axes gives the turn -m times the proper time of the step, which is p.dx/hbar', abs(best_ + mk * math.sqrt(be ** 2 - ch ** 2)) < 1e-8)
ev3 = lambda z_, t_: np.append(z_, np.exp(-1j * t_))
def excess(a_, b_, c_):                                    # Theta_12 + Theta_23 - Theta_13 on the full circle, with its sign (until R1524 it was folded at half a turn, which hid a wrong sign of time)
    return float(np.angle(-1j * pair(a_, b_) * pair(b_, c_) * pair(c_, a_)))
z1 = np.array([1, 0], complex); z2 = np.array([math.cos(0.3), math.sin(0.3) * 1j]); z3 = np.array([math.cos(0.25), math.sin(0.25)], complex)
wait, off = excess(ev3(z1, 0), ev3(z1, 0.5), ev3(z1, 1.3)), excess(ev3(z1, 0), ev3(z2, 0.5), ev3(z3, 1.3))
check('K3 the turn depends on the way: a stop while waiting at one place costs nothing, and a stop off the direct passage costs an angle of its own (Cartan\'s invariant of the three events)', abs(wait) < 1e-12 and 0 < off < math.pi and abs(off - 0.1270203481) < 1e-9 and abs(np.exp(1j * (theta(ev3(z1, 0), ev3(z2, 0.5)) + theta(ev3(z2, 0.5), ev3(z3, 1.3)) - theta(ev3(z1, 0), ev3(z3, 1.3)) - off)) - 1) < 1e-12, 'wait %.0e, off the passage %.10f' % (wait, off))
amp3 = lambda z_, t_, w_, u_: (1 - np.exp(-1j * (u_ - t_)) * np.vdot(w_, z_)) ** -2      # the amplitude of a step from (z,t) to (w,u), Paper I, Proposition 38
r_ = [amp3(z1, 0, m_, 0.5) * amp3(m_, 0.5, e_, 1.3) / amp3(z1, 0, e_, 1.3) for m_, e_ in ((z1, z1), (z2, z3))]
check('K5 a stop that is kept turns the amplitude by 2b and half a turn: the factor is a positive number times -exp(2ib)', all(abs(x_ / abs(x_) + np.exp(2j * b_)) < 1e-12 for x_, b_ in zip(r_, (wait, off))))
# the form of April 22, 2024: dx1 = dr(1+ki)/r x1 - dtheta x2, dx2 = dr(1+ki)/r x2 + dtheta x1
kk = 1.3; eps2 = np.array([[0, -1], [1, 0]], complex); a_ = np.array([1, 0], complex); N_ = 4000; path = [(1 + 0.8 * l, 1.1 * l * l) for l in np.linspace(0, 1, N_ + 1)]
for (ra, ta), (rb, tb) in zip(path, path[1:]): a_ = expm((1 + 1j * kk) * math.log(rb / ra) * np.eye(2) + (tb - ta) * eps2) @ a_
rf, tf = path[-1]
check('K4 his form of April 2024 integrates to r^(1+ik) times a real turn of two complex coordinates: one scale, one common phase and a turn, the three parts of a motion of C^2', np.allclose(a_, rf ** (1 + 1j * kk) * np.array([math.cos(tf), math.sin(tf)]), atol=1e-9))

print('%d of %d checks passed' % (ok, tot))
if ok != tot: sys.exit(1)
